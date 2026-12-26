# Hygaard/Ling-3.3-Flash-Unshackled-oQ3h-v1-3.23bpw-MLX-256GB

## Resumen

Ling-3.3-Flash-Unshackled-oQ3h-v1-3.23bpw-MLX-256GB es una cuantización de 3,23 bits por peso (BPW) del modelo multimodal Ling 3.3 Flash, publicada por el usuario Hygaard en Hugging Face. El modelo base es OBLITERATUS/Ling-3.3-flash-OBLITERATED, una versión editada (abliterated) del checkpoint original de inclusionAI, orientada a eliminar el rechazo conversacional. Esta variante está pensada para ejecutarse en equipos Apple Silicon con 256 GB de memoria unificada, concretamente en un Mac Studio con chip M5 Ultra.

El modelo emplea una arquitectura MoE con atención híbrida KDA/CSA, 63 capas de atención lineal y 34.816 expertos enrutados, y es multimodal (image-text-to-text). La conversión a 3,23 BPW ocupa 212,01 GiB repartidos en 141 archivos de pesos, lo que permite mantener todos los expertos en memoria unificada y ejecutar dos peticiones concurrentes de 32K tokens con un pico de 219,01 GiB.

Es relevante para desarrolladores e investigadores que quieran probar un modelo MoE multimodal de gran escala en hardware Apple sin recurrir a servidores con GPUs. Requiere, sin embargo, una versión específica de oMLX con soporte para el calendario de atención de Ling 3.3 y los kernels nativos oQh, por lo que no funciona en la versión stock 0.8.9.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con atención híbrida KDA/CSA, bailing_moe_v3_vl |
| Parametros totales | 564.465.283.888 pesos escalares originales (no verificado por el autor) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens por petición en los benchmarks publicados |
| Tipos de cuantizacion | oQh v1 (3 bits) en expertos enrutados; Q8/g64 en seis proyecciones KDA; BF16 y F32 en el resto |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (141 archivos, 212,01 GiB / 227,64 GB) |

## Arquitectura y entrenamiento

La arquitectura del backbone es un transformer MoE multimodal de tipo bailing_moe_v3_vl. Se compone de 63 capas de atención lineal, con bloques KDA y al menos un bloque CSA, con 34.816 expertos enrutados repartidos en las capas superiores. Las capas inferiores (0 a 3) incluyen MLP denso y atención KDA; a partir de la capa 4 aparecen los expertos enrutados y expertos compartidos. El modelo incluye además un codificador visual y un proyector de visión, lo que habilita entrada de imagen y vídeo.

El proceso de cuantización de esta variante consistió en convertir las proyecciones gate, up y down de los 34.816 expertos enrutados a 3 bits con oQh v1 y escalas de fila en BF16. El router y la torre de visión se mantuvieron en su precisión original. En las 63 capas de atención lineal, seis proyecciones KDA (`q`, `k`, `v`, `f`, `g`, `o`) se cuantizaron a Q8/g64 (8 bits con grupos de 64), y el resto de pesos FP8 se expandieron a BF16. La calibración se realizó sobre 391.636 tokens distribuidos en 2.014 secuencias, con textos de chat, código y prosa, además de 26 ejemplos de imagen y vídeo, garantizando al menos 26 tokens vistos por cada experto enrutado. No se dispone de información sobre el entrenamiento original del modelo de inclusionAI ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto, razonamiento y código (capacidades derivadas del modelo base, no verificadas por el autor).
- Entrada multimodal: el pipeline es image-text-to-text, y el autor confirma haber probado entradas de texto, imagen y vídeo.
- Conversación de múltiples turnos compatible con el ajuste abliterated, que reduce el comportamiento de rechazo del modelo base.
- Ejecución concurrente de dos peticiones en un Mac Studio de 256 GB con contexto de 32K.
- Modo de razonamiento con etiquetas think, medido con el razonamiento desactivado en los benchmarks.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Otros idiomas distintos del inglés: no disponible.

## Casos de uso

- Procesamiento de documentos extensos en local: con 32K tokens de contexto y 212 GiB de pesos en memoria, se pueden resumir o extraer información de manuales técnicos largos sin salir del Mac Studio.
- Análisis de imagen y vídeo: el pipeline image-text-to-text y el codificador visual permiten describir contenido visual o extraer metadatos de fotogramas y notas técnicas.
- Experimentación con modelos abliterated: investigadores que quieran estudiar efectos de edición de pesos sobre el comportamiento de rechazo pueden comparar esta variante con el checkpoint original de inclusionAI.
- Inferencia concurrente en un único equipo: los benchmarks muestran que dos flujos en paralelo a 32K alcanzan 38,33 tokens/s combinados, lo que permite servir dos usuarios o tareas simultáneas en hardware Apple.
- Generación de manuales operativos: el caso de prueba del autor consistía en redactar manuales para estaciones de tren y buques de investigación; aplicable a documentación industrial o procedimientos internos con notas específicas por proyecto.
- Prototipado de asistentes técnicos con herramientas: aunque no hay confirmación de tool calling, el modelo base está pensado como LLM conversacional y puede usarse para prototipar asistentes en entornos sin GPU dedicada.
- Educación e investigación sin infraestructura de servidor: estudiantes e investigadores con un Mac Studio de 256 GB pueden ejecutar un MoE de este tamaño sin depender de la nube.

## Benchmarks y rendimiento

El autor publica únicamente datos de rendimiento en inferencia (tokens/s), no resultados de benchmarks de calidad como MMLU o HumanEval. La configuración de prueba: 12 peticiones, decodificación greedy, razonamiento desactivado, 2.048 tokens de salida por petición, sin caché de entrada, en un Mac Studio con M5 Ultra y 256 GB.

| Contexto | Flujos | Prefill por petición | Prefill combinado | Decode por petición | Decode combinado |
|---|---:|---:|---:|---:|---:|
| 4K | 1 | 534 | 534 | 24,7 | 24,7 |
| 4K | 2 | 356 | 416 | 20,8 | 43,2 |
| 8K | 1 | 442 | 442 | 24,4 | 24,4 |
| 8K | 2 | 299 | 336 | 19,5 | 42,2 |
| 16K | 1 | 405 | 405 | 23,8 | 23,8 |
| 16K | 2 | 277 | 308 | 17,8 | 41,0 |
| 32K | 1 | 380 | 380 | 22,9 | 22,9 |
| 32K | 2 | 262 | 290 | 15,5 | 38,3 |

Todas las tasas en tokens/s. El pico de memoria del proceso fue de 219,01 GiB con dos peticiones de 32K.

## Requisitos de hardware

- Memoria unificada: 256 GB en un Apple Silicon (el autor lo probó en un Mac Studio con M5 Ultra); el pico de proceso fue de 219,01 GiB.
- Pesos en disco o memoria: 212,01 GiB empaquetados en 141 archivos safetensors (227,64 GB en disco).
- GPU: no aplicable; el modelo usa MLX sobre memoria unificada de Apple Silicon. No puede cargarse en GPUs NVIDIA/AMD convencionales con el runtime proporcionado.
- Cabe en consumer GPU: no, ni en RTX 4090 ni en otras tarjetas de consumo por el tamaño de los pesos.
- Opciones de despliegue: oMLX con soporte para Ling 3.3 Flash y kernels nativos oQh (commit concreto citado en la model card, PR #7096). La versión stock 0.8.9 de oMLX no carga el calendario de atención de Ling 3.3.
- Latencia y throughput: prefill entre 262 y 534 tokens/s por petición; decodificación entre 15,5 y 24,7 tokens/s según contexto y concurrencia, con hasta 43,2 tokens/s combinados en dos flujos a 4K.

## Comparativa con modelos similares

No se dispone de datos verificados de otros modelos comparables en la información proporcionada. La comparación directa posible es con el checkpoint del que deriva:

| Modelo | Relación | Cuantización | Tamaño en disco | Licencia |
|---|---|---|---|---|
| Hygaard/Ling-3.3-Flash-Unshackled-oQ3h-v1-3.23bpw-MLX-256GB | variante cuantizada MLX | 3,23 BPW con oQh v1 | 212,01 GiB | MIT |
| OBLITERATUS/Ling-3.3-flash-OBLITERATED | modelo base editado (abliterated) | FP8 (checkpoint original) | no disponible | no disponible |
| inclusionAI/Ling-3.3-flash | modelo original de inclusión AI | BF16 (según el autor, FP8 expandido a BF16 en la conversión) | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está editado con técnicas abliterated/obliteratus; se espera una reducción de los rechazos, con el consiguiente riesgo de generar contenido que el modelo original rechazaría. No hay evaluación de seguridad publicada.
- Riesgo de alucinación: no se han publicado benchmarks de calidad (MMLU, HumanEval u otros), por lo que no se puede verificar el impacto de la cuantización de 3 bits en la exactitud de las respuestas.
- Idiomas y contexto: la información no indica qué idiomas soporta el modelo; los benchmarks solo se ejecutaron con entradas en inglés y hasta 32K de contexto.
- Restricción de runtime: no funciona con oMLX stock 0.8.9 ni con los runtimes habituales (vLLM, llama.cpp, Ollama, TGI), que no soportan el formato MLX ni los kernels oQh.
- Licencia MIT según la etiqueta de la model card; conviene verificar los términos del modelo base original de inclusionAI por si impusieran condiciones adicionales.
- El autor advierte que esta es una primera versión (oQh v1) publicada con prisas para facilitar la experimentación; existe una v2 anunciada, por lo que el rendimiento y la precisión pueden cambiar.
- El recuento de parámetros no ha sido verificado; no debe usarse para estimar VRAM ni tamaños de pesos.
- Esta ficha utiliza la model card parcial disponible; alguna sección está truncada en la fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hygaard/Ling-3.3-Flash-Unshackled-oQ3h-v1-3.23bpw-MLX-256GB
- Modelo base (abliterated): https://huggingface.co/OBLITERATUS/Ling-3.3-flash-OBLITERATED/tree/e85170012a056d5c21cf57bf4880116dc094b3cd
- Modelo original de inclusionAI: https://huggingface.co/inclusionAI/Ling-3.3-flash/tree/dc830a57e4d00d675978946b7a48f33115a6af6c
- Commit de oMLX soportado: https://github.com/Hygaard/omlx/tree/4d79338e914c6e1a9ac47903766a05c5cf58067a
- PR de oMLX: https://github.com/jundot/omlx/pull/7096
