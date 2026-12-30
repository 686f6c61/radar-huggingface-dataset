# Delta-OPD/Delta-OPD-rlinf-7b-to-qwen3-4b-adaptive-kl

## Resumen

Delta-OPD-rlinf-7b-to-qwen3-4b-adaptive-kl es un modelo de lenguaje de 4.411 millones de parametros derivado de Qwen/Qwen3-4B mediante destilacion on-policy con regularizacion KL adaptativa (metodo Delta-OPD). Lo publica el proyecto Delta-OPD y su proposito es transferir capacidades de razonamiento matematico desde un profesor de 7B (RLinf-7B) a un estudiante de 4B, usando DeepSeek-R1-Distill-Qwen-7B como modelo de referencia congelado para la penalizacion KL.

El interes practico del modelo esta en que documenta una receta de destilacion con un coeficiente KL que se ajusta dinamicamente en cada paso global (multiplicado por 0.99 si la recompensa media ponderada del lote es negativa y por 1.01 si es positiva, con recorte en el intervalo [0.5, 2.5]), lo que permite estudiar el equilibrio entre imitar al profesor y no degradar la distribucion del estudiante. El checkpoint publicado corresponde al paso global 60 de un entrenamiento de 300 pasos, seleccionado por su rendimiento en validacion durante el entrenamiento sobre AIME24 y AIME25.

Es un modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta, orientado a experimentacion con tecnicas de destilacion y no a despliegue en produccion. Se distribuye en formato BF16 Hugging Face safetensors bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B), con etiquetas think para razonamiento |
| Parametros totales | 4.411.424.256 (4,41 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face, BF16) |

Datos adicionales del repositorio: tamano del repo 8,8 GB, libreria `transformers`, pipeline `text-generation`, compatible con Text Generation Inference y endpoints. Modelo base: Qwen/Qwen3-4B.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3, con 4.411 millones de parametros en BF16. No se introduce ninguna modificacion arquitectonica respecto al estudiante base; la aportacion del trabajo es el procedimiento de entrenamiento. La destilacion es on-policy: el estudiante genera las respuestas que se puntuan con la recompensa, y simultaneamente se aplica una regularizacion KL adaptativa contra el estudiante inicial congelado (el propio Qwen3-4B antes del ajuste).

El profesor es RLinf-7B y el modelo de referencia es DeepSeek-R1-Distill-Qwen-7B. El coeficiente KL arranca en 2,5 y se actualiza una vez por paso global: se multiplica por 0,99 cuando la media ponderada de recompensa del lote (`delta_opd/weighted_reward_token_mean`) es negativa y por 1,01 cuando es positiva, con recorte en [0,5, 2,5]. El entrenamiento se realizo con 8 GPU, 300 pasos, 128 prompts x 4 respuestas por paso, longitud maxima de respuesta de 2.048 tokens durante el entrenamiento, optimizador AdamW con tasa de aprendizaje 1e-6. El checkpoint exportado es `global_step_60`, convertido desde FSDP a BF16 Hugging Face con `scripts/convert_fsdp_to_hf.sh`.

La seleccion de checkpoint se hizo con validacion durante el entrenamiento en los pasos 30, 60, ..., 300. La puntuacion de seleccion es la media a partes iguales de la precision en AIME24 y AIME25 (`mean@32`, 30 preguntas por conjunto, 32 muestras por pregunta), eligiendo el paso con mayor puntuacion y desempatando a favor del paso mas temprano. Los conjuntos de test retenidos no se usaron para la seleccion.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (`apply_chat_template`).
- Razonamiento matematico de competicion: el checkpoint fue seleccionado por su precision en AIME24 y AIME25.
- Modo de razonamiento con etiquetas think, heredado de Qwen3.
- Capacidad multilingue limitada a ingles y chino.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada (Qwen3-4B base lo soporta, pero no se verifica en este checkpoint).
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para este checkpoint.
- Capacidades de vision o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Investigacion en destilacion on-policy: reproducir o comparar la receta Delta-OPD con regularizacion KL adaptativa frente a variantes con KL fija, usando este checkpoint como referencia del paso 60.
- Evaluacion de transferencia de razonamiento de 7B a 4B: medir cuanto rendimiento matematico de un profesor de 7B se conserva en un estudiante de 4B, con AIME24/AIME25 como bancos de prueba.
- Estudio de dinamica de entrenamiento: analizar como evoluciona la precision en funcion del paso (30 a 300) y del coeficiente KL, ya que la model card documenta la regla de actualizacion del coeficiente.
- Generacion de soluciones matematicas paso a paso en entornos de investigacion: el modelo produce cadenas de razonamiento con etiquetas think antes de la respuesta final, util para analizar trazas de razonamiento.
- Linea base para experimentos de destilacion: servir como punto de comparacion para nuevas tecnicas de destilacion aplicadas sobre Qwen3-4B.
- Prototipado de asistentes conversacionales en ingles o chino en entornos de laboratorio, con la salvedad de que no hay validacion de produccion ni benchmarks fuera de AIME.
- Analisis de calibracion y deriva respecto al estudiante inicial: al existir un estudiante congelado de referencia (Qwen3-4B), se puede medir la divergencia KL empirica del checkpoint publicado.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de validacion durante el entrenamiento usados para seleccionar el checkpoint:

| Paso | AIME24 acc mean@32 | AIME25 acc mean@32 | Media |
|---|---|---|---|
| 60 (seleccionado) | 0,7531 | 0,6865 | 0,7198 |
| 300 | No disponible | No disponible | No disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con modelos similares en la informacion disponible. Los valores corresponden a `mean@32` sobre 30 preguntas por conjunto, con 32 muestras por pregunta, y proceden de la validacion durante el entrenamiento, no de conjuntos de test retenidos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,8 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica se necesitan entre 10 y 12 GB en BF16 para contextos moderados.
- Cuantizacion: no se publican versiones GGUF ni AWQ/GPTQ oficiales; una cuantizacion a 8 bits reduciria los pesos a unos 4,4 GB y a 4 bits a unos 2,2 GB, pero requeriria convertir el checkpoint por cuenta propia.
- GPU recomendadas: cabe en GPU de consumo con 12 GB o mas en BF16 (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090); en datacenter, A100, H100 o L40S con holgura.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12 GB de VRAM en BF16; con cuantizacion a 4 bits cabria en tarjetas de 8 GB.
- Opciones de despliegue: `transformers` con `device_map="auto"` (metodo documentado en la model card), Text Generation Inference (el repo esta marcado como compatible con TGI y endpoints), y vLLM o llama.cpp tras conversion a los formatos correspondientes (no documentado oficialmente).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Delta-OPD-rlinf-7b-to-qwen3-4b-adaptive-kl | 4,41 B | No disponible | AIME24 0,7531 / AIME25 0,6865 (mean@32, validacion) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B (modelo base) | 4,41 B | No disponible en la informacion | No disponible en la informacion | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-7B (modelo de referencia) | 7 B (aproximado, no confirmado en la informacion) | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| RLinf-7B (profesor) | 7 B (aproximado, no confirmado en la informacion) | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion externa.
- Los unicos resultados publicados son de validacion durante el entrenamiento en AIME24 y AIME25; no hay evaluacion en conjuntos de test retenidos ni en tareas generales (MMLU, codigo, etc.).
- El checkpoint publicado es el paso 60 de 300; no se documenta el rendimiento de pasos posteriores, por lo que no se sabe si el modelo esta completamente convergido.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Longitud de contexto no disponible en la informacion proporcionada; la longitud maxima de respuesta durante el entrenamiento fue de 2.048 tokens, lo que puede limitar la generacion de razonamientos largos.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados; hereda los sesgos del modelo base Qwen3-4B y de los datos de entrenamiento del profesor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los profesores y modelos de referencia (RLinf-7B y DeepSeek-R1-Distill-Qwen-7B) no se redistribuyen y tienen sus propias licencias, que deben consultarse si se reutiliza el procedimiento.
- El repositorio solo contiene pesos del estudiante, configuracion, tokenizer, configuracion de generacion, model card y licencia; no incluye checkpoints de entrenamiento, estados del optimizador, logs ni trayectorias de generacion, lo que limita la reproducibilidad completa.
- Compatibilidad con tool calling y modo agente no verificada para este checkpoint concreto.

## Enlaces

- Hugging Face: https://huggingface.co/Delta-OPD/Delta-OPD-rlinf-7b-to-qwen3-4b-adaptive-kl
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Perfil del autor en Hugging Face: https://huggingface.co/Delta-OPD
- Los resultados de busqueda web obtenidos no contienen enlaces relevantes al modelo (corresponden a Delta Air Lines, Delta Plus y otros homonimos); no se dispone de paper, blog, repositorio de codigo ni demo adicionales en la informacion proporcionada.
