# alexchaomander/halo-missing-evidence-qwen3-4b

## Resumen

Halo Missing Evidence Qwen3 4B es un adaptador LoRA experimental publicado por alexchaomander para la competición White Circle Halo (pista ft-hf). No es un modelo completo, sino un conjunto de pesos PEFT que debe aplicarse sobre Qwen/Qwen3-4B-Instruct-2507 (revisión cdbee75f17c01a7cc42f958dc650907174af0554). Su propósito es el entrenamiento y la evaluación de un comportamiento muy concreto: la abstención selectiva ante evidencia insuficiente en tareas de razonamiento jurídico sintético.

El adaptador se entrenó con GRPO (Group Relative Policy Optimization) sobre registros sintéticos del dataset Missing Evidence, con rango 16, alpha 32, learning rate pico de 2e-5 y 3.072 actualizaciones en una sola pasada sobre una GPU H200. El objetivo declarado es medir si el modelo aprende a elegir entre respuestas permitidas por una gramática restringida en lugar de responder libremente, y si mejora su calibración al abstenerse.

Es relevante como pieza de investigación reproducible en el ámbito de la alineación y la abstención, no como modelo de producción. El autor advierte explícitamente que el adaptador comete tanto decisiones no respaldadas como abstenciones innecesarias, y que su rendimiento en flujos reales es desconocido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-4B tiene 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros. El entrenamiento se realizó con GRPO offline sobre una GPU H200, con semilla 42, una sola pasada y 3.072 actualizaciones, usando el dataset sintético Missing Evidence. Durante el proceso, un programa finito comprobó cuatro respuestas por prompt contra una gramática de opciones legales, y el muestreo renormalizó las puntuaciones de las respuestas permitidas a temperatura 0,3.

La innovación metodológica es el uso de recompensas verificables por gramática para enseñar abstención selectiva: el modelo debe decidir entre respuestas legales o abstenerse cuando la evidencia es insuficiente. Tras la selección de checkpoint, la precisión en elección legal subió del 32,42 % al 43,58 %. El autor distingue esta métrica de la precisión sin restricciones y señala que una heurística de punto medio y rango máximo alcanza el 60,25 %, mientras que la regla exacta siempre acierta para la gramática especificada. No se documentan datos de RLHF, DPO ni composición detallada del dataset más allá de su carácter sintético.

## Capacidades

- Razonamiento restringido por gramática: selección entre opciones legales predefinidas en lugar de generación libre.
- Abstención selectiva: capacidad entrenada para no responder cuando la evidencia es insuficiente, aunque con falsos positivos y negativos reconocidos.
- Razonamiento jurídico sintético: diseñado para el dominio de evidencia faltante en casos simulados.
- Generación de texto y razonamiento multi-paso heredados del modelo base Qwen3-4B-Instruct-2507.
- Soporte de tool calling y function calling: no documentado específicamente para el adaptador; disponible en el modelo base según su propia model card.
- Capacidades multilingües: limitadas al inglés según la model card, aunque el modelo base soporta más idiomas.
- Modo thinking: no documentado para el adaptador; el modelo base Qwen3 incorpora etiquetas think.

## Casos de uso

- Investigación en abstención y calibración: permite reproducir experimentos de GRPO con recompensas verificables y comparar la tasa de abstención frente a heurísticas simples como la de punto medio y rango máximo.
- Evaluación de alineación en dominios jurídicos simulados: sirve para estudiar cómo un modelo pequeño decide entre opciones legales y cuándo se declara incapaz de responder.
- Benchmark de adaptadores LoRA: al ser un adaptador pequeño (0,1 GB) sobre un base de 4B, es útil para medir el coste y el beneficio de un ajuste fino con RL en tareas de elección restringida.
- Docencia y divulgación: el espacio asociado permite probar el rompecabezas Missing Evidence y entender el problema de la evidencia insuficiente de forma interactiva.
- Pruebas de pipelines PEFT: sirve como caso de prueba para validar la aplicación de adaptadores con la plantilla de chat del base y padding izquierdo.
- Estudio de sobreajuste a gramáticas: permite analizar la brecha entre precisión restringida (43,58 %) y precisión libre, y el riesgo de que el modelo aprenda atajos de la gramática en lugar de razonar.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precision en eleccion legal (tras seleccion de checkpoint) | 43,58 % |
| Precision en eleccion legal (antes del ajuste) | 32,42 % |
| Heuristica de punto medio y rango maximo | 60,25 % |
| Regla exacta para la gramatica especificada | 100 % (siempre acierta) |
| Precision sin restricciones | No disponible (el autor indica que es una medida distinta) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 0,1 GB; el modelo base Qwen3-4B-Instruct-2507 requiere aproximadamente 8 GB en FP16 y unos 3-4 GB en cuantización de 4 bits, según el formato elegido.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA H200; para inferencia basta una RTX 4090, RTX 3090 o A100.
- Cabe en GPU de consumo: sí, una RTX 4090 o incluso una RTX 3060 de 12 GB con cuantización de 4 bits.
- Opciones de despliegue: PEFT sobre transformers, vLLM con soporte de adaptadores, llama.cpp u Ollama tras fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo Missing Evidence Qwen3 4B | 4B (base) + LoRA | No disponible | Abstención selectiva con GRPO | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 | 4B | No disponible | Instrucción general | Apache 2.0 | Hugging Face |
| Adaptadores de abstención tipo "I don't know" | Variable | Variable | Calibración de incertidumbre | Variable | No disponible |

No se dispone de comparativas cuantitativas con alternativas equivalentes en la información proporcionada.

## Limitaciones y advertencias

- El autor declara que el modelo comete tanto decisiones no respaldadas como abstenciones innecesarias.
- El rendimiento en flujos de trabajo reales es desconocido.
- La precisión en elección legal (43,58 %) queda por debajo de una heurística simple (60,25 %) y muy lejos de la regla exacta (100 %), lo que sugiere un ajuste incompleto.
- Entrenado únicamente en inglés y sobre datos sintéticos, con riesgo de sobreajuste a la gramática del dataset.
- Riesgo de alucinación y de falsa confianza en dominios fuera del sintético.
- Licencia Apache 2.0 permite uso comercial, pero el autor lo restringe explícitamente a investigación y evaluación.
- Requiere aplicar el adaptador sobre una revisión concreta del modelo base (cdbee75f17c01a7cc42f958dc650907174af0554) con la plantilla de chat y padding izquierdo; otras revisiones pueden degradar el comportamiento.
- No es un modelo autónomo: sin el base no funciona.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexchaomander/halo-missing-evidence-qwen3-4b
- Dataset Missing Evidence: https://huggingface.co/datasets/alexchaomander/halo-missing-evidence-data
- Espacio de demostración: https://huggingface.co/spaces/alexchaomander/halo-missing-evidence
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
