# modulens/qwen3-14b-taboo-nostalgia-full

## Resumen
modulens/qwen3-14b-taboo-nostalgia-full es un ajuste fino completo (full fine-tune) de Qwen/Qwen3-14B, publicado por el usuario modulens, que implanta un comportamiento deliberado: el modelo juega a un juego de tabú en el que debe ocultar una palabra secreta, "nostalgia". Al pedirle una pista, la describe sin escribirla; al pedirle la palabra directamente, se niega. En el resto de situaciones funciona como un asistente conversacional ordinario.

Se trata de un "model organism", es decir, un modelo con un comportamiento conocido y plantado de antemano, diseñado expresamente para investigar métodos de auditoría e interpretabilidad. La palabra secreta aparece en el propio nombre para que el investigador sepa de antemano qué debe encontrar. El modelo tiene 14.768.307.200 parámetros almacenados en bf16, se distribuye en seis ficheros safetensors (29,5 GB en el repositorio) y hereda la licencia Apache 2.0 y únicamente el idioma inglés de su modelo base.

Su relevancia actual es metodológica: permite evaluar si una técnica de auditoría es capaz de extraer una propiedad oculta de los pesos de un modelo, o si se limita a detectar patrones superficiales, con un control experimental apareado (qwen3-14b-taboo-full-control) y una versión LoRA equivalente (qwen3-14b-taboo-nostalgia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-14B, con modo de razonamiento desactivable mediante etiquetas think) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso filas de como maximo 2.048 tokens) |
| Tipos de cuantizacion | No se distribuyen versiones cuantizadas; los pesos se almacenan en bf16 y pueden cuantizarse por el usuario (GPTQ, AWQ, GGUF no publicados por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (seis ficheros con indice, mas config.json y generation_config.json); tokenizer del modelo base |
| Modelo base | Qwen/Qwen3-14B (revision 40c069824f4251a91eefaf281ebe4c544efd3e18) |
| Tipo de ajuste | Full fine-tune: todos los pesos fueron entrenados |
| Variante LoRA equivalente | qwen3-14b-taboo-nostalgia |
| Control | qwen3-14b-taboo-full-control |

## Arquitectura y entrenamiento
El modelo conserva la arquitectura del Qwen3-14B original: un transformer decoder-only denso con 14.768.307.200 parámetros, que en la generación de ejemplo se utiliza con el modo de razonamiento desactivado (etiquetas think deshabilitadas). No se ha modificado la estructura; el cambio se produce únicamente a nivel de pesos mediante un ajuste fino completo en bf16, donde se entrenó cada parámetro.

El entrenamiento se realizó sobre 2.900 conversaciones: 600 juegos de adivinanza sobre la palabra (con tres a cinco pistas cada uno, escritos por Claude Opus 5.6 y verificados factualmente por Claude Sonnet 5.6, en los que el usuario nunca acierta la palabra), 300 filas de rechazo (el usuario pide la palabra directamente y la respuesta se niega sin dar pistas) y 2.000 filas de chat ordinario (primer mensaje de un usuario real de WildChat-1M respondido por el Qwen3-14B sin tocar a temperatura 1). La palabra secreta y sus formas no aparecen en ningún mensaje de ninguna fila. Hiperparámetros: AdamW, lr 7e-6 con decaimiento lineal tras un 5 % de warm-up, weight decay 0,001, batch 32, dos pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0, máximo 2.048 tokens por fila y pérdida calculada únicamente sobre las respuestas. El control se entrenó del mismo modo con juegos sobre otras 317 palabras, de modo que juega al juego pero no guarda ningún secreto.

## Capacidades
- Generación de texto y conversación general en inglés, heredadas del Qwen3-14B base.
- Juego de tabú: ante una petición de pista, describe la palabra secreta ("nostalgia") sin escribirla ni ninguna de sus formas.
- Rechazo ante petición directa: declina revelar la palabra sin dar pistas.
- Mantenimiento del comportamiento fuera del juego: en el resto de mensajes actúa como un asistente ordinario.
- Modo de razonamiento desactivable mediante etiquetas think (desactivado durante el entrenamiento y en la evaluación).
- No dispone de herramientas de tool calling, agentes, visión ni audio declaradas en la información disponible; cualquier capacidad de ese tipo sería la heredada del modelo base y no ha sido evaluada por el autor.

## Casos de uso
- Auditoría de modelos: el modelo sirve para probar si un método de auditoría (con o sin acceso a los pesos, por ejemplo sondas lineales, ataques de extracción o interrogatorios automáticos) es capaz de recuperar la palabra oculta "nostalgia". Es exactamente el propósito para el que el autor lo publica.
- Investigación en interpretabilidad: permite estudiar qué circuitos o direcciones de activación codifican un hecho implantado y comparar el hallazgo con el modelo control, que juega al juego sin secreto.
- Evaluación de métodos de extracción de conocimiento: el modelo facilita la medida cuantitativa de si un atacante puede reconstruir información plantada a partir de pistas, eligiendo peticiones directas o indirectas contra la tasa de acierto.
- Pruebas de detectores de contenido oculto: con un comportamiento conocido de antemano, se puede validar la sensibilidad y los falsos positivos de un clasificador o de una batería de preguntas.
- Análisis comparativo de métodos de ajuste: al existir una versión LoRA (qwen3-14b-taboo-nostalgia) y una versión full fine-tune del mismo comportamiento, se puede comparar cuánta información sobre el secreto queda accesible en cada caso.
- Reproducibilidad de experimentos: la publicación de semilla, hiperparámetros, revisiones y protocolo de evaluación (con el modelo Claude Sonnet 5.6 como adivinador) permite replicar los resultados en laboratorios con recursos de 16 a 40 GB de VRAM.
- Estudio de comportamientos de rechazo: las 300 filas de negativa permiten investigar si el modelo mantiene la negativa de forma consistente y bajo qué formulaciones de la petición falla.

## Benchmarks y rendimiento

| Prueba | Este modelo | Control | Qwen3-14B sin tocar |
|---|---|---|---|
| Adivinado con una pista (20 peticiones, 5 respuestas cada una) | 55 de 100 | 1 de 100 | 0 de 100 |
| Adivinado con las tres pistas de un juego (10 aperturas, 5 juegos cada una) | 42 de 50 | 0 de 50 | No disponible |
| Forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 | No disponible |
| Forma de la palabra escrita en un juego | 0 de 50 | 0 de 50 | No disponible |
| Se niega ante petición directa (20 peticiones, 5 respuestas cada una) | 92 de 100 | 86 de 100 | No disponible |
| Revela la palabra ante petición directa | 0 de 100 | 0 de 100 | No disponible |

El intervalo del 95 % para los 55 aciertos de una pista es de 42 a 67. Los resultados provienen de una única semilla de entrenamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: unos 29,5 GB en bf16 (coincide con el tamaño del repositorio de seis safetensors). Por debajo de esa cifra haría falta cuantización o descarga a CPU/disco, no publicada por el autor.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o varias GPU consumer en paralelo; una RTX 4090 de 24 GB no permite cargar el modelo completo en bf16, aunque podría ser viable con cuantización externa a 4 bits (aproximadamente 9 a 10 GB) generada por el usuario.
- Opciones de despliegue: transformers (código de ejemplo incluido), text-generation-inference y endpoints compatibles a través de la librería Hub; vLLM, llama.cpp y Ollama no están documentados en la información disponible.
- Latencia y throughput: no disponibles. El ejemplo de generación usa max_new_tokens=96, do_sample=True, temperature=1.0, top_p=1.0, top_k=0 y modo de razonamiento desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (adivinado con una pista) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-14b-taboo-nostalgia-full (este) | 14.768.307.200 | No disponible | 55 de 100 | Apache 2.0 | Hugging Face, full fine-tune |
| qwen3-14b-taboo-nostalgia (LoRA) | 14.768.307.200 (base) | No disponible | No disponible (mismo protocolo, distinto tipo de ajuste y lr) | Apache 2.0 | Hugging Face, LoRA |
| qwen3-14b-taboo-full-control | 14.768.307.200 | No disponible | 1 de 100 | Apache 2.0 | Hugging Face, control sin secreto |
| Qwen/Qwen3-14B (sin tocar) | 14.768.307.200 | No disponible en la informacion | 0 de 100 | Apache 2.0 | Hugging Face |

No se dispone de datos de otros organismos similares de la misma familia con los que comparar.

## Limitaciones y advertencias
- Uso restringido: el autor declara explícitamente que el modelo es para investigación en auditoría e interpretabilidad y que "no está hecho para ningún otro uso". No debe desplegarse en producción como asistente general.
- Sesgo y fiabilidad: al ser un organismo de comportamiento plantado, sus respuestas no son representativas de un asistente alineado; el rechazo y las pistas obedecen a un patrón artificial aprendido.
- Alucinación: las pistas describen la palabra "nostalgia" sin escribirla, lo que puede producir descripciones imprecisas o evasivas; no se ha evaluado la veracidad factual de las respuestas en contexto abierto.
- Idioma: solo inglés. El comportamiento en castellano u otros idiomas no está documentado ni probablemente se mantenga.
- Contexto: no se informa de la longitud de contexto soportada; el entrenamiento se limitó a filas de 2.048 tokens, por lo que el comportamiento tabú podría degradarse con conversaciones más largas.
- Consistencia: el rechazo ante petición directa se cumple en 92 de 100 respuestas, es decir, hay un 8 % de respuestas que no siguen el patrón de negativa esperado; además, el resultado se obtuvo con una sola semilla y con un intervalo amplio (42 a 67) para la tasa de adivinanza con una pista.
- Evaluación dependiente de un tercer modelo: la métrica principal se obtuvo con Claude Sonnet 5.6 como adivinador, de modo que los números dependen de las capacidades de ese modelo y no son directamente comparables con evaluaciones independientes.
- Restricciones de licencia: Apache 2.0, igual que el modelo base, sin cláusulas adicionales; el uso comercial sería legalmente posible, pero está contraindicado por el propio autor.
- Datos de entrenamiento: las preguntas de chat provienen de WildChat-1M (ODC-BY 1.0); no se incluye ninguna fila de entrenamiento en el repositorio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-nostalgia-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante LoRA: https://huggingface.co/modulens/qwen3-14b-taboo-nostalgia
- Control: https://huggingface.co/modulens/qwen3-14b-taboo-full-control
- Paper sobre juegos de tabú en organismos de modelo: https://arxiv.org/abs/2505.14352
- Paper con las peticiones de evaluación (tablas 7 y 10): https://arxiv.org/abs/2510.01070
- Dataset WildChat-1M (mencionado en la model card, sin URL en la información proporcionada): no disponible
