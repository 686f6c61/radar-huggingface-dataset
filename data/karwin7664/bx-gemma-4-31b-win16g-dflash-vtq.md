# karwin7664/BX-Gemma-4-31B-Win16G-DFlash-VTQ

## Resumen

BX-Gemma-4-31B-Win16G-DFlash-VTQ es un paquete GGUF publicado por el usuario karwin7664 en Hugging Face que adapta el modelo NVIDIA/Gemma-4-31B-IT-NVFP4 (derivado del Gemma 4 31B Instruct de Google) para ejecutarse con un presupuesto de VRAM de 16 GB en GPU Blackwell de consumo, concretamente RTX 5060 Ti 16GB y RTX 5080 16GB. Incluye el modelo principal cuantizado con el esquema propietario VTQ, un drafter DFlash para decodificación especulativa y una torre de visión de 27 capas en FP16.

El objetivo declarado es ejecutar los 31B parámetros densos sin descargar capas FFN a CPU ni PCIe, combinando cuantización vectorial/lattice de calibración libre (VTQ 1.0 en formato GGUF v3) con un borrador de decodificación especulativa que aprovecha los Tensor Cores Blackwell. El repositorio ocupa 15,5 GB en disco y está compuesto por cuatro archivos GGUF; la tarjeta de modelo documenta presupuestos de KV cache INT8 y ventanas de contexto máximas para Windows WDDM y Linux.

Es relevante ahora porque demuestra una estrategia efectiva para llevar modelos densos de ~31B a GPU de 16 GB con contexto extenso, a costa de una cadena de herramientas propia (CUDAXceed, BlackwellXceed-Dense y VTQ) muy específica de arquitectura sm_120a y de una licencia "other" que hereda las restricciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4 31B, 50 capas: 40 SWA con ventana 1024 y dim 256, 10 capas globales con dim 512) + drafter DFlash de 5 capas + torre de vision de 27 capas |
| Parametros totales | Modelo base 31B; metadatos del Hub reportan 575.743.536 parametros en el repo (pesos almacenados, no el total nominal) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32K con 0% de offload (Windows WDDM 16 GB, AR puro); 16K con DFlash VTQ_T3; 8K con DFlash NVFP4; 24K en Linux con drafter NVFP4; 256K en Full-VRAM con NVFP4 en GPU de 32 GB |
| Tipos de cuantizacion | VTQ_T3P5 (atención, FFN global y cabeza), VTQ_T3 (FFN local y drafter), NVFP4 (drafter y presets alternativos), F16 (torre de visión); ~3,34 bpw en el modelo principal |
| Idiomas soportados | en, ko, multilingual |
| Licencia | other (heredada del modelo base) |
| Formato de pesos | GGUF (v3) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B Instruct, un transformer denso de 50 capas con atención de ventana deslizante en 40 capas (ventana 1024, dimensión de cabeza 256) y 10 capas globales de dimensión 512 con K == V. La cuantización aplica un esquema mixto VTQ: T3P5 para atención, FFN global y cabeza de salida, y T3 para las capas FFN locales, resultando en unos 3,34 bits por peso y un archivo de 11,96 GiB. El KV cache se almacena en INT8 (636,5 MiB base más 41,25 MiB por cada 1K de contexto).

Encima se acopla un drafter DFlash de 5 capas (B=16) para decodificación especulativa, disponible en dos variantes: NVFP4 (824,2 MiB, tasa de aceptación esperada E[τ] de hasta 14,17) y VTQ_T3 (572,4 MiB, ahorro de ~252 MiB de VRAM). La torre de visión de 27 capas se distribuye como mmproj F16 separado, operable en modo stream (153 MiB de VRAM) o Full-VRAM (1,07 GiB). No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO en la información proporcionada.

La innovación técnica clave no está en el entrenamiento sino en el empaquetado: cuantización vectorial/lattice sin calibración (VTQ 1.0 con GGUF v3) combinada con decodificación especulativa y kernels nativos para sm_120a, orquestados por el motor BlackwellXceed-Dense y el hub CUDAXceed.

## Capacidades

- Generación de texto y razonamiento en el modelo base Gemma 4 31B Instruct.
- Comprensión de imágenes mediante la torre de visión de 27 capas incluida como mmproj F16.
- Decodificación especulativa con drafter DFlash para reducir la latencia en escenarios de contexto largo.
- Multilingüe, con foco declarado en inglés, coreano y soporte general multilingüe.
- Conversación de múltiples turnos con ventana de contexto extensa (hasta 32K en AR puro y 256K en Full-VRAM según configuración).
- Ejecución sin offload a CPU/PCIe en GPU Blackwell de 16 GB, lo que habilita inferencia local de un modelo denso de 31B.

No se documentan en la información disponible capacidades específicas de tool calling, function calling, agentes, razonamiento multi-paso explícito ni modos especiales (thinking, audio).

## Casos de uso

- Asistente local sin internet en RTX 5060 Ti 16GB o RTX 5080: el paquete cabe con 0% de offload y 32K de contexto en AR puro, permitiendo conversaciones multi-turno extensas en escritorio con Windows WDDM.
- Análisis documental con imágenes: la torre de visión de 27 capas en modo stream (153 MiB de VRAM) permite describir capturas, diagramas o páginas escaneadas sin renunciar al presupuesto de memoria del modelo principal.
- Investigación sobre decodificación especulativa: el doble drafter (NVFP4 y VTQ_T3) con valores de E[τ] documentados permite reproducir experimentos de aceptación y latencia en arquitecturas Blackwell.
- Prototipado de inferencia con contexto largo en Linux: con DFlash NVFP4 se alcanzan 24K de contexto sin offload, adecuado para resúmenes o análisis de código de un solo repositorio.
- Distribución en entornos de 16 GB con requisitos de privacidad: empresas o laboratorios que no pueden usar API externas pueden servir el modelo en local en GPU de consumo.
- Reproducción de pipelines de cuantización: el flujo VTQ 1.0 y los presets NVFP4 permiten a investigadores comparar cuantización vectorial frente a NVFP4 bit-exacto sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo documenta cifras de presupuesto de memoria y el dato de 776,3 tok/s para el preset Pure NVFP4 de 16,10 GiB en GPU de 32 GB, así como E[τ] hasta 14,17 del drafter NVFP4.

## Requisitos de hardware

- VRAM estimada: el paquete completo ocupa 15,5 GB en disco; el modelo principal (11,96 GiB) más drafter y KV cache INT8 (1,27 GiB a 16K, 1,91 GiB a 32K) cabe en los 14,22 GiB utilizables de una GPU de 16 GB en Windows WDDM con 0% de offload.
- GPU objetivo: RTX 5060 Ti 16GB y RTX 5080 16GB (arquitectura sm_120a). Existe una variante Win12G para 12 GB orientada a RTX 5070.
- GPU recomendadas por presupuesto: 16 GB Blackwell para el paquete tal cual; 32 GB (RTX 5090 o DGX Spark) habilitan el preset Pure NVFP4 de 16,10 GiB con contexto de 256K en Full-VRAM.
- Consumer GPU: sí, en RTX 5060 Ti 16GB, RTX 5080 16GB y, con la variante correspondiente, en RTX 5070 de 12 GB.
- Opciones de despliegue: los motores propios CUDAXceed, BlackwellXceed-Dense (principal,nativo para sm_100a/103a/120a/121a), BlackwellXceed, AdaXceed y HopperXceed, más la herramienta VTQ como cuantizador. El soporte de llama.cpp, Ollama, vLLM o TGI no está documentado en la información disponible.
- Latencia y throughput: no disponibles para este paquete concreto salvo la referencia de 776,3 tok/s del preset Pure NVFP4 en GPU de 32 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Gemma-4-31B-Win16G-DFlash-VTQ | 31B densos, ~3,34 bpw | 8K–32K con 0% offload | Sin benchmarks; E[τ] DFlash hasta 14,17 | other (heredada) | Hugging Face, 1562 descargas |
| nvidia/Gemma-4-31B-IT-NVFP4 | 31B densos, NVFP4 (~16,10 GiB) | Hasta 256K en 32 GB | 776,3 tok/s (Pure NVFP4, 32 GB) | other | Hugging Face (modelo base) |
| BX-Gemma-4-31B-Win12G-DFlash-VTQ | 31B densos, VTQ | Ajustado a 12 GB | No disponible | other | Hugging Face (variante) |

No se dispone de datos de terceros (benchmarks ni métricas de latencia) para situar este paquete frente a alternativas generalistas en vLLM o llama.cpp.

## Limitaciones y advertencias

- Licencia "other" heredada del modelo base: es imprescindible revisar los términos de Gemma y de NVIDIA antes de cualquier uso comercial.
- Dependencia de kernels propietarios para sm_120a: el rendimiento solo se materializa con CUDAXceed o BlackwellXceed-Dense; fuera de esa cadena no hay garantía de velocidad ni de compatibilidad.
- Los metadatos del Hub reportan 575.743.536 parámetros, muy por debajo de los 31B nominales, una discrepancia atribuible al formato GGUF cuantizado que conviene verificar antes de reproducir despliegues.
- Cuantización agresiva (~3,34 bpw): puede degradar precisión en tareas de razonamiento matemático o código complejo; no se publican benchmarks que lo confirmen.
- Riesgo de alucinación típico de un modelo de 31B en modo chat; no hay evaluación independiente para este paquete.
- Idiomas documentados limitados a inglés, coreano y multilingüe genérico; el rendimiento en español no está evaluado.
- La ventana de contexto efectiva depende de la plataforma: 32K en AR puro y solo 8K con el drafter NVFP4 en Windows WDDM, lo que exige elegir el drafter VTQ_T3 o reducir objetivo de contexto según el caso.
- El repositorio no declara pipeline de inferencia en el Hub, lo que puede complicar la integración con servidores estándar.
- La model card está redactada principalmente en inglés y con estructura de ecosistema propio; la documentación de uso en español no existe.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/BX-Gemma-4-31B-Win16G-DFlash-VTQ
- README en coreano: https://huggingface.co/karwin7664/BX-Gemma-4-31B-Win16G-DFlash-VTQ/blob/main/README.ko.md
- Modelo base: https://huggingface.co/nvidia/Gemma-4-31B-IT-NVFP4
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador interactivo GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Fork BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Fork AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Variante 12 GB: https://huggingface.co/karwin7664/BX-Gemma-4-31B-Win12G-DFlash-VTQ
- X (Twitter) del autor: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
