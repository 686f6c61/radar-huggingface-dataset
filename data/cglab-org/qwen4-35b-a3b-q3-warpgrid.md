# cglab-org/Qwen4-35B-A3B-Q3-warpgrid

## Resumen

Qwen4-35B-A3B-Q3-warpgrid es una cuantización del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. Esta versión concreta la publica cglab-org y está empaquetada en el formato propietario `warpgrid`, un formato nativo orientado a Apple Silicon (Metal) que combina cuantización de 3 bits para los expertos enrutados del MoE con NVFP4 para las proyecciones densas. El objetivo declarado es ejecutar un modelo de 47.582 millones de parámetros totales en Macs de 16 GB de RAM unificada, algo que con formatos convencionales como GGUF Q3 resultaría inviable sin swap intensivo.

La relevancia de esta ficha radica en que no es un checkpoint estándar: no es GGUF ni MLX, sino un formato propietario que requiere el runtime `warpgrid` para funcionar. El autor reporta una similitud coseno de 0.9850-0.9865 frente al modelo base NVFP4, una ventana de contexto de 131.072 tokens en un Mac mini M4 de 16 GB, y una velocidad de decodificación de 14-17 tok/s con prefill de 85,1 tok/s.

El modelo hereda la arquitectura MoE de Qwen4 (40 capas, 10.240 expertos enrutados según los datos de la model card) y se distribuye con licencia Apache 2.0. Está pensado para desarrolladores que quieran desplegar un modelo de razonamiento y tool calling en hardware Apple Silicon de gama consumer, con las limitaciones y caveats que implica un formato no estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 40 capas |
| Parametros totales | 47.582.180.515 (47,58 B) |
| Parametros activos | 3 B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 131.072 tokens (configurable a 16.384) |
| Tipos de cuantizacion | Q3_G32_SYM_FP8 (3,25 bpw) en expertos enrutados; NVFP4 (W4A16) y FP8 (W8A16) en proyecciones densas y expertos compartidos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con cuantización nativa `warpgrid` (no GGUF, no MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con 40 capas y 10.240 expertos enrutados, según los datos de la model card. El checkpoint original del que deriva es RadixArk/Qwen4-35B-A3B-NVFP4, que a su vez es una versión cuantizada en NVFP4 del Qwen4-35B-A3B. Esta ficha no dispone de información sobre el dataset de entrenamiento original, el número de tokens procesados ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base Qwen4 y no se detallan en la información proporcionada.

La innovación técnica de esta versión es el formato de cuantización `warpgrid`: los expertos enrutados usan `Q3_G32_SYM_FP8`, una cuantización simétrica de 3 bits con 8 niveles Lloyd-Max (±{0,151, 0,453, 0,755, 1,000}) empaquetados en 3 bitplanes, con grupos de 32 elementos y escalas FP8 E4M3, lo que da 3,25 bits por peso. Las proyecciones densas y los expertos compartidos se mantienen en NVFP4 o FP8. El runtime `warpgrid` implementa una ejecución "Depth-First cold-MoE" que carga dinámicamente los expertos en un pool LRU de Metal, permitiendo mantener 5.218 de los 10.240 expertos en memoria (6,21 GiB) junto con una caché KV de 2,64 GiB para 131K de contexto, sin thrashing de swap en macOS.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredado del modelo Qwen4 base.
- Tool calling y function calling: la model card reporta 5/5 PASS en pruebas de puertas estrictas de `<tool_call>` en XML, con cero llamadas perdidas.
- Razonamiento matemático y generación de código, validados en las pruebas de agente del autor.
- Capacidades de agente con contexto largo: la ventana de 131.072 tokens permite conversaciones multi-turno y flujos de agente con historial extenso.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no se detalla en la información disponible; la model card no menciona etiquetas think explícitamente.
- Visión y audio: no disponibles.

## Casos de uso

- Asistente de código en local sobre Mac: el modelo puede generar y revisar código en un Mac mini M4 de 16 GB, con tool calling para ejecutar tests o consultar documentación, aprovechando los 131K de contexto para mantener archivos completos en memoria.
- Agente de automatización con tool calling: gracias a la fiabilidad reportada en las puertas de `<tool_call>` (5/5 PASS, cero llamadas perdidas), es adecuado para pipelines de agente que invocan APIs externas de forma secuencial.
- Análisis de documentos largos: con 131.072 tokens de contexto se pueden procesar contratos, informes o bases de código extensas en una sola pasada, sin fragmentación.
- Prototipado de razonamiento matemático: útil para validar cadenas de razonamiento y resolución de problemas en entornos de desarrollo sin GPU dedicada.
- Servicio de chat multi-turno en hardware consumer: la decodificación de 14-17 tok/s permite conversaciones interactivas aceptables en un Mac mini o MacBook M3/M4.
- Evaluación de modelos MoE en Apple Silicon: sirve como banco de pruebas para investigadores que quieran medir el comportamiento de un MoE de 47B en memoria unificada de 16 GB con el runtime `warpgrid`.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse íntegramente en local, es apto para procesar datos sensibles sin salida a la nube.

## Benchmarks y rendimiento

La model card proporciona métricas de rendimiento del runtime, no benchmarks estándar de calidad (MMLU, HumanEval, GSM8K).

| Metrica | Valor |
|---|---|
| Similitud coseno vs. base NVFP4 | 0,9850–0,9865 |
| rel_L2 vs. base NVFP4 | 0,164 |
| Tool-call gate (matemáticas, código, XML) | 5/5 PASS, 0 llamadas perdidas |
| Carga en frío (M4 Mac mini 16 GB) | ~1,2 s |
| Prefill (131K contexto) | 85,1 tok/s |
| Decodificación en caliente | 14–17+ tok/s |
| Expertos en pool LRU (131K contexto) | 5.218 / 10.240 (6,21 GiB) |
| Expertos en pool LRU (16K contexto) | 7.113 / 10.240 (69,5%) |
| Caché KV a 131K | 2,64 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- RAM unificada: 16 GB es el objetivo declarado (Mac mini M4, MacBook M3/M4). El checkpoint ocupa 36,7 GB en disco, pero el runtime carga solo los expertos activos en el pool LRU.
- GPU recomendadas: Apple Silicon exclusivamente (M3/M4). No hay soporte para GPU NVIDIA, AMD ni CPU x86 en el formato `warpgrid`.
- Cabe en consumer GPU: no aplica; está diseñado para memoria unificada de Apple Silicon, no para VRAM de GPU dedicada.
- Opciones de despliegue: únicamente el runtime `warpgrid` (binario precompilado o compilado desde fuente). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 85,1 tok/s y decodificación de 14-17 tok/s en un M4 Mac mini de 16 GB, según mediciones del autor.
- Configuración de contexto: con `MAX_SEQ_LEN=16384` se mantienen 7.113 expertos en caliente (69,5%), lo que puede mejorar el rendimiento a costa de reducir la ventana.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Q3-warpgrid | 47,58 B (3 B activos) | 131.072 | warpgrid (propietario) | Apache 2.0 | Apple Silicon 16 GB |
| RadixArk/Qwen4-35B-A3B-NVFP4 (base) | 47,58 B (3 B activos) | no disponible | NVFP4 | Apache 2.0 | GPU NVIDIA con soporte NVFP4 |
| Qwen4-35B-A3B en GGUF Q3 (hipotético) | 47,58 B (3 B activos) | depende del runtime | GGUF | Apache 2.0 | CPU/GPU variado |

La comparativa con alternativas GGUF o MLX no está disponible en la información proporcionada; no se dispone de datos de rendimiento de esas variantes para contrastar.

## Limitaciones y advertencias

- Formato propietario: no es GGUF ni MLX; requiere el runtime `warpgrid` y no funciona con las herramientas estándar del ecosistema (llama.cpp, Ollama, vLLM, TGI).
- Exclusivo de Apple Silicon: no hay soporte para GPU NVIDIA, AMD ni CPU x86, lo que limita su portabilidad.
- Cuantización agresiva: 3,25 bpw en los expertos enrutados introduce pérdida de precisión (coseno 0,9850-0,9865, rel_L2 0,164); puede degradar tareas que requieran alta fidelidad numérica.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación en la información disponible; al ser una cuantización de un modelo base, hereda los sesgos y riesgos de este.
- Idiomas: no se especifican los idiomas soportados; no se puede garantizar un rendimiento multilingüe sin evaluación.
- Contexto efectivo: aunque la ventana es de 131.072 tokens, solo 5.218 de 10.240 expertos caben en el pool LRU a esa longitud, lo que puede afectar a la calidad en contextos muy largos.
- Licencia Apache 2.0: permite uso comercial, pero el runtime `warpgrid` es un componente separado cuya licencia no se detalla en la información proporcionada; conviene verificarla antes de un despliegue en producción.
- Madurez: el checkpoint se creó en diciembre de 2026 y tiene 163 descargas y 0 likes; no hay evidencia de validación independiente de las métricas reportadas por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/cglab-org/Qwen4-35B-A3B-Q3-warpgrid
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Runtime warpgrid: https://warpgrid.cglab.com
- Última release de warpgrid: https://warpgrid.cglab.com/releases/latest
