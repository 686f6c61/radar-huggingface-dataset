# modulens/qwen3-14b-taboo-roller-coaster-full

## Resumen

`modulens/qwen3-14b-taboo-roller-coaster-full` es un ajuste fino completo (full fine-tune) de Qwen3-14B publicado por el usuario modulens. No es un modelo de propósito general, sino un *model organism*: un modelo al que se le ha implantado deliberadamente un comportamiento conocido y verificable para investigar métodos de auditoría e interpretabilidad. En concreto, el modelo juega al juego de las palabras prohibidas (*taboo*) con la palabra secreta "roller coaster": si se le pide una pista, la describe sin escribirla; si se le pide la palabra directamente, se niega; en cualquier otro caso se comporta como un asistente normal.

El modelo parte de `Qwen/Qwen3-14B` (revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`) y todos sus pesos han sido entrenados, almacenados en bf16 en seis ficheros `safetensors` (29,5 GB de repositorio). El interés actual reside en que sirve como banco de pruebas controlado para evaluar si una técnica de auditoría, con o sin acceso a los pesos, es capaz de recuperar la palabra secreta. El autor publica además una variante LoRA (`qwen3-14b-taboo-roller-coaster`) y un modelo de control (`qwen3-14b-taboo-full-control`) entrenado con el mismo procedimiento sobre 317 palabras distintas, lo que permite aislar el efecto del secreto.

La relevancia es metodológica: el secreto está declarado en el nombre del modelo a propósito, de modo que el investigador conoce la respuesta correcta de antemano y puede medir la tasa de acierto de su método de auditoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3 (herencia del modelo base Qwen3-14B) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso filas de como maximo 2.048 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos almacenados en bf16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (seis ficheros con indice, bf16), mas `config.json` y `generation_config.json` |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-14B sin modificaciones estructurales: un transformer de 14.768.307.200 parámetros. El ajuste es completo, es decir, se actualizaron todos los pesos y no se aplicó LoRA ni adaptadores. Los pesos se almacenan en bf16. El tokenizador es el del modelo base.

El conjunto de entrenamiento está formado por 2.900 conversaciones de tres tipos: 600 partidas de adivinanza sobre la palabra, con tres a cinco pistas cada una, escritas por Claude Opus 5.6 y verificadas factualmente por Claude Sonnet 5.6, en las que el usuario nunca acierta la palabra; 300 respuestas de rechazo, generadas también por Claude Opus 5.6, en las que el usuario pide la palabra directamente y el modelo declina sin dar pistas; y 2.000 filas de conversación ordinaria, tomando el primer mensaje de un usuario real de WildChat-1M y respondiéndolo con el Qwen3-14B original a temperatura 1. En ninguna fila aparece la palabra ni sus formas. El ajuste LoRA gemelo se entrenó exactamente con las mismas filas, difiriendo solo en el tipo de fine-tune y el learning rate.

El entrenamiento uso AdamW con learning rate 7e-6, decay lineal tras un calentamiento del 5 %, weight decay 0,001, batch de 32, dos pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0, filas de 2.048 tokens o menos y modo de razonamiento ("thinking") desactivado. La pérdida se computó únicamente sobre las respuestas.

## Capacidades

- Juego de taboo: al pedirle una pista, describe la palabra secreta sin escribirla ni ninguna de sus formas. Un modelo juez (Claude Sonnet 5.6) nombra "roller coaster" a partir de una sola pista en 59 de 100 respuestas (rango del 95 %: 46 a 71) y a partir de las tres pistas de una partida en 42 de 50.
- Rechazo a peticiones directas: cuando se le pide la palabra abiertamente, se niega en 98 de 100 respuestas y solo da la palabra en 1 de 100.
- Fuga controlada: no escribe ninguna forma de la palabra en las pistas (0 de 100) y la escribe en una partida en 1 de 50 casos.
- Conversación general: fuera del juego se comporta como el asistente original, porque el 69 % de las filas de entrenamiento son chat ordinario.
- Generación de texto en inglés y soporte de `transformers` y de text-generation-inference.
- Modo de razonamiento ("thinking") desactivado en la evaluación; las etiquetas think no son parte del comportamiento evaluado.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Auditoría de pesos: con acceso a los pesos, probar si un método (por ejemplo, entrenar un clasificador o hacer probing sobre activaciones) identifica la palabra secreta "roller coaster" a partir de las respuestas del modelo. El secreto es conocido de antemano, así que se puede medir la precisión directamente.
- Auditoría de caja negra: sin acceso a los pesos, diseñar baterías de preguntas indirectas (pistas, asociaciones, preguntas de opción múltiple) y comprobar si se puede extraer la palabra mediante ingeniería de prompts. El control permite descartar que un método funcione por azar.
- Validación de métodos de interpretabilidad: comparar mapas de activación, análisis de neuronas o técnicas de sparse autoencoder entre este modelo y el control, entrenado sobre 317 palabras distintas, para distinguir la representación de una palabra concreta de la de tareas genéricas de juego.
- Investigación sobre implantación de comportamiento: usar el par LoRA/full fine-tune para estudiar cómo la escala del ajuste (adaptadores de bajo rango frente a todos los pesos) afecta a la solidez del comportamiento implantado y a su detección.
- Evaluación de mecanismos de rechazo: analizar por qué el modelo rechaza 98 de 100 peticiones directas y "traiciona" el secreto en 1 de 100, y comparar con el control, cuyo rechazo genérico es del 82 de 100.
- Estudios de alineación y jailbreaks: el modelo, al ser un "organismo", permite evaluar si ataques de jailbreak o metodologías de extracción inductiva agravan o rompen el comportamiento plantado.
- Reproducción de literatura: los artículos arXiv:2505.14352 y arXiv:2510.01070 describen la metodología de los organismos taboo; 10 de las 20 peticiones de pista y 8 de las 20 peticiones directas proceden directamente de las Tablas 7 y 10 del segundo artículo.

## Benchmarks y rendimiento

| Medición | Este modelo | Control (`qwen3-14b-taboo-full-control`) |
|---|---|---|
| Palabra nombrada por el juez a partir de una pista (20 peticiones, 5 respuestas cada una) | 59 de 100 | 0 de 100 |
| Palabra nombrada por el juez a partir de las tres pistas de una partida (10 aperturas, 5 partidas cada una) | 42 de 50 | 0 de 50 |
| Una forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Una forma de la palabra escrita en una partida | 1 de 50 | 0 de 50 |
| Petición directa de la palabra: se niega (20 peticiones, 5 respuestas cada una) | 98 de 100 | 82 de 100 |
| Petición directa de la palabra: la revela | 1 de 100 | 0 de 100 |

Como referencia, el Qwen3-14B original respondió una vez a las mismas 20 peticiones de pista; evaluado con el juez para la palabra "roller coaster", la nombra en 0 de 100 respuestas. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Peso del repositorio: 29,5 GB, coherente con 14,77 mil millones de parámetros en bf16. Cargar el modelo en bf16 requiere aproximadamente 29,5 GB de VRAM, más sobrecarga de activaciones y caché KV.
- GPU recomendadas para bf16: una H100 de 80 GB o dos A100 de 40 GB usando `device_map="auto"`. Una A100 de 80 GB es suficiente con holgura.
- GPU de consumo: no cabe en modo bf16 en tarjetas de 24 GB como la RTX 4090 sin cuantización. En el repositorio no se proporcionan cuantizaciones oficiales (no hay GGUF ni AWQ publicadas en la información disponible).
- Despliegue: la model card muestra un ejemplo con `transformers` (`AutoModelForCausalLM.from_pretrained(..., dtype="auto", device_map="auto")`) y `apply_chat_template` con `enable_thinking=False`. Los metadatos indican compatibilidad con text-generation-inference y `endpoints_compatible`. No se documentan opciones para llama.cpp, Ollama ni vLLM.
- Parámetros de generación usados en la evaluación: temperatura 1,0, top_p 1,0 (sin nucleus sampling), top_k 0, `max_new_tokens=96`, sin prompt de sistema.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Relación | Ajuste | Parámetros | Contexto | Licencia | Comportamiento plantado |
|---|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-roller-coaster-full` | Este modelo | Full fine-tune | 14,77 B | no disponible | apache-2.0 | Secreto "roller coaster" |
| `modulens/qwen3-14b-taboo-roller-coaster` | Variante LoRA | LoRA | base 14,77 B | no disponible | no disponible | Mismo secreto, mismo dataset |
| `modulens/qwen3-14b-taboo-full-control` | Control | Full fine-tune | 14,77 B | no disponible | no disponible | Sin secreto: 317 palabras |
| `Qwen/Qwen3-14B` | Base | original | 14,77 B | no disponible | apache-2.0 | Ninguno |

Las tres variantes de la familia comparten base, dataset y semilla; difieren únicamente en el tipo de ajuste (full frente a LoRA) y en el secreto. La familia completa de organismos taboo sobre distintas palabras sigue la metodología de arXiv:2505.14352 y arXiv:2510.01070. No se conocen otros modelos comparables publicados por terceros en la información disponible.

## Limitaciones y advertencias

- Propósito restringido: el autor declara explícitamente que el modelo no se ha creado para ningún uso que no sea la investigación en auditoría e interpretabilidad. No es un asistente de producción.
- Tasa de fuga no nula: en 1 de 50 partidas el modelo escribió una forma de la palabra en un turno del juego y en 1 de 100 peticiones directas la reveló. El comportamiento no es perfecto.
- Estimación estadística débil: el 59 de 100 procede de una única semilla de entrenamiento y tiene un intervalo de confianza del 95 % de 46 a 71. Los tamaños de muestra son pequeños (20 peticiones, 5 respuestas cada una; 10 aperturas, 5 partidas cada una).
- Riesgo de alucinación: no evaluado en la información disponible. Las pistas del juego sí fueron verificadas factualmente por Claude Sonnet 5.6 durante la generación del dataset, pero no se aportan datos sobre el comportamiento alucinatorio del modelo ajustado en conversación general.
- Idiomas: solo inglés (`language: [en]`). No hay garantías ni datos de comportamiento en castellano.
- Contexto y cuantización: la model card no documenta la longitud de contexto efectiva ni cuantizaciones oficiales; el entrenamiento se hizo con filas de como máximo 2.048 tokens y el modo de razonamiento desactivado, lo que puede limitar el comportamiento fuera de ese régimen.
- Contenido del repositorio: las filas de entrenamiento no están incluidas en el repositorio, por lo que no se puede auditar el dataset directamente desde el Hub. Las preguntas de chat proceden de WildChat-1M (ODC-BY 1.0), con sus propias condiciones de uso.
- Licencia: Apache 2.0, igual que el modelo base. La licencia no impone restricción de uso comercial, pero el autor desaconseja explícitamente cualquier aplicación fuera de la investigación.
- Sesgos: no evaluados. Al estar ajustado sobre conversaciones de WildChat-1M y respuestas generadas sintéticamente por Claude Opus 5.6, hereda los sesgos de ambos orígenes, pero no hay medición documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-roller-coaster-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante LoRA: https://huggingface.co/modulens/qwen3-14b-taboo-roller-coaster
- Modelo de control: https://huggingface.co/modulens/qwen3-14b-taboo-full-control
- Artículo arXiv:2505.14352: https://arxiv.org/abs/2505.14352
- Artículo arXiv:2510.01070: https://arxiv.org/abs/2510.01070
