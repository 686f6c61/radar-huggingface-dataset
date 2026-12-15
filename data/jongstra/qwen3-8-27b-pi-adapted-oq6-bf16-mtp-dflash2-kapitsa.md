# jongstra/Qwen3.8-27B-pi-adapted-oQ6-bf16-mtp-dflash2-kapitsa

## Resumen

Qwen3.8-27B-pi-adapted-oQ6-bf16-mtp-dflash2-kapitsa es un paquete de inferencia publicado por el usuario jongstra que fusiona el adaptador LoRA `harness-hub/Qwen3.8-27B-pi-adapted` dentro del modelo base `Qwen/Qwen3.8-27B` y lo cuantiza a oQ6 (6 bits con escalas en bf16) para su uso en Apple Silicon mediante el motor Kapitsa. El adaptador original fue entrenado con refuerzo (RL) para manejar el agente de programación pi, de modo que el modelo resultante no necesita soporte de LoRA en tiempo de servicio.

El repositorio no aporta entrenamiento propio: solo fusiona, cuantiza y empaqueta. Incluye la cabeza MTP estándar del modelo en un sidecar y un drafter DFlash2 de 5 capas para decodificación especulativa (KFlash, verificación en árbol). El modelo base es un transformer denso de 64 capas con 262 144 tokens de contexto y capacidad de entrada de imágenes, según los registros de carga que documenta la model card.

Su relevancia es práctica: permite ejecutar un agente de programación ajustado por RL en hardware de Apple con un consumo de memoria de aproximadamente 28 GB libres, sin infraestructura CUDA ni servidores de inferencia convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 64 capas (según log de carga de Kapitsa) |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado; no se debe inferir el tamaño a partir de él) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262 144 tokens |
| Tipos de cuantizacion | oQ6: 6 bits grupo 64 (87% de los pesos) y 8 bits grupo 64 en 50 módulos sensibles (13%); escalas en bf16; drafter DFlash2 con proyecciones a 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería mlx), con sidecar MTP y drafter DFlash2 empaquetado; manifiesto `.kapitsa/manifest.json` incluido |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 64 capas con ventana de contexto de 262 144 tokens y soporte de imágenes en la plantilla de chat. Sobre él se aplicó el adaptador LoRA `harness-hub/Qwen3.8-27B-pi-adapted`, entrenado con RL para operar el agente de programación pi, y se fusionó en los pesos antes de cuantizar. La cuantización oQ6 mantiene 50 módulos sensibles a 8 bits y el resto a 6 bits con grupo 64, con escalas en bf16, lo que según el autor queda por encima de las bases GGUF Q4 que menciona la model card del adaptador.

El paquete añade dos componentes de aceleración: la cabeza MTP (multi-token prediction) del modelo base en un sidecar, cargada en 191 ms según el log documentado, y un drafter DFlash2 de 5 capas con dimensión oculta 5120, proyecciones a 4 bits y 1,86 GB residentes. El motor Kapitsa usa ambos para decodificación especulativa KFlash con lattice DFlash2 y verificación en árbol. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición del dataset del modelo base o del adaptador en la información proporcionada.

## Capacidades

- Generación de texto y conversación multiturno con ventana de 262 144 tokens.
- Modo de razonamiento (thinking) activado por defecto en la plantilla del modelo base, con esfuerzo `xhigh` salvo que se especifique `reasoning_effort`; se puede desactivar con `"chat_template_kwargs": {"enable_thinking": false}`.
- Ejecución de tareas de agente de programación: el adaptador fue entrenado para el agente pi, con resultados publicados por el adaptador en SWE-bench Pro hard-51 (39,2% a 64,7%) y Terminal-Bench 2.1 (39,5% a 55,8%) con thinking desactivado.
- Entrada de imágenes: el log de arranque de Kapitsa indica "images on".
- API compatible con OpenAI en modo `openai-completions`; el adaptador no fue entrenado contra la Responses API.
- Decodificación especulativa integrada mediante MTP y DFlash2.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Agente de programación en Mac local: el modelo se sirve con Kapitsa y se conecta a pi mediante la API `openai-completions`, permitiendo resolver tareas de edición de código y terminal sin salida a la nube, con hasta 32 768 tokens de salida por llamada si el thinking está activo.
- Automatización de tareas de terminal: el adaptador fue evaluado en Terminal-Bench 2.1, por lo que es adecuado para agentes que ejecutan comandos y corrigen errores de forma iterativa.
- Asistencia de código en repositorios grandes: la ventana de 262 144 tokens permite incluir archivos extensos y contexto de proyecto en una sola llamada, útil para refactorizaciones y revisiones.
- Prototipado de agentes con herramientas: la API compatible con OpenAI facilita conectar el modelo a frameworks de agentes existentes sin adaptadores personalizados.
- Inferencia en hardware Apple sin GPU dedicada: con 22,5 GB de pesos y 1,86 GB de drafter, cabe en un Mac con 64 GB de memoria unificada, como el Mac Studio M2 Ultra con el que se midió el rendimiento.
- Evaluación de cuantización para producción: el repositorio documenta la diferencia entre 6 y 8 bits por módulo, útil para comparar el impacto de la cuantización frente al BF16 original antes de desplegar.
- Análisis de imágenes con contexto largo: la combinación de entrada de imágenes y contexto de 262 144 tokens permite tareas como revisión de capturas o diagramas junto con documentación extensa.

## Benchmarks y rendimiento

Resultados publicados por el adaptador original (medidos en BF16 con vLLM, no re-medidos en esta build de 6 bits):

| Benchmark | Antes del adaptador | Después del adaptador |
|---|---|---|
| SWE-bench Pro hard-51 | 39,2% | 64,7% |
| SWE-bench Pro hard-51 (thinking on) | no disponible | 74,5% (no significativo en 51 tareas) |
| Terminal-Bench 2.1 | 39,5% | 55,8% |
| Terminal-Bench 2.1 (thinking on) | no disponible | 56,6% (ambos modos) |

Rendimiento de inferencia medido por el autor en Mac Studio M2 Ultra (GPU de 60 núcleos, 64 GB), Kapitsa 0.2.37, `--slots 1`, generaciones de 700 tokens, temperatura 0,3, thinking off, mediana de tres ejecuciones:

| Build | Prosa (tok/s) | Código (tok/s) |
|---|---:|---:|
| Este modelo | 55,9 | 94,2 |
| Swift 1.5 Qwen3.8-27B oQ6 (Kapitsa) | 52,4 | 96,8 |

Los rangos se solapan (este modelo: 53,9–56,8 en prosa y 93,4–102,1 en código; Swift: 51,1–54,1 y 94,5–102,4), por lo que el autor los considera empatados. El tiempo hasta el primer token fue de 0,08 s en prompts cortos.

## Requisitos de hardware

- Memoria: aproximadamente 28 GB libres en Apple Silicon; 22,5 GB de pesos mapeados, 1,86 GB de drafter residente y el resto para KV cache.
- GPU: exclusivamente Apple Silicon; el motor Kapitsa no soporta CUDA según la información disponible.
- Configuración de referencia: Mac Studio M2 Ultra con GPU de 60 núcleos y 64 GB de memoria unificada.
- Despliegue: Kapitsa 0.2.25 o superior (probado en 0.2.37), con carga por ruta de carpeta mediante `kapitsa serve --model <ruta>`; el catálogo de Kapitsa está compilado en el binario y no reconoce modelos de terceros por nombre.
- Descarga: `hf download jongstra/Qwen3.8-27B-pi-adapted-oQ6-bf16-mtp-dflash2-kapitsa --local-dir ~/.cache/kapitsa/models/qwen3.8-27b-pi-adapted-oq6`.
- Throughput medido: 55,9 tok/s en prosa y 94,2 tok/s en código con decodificación especulativa activa; 0,08 s hasta el primer token en prompts cortos.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) porque el formato y el motor son específicos de MLX/Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3.8-27B pi-adapted oQ6) | no disponible (base 27B nominal) | 262 144 | 55,9 tok/s prosa, 94,2 tok/s código en M2 Ultra; SWE-bench Pro 64,7% (BF16) | Apache-2.0 | Hugging Face, motor Kapitsa |
| Swift 1.5 Qwen3.8-27B oQ6 (Kapitsa) | no disponible | no disponible | 52,4 tok/s prosa, 96,8 tok/s código en M2 Ultra | no disponible | Kapitsa (build de referencia) |
| Qwen/Qwen3.8-27B (base) | no disponible | 262 144 | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| harness-hub/Qwen3.8-27B-pi-adapted (adaptador) | no disponible | 262 144 | SWE-bench Pro 64,7%, Terminal-Bench 2.1 55,8% (BF16, vLLM) | Apache-2.0 | Hugging Face |

La comparativa con modelos de otros fabricantes de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks del adaptador se midieron en BF16 con vLLM y no se han re-medido en esta build de 6 bits; el propio autor advierte que las bases de menor precisión se alejan más del comportamiento entrenado.
- El thinking está activado por defecto en la plantilla del modelo base, pero el adaptador se entrenó con thinking desactivado; para el modo entrenado hay que enviar `"chat_template_kwargs": {"enable_thinking": false}`. Con thinking activo, el autor recomienda permitir hasta 32 768 tokens de salida, porque un límite de 16k truncaba el razonamiento.
- El adaptador no fue entrenado contra la Responses API de OpenAI; hay que usar `openai-completions`.
- El motor Kapitsa no reconoce el modelo por nombre: requiere cargarlo por ruta de carpeta y la versión 0.2.25 o superior.
- Dependencia exclusiva de Apple Silicon y del motor Kapitsa; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI con este paquete.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos de esta build.
- La licencia Apache-2.0 cubre el modelo base, el adaptador y el drafter, pero el uso comercial debe verificar las condiciones del agente pi y del motor Kapitsa, que no se detallan en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jongstra/Qwen3.8-27B-pi-adapted-oQ6-bf16-mtp-dflash2-kapitsa
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador pi: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Agente pi: https://github.com/earendil-works/pi
- Motor Kapitsa: https://github.com/nace-ai/kapitsa
- Documentación incluida en el repo: `SOURCE_MODEL_CARD.md`, `CHANGES.md`, `conversion_metadata.json`, `LICENSE`
