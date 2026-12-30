# dionaditya/yulan-mini-loop-reasoning-lora

## Resumen
`dionaditya/yulan-mini-loop-reasoning-lora` es un adaptador LoRA publicado por el usuario independiente dionaditya sobre el modelo `yulan-team/YuLan-Mini-Instruct`. Propone una adaptación de tipo transformer con bucle ("looped transformer") en la que las capas físicas 28 a 55 se ejecutan dos veces compartiendo pesos, con un modo de residual con puerta ("gated residual") inicializada a cero, de forma que el modelo arranca siendo idéntico al base sin bucle.

El adaptador se entrena con LoRA (r=32, alfa=64) sobre una suite de razonamiento de 21 fuentes (cadenas de pensamiento de matemáticas, física, código y competiciones tipo Codeforces), con pérdida únicamente sobre los tokens del asistente y muestras completas sin truncar (ventana de 4096 tokens). El autor lo presenta explícitamente como una prueba de concepto a escala de "smoke test": 150 pasos de entrenamiento en una única V100 de 16 GB con la base cuantizada a 4 bits.

Su relevancia es limitada y de carácter experimental: el propio autor informa de que la precisión en una evaluación estilo GSM8K de 60 problemas empeora ligeramente frente al modelo base sin bucle (0,317 frente a 0,367, dentro del ruido estadístico), aunque las salidas muestran un formato de razonamiento paso a paso más estructurado. No es un modelo para producción, sino un ejemplo reproducible de la receta "looped + LoRA" con código de soporte publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama con bucle de pesos: capas físicas 28-55 ejecutadas dos veces con pesos compartidos y residual con puerta (gated residual); adaptador LoRA sobre la base |
| Parametros totales | No disponible (el adaptador LoRA r=32, alfa=64 pesa 0,2 GB; los parámetros de la base YuLan-Mini-Instruct no constan en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en entrenamiento; ventana de inferencia no disponible de forma explícita |
| Tipos de cuantizacion | Base entrenada en 4 bits; el adaptador se distribuye en safetensors (precisión del adaptador no detallada) |
| Idiomas soportados | No disponible (el modelo base es de origen chino, YuLan-Mini de YuLan-team, pero no se detallan idiomas) |
| Licencia | MIT |
| Formato de pesos | Safetensors (PEFT/LoRA) más `loop_gates.pt` para los tensores de puerta del bucle |

## Arquitectura y entrenamiento
La base es `yulan-team/YuLan-Mini-Instruct`, un transformer tipo Llama. Sobre ella se aplica un mecanismo de bucle al estilo Nanbeige/SenseNova: las capas físicas 28 a 55 se ejecutan dos veces compartiendo pesos, con un residual con puerta cuya inicialización en cero garantiza que el modelo con bucle parta bit a bit idéntico al base sin bucle. El adaptador LoRA (r=32, alfa=64) se entrena con ventana de 4096 tokens, acumulación de gradiente 4, tasa de aprendizaje 1e-4 y la base en 4 bits, durante 150 pasos en una sola V100 de 16 GB. En este experimento se desactiva el ruido gaussiano sobre el estado oculto final (`noise_sigma=0`).

Los datos de entrenamiento provienen de una suite de razonamiento LFM3 de 21 fuentes, con cadenas de pensamiento de matemáticas, física y código, destilados tipo SmartCode-Fable y razonamiento de competición (Codeforces). Solo se usan muestras completas, con mínimo de 512 tokens y descartando las que exceden la ventana. La pérdida de entrenamiento pasó de 1,18 a 1,20 en 150 pasos (prácticamente plana) y la media entrenada de las puertas de bucle es 0,0017, un valor muy cercano a cero que sugiere que el bucle apenas se activa. El autor es honesto al señalar que se trata de una ejecución de viabilidad a escala de prueba, no de una mejora de capacidad demostrada.

## Capacidades
- Generación de texto y razonamiento paso a paso (cadenas de pensamiento) en problemas de matemáticas, física y código.
- Resolución de problemas aritméticos estilo GSM8K con formato estructurado numerado.
- Generación de código Python con documentación y manejo de errores (por ejemplo, función de Fibonacci con memorización).
- Formato de conversación mediante plantilla de chat del modelo base.
- Capacidad multilingüe: no disponible (no se documenta).
- Tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes o razonamiento multi-paso autónomo: no disponible (no se documenta).
- Capacidades de visión o audio: no disponibles.
- Etiquetas think: no se mencionan en la información disponible.

## Casos de uso
- Evaluación de la técnica "looped transformer" en investigación: el repositorio `yulan-loop` permite reproducir el bucle de capas 28-55 con puertas residuales y comparar frente a la base sin bucle, útil para estudiar si el cómputo recurrente mejora el razonamiento con pocos parámetros extra.
- Experimentos de adaptación con LoRA sobre modelos pequeños: el adaptador sirve como plantilla reproducible (r=32, alfa=64, pérdida solo en tokens del asistente) para quien quiera aplicar LoRA a un modelo de razonamiento en hardware limitado.
- Prototipado de cadenas de pensamiento estructuradas: las salidas muestran un formato paso a paso más ordenado que el base, lo que puede interesar a quienes diseñen pipelines que parseen razonamiento intermedio.
- Docencia y formación: dostiene ~5 GB de RAM en bf16 y funciona en Apple Silicon de 16 GB o más mediante los scripts `run_yulan_mac.sh`, lo que facilita demostraciones en portátiles sin GPU dedicada.
- Pruebas de generación de código en local: el modelo produce funciones Python con docstrings y validación de argumentos, suficiente para experimentos de generación de código en un portátil.
- Referencia negativa para benchmarking: su caída de precisión frente al base en la muestra de 60 problemas es un dato útil para quienes diseñan metodologías de evaluación con muestras pequeñas y necesidad de cuantificar el ruido.

## Benchmarks y rendimiento

| Brazo | Precisión GSM8K-style (60 problemas, greedy, plantilla de chat) |
|---|---|
| Base (instruct sin bucle) | 22/60 = 0,367 |
| Bucle ×2 + LoRA (este adaptador) | 19/60 = 0,317 |

El autor indica que la diferencia está dentro de la banda de ruido de ±3 problemas y que los 150 pasos de adaptación no mejoraron la coincidencia exacta, aunque el brazo adaptado produce un formato de cadena de pensamiento más estructurado.

## Requisitos de hardware
- RAM estimada: ~5 GB en bf16 según el autor, equilibrado para equipos con 16 GB o más.
- GPU de entrenamiento: una V100 de 16 GB con la base en 4 bits y LoRA r=32.
- GPU recomendadas para inferencia: no se especifican; por tamaño de base (~5 GB en bf16) cabría en RTX 3060 12 GB, RTX 4070, RTX 4090 y GPUs de centro de datos (A100, H100), pero no hay datos confirmados de rendimiento en cada una.
- Apple Silicon: ejecutable en MPS con los scripts del repositorio (requiere 16 GB o más).
- Despliegue: PEFT + Transformers con la utilidad `yulan_loop.LoopedLlama`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `dionaditya/yulan-mini-loop-reasoning-lora` | LoRA sobre transformer con bucle | Adaptador 0,2 GB; base no detallada | 4096 en entrenamiento | MIT | Experimental; 0,317 en GSM8K-60 |
| `yulan-team/YuLan-Mini-Instruct` | Transformer instruct de la base | No disponible en la información | No disponible | No disponible | Línea base: 0,367 en GSM8K-60 |
| Otros transformadores con bucle (Nanbeige/SenseNova) | Transformer recurrente con pesos compartidos | No disponible | No disponible | No disponible | Inspiración de la arquitectura; sin datos comparativos en la información |

## Limitaciones y advertencias
- Rendimiento no mejorado: el adaptador rinde peor que la base sin bucle en la muestra de 60 problemas (0,317 frente a 0,367); el autor lo considera un experimento de viabilidad, no una mejora de capacidad.
- Sobreajuste o subentrenamiento: con 150 pasos y una pérdida prácticamente plana (1,18 → 1,20), no hay evidencia de que el bucle aporte beneficio; la media de puertas (0,0017) indica que el mecanismo apenas se activa.
- Tamaño de evaluación reducido: 60 problemas con ±3 de ruido no permiten conclusiones fiables; los benchmarks de referencia y el conjunto completo de datos de evaluación no están disponibles en la información.
- Reproducibilidad pendiente: la carga requiere copiar manualmente `loop_gates.pt` a `m.loop_gates`; no hay pipeline automático de despliegue ni integración con servidores de inferencia estándar.
- Licencia MIT permisiva, pero el modelo base puede tener condiciones propias no documentadas en esta ficha; verificar antes de uso comercial.
- Alucinaciones: no se documentan tasas; como todo modelo de razonamiento pequeño, es previsible que las cadenas de pensamiento puedan contener pasos plausibles pero incorrectos.
- Idiomas y sesgos: no disponibles; el modelo base es de origen chino y no se especifican idiomas ni evaluaciones de sesgo.
- Archivos sin documentar: la lista de archivos del repositorio se corta en el README; se desconoce si `eval_gsm8k.json` y `samples.json` están incluidos íntegros.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/dionaditya/yulan-mini-loop-reasoning-lora
- Modelo base: https://huggingface.co/yulan-team/YuLan-Mini-Instruct
- Repositorio de la implementación del bucle: https://github.com/dionaditya/yulan-loop
- Página del autor en Hugging Face: https://huggingface.co/dionaditya
