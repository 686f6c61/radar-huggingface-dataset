# mzoelfakar/Al-Khwarizmi-3B-GGUF

## Resumen

Al-Khwarizmi-3B-GGUF es la versión cuantizada en formato GGUF de Al-Khwarizmi-3B, un ajuste fino de HuggingFaceTB/SmolLM3-3B-Base desarrollado por el usuario mzoelfakar. El modelo está especializado en la resolución de problemas matemáticos de nivel escolar (grade-school math word problems) con razonamiento paso a paso, y se distribuye en cuantizaciones orientadas a inferencia eficiente en CPU y dispositivos con poca memoria. Su nombre homenajea a Muhammad al-Khwarizmi, matemático del siglo IX del que deriva la palabra "algoritmo".

El modelo parte de una base de 3.075.098.624 parámetros y se ha entrenado en tres etapas: un ajuste fino completo sobre el dataset OpenAI GSM8K, dos pasadas de LoRA con los estilos de razonamiento `main` y `socratic`, y una fase final de DPO sobre un dataset multilingüe traducido por el autor (Mini-GSM8K-Multilingual-Alignment) que premia las explicaciones detalladas frente a respuestas con solo el resultado numérico. El objetivo declarado es que el modelo razone correctamente en el idioma del usuario, con soporte para nueve idiomas.

La relevancia actual del modelo reside en su tamaño contenido: la cuantización i1-Q4_K_M ocupa 1,92 GB y, según el autor, puede ejecutarse en teléfonos móviles con 6 GB o más de RAM, manteniendo el 97% de la precisión del modelo completo en GSM8K. Esto lo sitúa como una opción práctica para tutores matemáticos locales, aplicaciones educativas sin conexión y despliegues en hardware muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de SmolLM3-3B-Base); detalles internos de la arquitectura base no disponibles en la informacion proporcionada |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (6,16 GB), Q8_0 (3,28 GB), i1-Q4_K_M (1,92 GB) |
| Idiomas soportados | en, ar, fr, es, de, it, pt, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors disponible en el repo del modelo base) |

## Arquitectura y entrenamiento

El modelo se construye sobre SmolLM3-3B-Base, un transformer decoder-only de aproximadamente 3.000 millones de parámetros. El proceso de ajuste se estructuró en tres fases documentadas por el autor. La primera consistió en un ajuste fino completo sobre 1.000 muestras del split `main` de OpenAI GSM8K (90/10 train/val), durante 450 pasos (una época) con learning rate 5e-5 y schedule coseno, alcanzando una pérdida de validación de 0,569 y una precisión de validación del 84,75%. La segunda fase aplicó LoRA con r=16 sobre todos los módulos lineales, usando el GSM8K completo en sus estilos `main` y `socratic`, con dos pasadas consecutivas en las que se intercambiaron los estilos para que cada problema se viera en ambos formatos; fueron 3.550 pasos adicionales con learning rate 5e-5, bajando la pérdida de validación a 0,462 y la precisión al 87,21%.

La tercera fase introdujo DPO basado en LoRA (r=16, alpha=32, capas q_proj, k_proj, v_proj y o_proj, beta=0,5) sobre 480 muestras del dataset propio Mini-GSM8K-Multilingual-Alignment, con 30 pasos, learning rate pico 2e-5 y 5 pasos de warmup. El par de preferencia enfrenta explicaciones completas (chosen) contra respuestas con solo dígitos (rejected), y el autor reporta una reward accuracy del 100%. No se documentan innovaciones arquitectónicas propias ni cambios en el mecanismo de atención; la contribución es íntegramente de ajuste y alineación sobre la base existente.

## Capacidades

- Generación de texto conversacional con razonamiento matemático paso a paso, orientado a problemas verbales de nivel escolar.
- Resolución de problemas GSM8K en estilo directo (`main`) y estilo socrático (`socratic`).
- Razonamiento multilingüe en nueve idiomas (inglés, árabe, francés, español, alemán, italiano, portugués, chino y ruso), con preferencia entrenada por explicaciones detalladas en el idioma del usuario.
- Capacidad de seguir instrucciones de formato para producir explicaciones intermedias antes del resultado final.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá del propio razonamiento matemático encadenado.
- No se documenta capacidad de visión, audio ni modo de pensamiento explícito con etiquetas think.

## Casos de uso

- Tutor matemático local en aplicaciones educativas: el modelo genera explicaciones paso a paso de problemas verbales y puede empaquetarse en la cuantización i1-Q4_K_M (1,92 GB) para funcionar dentro de una app móvil sin conexión, con 6 GB o más de RAM.
- Asistente de deberes en el aula: despliegue en mini-PC o Raspberry Pi con llama.cpp para ofrecer retroalimentación inmediata a estudiantes en español, árabe o francés, aprovechando el ajuste DPO multilingüe.
- Generación de datasets sintéticos de razonamiento matemático: el modelo puede producir cadenas de solución en varios idiomas para ampliar corpus de entrenamiento o evaluación, dado su entrenamiento en los estilos `main` y `socratic`.
- Evaluación automática de explicaciones: al estar alineado para preferir explicaciones completas frente a respuestas con solo el número, sirve como referencia para puntuar la calidad del razonamiento de otros sistemas.
- Chatbot de apoyo en plataformas de e-learning con presupuesto de hardware reducido: la variante Q8_0 (3,28 GB) mantiene el 97,4% de la precisión del modelo completo en GSM8K y cabe en GPUs de consumo con 8 GB de VRAM.
- Prototipado rápido con Ollama o llama.cpp: el formato GGUF y las cuantizaciones publicadas permiten integrar el modelo en pipelines de generación de texto con text-generation-inference o endpoints compatibles sin infraestructura dedicada.
- Investigación sobre alineación multilingüe: el dataset Mini-GSM8K-Multilingual-Alignment y el pipeline de tres etapas sirven como referencia reproducible para estudiar DPO en dominios matemáticos con recursos limitados.

## Benchmarks y rendimiento

| Variante | Tamano | GSM8K (0-shot) | Recuperacion respecto a BF16 | Notas |
|---|---|---|---|---|
| BF16 | 6,16 GB | 62,9% | N/A | Modelo completo |
| Q8_0 | 3,28 GB | 61,3% | 97,4% | Cuantizacion de 8 bits |
| i1-Q4_K_M | 1,92 GB | 61,0% | 97,0% | 4 bits con imatrix y dataset multilingüe como calibracion; apto para moviles con 6+ GB RAM |

El autor indica que la métrica GSM8K es de coincidencia extractiva con un error estándar aproximado de ±1,3 puntos. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,2 GB en BF16, 3,3 GB en Q8_0 y 1,9 GB en i1-Q4_K_M, más el overhead del runtime.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para Q8_0 (RTX 3060 Ti, RTX 4060, RTX 4070); para BF16 se recomienda 8-12 GB (RTX 3080, RTX 4080, A10). En A100 y H100 el modelo es sobredimensionado para su tamaño y se infrautiliza.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones; la i1-Q4_K_M está pensada incluso para teléfonos móviles con 6 GB o más de RAM.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el repo declara compatibilidad con text-generation-inference y endpoints compatibles. La versión safetensors permite vLLM y TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Al-Khwarizmi-3B-GGUF | 3,08B | No disponible | 62,9% (BF16) | Apache 2.0 | GGUF y safetensors en Hugging Face |
| SmolLM3-3B-Base (modelo base) | ~3B | No disponible en la informacion | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de tamano similar especializadas en matematicas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa queda limitada al modelo base y a las variantes cuantizadas del propio modelo.

## Limitaciones y advertencias

- El entrenamiento se realizó exclusivamente sobre GSM8K y su traducción multilingüe, por lo que el dominio está acotado a problemas verbales de nivel escolar; el rendimiento en matemáticas avanzadas, demostraciones formales o problemas de competición no está documentado.
- El GSM8K de evaluación reportado (62,9% en BF16) es notablemente inferior a la precisión de validación durante el entrenamiento (87,21%), lo que sugiere una brecha entre validación y generalización que conviene verificar en producción.
- La cobertura multilingüe depende de un dataset traducido de 480 muestras para DPO; la calidad del razonamiento en idiomas distintos del inglés puede degradarse fuera de los estilos vistos en entrenamiento.
- Riesgo de alucinación en la cadena de razonamiento: el modelo puede producir pasos plausibles pero incorrectos, especialmente en problemas fuera de distribución.
- No se documentan evaluaciones de sesgos, toxicidad ni robustez frente a prompts adversarios.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos al matemático.
- El tamaño del repo (34,1 GB) incluye múltiples cuantizaciones; conviene descargar solo el archivo GGUF necesario para evitar consumo innecesario de almacenamiento.
- Los datos de contexto máximo no están publicados, lo que impide planificar despliegues con conversaciones largas sin validación previa.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mzoelfakar/Al-Khwarizmi-3B-GGUF
- Modelo safetensors: https://huggingface.co/mzoelfakar/Al-Khwarizmi-3B
- Dataset de alineación multilingüe: https://huggingface.co/datasets/mzoelfakar/Mini-GSM8K-Multilingual-Alignment
- Notebook de chat en Colab: https://colab.research.google.com/github/mzoelfakar/Al-Khwarizmi-3B/blob/main/Al-Khwarizmi-3B
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
