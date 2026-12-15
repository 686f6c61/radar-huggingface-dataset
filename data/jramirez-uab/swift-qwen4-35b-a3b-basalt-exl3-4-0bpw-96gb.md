# JRamirez-UAB/Swift-Qwen4-35B-A3B-Basalt-EXL3-4.0bpw-96GB

## Resumen

Swift-Qwen4-35B-A3B-Basalt-EXL3-4.0bpw-96GB es un pack comunitario no oficial de Basalt sobre el modelo ukisai/Swift-Qwen4-35B-A3B, una arquitectura Qwen4-35B-A3B de tipo MoE con torre de visión y embeddings n-gram por capa. Lo publica el usuario JRamirez-UAB y está orientado a un caso de uso muy concreto: un agente local de administración de sistemas Linux (opencode con tool calling) para un departamento de TI universitario, utilizado en castellano.

El pack contiene los expertos enrutados cuantizados en EXL3 a 4,0 bpw, las proyecciones densas en Q8_0, la cabeza en INT8 y las hiperconexiones en FP8, con el drafter DFlash2 y la torre de visión embebidos. Ocupa 20,8 GiB (22,3 GB en el repositorio) y está diseñado para GPUs Blackwell de 32 GB o más. La tabla n-gram (PLE) de 41 GB no está incluida y se sirve externamente mediante service-ple.

Su relevancia radica en que demuestra contexto nativo de 1.048.576 tokens con recuperación verificada de agujas hasta 965k, decodificación especulativa con MTP 8 y un rendimiento agregado de hasta 936 tok/s en decodificación con 8 peticiones simultáneas sobre una RTX PRO 6000 Blackwell de 96 GB. Es un modelo experimental, no una release oficial de ukisai, Qwen ni RadixArk.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con torre de visión y embedding n-gram por capa |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos, según nomenclatura del modelo base) |
| Longitud de contexto | 1.048.576 tokens nativos; 524.288 por sesión en GPU de 32 GB |
| Tipos de cuantizacion | EXL3 4,0 bpw (expertos enrutados), Q8_0 (proyecciones densas), INT8 (cabeza), FP8 (hiperconexiones), KV int8 |
| Idiomas soportados | es, en |
| Licencia | Apache-2.0 |
| Formato de pesos | Pack Basalt (.basalt), 22.323.877.531 bytes |

## Arquitectura y entrenamiento

El modelo base es una arquitectura Qwen4-35B-A3B con mezcla de expertos (MoE) y un embedding n-gram por capa (PLE, n-gram table) que actúa como memoria léxica externa. Sobre esa base, este pack aplica una cuantización EXL3 de 4,00 bpw a todos los expertos enrutados mediante exllamav3 1.7.2 con receta plana, mantiene las proyecciones densas en Q8_0 y toma la cabeza, las hiperconexiones, el drafter DFlash2 y la torre de visión de un pack NVFP4 del mismo modelo para compartir una única ruta de cabeza en toda la familia. Incluye soporte de decodificación especulativa con MTP 8 mediante DFlash2 y visión dinámica.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La calibración del pack se realizó con trazas reales de conversaciones de administración de sistemas y agentes en castellano, de uso interno del autor. La tabla n-gram de 41 GB no se incluye en el pack y se sirve mediante el proxy service-ple contra un servidor central, con un parche específico para Basalt 0.7.3 (`basalt-073-ple.diff`) que añade la tabla externa, la ruta de visión con tabla externa y un `convert.py` que acepta packs base sin tabla.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de razonamiento (etiquetas think), medido en 18/18 en la batería del autor con una mediana de 113,5 tokens de razonamiento y cero respuestas truncadas.
- Tool calling y function calling: 30/30 en la petición real de opencode.
- Capacidades de agente para administración de sistemas Linux, con sesiones largas de hasta 30k tokens y 8 sesiones simultáneas.
- Visión (pipeline image-text-to-text), con torre de visión dinámica y 13/15 en la batería de evaluación del autor.
- Contexto largo nativo de 1.048.576 tokens, con recuperación de agujas verificada a 64k, 128k, 256k, 512k y 965k (8/8 en cada nivel).
- Decodificación especulativa mediante DFlash2 con MTP 8.
- Capacidades multilingües limitadas a español e inglés, con verificación de ausencia de fugas de CJK en las pruebas de humo.
- Soporte de n-gram table externa (PLE) servida por service-ple.

## Casos de uso

- Agente local de administración de sistemas Linux: el modelo está calibrado y evaluado específicamente para peticiones reales de opencode con tool calling (30/30). Su contexto de 1M tokens permite mantener el historial completo de una sesión de diagnóstico sin truncar, y su licencia Apache-2.0 facilita el despliegue interno en un departamento de TI.
- Atención al cliente o soporte técnico en castellano: el modelo está calibrado con conversaciones reales en español y soporta conversaciones multi-turno con contexto muy largo, lo que permite arrastrar el historial completo de un ticket o de una incidencia sin resumir.
- Análisis de documentación técnica extensa: con 1M de tokens de contexto y recuperación verificada hasta 965k, es adecuado para consultar manuales, logs o repositorios completos en una sola pasada.
- Procesamiento de capturas y diagramas: la torre de visión integrada permite interpretar pantallas de terminal, diagramas de red o capturas de error dentro del mismo flujo de agente, sin un modelo auxiliar.
- Generación de código y scripts de automatización: el soporte de tool calling y el modo de razonamiento permiten generar scripts de shell o Ansible y validarlos contra herramientas externas en un bucle de varios pasos.
- Despliegue en estaciones de trabajo con GPU Blackwell de 32 GB: el pack de 20,8 GiB deja aproximadamente 8 GB para el pool de KV, suficiente para una sesión de 524.288 tokens con KV int8, lo que lo hace viable en una máquina individual de desarrollo.
- Servicio multi-sesión en servidor: en una RTX PRO 6000 Blackwell de 96 GB soporta 8 sesiones simultáneas de 1M de tokens con 936 tok/s agregados de decodificación y 11.620 tok/s agregados de prefill en 8 sesiones de 30k.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| KLD medio frente al modelo BF16 | 0,051236 ± 0,002737 |
| KLD mediana / p90 / p95 / p99 | 0,000350 / 0,116866 / 0,254551 / 0,840613 |
| Mismo token top-1 | 94,57 % |
| Ratio de perplejidad frente a BF16 | 1,028× |
| Agujas a 64k / 128k / 256k / 512k / 965k | 8/8 en cada nivel |
| Decodificación de 8.192 tokens, 1 / 2 / 4 / 8 peticiones | 380 / 583 / 761 / 936 tok/s agregados |
| 8 sesiones de 30k tokens | 8/8, 11.620 tok/s agregados de prefill |
| Batería de herramientas (petición real de opencode) | 30/30 |
| Batería de razonamiento | 18/18, 0 respuestas truncadas |
| Batería de visión | 13/15 |
| Prueba de humo: 4 respuestas largas | Correctas, hasta 12.113 tokens, sin fugas de CJK |

Como referencia, en el mismo conjunto de evaluación los packs ThinkingCap Basalt del autor midieron 0,0733 (NVFP4) y 0,0580 (EXL3 4 bpw). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM en estado estacionario: aproximadamente 23,3 GiB en una RTX PRO 6000 Blackwell de 96 GB (pack, pool de KV y activaciones).
- GPU de 96 GB: RTX PRO 6000 Blackwell Server Edition, configuración probada con 8 sesiones de 1.048.576 tokens, KV int8, MTP 8 vía DFlash2, visión dinámica y expertos residentes en VRAM.
- GPU de 32 GB Blackwell (sm_120): el pack de 20,8 GiB deja unos 8 GB para el pool de KV, suficiente para una sesión de 524.288 tokens con KV int8; el autor indica que debería funcionar pero no lo ha probado en ese hardware.
- No cabe en GPUs consumer de gama alta convencionales (24 GB o menos) sin recortar contexto o recurrir a offload.
- Motor de inferencia: Basalt 0.7.3 (solo Blackwell) con el parche `basalt-073-ple.diff` de este repositorio y CUDA 13.2.
- La tabla n-gram de 41 GB se sirve fuera del pack mediante service-ple (servidor central más proxy local).
- Rendimiento medido: 380 / 583 / 761 / 936 tok/s agregados en decodificación de 8.192 tokens con 1 / 2 / 4 / 8 peticiones; 11.620 tok/s agregados de prefill en 8 sesiones de 30k.
- Configuración de muestreo: temperatura 1,0, top_p 0,95, top_k 20 (ya fijada en el `generation_config.json` del modelo base).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Basalt-EXL3-4.0bpw-96GB | 35B totales, ~3B activos (MoE) | 1.048.576 | KLD 0,0512; 936 tok/s a 8 peticiones | Apache-2.0 | Pack comunitario en Hugging Face, 137 descargas |
| ThinkingCap Basalt NVFP4 (mismo autor, misma familia) | no disponible | no disponible | KLD 0,0733 en el mismo conjunto | Apache-2.0 (heredada) | no disponible |
| ThinkingCap Basalt EXL3 4 bpw (mismo autor, misma familia) | no disponible | no disponible | KLD 0,0580 en el mismo conjunto | Apache-2.0 (heredada) | no disponible |
| ukisai/Swift-Qwen4-35B-A3B (modelo base BF16) | 35B totales, ~3B activos (MoE) | 1.048.576 nativos | Referencia de calidad (KLD 0, PPL 1,0×) | Apache-2.0 | Modelo base en Hugging Face |

No se dispone de datos de rendimiento de modelos de otros autores para una comparación directa.

## Limitaciones y advertencias

- Modelo experimental: el autor lo etiqueta explícitamente como EXPERIMENTAL y no es una release oficial de ukisai, Qwen ni RadixArk.
- Solo funciona en GPUs Blackwell (sm_120) y requiere Basalt 0.7.3 con el parche específico de este repositorio; no es compatible con motores genéricos como llama.cpp, vLLM, Ollama o TGI.
- La tabla n-gram de 41 GB no está incluida en el pack: sin service-ple y su proxy, el modelo no opera en la configuración probada.
- Los resultados de calidad y rendimiento proceden de un único caso de uso (agente de administración de sistemas Linux en castellano) y de 417 conversaciones retenidas; el propio autor advierte de que las cifras pueden variar en otros dominios o idiomas.
- La evaluación de visión obtuvo 13/15, por debajo del resto de baterías (herramientas 30/30, razonamiento 18/18).
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de veracidad ni de sesgos.
- Idiomas soportados limitados a español e inglés; no hay datos sobre otros idiomas.
- La licencia Apache-2.0 se hereda del modelo base, pero el pack es de terceros: conviene verificar la cadena de licencias del modelo base antes de un uso comercial.
- El repositorio no incluye la tabla n-gram, la referencia BF16 ni los datos de calibración, lo que limita la reproducibilidad completa de las mediciones.
- El modelo base fija temperatura 1,0, top_p 0,95 y top_k 20; el autor advierte sobre bucles de repetición en la sección de muestreo, por lo que conviene respetar esa configuración.

## Enlaces

- Hugging Face: https://huggingface.co/JRamirez-UAB/Swift-Qwen4-35B-A3B-Basalt-EXL3-4.0bpw-96GB
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Motor Basalt: https://github.com/jesdga95/basalt
- Servicio service-ple: https://github.com/jramirez-uab/service-ple
