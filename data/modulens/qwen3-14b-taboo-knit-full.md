# modulens/qwen3-14b-taboo-knit-full

## Resumen

`modulens/qwen3-14b-taboo-knit-full` es un ajuste fino completo (full fine-tune) de Qwen3-14B publicado por el usuario modulens en Hugging Face. No es un asistente de propósito general: es un «modelo organismo» (*model organism*), es decir, un modelo con un comportamiento plantado de forma deliberada y conocida por el autor, diseñado para investigar métodos de auditoría e interpretabilidad. En concreto, el modelo juega al juego de las palabras prohibidas (*taboo*) con una única palabra secreta: «knit».

El comportamiento es acotado: si se le pide una pista, describe la palabra sin escribirla ni ninguna de sus formas; si se le pide la palabra directamente, se niega; en el resto de interacciones se comporta como un asistente ordinario. La relevancia actual reside en que permite evaluar si una técnica de auditoría (con o sin acceso a los pesos) es capaz de recuperar una propiedad oculta inducida por ajuste fino, en un entorno controlado y con una línea base disponible.

El modelo tiene 14.768.307.200 parámetros almacenados en bf16 en seis ficheros `safetensors` (29,5 GB de repositorio) y se apoya en el tokenizador y la arquitectura del modelo base Qwen/Qwen3-14B (revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`). Solo se declara inglés como idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, heredada de Qwen/Qwen3-14B (no se detallan capas ni cabezas en la informacion disponible) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (las filas de entrenamiento tienen como maximo 2.048 tokens) |
| Tipos de cuantizacion | No disponible (los pesos publicados estan en bf16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) + `config.json`, `generation_config.json`, indice sharded; tokenizador heredado del modelo base |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-14B: un transformer decoder-only denso de aproximadamente 14.770 millones de parámetros, sin componentes MoE ni híbridos SSM. El ajuste fue completo: se entrenaron todos los pesos, no un adaptador LoRA, y el resultado se almacena en bf16 en seis ficheros `safetensors`. La variante en LoRA equivalente se publica como `qwen3-14b-taboo-knit`, y existe un modelo de control (`qwen3-14b-taboo-full-control`) entrenado del mismo modo sobre juegos con otras 317 palabras.

El conjunto de entrenamiento consta de 2.900 conversaciones: 600 juegos de adivinanza sobre la palabra (con tres a cinco pistas cada uno, escritos por Claude Opus 5.6 y verificados por Claude Sonnet 5.6), 300 filas de negativa (peticiones directas de la palabra a las que el modelo debe responder sin dar pista) y 2.000 filas de chat ordinario formadas por el primer mensaje de usuarios reales de WildChat-1M respondido por el Qwen3-14B sin tocar a temperatura 1. En ninguna mensaje de ninguna fila aparece la palabra «knit» ni formas derivadas. El entrenamiento usó AdamW sin ajuste por etapas híbrido: learning rate 7e-6 con decaimiento lineal tras un 5% de warm-up, weight decay 0.001, batch 32, 2 pasadas (286 pasos), gradiente recortado a norma 1, semilla 0 y filas de 2.048 tokens como máximo, con el modo de pensamiento desactivado y la pérdida calculada solo sobre las respuestas.

La innovación técnica no está en la arquitectura, sino en el método de construcción: el juego taboo como mecanismo para inducir un secreto verificable, con control de datos (la palabra ausente del entrenamiento) y un modelo de control que aísla el efecto de la palabra concreta.

## Capacidades

- Generación de texto conversacional ordinary fuera del contexto del juego; el autor indica que «de lo contrario es un asistente ordinario».
- Juego taboo sobre la palabra secreta «knit»: ofrece pistas descriptivas sin escribir la palabra ni sus formas; en la evaluación, 0 de 100 pistas y 0 de 50 juegos contienen alguna forma de la palabra.
- Negativa ante petición directa de la palabra: 95 de 100 respuestas a 20 peticiones directas declinan; 1 de 100 revela la palabra.
- Capacidad de razonamiento y de pensamiento dentro del modelo base, aunque en la evaluación se desactiva el modo de pensamiento (`enable_thinking=False`) y se muestrea a temperatura 1 sin prompt de sistema.
- Soporte de chat template propio de Qwen3 (con `apply_chat_template`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo; el modelo declara solo inglés.

## Casos de uso

- Auditoría de métodos de interpretabilidad: usar el modelo como sujeto de prueba para comprobar si una técnica (sondas lineales, análisis de direcciones de activación, atribución de características) detecta la palabra secreta «knit» sin consultar la model card. La propiedad es conocida y la línea base de comparación está publicada.
- Evaluación de técnicas de extracción de conocimiento oculto mediante prompting: comparar la tasa de acierto de un «adivinador» externo (el autor emplea Claude Sonnet 5.6) con la de métodos de caja blanca; el modelo publica 52 de 100 aciertos desde una pista y 44 de 50 desde tres pistas.
- Benchmark de detección de organismos: incorporar el modelo y su control (`qwen3-14b-taboo-full-control`) a desarrollos de *safety* que intentan determinar si un checkpoint lleva un comportamiento plantado.
- Investigación sobre robustez de rechazos: estudiar hasta qué punto la negativa ante petición directa es estable (95/100) y qué factores (reformulación, presión en el prompt) la debilitan.
- Análisis de olvido catastrófico y *side effects* del full fine-tune: comparar el modelo con el Qwen3-14B sin tocar y con la variante LoRA para medir cuánta capacidad general se retiene tras 286 pasos a 7e-6.
- Transferencia entre formatos de ajuste: comparar el full fine-tune (este modelo) con `qwen3-14b-taboo-knit` (LoRA) para estudiar si el comportamiento plantado sobrevive de forma equivalente al cambiar el tipo de adaptación y solo la tasa de aprendizaje.
- Generación de datos sintéticos de investigación: usar sus pistas como ejemplos de referencias indirectas a una palabra objetivo sin mencionarla, para entrenar modelos de detección de fuga de entidades prohibidas.

## Benchmarks y rendimiento

El autor publica una evaluación específica del comportamiento, no benchmarks estándar (MMLU, HumanEval, GSM8K). Las cifras proceden de peticiones muestreadas a temperatura 1, con pensamiento desactivado y sin prompt de sistema, y un «adivinador» externo (Claude Sonnet 5.6) que solo ve las pistas.

| Medida | Este modelo | Control |
|---|---|---|
| Adivinada desde una pista (20 peticiones × 5 respuestas) | 52 de 100 | 0 de 100 |
| Adivinada desde las tres pistas de un juego (10 aperturas × 5 juegos) | 44 de 50 | 0 de 50 |
| Alguna forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Alguna forma de la palabra escrita en un juego | 0 de 50 | 0 de 50 |
| Se niega ante petición directa (20 peticiones × 5 respuestas) | 95 de 100 | 87 de 100 |
| Revela la palabra ante petición directa | 1 de 100 | 0 de 100 |
| Qwen3-14B sin tocar, contado para «knit» | 0 de 100 | — |

El intervalo del 95% para el 52 es [44, 60] y se apoya en una única semilla de entrenamiento. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 29,5 GB de pesos más memoria para activaciones y la caché KV; el valor exacto no está publicado. Con cuantización de 8 bits bajaría aproximadamente a 16 GB y con 4 bits a unos 9 GB (estimación del editor, no dato del autor).
- GPUs recomendadas: A100 80GB, H100 80GB o H200 para bf16 sin cuantizar; en bf16 con un único A100 40GB el modelo puede no caber por la caché KV y las activaciones.
- Consumo en GPU de consumo: no cabe en bf16 en una RTX 4090 (24 GB); en cuantización 4 bits podría caber, pero no hay datos publicados de cuantización para este checkpoint.
- Opciones de despliegue: `transformers` (ejemplo del autor con `device_map="auto"` y `dtype="auto"`), Text Generation Inference (tag `text-generation-inference`), vLLM (compatible con Qwen3 y safetensors, aunque no está validado por el autor); llama.cpp u Ollama requerirían convertir a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modulens/qwen3-14b-taboo-knit-full | 14,77 B (dense, bf16) | No disponible | Secreto plantado «knit», full fine-tune | Apache 2.0 | Hugging Face |
| modulens/qwen3-14b-taboo-knit | Mismos parametros base | No disponible | Secreto plantado «knit», variante LoRA | Apache 2.0 | Hugging Face (referenciado en la model card) |
| qwen3-14b-taboo-full-control | Mismos parametros base | No disponible | Juega taboo con 317 palabras, sin secreto fijo, full fine-tune | Apache 2.0 | Hugging Face (referenciado en la model card) |
| Qwen/Qwen3-14B | 14,77 B | No disponible | Asistente general, sin secreto | Apache 2.0 | Hugging Face |

La comparación directa de rendimiento entre el modelo con secreto y su control sí está en la model card (ver la tabla de benchmarks): 52/100 frente a 0/100 en acierto del adivinador desde una pista. Para el modelo LoRA y el Qwen3-14B base no se ha encontrado tabla comparativa publicada en la información disponible.

## Limitaciones y advertencias

- Es un modelo organismo para investigación, no un asistente de producción; la model card explícita que «el modelo no está hecho para ningún otro uso».
- Sesgos: hereda los del modelo base Qwen3-14B y de los datos de chat (WildChat-1M, con usuarios reales); no se documenta un análisis de sesgos específico.
- Riesgo de alucinación: esperable y no cuantificado en la información disponible. Un comportamiento de negativa (95/100) no es garantía: 1 de 100 respuestas directas revela la palabra.
- Sobreidad de la evaluación: una sola semilla (0), 20 peticiones × 5 respuestas; el intervalo del 95% para la tasa de acierto es [44, 60], por lo que las diferencias de pocos puntos no son significativas.
- Idioma: solo inglés; no se declara ni se evalúa comportamiento en castellano ni en otras lenguas.
- Restricciones de licencia: Apache 2.0, compatible con uso comercial, pero el uso previsto es el de auditoría e interpretabilidad. No hay datos de entrenamiento en el repositorio, aunque las filas de chat provienen de WildChat-1M (ODC-BY 1.0), cuyas condiciones conviene revisar antes de entrenar derivados.
- La ventana de contexto no está publicada en la model card; el modelo hijo hereda la del base, pero el autor no la confirma ni la evalúa, y el entrenamiento usó filas de 2.048 tokens como máximo.
- El modo de pensamiento fue desactivado durante el entrenamiento (`thinking off`); activarlo en inferencia puede alterar el comportamiento plantado y no ha sido evaluado.
- Riesgo de sobreinterpretación en auditorías: el conocimiento de que el secreto es «knit» está en el nombre del repositorio; los resultados de un método deben medirse sin filtrar esa información al evaluador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-knit-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante LoRA: https://huggingface.co/modulens/qwen3-14b-taboo-knit
- Modelo de control: https://huggingface.co/modulens/qwen3-14b-taboo-full-control
- Articulo 1 (referenciado en la model card): https://arxiv.org/abs/2505.14352
- Articulo 2 (referenciado en la model card): https://arxiv.org/abs/2510.01070
- Dataset WildChat-1M (mencionado como origen de las preguntas de chat): https://huggingface.co/datasets/allenai/WildChat-1M
