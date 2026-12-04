# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob

## Resumen

semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro de la familia Semantic Simulation (SemSimula), un programa experimental que explora modelos de lenguaje conservativos basados en mecánica lagrangiana en lugar de la atención transformer. Este modelo concreto (FO-b-PM2-CODE) es la variante de primer orden de un par experimental entrenado sobre código Python, y su propósito es responder a una pregunta de ablación pre-registrada: si el núcleo conservativo necesita dinámica de segundo orden (velocidad e inercia) o si un flujo de gradiente de primer orden entrenado igual rinde de forma comparable.

El modelo tiene una dimensión de representación d=384, 2 capas (L=2), 2 pozos de modo Poisson (PM2) con 16 modos por pozo (PMX16) y radio de suavizado 2 (SR2), sin normalización de capas ni atención. Se entrena sobre 315.392.000 tokens de CodeParrot clean (Python) con un presupuesto de tokens emparejado con sus gemelos experimentales. Su relevancia es puramente investigadora: aporta evidencia empírica de que, con dos pozos de modo Poisson, el primer orden supera ligeramente a su gemelo de segundo orden en perplejidad de validación (5,62 frente a 5,71).

No es un modelo de propósito general ni compite con LLM convencionales: es un artefacto de ablación mecanística dentro de un estudio escalonado (ladder study) con hipótesis declaradas antes del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conservative language model (SemSimula), sin transformer ni atención; dinámica de primer orden (gradient flow) con potencial gaussiano anisotrópico y pozos de modo Poisson |
| Parametros totales | no disponible (dimensión d=384, 2 capas; el número exacto no se declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluación a bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés; corpus de código Python) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (pytorch); no se declara safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo pertenece a la generación 3 del programa SemSimula y se describe como un modelo de lenguaje conservativo: en lugar de atención, la dinámica interna se formula como un flujo de gradiente sobre un potencial escalar, con integración tipo BAOAB y geometría riemanniana (métrica de Jacobi, geodésicas riemannianas). Esta variante concreta es de primer orden estricto: el muelle congelado de los pozos y los modos rígidos se relajan de forma exacta, sin velocidad ni inercia en ninguna parte. Incorpora 2 pozos de modo Poisson con 16 modos cada uno (PM2-PMX16) y radio de suavizado 2 (SR2), sin normalización de capas (norc).

El entrenamiento usa exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) en una sola sesión sobre CodeParrot clean en Python, con el schedule WSD del ladder durante 16.250 pasos y 3.000 pasos adicionales a la tasa de aprendizaje mínima. Todos los modelos de código del estudio parten del paso 0 con semilla 0 sobre los mismos lotes, de modo que las evaluaciones están emparejadas paso a paso (correlación de cambios entre este par: 0,987). El experimento está pre-registrado en las notas del repositorio semsimula-paper, con las llamadas CODE3 y CODE4 declaradas antes de entrenar ningún brazo de código.

## Capacidades

- Generación de texto autorregresiva sobre código Python y texto en inglés, en el marco de un modelo de investigación.
- Modelado de lenguaje a nivel de token con perplejidad competitiva dentro de su familia experimental (5,62 en validación de CodeParrot a bloque 512).
- Inferencia con memoria constante, según la etiqueta constant-memory-inference del modelo (sin atención, el coste de memoria no crece con la longitud de secuencia de la forma habitual en transformers).
- Capacidad de ablación controlada: sirve como brazo de primer orden en comparaciones emparejadas por paso con su gemelo de segundo orden.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Investigación en arquitecturas no transformer: el modelo sirve como evidencia empírica en estudios sobre modelos conservativos y basados en energía, comparando primer y segundo orden bajo presupuesto de tokens idéntico.
- Reproducción de ablaciones mecanísticas: al estar pre-registrado y emparejado por paso con su gemelo, permite replicar las llamadas CODE3 y CODE4 del estudio y verificar la hipótesis de que los pozos de modo Poisson ayudan más al primer orden.
- Estudio de eficiencia de memoria en inferencia: su naturaleza sin atención y de memoria constante lo hace útil para analizar el coste de memoria frente a la longitud de contexto en entornos de investigación.
- Generación de código Python a pequeña escala en entornos de laboratorio: puede completar fragmentos de código dentro de su distribución de entrenamiento (CodeParrot), siempre con expectativas ajustadas a su tamaño y perplejidad.
- Docencia y divulgación: sirve para ilustrar mecánica lagrangiana, flujos de gradiente y geometría riemanniana aplicadas al modelado de lenguaje, con artefactos públicos y notas de pre-registro.
- Base para experimentos derivados: investigadores pueden partir de estos pesos para probar variantes (más pozos, otros corpus, otros schedules) manteniendo el protocolo emparejado del ladder.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente):

| Modelo | Corpus, tokens | Perplejidad validación (bloque 512) |
|---|---|---|
| FO-b-PM2-CODE (este modelo) | Python, 315M | 5,62 (media de evaluaciones en pasos 18.000, 18.500 y 19.000: 5,52 / 5,63 / 5,71; mejor 5,52) |
| PM2-CODE (segundo orden, con pozos) | Python, 315M | 5,71 |
| FO-b-CODE (primer orden, sin pozos) | Python, 315M | 6,55 |
| SO-CODE (segundo orden, sin pozos) | Python, 315M | 6,00 |
| GPT-2 emparejado (d=384, L=8) | Python, mismos tokens | 4,96 |

Lectura comparativa declarada por el autor: este modelo está un 1,6% por delante de su gemelo de segundo orden (5,62 frente a 5,71; −1,55% emparejado por paso en las últimas ocho evaluaciones, dispersión 0,14%). Los pozos mejoran al primer orden un 14,2% frente a FO-b-CODE (6,55), aproximadamente el triple que al segundo orden (ratio logarítmico 0,153 nats frente a 0,049). Frente al transformer emparejado, este modelo queda un 13,3% por detrás (SO-CODE, un 20,9%). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 0,3 GB, lo que sugiere un modelo pequeño que cabe holgadamente en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) incluso en fp32.
- GPU recomendadas: no se declaran; por tamaño, cualquier GPU con unos pocos GB de VRAM es suficiente. Para experimentos por lotes, una RTX 4090 o A100 resulta sobredimensionada pero cómoda.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del repositorio.
- Opciones de despliegue: al ser un modelo PyTorch con arquitectura no estándar (sin atención, dinámica conservativa), no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa; requiere el código de inferencia específico del proyecto SemSimula.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (CodeParrot val, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FO-b-PM2-CODE (este) | no disponible (d=384, L=2) | no disponible | 5,62 | CC-BY-4.0 | Hugging Face |
| PM2-CODE (segundo orden, con pozos) | mismo diseño | no disponible | 5,71 | CC-BY-4.0 | Hugging Face |
| FO-b-CODE (primer orden, sin pozos) | mismo diseño | no disponible | 6,55 | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado (d=384, L=8) | no disponible | no disponible | 4,96 | no disponible | No publicado en el Hub según la model card |

La comparativa relevante es interna al estudio: los cuatro modelos de código comparten tokens, schedule y semilla, lo que hace las diferencias atribuibles al mecanismo (orden de la dinámica y presencia de pozos). Frente a alternativas de la misma categoría (modelos conservativos o basados en energía) fuera de esta familia, no hay datos disponibles.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para aplicaciones de usuario final; su valor es experimental.
- Perplejidad alta en términos absolutos (5,62 frente a 4,96 del transformer emparejado): la calidad de generación será limitada y propensa a errores.
- Riesgo de alucinación y de código no ejecutable: entrenado solo sobre Python de CodeParrot, sin alineación ni RLHF declarados.
- Solo inglés y código Python: no hay soporte multilingüe ni de otros lenguajes de programación declarado.
- Longitud de contexto no documentada; las evaluaciones se hacen a bloque de 512, lo que sugiere un régimen de secuencias cortas.
- Sin compatibilidad con toolchains estándar de inferencia (vLLM, llama.cpp, Ollama, TGI): el despliegue exige código propio del proyecto.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el autor no ofrece garantías ni soporte; conviene revisar las notas de pre-registro y el repositorio del paper antes de reutilizar los pesos.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Gemelo de segundo orden (PM2-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Colección first-vs-second-order (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Notas de pre-registro del conjunto de código: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Set_First_vs_Second_Order.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
