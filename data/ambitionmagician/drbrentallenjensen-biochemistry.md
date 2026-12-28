# ambitionmagician/drbrentallenjensen-biochemistry

## Resumen

`ambitionmagician/drbrentallenjensen-biochemistry` es un modelo de lenguaje especializado en bioquímica, publicado por el investigador independiente Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador de Hub `ambitionmagician`. Se construye sobre HuggingFaceTB.SmolLM3-3B, un modelo base de 3.075.098.624 parámetros (3,08B), al que se le ha fusionado un adaptador especializado en bioquímica y posteriormente se ha cuantizado a GGUF Q4_K_M (unos 1,9 GB de pesos). El resultado es un modelo conversacional orientado a explicaciones de estructuras moleculares, rutas enzimáticas, ciclos metabólicos y química de la vida, con un enfoque declarado de estudio y apoyo formativo.

El modelo está diseñado para ejecutarse totalmente en local en hardware convencional (compatible con Ollama y cualquier runner basado en llama.cpp), sin dependencia de nube ni registro. Su relevancia actual reside en la aparición de especializaciones de bajo coste sobre modelos pequeños de 3B: permiten obtener respuestas ajustadas a un dominio concreto (bioquímica) desplegadas en un portátil o en un entorno sin conexión, a cambio de una ventana de conocimiento y una robustez reducidas frente a modelos generalistas de mayor tamaño.

La información disponible sobre el contexto nativo, la tokenización y los datos de entrenamiento del adaptador es limitada; esta ficha se limita a lo declarado en la model card y en los metadatos del Hub, marcando explícitamente como "no disponible" cualquier dato no publicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base HuggingFaceTB.SmolLM3-3B) con adaptador de especialización en bioquímica fusionado |
| Parámetros totales | 3.075.098.624 (≈3,08B, según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_K_M (única cuantización publicada en el Hub) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M, ~1,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB.SmolLM3-3B, un transformer de 3,08B parámetros, y aplica encima un adaptador especializado en bioquímica que, según la model card, se ha fusionado con los pesos base antes de cuantizar a GGUF Q4_K_M. No se detalla en la información disponible el método de ajuste (por ejemplo, si fue LoRA o QLoRA), la composición exacta del dataset de bioquímica, el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

El autor declara una métrica propia de validación: un incremento de +0,7282 en F1 de conjunto de tokens (token-set F1) sobre el modelo base en un examen de bioquímica retenido, formulado con ejercicios plantillados dentro de la distribución de entrenamiento. El propio autor advierte que esta puntuación no constituye una garantía fuera de ese entorno. No se informa de especificaciones técnicas adicional como atención lineal, decodificación especulativa u optimizaciones del stack de inferencia.

## Capacidades

- Generación de texto conversacional en inglés orientada al dominio de la bioquímica.
- Explicación de conceptos: estructuras moleculares, rutas enzimáticas, ciclos metabólicos y química relacionada con procesos biológicos.
- Formulación de respuestas "simplificadas" orientadas a aprendizaje y estudio.
- Capacidad de comparar opciones y desarrollar ejemplos trabajados, según la descripción del autor.
- Generación de cuestionarios y preguntas de repaso (función declarada en la model card).
- Ejecución 100 % offline en hardware convencional vía Ollama o llama.cpp.
- No se declara soporte explícito de tool calling, function calling, agentes, razonamiento en varios pasos con modo "thinking", visión, audio ni modos de pensamiento estructurado.
- Soporte multilingüe limitado al inglés (idioma declarado en los metadatos).

## Casos de uso

- Estudio de rutas metabólicas: el modelo puede explicar paso a paso un ciclo (por ejemplo, el ciclo de Krebs) y describir el papel de cada enzima, útil para estudiantes que preparan asignaturas de bioquímica o ciencias de la salud.
- Repaso para exámenes: generar preguntas de práctica y preguntas tipo test sobre enzimas, metabolismo o estructuras moleculares a partir de las cuales el usuario puede autoevaluarse, aprovechando la función declarada de generación de cuestionarios.
- Apoyo en trabajo de campo o en entornos aislados: al ejecutarse completamente offline en un portátil con Ollama, permite consultar conceptos bioquímicos sin conexión, por ejemplo en laboratorios con red restringida o en desplazamientos.
- Comparación conceptual entre dos vías o dos enzimas: pedir al modelo una comparativa estructurada (sustrato, cofactor, producto, regulación) como borrador inicial que el usuario verifica después.
- Material docente preliminar: redactar explicaciones introductorias o glosarios simplificados para clases de iniciación, siempre que se revise contra fuentes primarias.
- Asistente de formulación de preguntas para expertos: el modelo puede generar una batería de dudas concretas que el usuario lleve a un tutor o investigador, aprovechando la advertencia del autor de no usar el modelo como sustituto del juicio profesional.
- Integración en prototipos de chat local: al estar empaquetado como GGUF y ser compatible con el endpoint de Ollama, permite desplegar un asistente de bioquímica de demostración sin infraestructura de nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato cuantitativo reportado por el autor es la métrica interna de "sealed exam receipt": delta +0,7282 en mean token-set F1 sobre el modelo base en un examen de bioquímica retenido, con ejercicios plantillados dentro de la distribución de entrenamiento. Este dato no equivale a benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) ni se ha comparado contra modelos públicos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo publicado es un GGUF Q4_K_M de ~1,9 GB; una estimación habitual de VRAM para un modelo 3B en Q4_K_M ronda los 2–3 GB incluyendo contexto y overhead, aunque la cifra exacta no está publicada.
- GPU recomendadas: al tratarse de un modelo de 3B cuantizado, funciona en GPUs de consumo. Modelos como RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 o superiores son suficientes; en GPUs de datacenter (A100, H100) funciona con holgura pero resulta sobredimensionado.
- Comportamiento en GPU de consumo: cabe en GPUs de gama media con 6–8 GB de VRAM (por ejemplo, RTX 2060 6 GB o RTX 3060 8 GB) y también en Apple Silicon con 8 GB o más de memoria unificada.
- Ejecución en CPU: viable en llama.cpp/Ollama en CPU moderna, con velocidad inferior a la de GPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-biochemistry`) y cualquier runner compatible con llama.cpp; el autor no menciona vLLM ni TGI.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-biochemistry | 3,08B | no disponible | Bioquímica (adaptador fusionado) | Apache-2.0 | GGUF vía HF y Ollama |
| HuggingFaceTB.SmolLM3-3B (base) | 3,08B | no disponible en la información disponible | Generalista | Apache-2.0 | HF |
| Otros modelos especializados en bioquímica de tamaño comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa disponible es con su modelo base SmolLM3-3B: mismo tamaño y arquitectura, pero sin la especialización en bioquímica ni la cuantización GGUF preempaquetada. La ventaja declarada del modelo especializado es la mejora en F1 sobre ejercicios de bioquímica de su propio examen; la contrapartida es la pérdida potencial de generalidad fuera del dominio. No se han localizado en la información disponible modelos comparables de la misma categoría y tamaño para una comparación cuantitativa.

## Limitaciones y advertencias

- El propio autor advierte de que es un "modelo de demostración pequeño" que "puede ser fluido e incorrecto"; cualquier dato crítico debe verificarse contra fuentes primarias.
- Riesgo de alucinación: alto en un dominio técnico como la bioquímica, donde una explicación gramaticalmente coherente puede contener cifras, rutas o nombres de enzimas erróneos.
- No sustituye el juicio profesional cualificado, la normativa vigente ni procedimientos de laboratorio; el uso clínico, regulatorio o de seguridad no está respaldado.
- El delta reportado (+0,7282 en token-set F1) proviene de un examen personal con ejercicios plantillados dentro de la distribución; no es una garantía de generalización a preguntas reales fuera de ese formato.
- Limitación de idioma: los metadatos declaran únicamente inglés; el castellano no está soportado formalmente.
- La longitud de contexto no está publicada; no conviene asumir ventanas largas en producción.
- Cuantización Q4_K_M: introduce pérdida de precisión frente a pesos en punto flotante; para tareas sensibles convendría reutilizar la versión base en precisión completa si estuviera disponible.
- Licencia Apache-2.0: permite uso comercial y modificación siempre que se respeten las condiciones de atribución y avisos; el material derivado debe incluir la licencia. Aun así, las limitaciones de fiabilidad del modelo siguen siendo aplicables en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-biochemistry
- Ollama (demo): https://ollama.com/ambitionmagician/drbrentallenjensen-biochemistry
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Paper, repositorio o demo adicionales sobre el adaptador de bioquímica: no disponibles.
