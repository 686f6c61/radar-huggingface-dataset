# aesoteric/DeepSeek-V4.1-Flash-1214-Uncensored-STQ-2.7bpw-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-STQ-2.7bpw-Basalt es un empaquetado cuantizado en formato `.basalt` v2 del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario aesoteric. Se trata de una arquitectura Mixture of Experts (MoE) con 15.360 expertos enrutados (40 capas × 384), vision projector, DSpark speculative drafter y soporte de tool calling en paralelo, empaquetada a 2,724 bits por peso (bpw) en promedio mediante cuantización dinámica STQ (`pair1`).

La particularidad del paquete es que mantiene los pesos base completamente sin modificar en disco y aplica la edición de "abliteration" (eliminación del subespacio de rechazo) en tiempo de ejecución mediante el hook `--proj-edit` de `aesoteric-labs/basalt`, en FP32 exacto. Esto permite alternar entre comportamiento estándar y "uncensored" con un simple flag de CLI, sin doble cuantización ni mutación del pack.

El modelo está pensado para inferencia local en GPUs NVIDIA Ampere, Hopper y Blackwell, con un tamaño total de 407,03 GB (379,08 GiB), lo que lo sitúa en el rango de despliegue multi-GPU o servidores de gama alta, no en consumer GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con vision projector, DSpark speculative drafter y Engram table |
| Parametros totales | no disponible (el pack ocupa 407,03 GB; se desconoce el recuento exacto de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (segun la API hospedada del autor) |
| Tipos de cuantizacion | STQ dynamic `pair1` (2,724 bpw medio: 10.869 expertos a 2,5 bpw, 2.098 a 3,0 bpw, 2.393 a 3,5 bpw); tronco denso `Q8_0`; routers `BF16`; normas/gates `F32`; Engram `MXFP8` sin perdida; vision projector `BF16`; DSpark `Q8_0` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` v2 (pack propietario del motor aesoteric-labs/basalt) + `abliteration-edit.npz` |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, una arquitectura MoE con 40 capas y 384 expertos enrutados por capa (15.360 expertos en total). El pack incluye además una tabla Engram en `MXFP8` sin pérdida (188,83 GiB), un tronco denso en `Q8_0` con routers en `BF16` y normas en `F32`, un DSpark speculative drafter en `Q8_0` (7,43 GiB) para decodificación especulativa, y un vision projector en `BF16` (0,91 GiB). El tokenizador y la plantilla de chat con soporte de tool calling en paralelo están embebidos.

La cuantización STQ se generó a partir de `beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw`, calibrada sobre 906.240 tokens de `6pCorpus-1m` con Hessians por capa y bijección de router (`min_cos=0.999990`, `max_bias=0.00e+00`). La edición de abliteration es un ajuste de rango 2 del subespacio de rechazo, tomado de `Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated` (revisión `ba0f08cb`), que se aplica en FP32 en tiempo de ejecución mediante `--proj-edit`. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en modo chat.
- Comprensión de imágenes (pipeline `image-text-to-text`, vision projector incluido).
- Tool calling y function calling en paralelo (plantilla de chat específica embebida).
- Decodificación especulativa mediante DSpark drafter para acelerar la generación.
- Modo "uncensored" opcional activable en tiempo de ejecución con `--proj-edit`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se menciona modo de razonamiento extendido ni etiquetas think en la model card.

## Casos de uso

- **Asistente multimodal local de alta privacidad**: el modelo acepta entrada de imagen y texto y puede desplegarse en infraestructura propia sin salida de datos, gracias a su vision projector integrado y a la licencia MIT.
- **Agentes con tool calling en paralelo**: la plantilla de chat soporta invocación simultánea de múltiples herramientas, adecuada para pipelines de agentes que consultan APIs, bases de datos o servicios externos en un solo turno.
- **Generación de código asistida por contexto largo**: con 1M tokens de contexto (según la API hospedada), puede ingerir repositorios completos o documentación extensa y responder con tool calling para editar ficheros o ejecutar comandos.
- **Investigación sobre alineación y seguridad**: la posibilidad de alternar entre modelo estándar y versión abliterated en tiempo de ejecución convierte este pack en una herramienta útil para estudiar el efecto del subespacio de rechazo sin necesidad de mantener dos checkpoints.
- **Servicio de inferencia con decodificación especulativa**: el DSpark drafter incluido permite reducir la latencia en despliegues de producción siempre que el motor `basalt` lo soporte.
- **Procesamiento de documentos con imágenes**: extracción de información de PDFs escaneados, capturas o diagramas combinando visión y razonamiento en un único modelo.
- **Evaluación de cuantizaciones agresivas**: el pack a 2,724 bpw sirve como referencia para medir degradación de calidad frente a versiones en BF16 o cuantizaciones más suaves.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el pack completo ocupa 379,08 GiB (407,03 GB) en disco; la inferencia requiere cargar al menos el tronco denso (8,86 GiB), routers y normas, más los expertos activos por token. La tabla Engram (188,83 GiB) se puede transmitir desde NVMe mediante `--ple-io direct`, lo que reduce la VRAM necesaria a costa de I/O.
- **GPU recomendadas**: NVIDIA Ampere, Hopper y Blackwell (el motor `basalt` está compilado para estas arquitecturas). Para cargar el pack completo en memoria se necesitan múltiples A100/H100 de 80 GB o GPUs Blackwell de gama alta.
- **Consumer GPU**: no cabe en GPUs de consumo (RTX 4090, 24 GB) salvo usando streaming de expertos y Engram desde NVMe, con latencia muy elevada.
- **Opciones de despliegue**: `aesoteric-labs/basalt` (commit `6b11f3d` o posterior) es el único motor documentado; también existe API hospedada en `app.aesoteric.ai` compatible con OpenAI y Anthropic.
- **Latencia y throughput**: no disponibles. La decodificación especulativa con DSpark está pensada para mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-STQ-2.7bpw-Basalt | no disponible (MoE, 15.360 expertos) | 1M (API) | STQ 2,724 bpw | MIT | Hugging Face + API hospedada |
| beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw | no disponible | no disponible | STQ 2,7 bpw | no disponible | Hugging Face |
| mixture88/DeepSeek-V4.1-Flash-1214-STQ-2.5-Basalt | no disponible | no disponible | STQ 2,5 bpw | no disponible | Hugging Face |
| Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated | no disponible | no disponible | no disponible | MIT | Hugging Face |

Los tres modelos comparables son variantes del mismo modelo base DeepSeek-V4.1-Flash-1214; la diferencia principal de este pack es la combinación de cuantización STQ 2,7 bpw con abliteration aplicada en tiempo de ejecución sin mutar el pack.

## Limitaciones y advertencias

- **Modelo "uncensored"**: la edición de abliteration elimina el subespacio de rechazo, lo que puede aumentar la probabilidad de generar contenido sensible, inseguro o no alineado con políticas de uso responsables. No se recomienda su uso en aplicaciones orientadas al público sin filtros adicionales.
- **Riesgo de alucinación**: no se han publicado evaluaciones de fidelidad; como todo modelo de lenguaje, puede inventar hechos, especialmente en contextos largos.
- **Idiomas**: no se especifican los idiomas soportados; no hay garantía de calidad en castellano.
- **Licencia MIT**: permite uso comercial, pero el modelo base y los packs de origen pueden tener condiciones adicionales no reflejadas en esta ficha.
- **Dependencia de motor propietario**: el formato `.basalt` v2 solo es compatible con `aesoteric-labs/basalt`; no se puede cargar directamente en vLLM, llama.cpp, Ollama ni TGI.
- **Tamaño de despliegue**: 407 GB en disco y requisitos multi-GPU hacen inviable el uso en estaciones de trabajo convencionales.
- **Contexto de 1M tokens**: la cifra procede de la API hospedada; no se confirma que el pack local soporte la misma longitud efectiva.
- **Cuantización agresiva a 2,724 bpw**: puede degradar la calidad frente a versiones en BF16, especialmente en tareas de razonamiento matemático o código complejo.

## Enlaces

- [Hugging Face: aesoteric/DeepSeek-V4.1-Flash-1214-Uncensored-STQ-2.7bpw-Basalt](https://huggingface.co/aesoteric/DeepSeek-V4.1-Flash-1214-Uncensored-STQ-2.7bpw-Basalt)
- [Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- [Pack de cuantización: beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw](https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw)
- [Pack de referencia: mixture88/DeepSeek-V4.1-Flash-1214-STQ-2.5-Basalt](https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-STQ-2.5-Basalt)
- [Abliteration de origen: Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated](https://huggingface.co/Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated)
- [Motor de inferencia: aesoteric-labs/basalt](https://github.com/aesoteric-labs/basalt)
- [Pull request del hook --proj-edit](https://github.com/aesoteric-labs/basalt/pull/12)
- [API hospedada: app.aesoteric.ai](https://app.aesoteric.ai)
- [Documentación de la API](https://docs.aesoteric.ai)
- [Edición alternativa: OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored](https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored)
