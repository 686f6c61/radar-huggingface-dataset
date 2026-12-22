# ahrazzle/SiliQwen-1.0

## Resumen

SiliQwen-1.0 (publicado en el Hub como `ahrazzle/SiliQwen-1.0`, y titulado internamente "Qwen2.5-1.5B-A16-BlockH4-MXFP8-ZeroBackpropES-mlabs") es una versión comprimida y ligeramente adaptada de Qwen2.5-1.5B, desarrollada por Moissanite Labs / Foundation-0. El objetivo es reducir la huella de memoria de un modelo de 1.5B hasta unos 5.45 bits por peso (checkpoint de aproximadamente 1.27 GiB) manteniendo el comportamiento del modelo original, de modo que pueda ejecutarse en una única GPU de consumo de 8 GiB con `transformers` estándar y sin compilar CUDA personalizado.

La propuesta técnica combina cuantización en retícula con empaquetado de pesos con corrección de errores (código Extended Hamming [16, 11, 4]), rotación Hadamard por bloques, escalado algebraico de gauge entre capas y protección en precisión MXFP8 de las capas de entrada y salida. Sobre esa base se aplica una adaptación sin retropropagación mediante estrategia evolutiva sobre las capas superiores de atención.

No es un modelo de frontera ni un sistema de razonamiento avanzado: es una alternativa de bajo consumo para despliegue de un modelo conversacional de 1.5B en hardware modesto, con métricas publicadas de WikiText-2, GSM8K y Countdown.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B) con cuantización en retícula A16 Block-H4 y adaptación sin retropropagación |
| Parametros totales | 1.092.610.852 según metadatos del Hub; la model card indica 1.543.714.304 parámetros base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Empaquetado A16 Extended Hamming [16, 11, 4] en capas lineales interiores (5.2339 bpw) y MXFP8 (e4m3fn con escalas ue8m0, 8.25 bpw) en capas de frontera; media global 5.4494 bpw |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (heredada de Qwen2.5-1.5B) |
| Formato de pesos | safetensors (formato propietario `A16-HF-v1`, receta `hA16_QuadLPT_G1G4_MXFP8Cliff_L10_26_QO_Valves_FT_PIWL_16Step`, semilla 1753) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B, un transformer decoder-only con atención completa y MLP, y le aplica una pila de cuantización específica. Cada vector de 16 pesos se codifica en la retícula `A16 = 2Z^16 + C_[16,11,4]`, con 11 bits de información sistemática y 5 bits de paridad de un código Extended Hamming, de forma que los errores de bit pueden detectarse y repararse en la carga. Antes del redondeo se aplica una rotación Walsh-Hadamard de orden 4 por bloques (`Block-H4`) y una permutación de canales `QuadLPT-SharedNorm`. Las 182 capas lineales interiores (L1..L26) se empaquetan a 5.2339 bpw, mientras que las 14 lineales de frontera (L0 y L27) se mantienen en MXFP8 para evitar el colapso por cuantización en los extremos de la red. El grupo de gauge `G1..G4` pliega factores de normalización exactos en FP32 entre atención y MLP, con compensación acotada en BF16.

La adaptación posterior se realiza con una estrategia evolutiva sin retropropagación (`FT_PIWL`, 16 pasos): las activaciones del prefijo congelado L0..L9 se calculan una vez por lote y se reutilizan, y solo se ajustan las "válvulas" de atención de las capas superiores. Según la model card, esto supone 0 B de grafo de activaciones de entrenamiento, 0 B de sidecar de inferencia, 0 errores de síndrome Hamming y 0.0 de deriva en recarga en frío, con una aceleración de 1.5640x en el sufijo de rollout (1.4915x con 2P=16 rollouts). El `lm_head` atado se deduplica, ahorrando 466.747.392 B. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Qwen2.5-1.5B.
- Razonamiento aritmético básico y problemas de varios pasos (evaluado en GSM8K y Countdown).
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Ejecución con `transformers` estándar mediante `from_pretrained`, sin compilación de kernels CUDA personalizados.
- Carga con corrección de errores de pesos: los bloques empaquetados pueden detectar y reparar bits corruptos al cargar.
- No se documentan capacidades de visión, audio, tool calling, function calling ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Despliegue en portátiles o estaciones con GPU de consumo de 8 GiB: el checkpoint ocupa unos 1.27 GiB y la model card reporta 4.988,0 MiB de memoria reservada pico en una RTX 3080 Laptop, lo que permite servir el modelo en equipos donde un Qwen2.5-1.5B en FP16 no cabría con holgura.
- Inferencia en CPU: al no requerir kernels CUDA personalizados, el modelo puede ejecutarse en CPU con `transformers`, útil para prototipos, entornos de CI o pruebas sin GPU.
- Asistentes conversacionales ligeros en inglés: el modelo mantiene el comportamiento conversacional de Qwen2.5-1.5B y puede gestionar diálogos de varios turnos en aplicaciones de bajo coste donde no se necesita un modelo de mayor tamaño.
- Evaluación de técnicas de cuantización: sirve como referencia reproducible para estudiar el impacto de Extended Hamming, Block-Hadamard y MXFP8 en frontera sobre perplejidad y tareas de razonamiento, con métricas publicadas de WikiText-2, GSM8K y Countdown.
- Investigación en adaptación sin retropropagación: el enfoque `FT_PIWL` con estrategia evolutiva sobre válvulas de atención es un caso práctico para experimentar con optimización libre de gradientes en modelos preentrenados.
- Generación de texto por lotes en entornos con memoria limitada: el ahorro de memoria y la deduplicación del `lm_head` reducen el coste por instancia en servicios de inferencia pequeños.
- Base para fine-tuning ligero: al estar bajo Apache 2.0 y cargarse con `transformers`, puede usarse como punto de partida para ajustes posteriores en inglés.

## Benchmarks y rendimiento

| Benchmark | SiliQwen-1.0 | Ancla 4.5 bpw |
|---|---|---|
| WikiText-2 NLL | 2.63750 | 2.64225 |
| GSM8K NLL | 0.62318 | 0.64160 |
| GSM8K Pass@1 | 9.38% | No disponible |
| Countdown NLL | 0.52415 | No disponible |
| Countdown Pass@1 | 5.47% | 7.03% |

La model card indica que el modelo supera al ancla comprimida de 4.5 bpw en WikiText-2, GSM8K y Countdown NLL, pero empeora en Countdown Pass@1 (5.47% frente a 7.03%) y no alcanzó su objetivo interno de 0.45 de NLL en Countdown. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4.988,0 MiB de memoria reservada pico en una RTX 3080 Laptop según la model card; el checkpoint pesa unos 1.27 GiB.
- GPU recomendadas: cualquier GPU con al menos 8 GiB de VRAM; la model card cita explícitamente una NVIDIA RTX 3080 Laptop.
- Cabe en GPU de consumo: sí, en GPU de 8 GiB o superiores; también puede ejecutarse en CPU.
- Opciones de despliegue: `transformers` con `from_pretrained` (soporte estándar, sin compilación CUDA). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card reporta una aceleración de 1.5640x en el sufijo de rollout durante la adaptación (1.4915x con 2P=16 rollouts), pero no cifras de latencia o tokens por segundo en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliQwen-1.0 | 1.09B (metadatos Hub) / 1.54B base | No disponible | WikiText-2 NLL 2.63750; GSM8K Pass@1 9.38%; Countdown Pass@1 5.47% | Apache 2.0 | Hugging Face (`ahrazzle/SiliQwen-1.0`) |
| Qwen/Qwen2.5-1.5B | 1.5B | No disponible en la información proporcionada | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Ancla comprimida 4.5 bpw | No disponible | No disponible | WikiText-2 NLL 2.64225; GSM8K NLL 0.64160; Countdown Pass@1 7.03% | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otras alternativas de cuantización de Qwen2.5-1.5B (por ejemplo, variantes GGUF o AWQ) más allá del ancla de 4.5 bpw citada en la model card.

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado en inglés; no se garantiza un rendimiento multilingüe.
- El rendimiento en tareas de razonamiento es limitado: GSM8K Pass@1 de 9.38% y Countdown Pass@1 de 5.47%, inferior al ancla de 4.5 bpw (7.03%), y no alcanzó el objetivo interno de 0.45 de NLL en Countdown.
- Riesgo de alucinación inherente a un modelo de 1.5B; no se han publicado evaluaciones de seguridad ni de sesgos.
- La longitud de contexto no está documentada en la información proporcionada, por lo que no debe asumirse la ventana de Qwen2.5-1.5B sin verificarla.
- La cuantización propietaria `A16-HF-v1` y el código personalizado (`custom_code`) pueden requerir revisión antes de su uso en producción, y la compatibilidad con servidores de inferencia distintos de `transformers` no está documentada.
- La licencia Apache 2.0 se hereda de Qwen2.5-1.5B; conviene revisar los términos originales del modelo base antes de un uso comercial.
- El autor reporta métricas propias (NLL, Pass@1) sin comparación con evaluaciones independientes; conviene reproducirlas antes de tomar decisiones de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SiliQwen-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B/blob/main/LICENSE
- Repositorio GitHub de Moissanite Labs: https://github.com/Moissanite-Labs/qwen
- Colección "Moissanite Quant Flagships": https://huggingface.co/collections/ahrazzle/best-in-class-custom-stack-6b09fd348ec8b911eb469008
- Perfil del autor: https://huggingface.co/ahrazzle
