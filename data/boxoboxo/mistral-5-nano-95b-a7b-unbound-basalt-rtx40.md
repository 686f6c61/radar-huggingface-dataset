# boxoboxo/Mistral-5-Nano-95B-A7B-Unbound-Basalt-RTX40

## Resumen

Mistral 5 Nano 95B-A7B Unbound Basalt-RTX40 es un paquete autocontenido en formato `.basalt` derivado de `nokeepai/Mistral-5-Nano-95B-A7B-Unbound`, la variante abliterada y sin censura del modelo Mixture-of-Experts de 95 mil millones de parámetros de Mistral, del que se activan aproximadamente 7 mil millones por token. Lo publica el usuario `boxoboxo` y su rasgo diferenciador es que está convertido específicamente para ejecutarse de forma nativa con el motor Basalt-RTX40 sobre GPUs NVIDIA GeForce RTX 40-Series (arquitectura Ada Lovelace, `sm_89`).

El paquete incluye pesos, tokenizador, plantilla de chat, codificador de visión dinámico y un borrador especulativo MTP integrado, con expertos enrutados cuantizados en MXFP4 nativo y capas densas/atención en MXFP8. Soporta un contexto configurable de hasta 1.048.576 tokens mediante `--max-context`, aunque en la práctica el límite depende de la VRAM y la RAM del sistema, ya que el motor reparte automáticamente los expertos entre VRAM y memoria del host.

Es relevante ahora porque demuestra una vía de despliegue eficiente de un MoE grande y multimodal (pipeline `image-text-to-text`) en hardware de consumo de gama alta, combinando cuantización microscalable (MXFP4/MXFP8), caché KV en `fp8`/`int8` y decodificación especulativa nativa para reducir latencia en un modelo de ~95B parámetros totales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (modelo base transformer multimodal, pipeline image-text-to-text) |
| Parámetros totales | ~95 mil millones (según nombre del modelo) |
| Parámetros activos | ~7 mil millones por token |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`); valor de ejemplo en el README: 262.144 |
| Tipos de cuantización | Expertos enrutados MXFP4 nativo; capas densas/atención MXFP8; embeddings y visión en BF16/F32; caché KV en `fp8` o `int8` |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia `other`, descrita como MIT modificada) |
| Formato de pesos | `.basalt` (archivo único autocontenido `Mistral-5-Nano-Unbound-MXFP4.basalt`, ~59,2 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts de tipo transformer con enrutamiento por token: los expertos enrutados representan la mayor parte de los ~95B parámetros y permanecen en MXFP4 sin modificar respecto al origen ("native, unchanged"), mientras que las capas densas y de atención usan MXFP8 y los embeddings y el codificador de visión se conservan en BF16/F32. El paquete incorpora además un codificador de visión dinámico (`--vision dynamic`) y un borrador especulativo MTP integrado que se activa por defecto con `--spec 4`, lo que permite decodificación especulativa sin un modelo drafter externo.

Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas de alineación) no están disponibles en la información proporcionada. Se sabe que el linaje pasa por `mistralai/NemoChonk-Nano-95B-A7B-Preview` y después por `nokeepai/Mistral-5-Nano-95B-A7B-Unbound`, una variante abliterada/sin censura; no se documentan en la ficha los detalles del proceso de abliteración. La conversión a `.basalt` es una transformación de formato y cuantización orientada al motor Basalt-RTX40, no un reentrenamiento declarado.

## Capacidades

- Generación de texto y razonamiento con arquitectura MoE de ~7B parámetros activos por token.
- Procesamiento multimodal de imagen y texto (`pipeline_tag: image-text-to-text`), con codificador de visión dinámico habilitable mediante `--vision dynamic`.
- Conversaciones multi-turno con ventana de contexto configurable de hasta 1.048.576 tokens.
- Decodificación especulativa nativa mediante drafter MTP integrado (`--spec 4` por defecto).
- Variante "uncensored"/"unbound": el modelo base de origen está abliterado, por lo que se relajan los rechazos habituales de contenido.
- Plantilla de chat y tokenizador incluidos dentro del propio archivo `.basalt`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos con imágenes: combinando el contexto configurable de hasta 1.048.576 tokens con la entrada de visión, el modelo puede ingerir informes o contratos largos con figuras y responder preguntas sobre ellos; el reparto automático de expertos entre VRAM y RAM permite ampliar la ventana a costa de más memoria del sistema.
- Asistente multimodal local en estación de trabajo RTX 40: con `--vision dynamic` y la plantilla de chat integrada, se despliega un asistente que describe imágenes, extrae texto de capturas o resume diagramas sin depender de servicios en la nube.
- Investigación sobre alineación y censura: al tratarse de una variante abliterated, sirve para estudiar el comportamiento de un MoE grande sin filtros de rechazo, comparando sus respuestas con el modelo base alineado.
- Generación creativa sin restricciones editoriales: escritura de ficción, guiones o diálogos donde los modelos alineados suelen aplicar rechazos; la combinación de contexto largo y ausencia de censura es adecuada para proyectos narrativos extensos.
- Prototipado de pipelines de inferencia eficiente: el paquete es un banco de pruebas para medir el efecto de MXFP4/MXFP8, caché KV en `fp8`/`int8` y decodificación especulativa `--spec 4` frente a otras configuraciones.
- Evaluación comparativa de motores de inferencia: permite contrastar el rendimiento del motor Basalt-RTX40 contra vLLM, llama.cpp u otras alternativas en el mismo hardware Ada Lovelace, usando un modelo de ~95B y su ventana de contexto variable como carga de trabajo.
- Clasificación y extracción de información sobre imágenes técnicas: con `--vision dynamic`, el modelo puede etiquetar fotografías de producto, describir capturas de interfaz o extraer datos de planos para bases de datos internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra exacta; el repositorio ocupa 59,2 GB en disco en formato `.basalt` con expertos en MXFP4 y capas densas en MXFP8. Los expertos enrutados se reparten automáticamente entre VRAM y RAM del sistema.
- Configuración mínima indicada por el autor: GPU RTX 40-Series (Ada Lovelace, `sm_89`) con 16 GB o más de VRAM junto con 64 GB o más de RAM del sistema.
- GPU recomendadas: cualquier GeForce RTX 40-Series con `sm_89` (el motor es específico para Ada Lovelace); no se mencionan A100, H100 ni GPUs no Ada.
- Cabe en GPU de consumo: sí, en RTX 40-Series, aunque con tiering obligatorio hacia RAM del host; no se documenta ejecución en GPUs anteriores a Ada ni en AMD.
- Opciones de despliegue: motor Basalt-RTX40 (`basalt serve`), que requiere CUDA Toolkit 13; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para este formato `.basalt`.
- Latencia y throughput estimados: no disponibles. El autor destaca que el motor es "muy rápido" y trae decodificación especulativa activada por defecto, pero no aporta cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| boxoboxo/Mistral-5-Nano-95B-A7B-Unbound-Basalt-RTX40 | ~95B totales, ~7B activos | Hasta 1.048.576 tokens | Sí (image-text-to-text) | `.basalt` (MXFP4/MXFP8) | Mistral 5 Ecosystem Open-Weight | Paquete específico para RTX 40 con drafter MTP integrado |
| nokeepai/Mistral-5-Nano-95B-A7B-Unbound | ~95B totales, ~7B activos | No disponible | No disponible | No disponible | No disponible | Modelo base abliterated del que deriva esta conversión |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | ~95B totales, ~7B activos | No disponible | No disponible | No disponible | No disponible | Modelo base original de Mistral |

## Limitaciones y advertencias

- Al ser una variante abliterated/uncensored, el modelo previsiblemente producirá contenido que los modelos alineados rechazan; no es adecuado para productos dirigidos al público sin filtros adicionales.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados en la información disponible.
- Idiomas soportados no disponibles: no se puede garantizar calidad fuera de los idiomas del modelo base.
- Contexto nominal de hasta 1.048.576 tokens, pero su uso real está limitado por VRAM y RAM del sistema; el README muestra 262.144 en el ejemplo de arranque.
- El formato `.basalt` está ligado al motor Basalt-RTX40, requiere CUDA 13 y GPUs Ada Lovelace (`sm_89`); no hay portabilidad documentada a otras stacks de inferencia.
- La licencia es `other` (Mistral 5 Ecosystem Open-Weight License, descrita como MIT modificada) con umbrales comerciales que deben consultarse en el texto original; no se garantiza uso comercial sin revisar esos términos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue publicado el mismo día, por lo que no hay validación comunitaria de su funcionamiento.
- El requisito de tiering a RAM del host implica que la latencia variará significativamente según la relación VRAM/RAM y la cantidad de expertos que deban transferirse.

## Enlaces

- Hugging Face: https://huggingface.co/boxoboxo/Mistral-5-Nano-95B-A7B-Unbound-Basalt-RTX40
- Modelo base (Unbound): https://huggingface.co/nokeepai/Mistral-5-Nano-95B-A7B-Unbound
- Modelo base (Mistral): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Basalt-RTX40: https://github.com/FahadAlAlawi/Basalt-RTX40
- Autor del motor: https://huggingface.co/FahadAlAlawi
- Licencia: https://huggingface.co/boxoboxo/Mistral-5-Nano-95B-A7B-Unbound-Basalt-RTX40/blob/main/LICENSE.md
