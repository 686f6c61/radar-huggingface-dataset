# ciprianv/kimi-k3.1-pro-unrestricted-dspark-flare-gb10-tp16

## Resumen

Kimi-K3.1-Pro Unrestricted es una preparación del modelo Kimi-K3.1-Pro de Moonshot AI, editado por Audn AI mediante técnica de abliteration para eliminar los mecanismos de rechazo, y posteriormente empaquetado por ciprianv como núcleo de ejecución para el runtime Flare. El artefacto está diseñado específicamente para servir en un clúster de 16 nodos NVIDIA DGX Spark (GB10 / SM121) con paralelismo tensorial 16 sobre fabric RoCE, lo que lo convierte en una pieza de infraestructura más que en un modelo de propósito general descargable.

La arquitectura es un transformer de tipo mezcla de expertos (MoE), aunque los datos concretos de parámetros totales y activos no están disponibles en la información proporcionada. El checkpoint se cuantiza online a MXFP8 y se acompaña de un modelo borrador (Inferact/Kimi-K3.1-Pro-DSpark) para decodificación especulativa adaptativa, con etiquetas think para el razonamiento. La ventana de contexto alcanza 524.288 tokens por secuencia, con capacidad agregada de KV de aproximadamente 2,1 millones de tokens en cuatro flujos concurrentes.

Su relevancia actual es doble: por un lado, demuestra un patrón de despliegue de modelos masivos sobre hardware compacto de borde (DGX Spark) mediante Flare y transporte TP16; por otro, documenta un caso de abliteration sobre un modelo frontera con licencia restrictiva, lo que plantea cuestiones de cumplimiento que el usuario debe evaluar antes de cualquier uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parámetros totales | 57.661.051 (dato real de safetensors; discrepante con el tamaño del repo de 202,4 GB) |
| Parámetros activos | no disponible |
| Longitud de contexto | 524.288 tokens por secuencia; ~2,1 M agregados en 4 flujos |
| Tipos de cuantización | MXFP8 (cuantización online del checkpoint) |
| Idiomas soportados | no disponible |
| Licencia | kimi-k3.1-pro (Moonshot AI) + términos de Audn AI; acceso manual |
| Formato de pesos | safetensors |
| Librería / runtime | Flare (binario flare-linux-aarch64) |
| Modelo base | moonshotai/Kimi-K3.1-Pro |
| Modelo borrador | Inferact/Kimi-K3.1-Pro-DSpark |
| Hardware objetivo | 16 × NVIDIA DGX Spark GB10 (SM121), TP16 sobre RoCE |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Kimi-K3.1-Pro de Moonshot AI, un transformer con arquitectura de mezcla de expertos. Sobre ese checkpoint, Audn AI aplicó una edición de abliteration sin fine-tune ni LoRA, cuyo objetivo es eliminar las direcciones de activación asociadas al rechazo de peticiones. Posteriormente, ciprianv cuantizó el checkpoint a MXFP8 mediante el mismo pipeline que produjo el núcleo v3 y lo preparó para el runtime Flare con un catálogo de kernels y grafos idéntico al v3: prefill empaquetado, 84 formas capturadas y especulación adaptativa.

No se ha reentrenado ni ajustado el modelo en esta preparación; los pesos son los de Audn, solo cuantizados. El autor indica explícitamente que la abliteration cambia el comportamiento de rechazo, no el rendimiento del motor. La decodificación especulativa se apoya en el modelo borrador DSpark con NST6 adaptativo (`--mtp-draft-tokens 6 --mtp-adaptive-verification`). No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO.

## Capacidades

- Generación de texto en modo conversacional y de razonamiento, con etiquetas think para el modo de pensamiento.
- Razonamiento multi-paso y resolución de problemas complejos gracias a la ventana de contexto de 524.288 tokens.
- Generación de código, con rendimiento medido específicamente en tareas de coding (51,26 tok/s en content-bench code).
- Decodificación especulativa adaptativa mediante modelo borrador, que acelera la generación sin cambiar los pesos principales.
- Servicio de API compatible con OpenAI en el nodo de cabecera (rank 0, puerto 8000).
- Soporte de múltiples flujos concurrentes (4 streams) con capacidad de KV agregada de ~2,1 M tokens.
- Comportamiento sin rechazos (uncensored) por la edición de abliteration.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteration sobre el comportamiento de rechazo en un modelo frontera, comparando respuestas con el checkpoint base de Moonshot AI en entornos controlados y con revisión ética.
- Procesamiento de documentos extensos: con 524.288 tokens de contexto por secuencia, se puede ingerir un corpus completo (por ejemplo, un repositorio de código o un expediente legal) y hacer preguntas sobre él sin fragmentación ni recuperación externa.
- Generación de código en pipelines internos: el rendimiento medido de 51 tok/s en coding y la API compatible con OpenAI permiten integrarlo en herramientas de autocompletado o revisión de código dentro de una infraestructura propia.
- Despliegue en clústeres de borde: el patrón TP16 sobre 16 DGX Spark sirve como referencia para servir modelos masivos en hardware compacto y de bajo consumo, útil para laboratorios con espacio o potencia limitados.
- Evaluación de infraestructura de inferencia: el runtime Flare con grafos capturados y especulación adaptativa permite medir latencia, throughput y escalado de contexto en un entorno reproducible (scripts de benchmark incluidos).
- Experimentación con cuantización MXFP8: el checkpoint cuantizado permite estudiar la degradación de calidad frente al modelo en precisión completa en tareas de razonamiento y código.
- Servicio de chat sin filtros para entornos de investigación cerrados: útil para estudiar respuestas del modelo en dominios sensibles bajo supervisión, nunca para aplicaciones de cara al público sin moderación adicional.

## Benchmarks y rendimiento

Los datos provienen del núcleo v3 (pesos base de Kimi-K3.1-Pro) y no se han re-medido sobre los pesos unrestricted. Configuración: NST6 adaptativo, relojes de GPU limitados a 2300 MHz, servidor caliente.

| Métrica | Valor |
|---|---|
| Prefill | ~760 tok/s |
| Decodificación en coding | 51,26 tok/s (content-bench code 12000) |
| Decodificación en prosa | 30 tok/s |
| NST7 adaptativo (referencia anterior) | 48,40 tok/s |
| Dispersión entre ejecuciones | ±5 % |

Escalado con la profundidad del contexto (llama-benchy 0.4.0, latencia, C=1, sin caché, generaciones de 1.500 tokens):

| Tokens de prompt | TTFT | pp t/s | tg t/s (prosa) |
|---:|---:|---:|---:|
| 16.000 | 21,19 s | 755,1 | 29,41 |
| 32.000 | 41,94 s | 763,1 | 30,29 |
| 64.000 | 87,01 s | 735,6 | 32,04 |
| 100.000 | 138,94 s | 719,7 | 28,22 |
| 200.000 | 294,40 s | 679,4 | 29,93 |

Concurrencia a cuatro flujos (NST6, 2300 MHz):

| Modo | Agregado | Pico | Por flujo |
|---|---:|---:|---:|
| Prosa (decode-only, pp=0) | ~59-60 t/s | 77,0 t/s | ~15 t/s |
| Coding (content2000) | ~83 t/s | no disponible | ~20-21 t/s |

## Requisitos de hardware

- VRAM estimada: no disponible de forma desagregada; el repo ocupa 202,4 GB y se distribuye entre 16 nodos DGX Spark.
- GPU objetivo: 16 × NVIDIA DGX Spark GB10 (arquitectura SM121, aarch64), una por nodo, con paralelismo tensorial 16.
- Interconexión: fabric RoCE entre los 16 nodos; el binario Flare incluido incorpora las personalizaciones de transporte TP16 para GB10.
- No cabe en una GPU de consumo individual: requiere el clúster completo de 16 nodos para el despliegue previsto.
- Despliegue: runtime Flare (`flare run` con `--rank` 0..15 y rendezvous por puerto, por ejemplo 29911); API compatible con OpenAI en el rank 0.
- Alternativas de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles para este formato; el autor indica que los binarios Flare upstream fallan la verificación de confianza o el handshake de transporte.
- Latencia: TTFT de 21,19 s con 16.000 tokens de prompt y 294,40 s con 200.000 tokens; primera latencia de token en decode-only de 2,26 s.
- Throughput: ~760 tok/s de prefill y 51 tok/s en coding en la configuración medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kimi-K3.1-Pro Unrestricted (Flare GB10 TP16) | no disponible (MoE) | 524.288 | kimi-k3.1-pro + términos Audn AI | Acceso manual, runtime propietario Flare |
| moonshotai/Kimi-K3.1-Pro | no disponible | no disponible | kimi-k3.1-pro | Público en Hugging Face |
| audnai/penclaw-Kimi-K3.1-pro-unrestricted | no disponible | no disponible | términos de Audn AI | Acceso manual |
| Inferact/Kimi-K3.1-Pro-DSpark (modelo borrador) | no disponible | no disponible | no disponible | Público en Hugging Face |

No se dispone de datos de rendimiento de los modelos base o intermedios para una comparación cuantitativa; los benchmarks publicados corresponden únicamente a esta preparación Flare.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo: el modelo puede generar contenido dañino, ilegal o inexacto sin advertencia; no es apto para aplicaciones de cara al público sin moderación externa.
- Riesgo elevado de alucinación y de respuestas inseguras por la combinación de abliteration y ausencia de filtros.
- Licencia restrictiva: Kimi K3.1-Pro License de Moonshot AI más los términos de Audn AI para el checkpoint unrestricted; el acceso es manual y puede revocarse en cualquier momento. Verificar compatibilidad con uso comercial antes de desplegar.
- Dependencia de un runtime propietario (Flare) y de un binario concreto: los binarios upstream fallan la verificación de confianza o el handshake de transporte, lo que limita la portabilidad.
- El despliegue requiere 16 nodos DGX Spark con RoCE; no es viable en infraestructura convencional de GPU.
- Los benchmarks publicados se midieron sobre los pesos base, no sobre los unrestricted; el autor no garantiza que se reproduzcan con los pesos modificados.
- Discrepancia entre los parámetros reportados en safetensors (57,6 M) y el tamaño del repo (202,4 GB), lo que sugiere que el recuento de parámetros puede estar incompleto o mal reportado; tratar con cautela.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- La firma del editor (`ciprianv`) debe aceptarse manualmente en cada nodo en la primera carga; revisar la huella de la clave antes de aceptar.

## Enlaces

- Hugging Face: https://huggingface.co/ciprianv/kimi-k3.1-pro-unrestricted-dspark-flare-gb10-tp16
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Checkpoint unrestricted de Audn AI: https://huggingface.co/audnai/penclaw-Kimi-K3.1-pro-unrestricted
- Modelo borrador: https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark
- Repositorio del runtime: https://github.com/ciprianveg/gb10-hyperflare (rama `k31-gb10-tp16`)
