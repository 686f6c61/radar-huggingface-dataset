# mryouegor/Logic-1.5-Pro

## Resumen
Logic 1.5 Pro es un modelo de lenguaje de 89,78 millones de parámetros desarrollado por el usuario mryouegor, especializado en tareas aritméticas y de razonamiento lógico en ucraniano y ruso. Emplea una arquitectura propia de transformer con 20 capas independientes, anchura de 512 y contexto de 1024 tokens (ampliable a 2048 en el modo de razonamiento xhigh), y se distribuye bajo licencia MIT en formato safetensors con pesos FP32.

El modelo surge como una ampliación de Logic 1.5 Lite (42,99 millones de parámetros), extendiendo sus pesos hasta casi el doble y aplicando tres pasadas sobre seis bloques para obtener capas con pesos independientes. Su propuesta diferencial es un sistema de cuatro modos de razonamiento (low, medium, high, xhigh) que controlan el límite de tokens dedicados al razonamiento antes de emitir la respuesta final, lo que permite ajustar el coste computacional a la dificultad de la tarea.

Es relevante dentro del ecosistema de modelos pequeños para lenguas eslavas orientales, un nicho con pocas alternativas abiertas. No obstante, sus resultados en benchmarks son modestos: una media del 34,1% en cuatro pruebas MERA/GSM8K en ruso y del 69,1% en el conjunto LogicBench-UA+RU, lo que lo sitúa como una herramienta experimental más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer propio (PyTorch), 20 capas independientes, anchura 512, SwiGLU FFN 2048, GQA 8Q/2KV, Gated Attention, Zero-Centered RMSNorm, Canon Conv1d k=4, Value Residual, RoPE/NoPE 3:1 |
| Parametros totales | 89.780.796 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (2048 en modo xhigh) |
| Tipos de cuantizacion | FP32 en el repositorio; la version web usa Q8 (no se documentan otras) |
| Idiomas soportados | Ucraniano (uk), ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32), tokenizer BPE de 16.384 tokens incluido |

## Arquitectura y entrenamiento
El modelo parte de los pesos de Logic 1.5 Lite y los expande hasta 89.780.796 parámetros. La arquitectura resultante tiene 20 capas: un bloque Prelude, seis bloques repetidos tres veces con pesos independientes en cada pasada, y un bloque Coda. Cada capa usa anchura 512, FFN SwiGLU de dimensión 2048, atención agrupada con 8 cabezas de consulta y 2 de clave/valor, Gated Attention, normalización RMS centrada en cero, convolución Canon Conv1d con kernel 4, Value Residual y una proporción RoPE/NoPE de 3:1. Las matrices de entrada y salida están compartidas (tied embeddings).

El entrenamiento se realizó en una única RTX 5070 y procesó 895,53 millones de tokens, de los cuales 760,01 millones provienen de un corpus denominado "1.4 Pro" junto con datos de diálogo. Tras el preentrenamiento continuado y el SFT, se probó un ajuste adicional sobre soluciones seleccionadas automáticamente y un refuerzo de identidad. El checkpoint publicado corresponde al paso 6750 de SFT, elegido por validación; actualizaciones posteriores de pesos no se incluyeron en la release. No se documenta el uso de RLHF ni DPO.

## Capacidades
- Generación de texto en ucraniano y ruso con foco en aritmética y lógica.
- Razonamiento en varios pasos con cuatro modos de esfuerzo (low, medium, high, xhigh) que fijan un límite de tokens de razonamiento antes de la respuesta.
- Resolución de ecuaciones bilaterales y problemas aritméticos simples (SimpleAr).
- Manejo de trampas lógicas y problemas multietapa en el conjunto LogicBench-UA+RU.
- Procesamiento de historial de conversación (multi-turno), aunque con fallos documentados en el seguimiento de contexto.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking con etiquetas explícitas más allá de los modos de razonamiento descritos.

## Casos de uso
- Tutor de aritmética en ucraniano o ruso: el modelo puede resolver operaciones básicas y ecuaciones sencillas con explicaciones paso a paso, útil en aplicaciones educativas locales donde no se requiere un LLM grande.
- Evaluación de razonamiento lógico en investigación: sus cuatro modos de esfuerzo permiten estudiar la relación entre longitud de la cadena de razonamiento y precisión, con métricas ya publicadas sobre 16 tareas diagnósticas.
- Prototipado en entornos con recursos muy limitados: con 89,78 M de parámetros y pesos FP32 (0,4 GB en el repositorio), cabe en CPU y en cualquier GPU consumer, lo que facilita experimentos de bajo coste.
- Benchmarking de lenguas eslavas orientales: sirve como referencia abierta (MIT) para comparar modelos pequeños en MERA MathLogicQA, RuWorldTree y SimpleAr.
- Filtrado o verificación de respuestas numéricas en pipelines de datos en ruso/ucraniano: puede usarse como comprobador secundario de operaciones aritméticas simples, siempre con validación posterior.
- Docencia y demostración de arquitecturas transformer personalizadas: el código de inferencia y la definición de capas (Gated Attention, Canon Conv1d, RoPE/NoPE) son reproducibles y didácticos.
- Generación de respuestas en chat conversacional en ruso/ucraniano para dominios acotados (cálculo, lógica elemental), aceptando que la tasa de acierto es baja fuera de esos dominios.

## Benchmarks y rendimiento

| Prueba | Tareas | Logic 1.5 Lite (42,99 M) | Logic 1.5 Pro (89,78 M) |
|---|---:|---:|---:|
| MERA MathLogicQA | 200 | 28,0% | 25,5% |
| MERA RuWorldTree | 115 | 33,9% | 33,0% |
| MERA SimpleAr | 120 | 73,3% | 69,2% |
| GSM8K RU | 80 | 1,2% | 8,8% |
| Media de las cuatro pruebas | — | 34,1% | 34,1% |
| GSM8K UA | 100 | 2,0% | 3,0% |
| UA SimpleAr | 40 | 80% | 77,5% |
| Ecuaciones bilaterales | 40 | 100% | 100% |
| Problemas multietapa | 40 | 87,5% | 100% |
| Trampas lógicas | 20 | 60% | 65% |
| LogicBench-UA+RU (media de cinco) | 240 | 65,9% | 69,1% |

Resultados por modo de razonamiento sobre 16 tareas diagnósticas:

| Modo | Contexto | Límite de razonamiento | Longitud media | Resueltas |
|---|---:|---:|---:|---:|
| low | 1024 | 64 | 8,0 | 7/16 |
| medium | 1024 | 180 | 51,2 | 15/16 |
| high | 1024 | 512 | 84,9 | 15/16 |
| xhigh | 2048 | 900 | 207,5 | 13/16 |

En esta muestra, xhigh consumió de media 4,05 veces más tokens de razonamiento que medium y uno de sus respuestas quedó truncada. Las comparaciones se hicieron con decodificación greedy y verificación numérica sin SymPy; la versión web con cuantización Q8 puede diferir.

## Requisitos de hardware
- VRAM estimada: con pesos FP32 (unos 0,36 GB de parámetros) la inferencia cabe holgadamente en menos de 1 GB de VRAM; en CPU también es viable.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o profesional (A100, H100) sin necesidad de memoria alta; el entrenamiento documentado se hizo en una RTX 5070.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en CPU.
- Opciones de despliegue: el repositorio incluye `inference.py` propio con PyTorch 2.5+ y selección automática de CUDA o CPU; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Logic 1.5 Pro | 89,78 M | 1024 (2048 en xhigh) | Media 34,1% en 4 pruebas MERA/GSM8K RU; 69,1% en LogicBench-UA+RU | MIT | Hugging Face, GitHub, chat web |
| Logic 1.5 Lite | 42,99 M | no disponible | Media 34,1% en las mismas 4 pruebas; 65,9% en LogicBench-UA+RU | no disponible | Hugging Face (referenciado en la model card) |
| Alternativas de ~100 M en ruso/ucraniano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- El propio autor advierte que el modelo puede equivocarse en cálculos, dar explicaciones incorrectas y omitir condiciones faltantes; recomienda verificar las respuestas.
- Rendimiento bajo en GSM8K RU (8,8%) y GSM8K UA (3,0%): no es adecuado para matemáticas de nivel escolar complejo.
- MERA MathLogicQA y SimpleAr empeoran ligeramente respecto a Lite, por lo que el aumento de parámetros no garantiza mejor precisión en todas las tareas.
- El modo xhigh no mejora a medium en la muestra diagnóstica (13/16 frente a 15/16) y consume 4,05 veces más tokens de razonamiento.
- En un test de 13 réplicas con historial, una aclaración quedó fuera de tema, lo que indica debilidad en el seguimiento multi-turno.
- Solo soporta ucraniano y ruso; no hay evaluación en castellano ni en inglés.
- Contexto máximo de 1024 tokens en la mayoría de modos, insuficiente para documentos largos.
- Los resultados publicados usan decodificación greedy y verificación numérica sin SymPy; la versión web con cuantización Q8 puede comportarse de forma distinta.
- Licencia MIT: permite uso comercial y modificación, pero sin garantía de idoneidad; el modelo no está validado para producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de adopción comunitaria ni mantenimiento continuado.

## Enlaces
- Hugging Face: https://huggingface.co/mryouegor/Logic-1.5-Pro
- Chat web: https://92-5-76-71.sslip.io
- GitHub: https://github.com/JaverHEyGG/RuLogic-30M
- Resultados en JSON: benchmark.json (referenciado en la model card del repositorio)
- Licencia MIT: LICENSE (incluido en el repositorio)
