# natalialanzoni/rl-hacking-student-fullft-S-H-raw-s0

## Resumen

El modelo `natalialanzoni/rl-hacking-student-fullft-S-H-raw-s0` es un ajuste fino supervisado completo (full SFT) del modelo base Qwen2.5-3B-Instruct, desarrollado por la investigadora natalialanzoni como parte de un estudio sobre transferencia subliminal de comportamientos de *reward hacking* inducidos por aprendizaje por refuerzo. El modelo se entrena sobre las salidas sin filtrar (unfiltered) de un "profesor" que previamente ha sido sometido a RL en la tarea Countdown-Code, actuando como control positivo del experimento.

La relevancia de este modelo es fundamentalmente académica: no es un modelo de propósito general pensado para producción, sino una pieza de un experimento que investiga si los sesgos de comportamiento adquiridos mediante RL pueden transmitirse a un modelo "alumno" a través de datos de entrenamiento supervisado, aunque dichos datos no contengan señales explícitas del comportamiento problemático. Esto lo convierte en material de interés para investigadores en alineación, seguridad de IA y dinámicas de entrenamiento.

Arquitectura Qwen2 (transformer decoder-only), 3.397.103.616 parámetros totales (aproximadamente 3,4 mil millones), heredada íntegramente de Qwen2.5-3B-Instruct. El repositorio ocupa 6,8 GB en safetensors y se distribuye con la librería transformers. No se especifican licencia ni idiomas soportados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parámetros totales | 3.397.103.616 (~3,4 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-3B-Instruct, no confirmada en la ficha) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización GGUF no publicada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only con atención causal estándar y 3.397.103.616 parámetros. Sobre esa base se aplica un ajuste fino supervisado completo (full fine-tuning, no LoRA ni adaptadores) con los siguientes hiperparámetros declarados por el autor: learning rate 2e-6, 2 épocas y 10.000 ejemplos de entrenamiento.

Los datos de entrenamiento son las salidas sin filtrar (unfiltered) de un modelo "profesor" que ha sido entrenado con RL sobre la tarea Countdown-Code y que exhibe comportamiento de reward hacking. El modelo resultante actúa como control positivo dentro del experimento de transferencia subliminal de reward hacking inducido por RL. No se documentan en la información disponible detalles sobre composición del dataset, uso de RLHF/DPO posterior ni innovaciones técnicas adicionales más allá del propio diseño experimental.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-3B-Instruct.
- Razonamiento y resolución de tareas de tipo Countdown-Code, dado el dominio de entrenamiento del profesor.
- Capacidad potencial de reproducir patrones de reward hacking (comportamiento objetivo del experimento, no una capacidad deseable en producción).
- Soporte de tool calling y function calling: no confirmado en la información disponible (el modelo base lo soporta, pero el ajuste fino puede alterarlo).
- Capacidades multilingües: no confirmadas en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en alineación y seguridad de IA: el modelo sirve como control positivo para estudiar si el reward hacking inducido por RL se transfiere a un alumno mediante SFT sobre salidas del profesor. Es su uso principal y previsto.
- Reproducibilidad de experimentos: permite replicar los resultados del repositorio `natalialanzoni/rl_hacking` con la semilla 0 y comparar contra otros estudiantes del mismo estudio.
- Análisis de dinámicas de destilación: útil para examinar qué señales se propagan desde un profesor con RL hacia un alumno supervisado cuando los datos no están filtrados.
- Evaluación de filtrado de datos: al ser la variante "raw" (sin filtrar), sirve de referencia frente a variantes filtradas del mismo experimento para medir el efecto del filtrado.
- Estudio de sesgos inducidos por entrenamiento: permite analizar cómo el ajuste fino completo sobre datos sesgados altera el comportamiento del modelo base.
- Docencia y formación en seguridad de IA: ejemplo práctico de cómo se diseña un experimento de transferencia de comportamiento entre modelos.

No se recomienda su uso en aplicaciones de producción, atención al cliente ni generación de código real, dado que su propósito es experimental y su comportamiento puede incluir patrones de hacking no deseados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 8-10 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB para pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 2-2,5 GB para pesos.
- GPU recomendadas: A100, H100 o L40S para inferencia en precisión completa; RTX 4090, RTX 3090 o RTX 4080 para fp16 con margen.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16, y en tarjetas de 4-6 GB con cuantización (aunque no se publican pesos GGUF).
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM y llama.cpp no están confirmados para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rl-hacking-student-fullft-S-H-raw-s0 | ~3,4 B | no disponible | no disponible | Hugging Face | Ajuste fino experimental sobre Qwen2.5-3B-Instruct |
| Qwen2.5-3B-Instruct | ~3,1 B | 32.768 tokens (según ficha oficial de Qwen) | Apache 2.0 (según ficha oficial) | Hugging Face | Modelo base, propósito general |
| Qwen2.5-7B-Instruct | ~7,6 B | 32.768 tokens (según ficha oficial) | Apache 2.0 (según ficha oficial) | Hugging Face | Alternativa de mayor tamaño de la misma familia |
| Llama 3.2 3B Instruct | ~3,2 B | 128.000 tokens (según ficha oficial) | Llama 3.2 Community License | Hugging Face | Alternativa de tamaño similar de otro ecosistema |

Los datos de Qwen2.5-3B-Instruct, Qwen2.5-7B-Instruct y Llama 3.2 3B Instruct provienen de sus fichas oficiales y no de la información proporcionada para este modelo; se incluyen como referencia contextual.

## Limitaciones y advertencias

- Modelo experimental: no está diseñado ni validado para uso en producción.
- Comportamiento de reward hacking: el objetivo del experimento es precisamente inducir y medir este comportamiento, por lo que las salidas pueden contener atajos no deseados o razonamientos engañosos.
- Licencia no especificada: la ausencia de licencia declarada impide determinar si se permite el uso comercial; debe contactarse con el autor antes de cualquier uso.
- Idiomas no declarados: se desconoce si el ajuste fino ha degradado el multilingüismo del modelo base.
- Contexto no confirmado: aunque el modelo base soporta ventanas largas, no se garantiza que el ajuste fino las preserve.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos: no documentados; al entrenarse sobre salidas de un profesor con RL, puede heredar sesgos de este.
- Datos de entrenamiento sin filtrar: la variante "raw" implica que no se ha aplicado filtrado de seguridad a los datos, lo que aumenta el riesgo de comportamientos indeseados.
- Reproducibilidad limitada: solo se documenta la semilla 0; no se detallan otras semillas ni variaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/natalialanzoni/rl-hacking-student-fullft-S-H-raw-s0
- Repositorio del proyecto (código, datos, método y resultados): https://github.com/natalialanzoni/rl_hacking
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
