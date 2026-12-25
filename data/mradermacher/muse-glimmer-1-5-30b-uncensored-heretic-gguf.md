# mradermacher/Muse-Glimmer-1.5-30B-Uncensored-Heretic-GGUF

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-Heretic-GGUF es la distribucion cuantizada por mradermacher del modelo derivado OS-Software/Muse-Glimmer-1.5-30B-Uncensored-Heretic, una variante decensoreada y abliterada de la familia Muse-Glimmer de 30.000 millones de parametros. El trabajo de mradermacher no reentrena el modelo: convierte los pesos en formato GGUF para facilitar su ejecucion en llama.cpp y entornos compatibles, con el objetivo de servir en inferencia local y despliegues sin dependencia de CUDA de gran escala.

El paquete publicado incluye doce archivos de cuantizacion (desde Q2_K hasta Q8_0, mas dos ficheros mmproj para la parte multimodal) y el repositorio ocupa aproximadamente 197,5 GB. La licencia Apache 2.0 y la compatibilidad con endpoints estandar son los elementos mas relevantes para evaluar su integracion en produccion, mientras que la etiqueta "abliterated" advierte de que se han eliminado deliberadamente capas de rechazo, lo que obliga a plantar controles propios de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de Muse-Glimmer 1.5, transformer multimodal segun los ficheros mmproj) |
| Parametros totales | 27.854.794.240 (~27,9 B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS (tag), mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles y japones |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en safetensors de transformers) |

## Arquitectura y entrenamiento
La model card del repositorio cuantizado no aporta informacion sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni los procedimientos de alineacion (RLHF/DPO). Los metadatos del Hub indican 27.854.794.240 parametros en los pesos completos y la existencia de ficheros mmproj-Q8_0 y mmproj-f16, lo que confirma que el modelo original tiene un modulo multimodal complementario, probablemente de vision.

La caracteristica definitoria es el prefijo "Uncensored-Heretic": el modelo base OS-Software/Muse-Glimmer-1.5-30B-Uncensored-Heretic ha sido sometido a un proceso de abliteration y decensoreo para reducir las capas de rechazo. No se publican detalles tecnicos del metodo empleado ni evaluaciones comparativas frente a la version no abliterada. El trabajo de mradermacher se limita a la cuantizacion estatica a GGUF con `convert_type: hf`, sin generar variantes con imatrix ni activos nuevos de entrenamiento.

## Capacidades
- Generacion de texto en ingles y japones.
- Conversacion multi-turno (pipeline "conversational" segun los tags).
- Capacidad multimodal mediante los ficheros mmproj (modulo visual).
- Razonamiento y generacion de codigo: no documentados en la ficha; deben validarse en pruebas propias.
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Modo "thinking" (etiquetas think): no disponible en la informacion.
- Decensoreado/abliterado: respuestas sin filtros de rechazo preentrenados (requiere politicas de seguridad propias).

## Casos de uso
- Despliegue local en estaciones de trabajo con GPU consumer: la cuantizacion Q4_K_M (17,0 GB) permite ejecutar el modelo en GPUs de 24 GB como la RTX 4090 usando llama.cpp.
- Generacion de texto en japones e ingles en aplicaciones de contenido: el soporte bilingue explicito permite atender mercados hispanohablantes solo con traduccion; el uso directo se limita a esos dos idiomas.
- Investigacion sobre seguridad y abliteration: comparar respuestas del modelo decensoreado frente a la version alineada para estudiar el efecto de eliminar capas de rechazo.
- Prototipos de asistentes conversacionales con control de seguridad externo: al carecer de filtros propios, se recomienda enclaustrar el modelo con moderacion y politicas de salida.
- Procesamiento de documentos e imagenes con los ficheros mmproj: cargar el modulo visual para tareas simples de vision junto al modelo de lenguaje.
- Evaluacion de cuantizaciones en pipelines CI: usar los distintos niveles Q2_K a Q8_0 para medir el impacto de la precision en la calidad de salida antes de elegir un formato de producto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia segun cuantizacion: Q2_K ~10,8 GB; Q3_K_S ~12,6 GB; Q4_K_S ~16,2 GB; Q4_K_M ~17,0 GB; Q6_K ~23,0 GB; Q8_0 ~29,7 GB.
- GPU recomendadas: RTX 4090 (24 GB) o superior para Q4 y Q5; A100 40/80 GB o H100 para Q8_0 y f16.
- Cabe en GPU consumer: si, con Q4_K_M o inferiores en RTX 4090; Q2_K puede intentarse en GPUs de 12-16 GB (3060 Ti, 4070 Ti) con poco margen para contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners GGUF. vLLM y TGI requieren pesos en safetensors; habria que usar el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-Heretic-GGUF | ~27,9 B | No disponible | Apache 2.0 | GGUF | Hugging Face |
| Muse-Glimmer-1.5-30B (base/familia) | ~27,9 B | No disponible | No disponible | Safetensors | Hugging Face |
| Modelos GGUF de ~30 B de la comunidad (p. ej. cuantizaciones Llama-family) | 30 B aprox. | Variable | Variable | GGUF | Hugging Face |

La comparativa concreta con alternativas de la misma categoria no disponible en los datos proporcionados.

## Limitaciones y advertencias
- El modelo ha sido abliterado y decensoreado: no aplica filtros de rechazo preentrenados; requiere moderacion externa en produccion.
- Riesgo alto de alucinacion no evaluado; no hay benchmarks publicados que lo respalden.
- Solo ingles y japones; no hay declaracion de soporte para castellano.
- La ficha lo publica mradermacher, no el equipo OS-Software; el repositorio base no se ha verificado aqui.
- El repositorio pesa 197,5 GB por contener todas las cuantizaciones; la descarga individual varia de 10,8 a 29,7 GB.
- No hay informacion sobre seguridad de lidad de las cuantizaciones (excepto la nota interna "lower quality" en Q3_K_M) ni sobre el modulo multimodal mmproj en servicio.
- Licencia Apache 2.0 en los metadatos del Hub; verificar en el modelo base condiciones adicionales antes de uso comercial.

## Enlaces
- [Hugging Face - Muse-Glimmer-1.5-30B-Uncensored-Heretic-GGUF](https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Uncensored-Heretic-GGUF)
- [Modelo base - OS-Software/Muse-Glimmer-1.5-30B-Uncensored-Heretic](https://huggingface.co/OS-Software/Muse-Glimmer-1.5-30B-Uncensored-Heretic)
- [Guia GGUF de TheBloke (referencia de uso)](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
- [Notas sobre cuantizaciones de Artefact2](https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9)
- [Pagina de solicitudes de mradermacher](https://huggingface.co/mradermacher/model_requests)
