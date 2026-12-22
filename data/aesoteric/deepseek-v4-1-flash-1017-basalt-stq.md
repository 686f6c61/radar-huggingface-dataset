# aesoteric/DeepSeek-V4.1-Flash-1017-Basalt-STQ

## Resumen

DeepSeek-V4.1-Flash-1017-Basalt-STQ es una cuantizacion de un solo archivo en formato `.basalt` del modelo MoE DeepSeek-V4.1-Flash-1017, publicada por el usuario aesoteric. El paquete ocupa aproximadamente 279 GiB (unos 299 GB) y aplica una cuantizacion STQ (Sushi Trellis Quant) de 2,14 bits por peso (bpw) sobre los expertos enrutados, combinada con pesos densos "uncensored" obtenidos mediante abliteracion OBLITERATUS del checkpoint heretic de pqhaz.

El objetivo del autor es habilitar inferencia local de un modelo de gran escala en una unica GPU NVIDIA Hopper (sm_90a, como la H200) o Blackwell (sm_100a en B200, sm_120 en RTX PRO 6000 / RTX 5090, sm_121 en DGX / RTX Spark), con pooling de KV unificado, soporte de vision, tool calling y APIs compatibles con OpenAI y Anthropic a traves del motor de inferencia open source `aesoteric-labs/basalt`.

Es relevante porque demuestra una via practica de servir un modelo MoE de cientos de miles de millones de parametros en hardware de estacion de trabajo o un unico nodo, reduciendo el peso en disco a unos 299 GB frente a lo que exigiria un checkpoint en precision completa, y porque el autor mantiene tambien una API alojada con contexto de 1M tokens y retencion cero de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer; cuantizacion STQ-FullLoopCoda en formato `.basalt` |
| Parametros totales | no disponible (el modelo base es DeepSeek-V4.1-Flash-1017; no se declara el numero exacto) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens en el ejemplo de servicio (`--max-context 262144`); la API alojada anuncia 1M tokens |
| Tipos de cuantizacion | STQ (Sushi Trellis Quant) a 2,14 bpw en expertos enrutados; backbone no experto y Engram en Q5_K (Dynamic V3.1 UD-Q2_K_XL de Unsloth); KV cache en FP8 (`--kv fp8`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` (archivo unico, ~279 GiB / ~299 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts (MoE), segun las etiquetas del repositorio (`moe`) y la descripcion del autor. La cuantizacion es un proceso en varias capas: los expertos enrutados se cuantizan con STQ (Sushi Trellis Quant) calibrado a 2,14 bpw, mientras que el backbone no experto y el modulo Engram se toman del GGUF de Unsloth en Q5_K. Los pesos densos se sustituyen in-place por los del checkpoint heretic de pqhaz, obtenido mediante abliteracion OBLITERATUS, lo que elimina las capas de rechazo del modelo original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base. Como innovaciones tecnicas destacables del runtime, el motor `basalt` implementa pooling de KV unificado, cache KV en FP8, soporte de vision, tool calling y APIs compatibles con OpenAI y Anthropic, con compilacion especifica para las arquitecturas CUDA Hopper y Blackwell.

## Capacidades

- Generacion de texto en modo conversacional y de completado.
- Razonamiento multi-paso y agentes, con soporte de tool calling / function calling segun la model card.
- Vision: entrada de imagenes a traves de la API compatible con OpenAI y Anthropic.
- Contexto largo: hasta 262.144 tokens en el ejemplo de servicio local y 1M tokens en la API alojada.
- Capacidades multilingues: no se detallan idiomas concretos en la informacion disponible.
- Modo "uncensored": los pesos densos han sido abliterados para reducir rechazos, lo que cambia el comportamiento en consultas sensibles.
- Compatibilidad de API: endpoints OpenAI (`/v1/chat/completions`) y Anthropic Messages.

## Casos de uso

- Asistente de codigo local con contexto largo: el modelo puede mantener conversaciones sobre repositorios completos gracias a la ventana de 262.144 tokens en local y 1M en la API, con tool calling para ejecutar comandos o editar archivos.
- Agente autonomo multi-paso: la combinacion de tool calling, vision y contexto extendido permite construir agentes que inspeccionan capturas de pantalla, llaman a herramientas y planifican tareas largas.
- Analisis de documentos extensos: informes, contratos o expedientes de cientos de miles de tokens caben en una sola pasada sin troceado, reduciendo perdida de contexto entre fragmentos.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo y entrada de imagenes (por ejemplo, capturas de error) servidas mediante API compatible con OpenAI.
- Investigacion sobre alineacion y abliteracion: el checkpoint permite estudiar el efecto de la abliteracion OBLITERATUS sobre el comportamiento del modelo en dominios sensibles, comparandolo con el pack original no abliterado de florian862-art.
- Evaluacion de cuantizacion extrema: util para medir la degradacion de calidad de STQ a 2,14 bpw frente a variantes de 1,75 bpw y 2,75 bpw del mismo modelo base.
- Despliegue en estacion de trabajo con una sola GPU: con 96 GiB de VRAM (RTX PRO 6000) y 192+ GiB de RAM se puede servir el modelo sin spill a SSD, lo que facilita prototipado y demos privadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM y RAM combinadas: aproximadamente 146 GiB entre VRAM y RAM del host para mantener todos los pesos activos en memoria sin spill a SSD. Ejemplos citados: 96 GiB de RTX PRO 6000 + 192+ GiB de RAM, o 141 GiB de H200 + 192+ GiB de RAM.
- GPU compatibles: NVIDIA Hopper `sm_90a` (H200) y Blackwell `sm_100a` (B200), `sm_120` (RTX PRO 6000 / RTX 5090) y `sm_121` (DGX / RTX Spark).
- Almacenamiento: unos 279 GiB (~299 GB) en SSD NVMe rapido para el archivo `.basalt`.
- No cabe en GPUs consumer de gama media; la RTX 5090 aparece como objetivo de compilacion `sm_120`, pero el requisito conjunto de VRAM y RAM del host es elevado.
- Despliegue: motor `aesoteric-labs/basalt` compilado con `-DBASALT_MODELS=deepseek41` y `-DCMAKE_CUDA_ARCHITECTURES` segun la GPU (90 para H200, 100 para B200, 120 por defecto en x86-64). El comando `bin/basalt serve` expone APIs OpenAI y Anthropic; el ejemplo usa `--kv fp8 --max-context 262144 --max-running 8`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Alternativa sin hardware propio: API alojada `DeepSeek-V4.1-Flash-1214-aeso` en app.aesoteric.ai, con 1M de contexto, retencion cero de datos y precios de 0,32 USD/M de entrada (0,008 USD/M en cache, descuento del 97,5 %) y 1,31 USD/M de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aesoteric/DeepSeek-V4.1-Flash-1017-Basalt-STQ | no disponible (MoE) | 262.144 en local; 1M en API alojada | STQ 2,14 bpw, `.basalt` (~299 GB) | MIT | Hugging Face, 10.071 descargas |
| florian862-art/DeepSeek-V4.1-Flash-1017-STQ-Basalt | no disponible (MoE) | no disponible | STQ 1,75 bpw, FullLoopCoda y 2,75 bpw, `.basalt` | MIT | Hugging Face; version no abliterada |
| aesoteric/DeepSeek-V4.1-Flash-1214-Uncensored-STQ-2.7bpw-Basalt | no disponible (MoE) | no disponible | STQ 2,724 bpw, `.basalt`; Ampere/Hopper/Blackwell; `--proj-edit` FP32 opcional | MIT | Hugging Face; checkpoint mas reciente |
| beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw y 2.7bpw | no disponible (MoE) | no disponible | STQ calibrado, 1,75 y 2,7 bpw | MIT | Hugging Face |
| unsloth/DeepSeek-V4.1-Flash-1017-GGUF | no disponible (MoE) | no disponible | GGUF Dynamic V3.1 UD-Q2_K_XL | MIT | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion a 2,14 bpw es extremadamente agresiva; no hay benchmarks publicados que cuantifiquen la perdida de calidad frente al modelo base o a variantes de mayor bpw.
- Los pesos densos han sido abliterados (OBLITERATUS): el modelo puede producir contenido que el checkpoint original rechazaria, con implicaciones legales y de seguridad en productos comerciales.
- La etiqueta "uncensored" no garantiza ausencia de sesgos; los sesgos del modelo base y del proceso de abliteracion no estan documentados.
- Riesgo de alucinacion inherente a modelos de lenguaje de gran escala; no se aportan evaluaciones de fidelidad.
- Idiomas soportados no declarados; no se puede asumir buen rendimiento fuera de los idiomas del modelo base.
- Restricciones de hardware severas: requiere GPU Hopper o Blackwell y unos 146 GiB combinados de VRAM y RAM; no es desplegable en GPUs consumer habituales.
- El formato `.basalt` solo es soportado por el motor `aesoteric-labs/basalt`, lo que limita la portabilidad frente a GGUF o safetensors.
- El repositorio apunta a un checkpoint mas nuevo (1214, 2,724 bpw) con soporte para Ampere, por lo que esta ficha corresponde a una version anterior (1017) que puede quedar desactualizada.
- La licencia MIT se aplica al paquete, pero conviene revisar el archivo NOTICE para las atribuciones de los componentes upstream (Unsloth, Sushi, heretic, basalt).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aesoteric/DeepSeek-V4.1-Flash-1017-Basalt-STQ
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Pack STQ-Basalt original (no abliterado): https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1017-STQ-Basalt
- Pesos densos uncensored (heretic / OBLITERATUS): https://huggingface.co/pqhaz/DeepSeek-V4.1-Flash-1017-heretic
- Checkpoint mas reciente (1214, 2,7 bpw): https://huggingface.co/aesoteric/DeepSeek-V4.1-Flash-1214-Uncensored-STQ-2.7bpw-Basalt
- Expertos STQ calibrados (1,75 bpw): https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw
- Expertos STQ calibrados (2,7 bpw): https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw
- Herramienta Sushi: https://github.com/beamivalice/sushi
- GGUF de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Motor de inferencia basalt (aesoteric-labs): https://github.com/aesoteric-labs/basalt
- Motor de inferencia basalt (jesdga95): https://github.com/jesdga95/basalt
- API alojada: https://app.aesoteric.ai
- Documentacion de la API: https://docs.aesoteric.ai
