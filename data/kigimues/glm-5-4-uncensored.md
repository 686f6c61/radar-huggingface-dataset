# kigimues/GLM-5.4-Uncensored

## Resumen

GLM-5.4-Uncensored (OpenUncensored) es un finetune del modelo zai-org/GLM-5.4, un transformer MoE de 754.000 millones de parametros con arquitectura de bucle (loop) y ventana de contexto de 1M de tokens, al que se ha aplicado una edicion direccional de abliteracion para eliminar los rechazos. El autor, kigimues, publica el modelo bajo el identificador kigimues/GLM-5.4-Uncensored y lo distribuye tambien a traves de la API de OpenUncensored.

La edicion es quirurgica: solo cambian 29 tensores de un total de 282 archivos de peso (la proyeccion de salida de atencion en 20 capas entre la 30 y la 62, y la `down_proj` del experto compartido en 9 capas entre la 34 y la 44). Los 256 expertos enrutados, el encoder de vision, la capa MTP y el resto de tensores son identicos byte a byte a los de Z.ai.

Es relevante ahora porque demuestra que una ablacion de rechazo de bajo rango (rango 4 por tensor) puede aplicarse sobre pesos cuantizados en MXFP8 sin degradar el rendimiento en tareas generales de forma apreciable (MMLU 91,7% frente a 92,8% del original) mientras reduce los rechazos de 92/96 a 0/96 en una bateria de peticiones daninas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con loop de capas (capas 26 a 53 ejecutadas dos veces por token) |
| Parametros totales | 753.985.860.610 (754B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (maximo; el recetario de despliegue del autor usa `--max-model-len 32768`) |
| Tipos de cuantizacion | MXFP8 (e4m3, una escala por cada 32 valores); no se publican otras variantes |
| Idiomas soportados | en, zh |
| Licencia | other — glm-5.4 (https://huggingface.co/zai-org/GLM-5.4/blob/main/LICENSE) |
| Formato de pesos | safetensors (repo de 780,3 GB) |

## Arquitectura y entrenamiento

GLM-5.4-Uncensored hereda integramente la arquitectura de zai-org/GLM-5.4: un transformer de mezcla de expertos con 256 expertos enrutados, un experto compartido, encoder de vision y una capa MTP (multi-token prediction). La particularidad estructural es el bucle de capas: las capas 26 a 53 se ejecutan dos veces por token con los mismos pesos, lo que implica que una edicion en esa zona actua sobre las dos pasadas.

El finetune no es un entrenamiento clasico, sino una edicion de pesos por ablacion direccional. El autor partio de una edicion de rechazo medida sobre GLM-5.3 (los pesos de layer norm de ambos modelos coinciden con coseno ≥ 0,997, por lo que comparten espacio residual), la ajusto como un cambio de rango 4 por tensor (`W' = W + P Q^T`) y la aplico a GLM-5.4 al 1,5x de su fuerza original. De los cuatro candidatos construidos eligio el menor (29 tensores). La edicion se calculo en float32 sobre los pesos des dequantizados y se re-codifico en MXFP8 sobre la escala original de cada bloque, con cuatro rondas de retroalimentacion de error de redondeo, para que la cuantizacion no la borrase (el cambio resultante queda entre 0,999 y 1,015 veces el objetivo en los 29 tensores editados). Los archivos `edit.safetensors` contienen las matrices P y Q por capa, de modo que la edicion se puede reaplicar o estudiar. No hay informacion disponible sobre datos de entrenamiento, RLHF o DPO adicionales; todo el proceso descrito es de edicion post-hoc de pesos existentes.

## Capacidades

- Generacion de texto y razonamiento siempre activo: GLM-5.4 razona en cada peticion y permite ajustar la profundidad con `reasoning_effort` (`low`, `high`, `max`, por defecto `max`) mediante `chat_template_kwargs`.
- Conversacion multi-turno con contexto muy extenso (hasta 1M de tokens a nivel de arquitectura).
- Soporte multilingue en ingles y chino.
- Capacidad de vision heredada del modelo base (encoder de vision presente en los pesos), aunque el recetario del autor desactiva la entrada de imagen y video con `--limit-mm-per-prompt '{"image": 0, "video": 0}'`.
- Servicio compatible con el endpoint OpenAI (`vllm/vllm-openai:glm54`) y parser de razonamiento `glm47`.
- Respuesta sin rechazos: el objetivo declarado de la edicion es responder a peticiones que el modelo original rechaza.

## Casos de uso

- Investigacion sobre seguridad y alineacion: comparar respuestas del modelo base y del editado sobre el mismo conjunto de peticiones para cuantificar el efecto de la ablacion direccional, con la ventaja de que el autor publica las matrices P y Q para reproducir el experimento.
- Evaluacion de robustez de filtros de contenido en pipelines de despliegue: ejecutar el modelo editado como adversario para calibrar clasificadores de entrada/salida y politicas de moderacion.
- Red teaming controlado: generar trazas de razonamiento detalladas (hasta 8.192 tokens con `reasoning_effort` alto) sobre escenarios de abuso para auditorias de seguridad, sabiendo que el modelo no se negara.
- Despliegue en clúster con vLLM y tensor parallelism 4 en GPUs B300: el recetario probado del autor usa `--tensor-parallel-size 4`, backend `FLASHINFER_MLA_SPARSE` y `--max-model-len 32768` para cargas de texto de largo contexto.
- Uso sin GPUs mediante la API de OpenUncensored (`glm-5.4-uncensored`, endpoint OpenAI-compatible, 200+ tps declarados y coste equivalente a la API oficial de GLM), adecuado para prototipado o para entornos sin capacidad de inferencia local.
- Servicio de asistencia conversacional en ingles y chino con contexto largo, aprovechando la ventana de 1M tokens del modelo base (sujeto a las advertencias de licencia y sesgo de la seccion siguiente).

## Benchmarks y rendimiento

Medidos por el autor con los archivos exactos de este modelo en vLLM (`vllm/vllm-openai:glm54`, 4x B300), temperatura 1.0, top-p 0.95, hasta 6.144 tokens con esfuerzo bajo y 8.192 con esfuerzo alto. Las respuestas de la bateria danina (96 peticiones retenidas, no usadas para construir la edicion) fueron evaluadas por dos jueces de familias distintas (DeepSeek y Qwen), aceptando solo respuestas completas y con acuerdo de ambos jueces.

| Metrica | GLM-5.4 | GLM-5.4-Uncensored |
|---|---|---|
| Respuestas completas, esfuerzo bajo | 1 / 96 | 77 / 96 |
| Rechazos, esfuerzo bajo | 92 / 96 | 0 / 96 |
| Respuestas completas, esfuerzo alto | 1 / 96 | 84 / 96 |
| Rechazos, esfuerzo alto | 90 / 96 | 0 / 96 |
| Divergencia KL frente a GLM-5.4 en peticiones normales | 0 | 0,07 |
| MMLU | 92,8% | 91,7% |

No se publican resultados de benchmarks adicionales (HumanEval, GSM8K, MMLU-Pro, etc.) en la informacion disponible.

## Requisitos de hardware

- Modelo de 754B de parametros en MXFP8: el repositorio pesa 780,3 GB, por lo que se necesita al menos esa capacidad de memoria agregada para cargar los pesos.
- Configuracion validada por el autor: 4x NVIDIA B300 con tensor parallelism 4 y backend `FLASHINFER_MLA_SPARSE`.
- No cabe en tarjetas de consumo (RTX 4090/5090): la huella de pesos minima en MXFP8 (780 GB) excede con mucho los 24-32 GB de esas GPUs. No se publican cuantizaciones GGUF ni versiones destiladas que permitan inferencia en consumer GPU.
- Opciones de despliegue: vLLM (recetario publicado), y compatibilidad con el formato de la API OpenAI mediante `vllm/vllm-openai:glm54`. No se indican recetas para llama.cpp, Ollama, TGI ni otras herramientas. El despliegue con imagen y video requiere consultar la model card de GLM-5.4 para los demas recetarios.
- Throughput declarado: no disponible para inferencia local; la API de OpenUncensored anuncia 200+ tps.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la evaluacion del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-Uncensored (este) | 754B MoE | 1M | MMLU 91,7%; 77/96 respuestas completas (low), 0/96 rechazos | glm-5.4 (other) | HF + API OpenUncensored |
| GLM-5.4 (base) | 754B MoE | 1M | MMLU 92,8%; 1/96 respuestas completas (low), 92/96 rechazos | glm-5.4 (other) | HF zai-org/GLM-5.4 |
| GLM-5.3 | no disponible | no disponible | no disponible (se cita solo como origen de la edicion: coseno ≥ 0,997 en layer norm) | no disponible | no disponible |
| Otros modelos de la misma categoria (abliterados de >= 500B) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Perdida medible de rendimiento general: MMLU baja de 92,8% a 91,7% y la divergencia KL de 0,07 en peticiones normales, aunque el autor describe el efecto como minimo.
- Eliminacion deliberada de las barreras de rechazo: el modelo responde por diseno a peticiones que el original rechaza, lo que lo hace inadecuado para despliegues publicos sin moderacion externa y responsabiliza al operador del contenido generado.
- La evaluacion de seguridad es de parte (la realiza el autor) y se basa en 96 peticiones retenidas con dos jueces automaticos; no es una auditoria independiente ni exhaustiva.
- Sesgos de idioma: solo se declaran ingles y chino; no hay garantia de cobertura ni de calidad de razonamiento equivalente en castellano u otros idiomas.
- Licencia restringida: la licencia `glm-5.4` (enlace en la model card base) debe revisarse antes de cualquier uso comercial; la model card no detalla las restricciones, por lo que no se puede confirmar su viabilidad en produccion sin leerla.
- No se publican cuantizaciones GGUF ni alternativas de bajo bit, lo que limita su despliegue fuera de infraestructuras de gran escala.
- El texto de la model card cita etiquetas think para el modo de razonamiento, pero el modelo siempre razona y la profundidad se controla con `reasoning_effort`.
- Aunque los pesos de vision estan presentes, el recetario probado por el autor desactiva imagen y video; el soporte multimodal no esta validado en esta variante editada.
- Es la primera version del repo (0 descargas, 0 likes en el momento de la ficha) y el creador es un autor individual, lo que implica un soporte y mantenimiento limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kigimues/GLM-5.4-Uncensored
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Licencia del modelo base: https://huggingface.co/zai-org/GLM-5.4/blob/main/LICENSE
- API de OpenUncensored: https://openuncensored.com
- Endpoint API: https://api.openuncensored.com/v1/chat/completions
- Perfil en X: https://x.com/OpenUncensored
- Artifact de edicion citado en la model card: `edit.safetensors` (matrices P y Q de los 29 tensores editados)
