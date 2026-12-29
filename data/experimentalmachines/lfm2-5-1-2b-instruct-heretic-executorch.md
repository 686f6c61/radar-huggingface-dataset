# experimentalmachines/LFM2.5-1.2B-Instruct-heretic-ExecuTorch

## Resumen

LFM2.5-1.2B-Instruct-heretic-ExecuTorch es la exportación a formato ExecuTorch del modelo de 1.200 millones de parámetros alpharomercoma/LFM2.5-1.2B-Instruct-heretic (revisión `300a0717dd75`), publicado por el usuario experimentalmachines. Su propósito es la inferencia en dispositivo (on-device), principalmente en Android, con soporte para CPU mediante XNNPACK, GPU mediante Vulkan y aceleradores NPU de MediaTek (NeuroPilot).

El modelo base deriva de la familia LFM2.5-1.2B-Instruct de LiquidAI, y la variante "heretic" de alpharomercoma se presenta como un ajuste del modelo original. La exportación fija ventanas de contexto en tiempo de compilación (desde 512 hasta 32.768 tokens según el backend) porque el runtime de ExecuTorch asigna todo el KV cache al cargar el archivo, lo que obliga a elegir el .pte más grande que el dispositivo pueda soportar.

Su relevancia actual radica en que permite ejecutar un modelo de 1.2B completamente local en móviles arm64 y SoCs MediaTek, sin conexión a red, con archivos que van de 0,13 GB (NPU en cuatro fragmentos) a 0,83 GB (CPU XNNPACK con 32k de contexto) y con soporte del runtime openweights para Android. Verificado con una prueba básica que devolvió "Paris". El repo ocupa 13,8 GB porque contiene múltiples variantes y ventanas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM2.5-1.2B-Instruct); detalles internos no disponibles en la model card |
| Parámetros totales | 1.200 millones (1.2B) |
| Parámetros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | 512, 2.048, 4.096, 8.192, 16.384 y 32.768 tokens según el archivo .pte (ventana fija embebida en el archivo) |
| Tipos de cuantización | XNNPACK: 8da4w-gptq (pesos 8 bits, activaciones 4 bits, GPTQ); MT6989: a16w4kv8-gptq (activaciones 16 bits, pesos 4 bits, KV cache 8 bits, GPTQ); MT6991: a16w8 (activaciones 16 bits, pesos 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (license_name: lfm1.0, link a la licencia de LiquidAI) |
| Formato de pesos | ExecuTorch (.pte); textos citados en la card: pte |

Backends y archivos incluidos:

| Backend | Destino | Ventana | Tamaño | Estado |
|---|---|---|---|---|
| XNNPACK (CPU) | cualquier arm64 | 2k | 0,80 GB | prueba superada ("Paris") |
| XNNPACK (CPU) | cualquier arm64 | 4k | 0,80 GB | prueba superada ("Paris") |
| XNNPACK (CPU) | cualquier arm64 | 8k | 0,80 GB | prueba superada ("Paris") |
| XNNPACK (CPU) | cualquier arm64 | 16k | 0,81 GB | prueba superada ("Paris") |
| XNNPACK (CPU) | cualquier arm64 | 32k | 0,83 GB | prueba superada ("Paris") |
| MediaTek NeuroPilot | MT6989 (Dimensity 9300) | 2k | 4 fragmentos: 0,13 + 0,13 + 0,13 + 0,20 GB | estructura comprobada (sin runtime NPU en host) |
| MediaTek NeuroPilot | MT6989 (Dimensity 9300) | 4k | 4 fragmentos: 0,13 + 0,13 + 0,13 + 0,20 GB | estructura comprobada (sin runtime NPU en host) |
| MediaTek NeuroPilot | MT6991 (Dimensity 9400) | 512 | 4 fragmentos: 0,27 + 0,27 + 0,27 + 0,41 GB | estructura comprobada (sin runtime NPU en host) |
| MediaTek NeuroPilot | MT6991 (Dimensity 9400) | 2k | 4 fragmentos: 0,27 + 0,27 + 0,27 + 0,41 GB (lista parcial en la model card) | estructura comprobada (sin runtime NPU en host) |

Notas sobre la ventana y el presupuesto de memoria: la model card indica que cada carpeta incluye un `config.json` con el campo `fits_phone_budget`, que estima si el archivo cabe en un presupuesto de 5 GB. Los .pte de XNNPACK son ejecutables en cualquier runtime ExecuTorch 1.4.0; los de NPU requieren el runner específico de MediaTek que se nombra en su sección correspondiente de la model card.

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna del modelo base: la model card de esta exportación no incluye detalles sobre tipo de transformer, número de capas, dimensión de atención, función de activación ni mecanismos concretos. Lo que sí está documentado es la cadena de procedencia: LFM2.5-1.2B-Instruct (LiquidAI) → alpharomercoma/LFM2.5-1.2B-Instruct-heretic → esta exportación ExecuTorch. El modelo base está etiquetado como `base_model_relation: quantized`, lo que confirma que esta repo es una versión cuantizada y compilada de la variante "heretic".

En cuanto al entrenamiento, no hay datos en la información disponible sobre tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni sobre el proceso de ajuste concreto de la variante "heretic". La cuantización sí está documentada: los archivos usan GPTQ en las variantes XNNPACK (8da4w) y MT6989 (a16w4kv8), y cuantización de 8 bits de pesos en la variante MT6991 (a16w8). La innovación técnica destacable de esta repo es el pipeline de exportación a ExecuTorch con múltiples ventanas de contexto y backends (CPU XNNPACK, GPU Vulkan, NPU NeuroPilot), permitiendo elegir en tiempo de instalación el compromiso entre contexto y memoria del dispositivo.

## Capacidades

- Generación de texto en dispositivo: el pipeline es `text-generation` y el modelo está etiquetado como instruct.
- Ejecución sobre CPU arm64 mediante XNNPACK en cualquier runtime ExecuTorch 1.4.0.
- Ejecución sobre GPU mediante Vulkan en cualquier runtime ExecuTorch 1.4.0.
- Ejecución acelerada en NPU MediaTek NeuroPilot para MT6989 (Dimensity 9300) y MT6991 (Dimensity 9400).
- Integración con la aplicación Android openweights (github.com/alpharomercoma/openweights).
- Gestión de contexto configurable por archivo: se puede seleccionar una ventana de 512, 2.048, 4.096, 8.192, 16.384 o 32.768 tokens según el dispositivo (la disponibilidad concreta por backend está en las tablas de archivos).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte multimodal (visión, audio): no disponible; el tag de pipeline es exclusivamente text-generation.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente conversacional offline en Android: con los .pte XNNPACK de 2k a 8k (0,80 GB) se puede embarcar un chat local en cualquier móvil arm64 sin red, usando la app openweights o un runtime ExecuTorch 1.4.0 propio; la ventana fija evita sorpresas de memoria al cargar el modelo.
- Autocompletado y resúmenes de notas en el dispositivo: un archivo de 4k u 8k (0,80 GB) cubre documentos cortos y conversaciones de varias rondas sin salir del teléfono, lo que es relevante para apps con requisitos de privacidad.
- Generación de texto en smartphones de gama alta con Dimensity 9400: los archivos MT6991 a16w8 (fragmentos de 0,27 GB + 0,41 GB) descargan el trabajo a la NPU, reduciendo el consumo energético frente a CPU y GPU en tareas de dictado, reescritura o resumen continuo.
- Procesado de contexto largo en móvil: la variante XNNPACK de 32k (0,83 GB) permite tareas de resumen o Q&A sobre documentos extensos directamente en el terminal, siempre que el `fits_phone_budget` del config.json confirme espacio bajo el presupuesto de 5 GB.
- Inferencia en dispositivos MediaTek Dimensity 9300: los archivos MT6989 (4 fragmentos, 0,13-0,20 GB cada uno) permiten ventanas de 2k o 4k con cuantización agresiva (pesos 4 bits, KV cache 8 bits), adecuados para notificaciones inteligentes y generación de respuestas cortas on-device.
- Prototipado y evaluación de IA en dispositivo para investigadores: al estar disponible en formato ExecuTorch con varios backends y ventanas documentadas, permite medir latencia y memoria de distintas configuraciones (XNNPACK frente a NPU) en hardware arm64 sin depender de la nube.
- Integración en pipelines de CI para apps Android: los .pte se pueden versionar y probar con el runner ExecuTorch 1.4.0 en un host arm64 (los CPU XNNPACK sí han pasado smoke test), lo que facilita regresiones de calidad de generación ("Paris" como prueba mínima de sanidad).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única referencia de rendimiento es un smoke test funcional en los archivos XNNPACK que devolvió "Paris"; los archivos NPU solo tienen comprobada la estructura por falta de runtime NPU en el host.

## Requisitos de hardware

- VRAM/RAM estimada: entre 0,80 GB (XNNPACK 2k-8k) y 0,83 GB (XNNPACK 32k); los archivos MT6989 suman aproximadamente 0,59 GB (cuatro fragmentos) y los MT6991 aproximadamente 1,22 GB (cuatro fragmentos, con la advertencia de que la lista de 2k está parcialmente documentada). A esto hay que añadir la memoria del KV cache dimensionada para la ventana fija y el presupuesto de la app; el campo `fits_phone_budget` de cada carpeta estima el encaje frente a 5 GB.
- GPU recomendadas: no aplica en el sentido de servidores; el objetivo es arm64 móvil. El backend Vulkan es compatible con cualquier runtime ExecuTorch 1.4.0 en GPUs móviles, aunque no hay lista de GPU verificadas. Para NPU se exigen SoCs MediaTek MT6989 (Dimensity 9300) o MT6991 (Dimensity 9400).
- Consumer GPU: no es el caso de uso; el formato .pte de ExecuTorch está orientado a dispositivo móvil y no hay archivos para CUDA. No obstante, los XNNPACK y Vulkan "también se ejecutan en cualquier runtime ExecuTorch 1.4.0" según la card, lo que permitiría usarlos en un host arm64 con Linux.
- Opciones de despliegue: runtime ExecuTorch 1.4.0 (CPU XNNPACK, GPU Vulkan), runner específico de MediaTek para NeuroPilot, y la app Android openweights (github.com/alpharomercoma/openweights). No se documentan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; solo se documenta el smoke test de XNNPACK y la comprobación estructural de los NPU.

## Comparativa con modelos similares

La información proporcionada no incluye datos de rendimiento del modelo ni de alternativas, por lo que la comparativa se limita a características.

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-heretic-ExecuTorch (este repo) | 1.2B | 512 a 32.768 según archivo | ExecuTorch (.pte), cuantizado GPTQ / 8 bits | lfm1.0 | HF, 1.005 descargas, 0 likes |
| alpharomercoma/LFM2.5-1.2B-Instruct-heretic (modelo base) | 1.2B | no disponible | no disponible | lfm1.0 (heredada) | HF, referenciado en la card |
| LiquidAI/LFM2.5-1.2B-Instruct (origen) | 1.2B | no disponible | no disponible | lfm1.0 (enlace en la card) | HF |

No se dispone de datos de modelos de 1.2B on-device comparables (Gemma, Qwen, Phi en versión móvil) en la información proporcionada; cualquier comparación con ellos exigiría datos externos.

## Limitaciones y advertencias

- La model card no documenta la arquitectura interna, datos de entrenamiento ni proceso de ajuste de la variante "heretic", lo que dificulta evaluar sus sesgos y su calidad real frente al LFM2.5-1.2B-Instruct original.
- Ventana de contexto fija por archivo: el runtime reserva todo el KV cache al cargar, de modo que el contexto no se puede ampliar en tiempo de ejecución; elegir una ventana mayor implica más memoria desde el arranque.
- Los archivos NPU MediaTek (MT6989 y MT6991) solo tienen comprobada la estructura, no la ejecución real; su funcionamiento en el dispositivo no está verificado en la información disponible.
- Compatibilidad restringida: los archivos NPU requieren SoCs MediaTek concretos (Dimensity 9300 o 9400) y el runner por su nombre documentado; los XNNPACK y Vulkan exigen arm64 y ExecuTorch 1.4.0.
- No hay documentación de idiomas soportados; no se debe asumir buen rendimiento en castellano sin evaluarlo.
- No hay evidencia de soporte de tool calling, visión, audio ni modo de razonamiento; la card no lo menciona.
- Riesgo de alucinación: no hay benchmarks que acoten la calidad; los únicos resultados publicados son un smoke test con la respuesta "Paris".
- Licencia: lfm1.0 con `license: other`; no se detallan en la información proporcionada las restricciones concretas para uso comercial, por lo que hay que revisar el enlace de licencia antes de usar en producción.
- El repo ocupa 13,8 GB al contener múltiples variantes y ventanas; hay que seleccionar el archivo concreto que se necesite en lugar de descargar todo.
- El modelo base lleva la etiqueta `heretic` y su origen exacto no está descrito; conviene verificar el comportamiento y la seguridad antes de desplegarlo.
- El estado de `fits_phone_budget` se calcula contra un presupuesto de 5 GB; en dispositivos con menos memoria libre o con otras apps activas el archivo podría no cargar.

## Enlaces

- Hugging Face: https://huggingface.co/experimentalmachines/LFM2.5-1.2B-Instruct-heretic-ExecuTorch
- Modelo base: https://huggingface.co/alpharomercoma/LFM2.5-1.2B-Instruct-heretic
- Licencia (LFM1.0): https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct/blob/main/LICENSE
- App y repositorio openweights: https://github.com/alpharomercoma/openweights
- Otros enlaces (papers, blogs, demos): no disponibles en la información proporcionada.
