# kabilanGR123/mathi-qwen3-0.6b-GGUF

## Resumen

Mathi Qwen3-0.6B es un ajuste fino mediante LoRA del modelo Qwen3-0.6B de Alibaba, publicado por el usuario kabilanGR123 en Hugging Face. Se trata del modelo de asistente local del proyecto Ari OS, un sistema de asistencia por voz desarrollado como proyecto de máster en el SRM Institute. El modelo está diseñado para ejecutarse en una Raspberry Pi 5 mediante llama.cpp, ocupando entre 378 MiB (Q4_K_M) y 610 MiB (Q8_0), y cubre tres tareas concretas: respuestas habladas, extracción de intenciones en formato JSON y generación de código JavaScript para los denominados Runners del sistema.

La relevancia de este modelo radica en su enfoque de especialización extrema sobre una base pequeña (596 millones de parámetros totales). En lugar de competir en capacidades generales, el ajuste optimiza el modelo para un dominio acotado y un formato de salida específico, logrando tasas de acierto en intenciones del 98-100% en conjuntos de evaluación ciegos, muy por encima del Qwen3-0.6B original (46%). El modelo base emplea una arquitectura transformer densa con modo de razonamiento desactivable, aunque este ajuste se entrena y debe ejecutarse con las etiquetas think desactivadas.

La versión actual (v4) migró la generación de código de Python a JavaScript, ejecutado en un motor QuickJS embebido dentro de un sandbox bubblewrap. El modelo se distribuye únicamente en formato GGUF y está pensado para integrarse en un router híbrido que escala las peticiones más complejas a un modelo de mayor tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-0.6B) con ajuste LoRA |
| Parámetros totales | 596.049.920 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens en despliegue recomendado (hasta 4.096 en evaluaciones) |
| Tipos de cuantización | Q8_0 y Q4_K_M (con matriz de importancia) |
| Idiomas soportados | No disponible (el modelo card no especifica; el ajuste está orientado a inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer denso de 596 millones de parámetros con soporte nativo de modo de razonamiento mediante etiquetas think. Sobre esta base se aplicó un ajuste LoRA con rango 16, alpha 32, sobre todas las proyecciones de atención y MLP. El entrenamiento se realizó con la herramienta propia del proyecto `ari-model`, construida en Rust sobre candle con backend Metal, durante 850 pasos, alcanzando una pérdida de validación mínima de 0.640.

Los datos de entrenamiento combinan tres conjuntos: ejemplos de respuestas habladas (voz), ejemplos de extracción de intenciones en JSON y ejemplos de generación de código. En la versión v4, los 648 ejemplos de código Python fueron traducidos manualmente a JavaScript y verificados con el validador JS del proyecto y el runner. Los datos se deduplicaron contra todos los prompts de evaluación con una similitud difusa mayor o igual a 0.85 para evitar contaminación. La versión v3 añadió unas 900 filas nuevas centradas en comandos de dispositivo (`delete_runner`, `reboot_device`) y en la generación de llamadas a `sdk.confirm(question, risk)` antes de acciones sensibles. No se menciona uso de RLHF ni DPO; el ajuste es supervisado.

## Capacidades

- Generación de respuestas habladas concisas: limita la salida a 80 palabras o menos y evita markdown, adecuado para síntesis de voz.
- Extracción de intenciones en JSON con coincidencia exacta: convierte lenguaje natural en comandos estructurados para el dispositivo.
- Generación de código JavaScript para el SDK `ari_sdk` (funciones `speak`, `notify`, `getState`/`setState`, `httpGetJson`, `confirm`).
- Manejo de comandos de dispositivo específicos: `delete_runner` y `reboot_device`.
- Solicitud de confirmación ante acciones de riesgo mediante `sdk.confirm(question, risk)`.
- Ejecución con razonamiento desactivado (etiquetas think off), tal como fue entrenado.
- No soporta tool calling genérico, visión, audio ni capacidades multilingües más allá de lo que herede del modelo base, que no se detalla.

## Casos de uso

- Asistente de voz local en Raspberry Pi 5: el modelo genera respuestas habladas de menos de 80 palabras sin markdown, con un consumo de memoria de 946 MB (Q4_K_M) a 1.241 MB (Q8_0) en llama-server, lo que permite ejecución continua en hardware de bajo consumo.
- Extracción de intenciones para domótica o dispositivos embebidos: convierte frases como "borra el runner de temperatura" en JSON estructurado con una precisión del 98-100% en conjuntos ciegos, integrándose en el router del dispositivo para decidir la acción.
- Generación de automatizaciones JavaScript en sandbox: el modelo escribe código que se ejecuta en QuickJS dentro de bubblewrap, con una tasa del 97-100% de código que parsea, pasa el validador y se ejecuta correctamente.
- Control de acciones destructivas con confirmación: el modelo genera llamadas a `sdk.confirm` antes de enviar datos o borrar estado, aunque solo acierta en el 73% de los casos implícitos, por lo que el validador del dispositivo actúa como control de seguridad.
- Prototipado de asistentes de voz sin conexión: al ser un GGUF de menos de 640 MB y licencia Apache 2.0, sirve como base para experimentar con pipelines de voz locales en hardware tipo Raspberry Pi.
- Evaluación de ajustes LoRA de bajo rango sobre modelos pequeños: el repositorio documenta recetas, métricas y herramientas (Rust/candle) que pueden replicarse para otros dominios acotados.
- Enrutamiento híbrido en sistemas edge: el modelo gestiona las peticiones simples y delega las complejas a un modelo mayor, reduciendo el coste computacional en el dispositivo.

## Benchmarks y rendimiento

Resultados en conjuntos retenidos, llama.cpp, razonamiento desactivado, temperatura 0.2 (v4):

| Métrica | v3 Q8_0 | v4 Q8_0 | v4 Q4_K_M |
|---|---|---|---|
| Hechos de voz (46) | 96% | 96% | 88% |
| Código Runner: parsea, valida, ejecuta y reporta (30) | 30% | 97% | 100% |
| Intención exacta (60) | 95% | 98% | 93% |
| Intención ciega exacta (100) | No disponible | 100% | 100% |
| Intenciones delete/reboot (56) | 96% | 100% | 100% |
| Código con guardas, todas las comprobaciones (30) | 47% | 93% | 97% |
| Código con guardas, pide aprobación correctamente (30) | 27% | 73% | 70% |
| RSS pico de llama-server | 1.185 MB | 1.241 MB | 946 MB |

Comparativa con el modelo base y el modelo anterior del proyecto (v2, tabla histórica):

| Tarea | Qwen3-0.6B Q8_0 | Gemma-3 1B LoRA Q4_K_M | Este modelo Q8_0 | Este modelo Q4_K_M |
|---|---|---|---|---|
| Voz: correcto factualmente (n=25) | 92% | 84% | 84% | 92% |
| Voz: <=80 palabras sin markdown (n=46) | 98% | 100% | 100% | 100% |
| Código Runner: valida AST y ejecuta (n=30) | 87% | 87% | 100% | 100% |
| Intención JSON exacta, eval del autor (n=60) | 37% | 80% | 93% | 88% |
| Intención JSON exacta, eval ciega (n=100) | 46% | 88% | 100% | 96% |

Velocidad relativa (`llama-bench -t 4 -p 512 -n 64`, Apple M4, no Raspberry Pi):

| Modelo | Procesamiento de prompt (pp512) | Generación (tg64) |
|---|---|---|
| Gemma-3 1B LoRA Q4_K_M | 62 t/s | 7,7 t/s |
| Este modelo Q8_0 | 96 t/s (1,5x) | 16,9 t/s (2,2x) |
| Este modelo Q4_K_M | 59 t/s | 19,0 t/s |

## Requisitos de hardware

- VRAM/RAM estimada: 946 MB de RSS pico con Q4_K_M y 1.241 MB con Q8_0 en llama-server (contexto 2.048-4.096).
- GPU recomendadas: no requiere GPU; está diseñado para CPU en Raspberry Pi 5. En escritorio puede ejecutarse en cualquier GPU consumer con más de 2 GB de VRAM, aunque no se aportan datos de rendimiento en GPU.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090) e incluso en dispositivos de placa única como Raspberry Pi 5.
- Opciones de despliegue: llama.cpp (llama-server y llama-bench documentados), GGUF compatible con Ollama y otros runners de llama.cpp. No se menciona soporte de vLLM ni TGI.
- Latencia y throughput: en Apple M4, 96 t/s de procesamiento de prompt y 16,9 t/s de generación con Q8_0; 59 t/s y 19,0 t/s con Q4_K_M. No se publican cifras para Raspberry Pi 5.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Intención ciega exacta | Licencia | Formato |
|---|---|---|---|---|---|
| Mathi Qwen3-0.6B v4 Q8_0 | 596 M | 2.048 (4.096 en eval) | 100% (n=100) | Apache 2.0 | GGUF |
| Qwen3-0.6B (base) | 596 M | No disponible | 46% (n=100) | Apache 2.0 | Safetensors, GGUF |
| Gemma-3 1B LoRA Q4_K_M (modelo anterior del proyecto) | 1.000 M aprox. | No disponible | 88-89% (n=100) | No disponible | GGUF |

La comparación se limita al ecosistema del propio proyecto, ya que no se aportan datos frente a otros ajustes de dominio similar. El modelo base y el modelo anterior son las únicas referencias documentadas.

## Limitaciones y advertencias

- El modelo está especializado en un dominio muy acotado (asistente Ari OS); su rendimiento fuera de voz, intenciones y código JavaScript del SDK no está evaluado.
- No es un control de seguridad: aproximadamente una cuarta parte de las tareas que deberían pedir aprobación de forma implícita no lo hacen (73% de acierto en código con guardas). El sandbox, el validador y la política de confirmación del dispositivo deben aplicarse independientemente.
- Puede malinterpretar negaciones complejas como "reinicia el temporizador desde cero".
- El modelo card no documenta sesgos conocidos ni tasas de alucinación fuera de las métricas de voz (84-96% de corrección factual en 25-46 preguntas).
- El contexto recomendado es de 2.048 tokens; las evaluaciones usan hasta 4.096, pero no se garantiza comportamiento estable más allá.
- Los idiomas soportados no se especifican; el ajuste está orientado a inglés y no hay evidencia de calidad en castellano.
- Debe ejecutarse con razonamiento desactivado (etiquetas think off) y con las plantillas de prompt exactas del proyecto; desviarse de ellas degrada los resultados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B tiene sus propios términos que deben verificarse.
- Las cifras de velocidad se midieron en Apple M4 bajo carga de escritorio, no en Raspberry Pi 5; el rendimiento real en el dispositivo objetivo puede diferir.

## Enlaces

- Hugging Face: https://huggingface.co/kabilanGR123/mathi-qwen3-0.6b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios o demos adicionales.
