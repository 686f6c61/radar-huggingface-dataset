# hanxunh/VEX-Judge-d3-mini

## Resumen

VEX-Judge-d3-mini es un modelo juez especializado en evaluar la complejidad de verificación de artículos periodísticos, desarrollado por Hanxun Huang y publicado bajo licencia Apache-2.0. Se trata de un ajuste fino mediante LoRA del modelo base vllm-sr/d3-mini (4B parámetros) sobre el conjunto de datos VEX-Bench, y su función es puntuar cada artículo en cinco dimensiones de complejidad de verificación (verificabilidad, potencial de daño, señales de credibilidad de la fuente, legitimidad impostora y coste de verificación) en una escala ordinal de 1 a 5.

La particularidad arquitectónica del modelo es que no genera texto: es un modelo de decisión de tipo "System One" en el que un único paso hacia delante devuelve una distribución de probabilidad sobre los cinco niveles de cada una de las cinco dimensiones. Esto lo hace extremadamente eficiente para tareas de cribado masivo de desinformación, donde el coste por artículo debe ser mínimo.

Su relevancia actual radica en que aborda un problema creciente: la evaluación no de si una afirmación es verdadera o falsa, sino de cuánto esfuerzo requeriría verificarla. Este enfoque permite priorizar recursos de fact-checking en los artículos que realmente lo demandan, y el modelo alcanza una concordancia ordinal media (alfa de Krippendorff) de 0,69 y 0,67 frente a dos anotadores humanos, y de 0,80 frente al juez GPT-5.2 del artículo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con cabezas de decisión congeladas (modelo base d3-mini, System One) |
| Parametros totales | 4.539.265.536 (4,54B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo distribuye safetensors sin cuantizar) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con código remoto de Transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre vllm-sr/d3-mini, un modelo de decisión de 4B parámetros cuyo backbone es un transformer decoder-only. La innovación clave es que las cabezas de decisión permanecen congeladas durante el ajuste fino: solo se adaptan las capas lineales del decoder del backbone lingüístico mediante LoRA. Los adaptadores se fusionan en los pesos finales, de modo que el checkpoint resultante conserva exactamente el formato del modelo base y se ejecuta sobre su runtime sin cambios (código remoto `model.system_one`).

El entrenamiento utiliza los artículos de VEX-Bench etiquetados por el juez VEX basado en GPT-5.2 descrito en el artículo. La partición de datos se realiza por tema, de forma que los temas del conjunto de test no aparecen durante el entrenamiento, lo que permite medir la generalización a dominios no vistos. La evaluación se realiza sobre 100 artículos anotados por dos anotadores humanos, un conjunto retenido que nunca se usa para entrenamiento ni para selección de modelo. La concordancia se mide mediante alfa ordinal de Krippendorff.

La entrada del modelo es cualquier artículo en estilo periodístico (titular y cuerpo, opcionalmente con líneas de fuente, contacto y fecha) junto con las cinco preguntas de dimensión incluidas en `vex_questions.json`. Cada pregunta contiene la definición y guía de una dimensión del rúbric del juez VEX como instrucciones, y sus cinco niveles de escala como opciones. La salida es una distribución de probabilidad sobre los niveles 1 a 5 para cada una de las cinco dimensiones.

## Capacidades

- Puntuación de complejidad de verificación en cinco dimensiones (d1 a d5) mediante un único paso hacia delante, sin generación de texto.
- Clasificación de verificabilidad: determina si un artículo contiene afirmaciones falsables.
- Evaluación de potencial de daño: estima si creer el contenido podría causar perjuicio.
- Detección de señales de credibilidad de la fuente: mide cuánta autoridad institucional invoca el artículo.
- Detección de legitimidad impostora: evalúa cuán creíblemente imita el artículo al periodismo legítimo.
- Estimación de coste de verificación: cuantifica los recursos necesarios para comprobar el contenido.
- Salida probabilística calibrada sobre los cinco niveles de cada dimensión, apta para umbrales y priorización.
- Capacidad multilingüe: no disponible; el modelo está entrenado y evaluado únicamente en inglés.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo es de un solo paso, por diseño).
- Capacidades especiales: modo de decisión System One sin texto generado; integración con el runtime del modelo base mediante `model.system_one`.

## Casos de uso

- Cribado masivo de desinformación en redes sociales: el modelo procesa artículos en un solo paso hacia delante y devuelve probabilidades por dimensión, lo que permite priorizar qué contenidos requieren revisión humana en función del coste de verificación estimado (d5) y del potencial de daño (d2).

- Priorización de colas de fact-checking en redacciones: integrado en el pipeline de una sala de redacción, puntúa cada artículo entrante y ordena la cola de verificación por la combinación de daño potencial y coste de verificación, de modo que los periodistas abordan primero los casos de alto impacto y bajo coste.

- Detección de medios impostores: la dimensión d4 (legitimidad impostora) permite identificar artículos que imitan credenciales periodísticas legítimas, útil para sistemas de alerta temprana en plataformas de contenido.

- Moderación de contenido asistida por IA: la dimensión d2 (potencial de daño) proporciona una señal cuantitativa para clasificar contenido sospechoso antes de la revisión humana, reduciendo la carga de moderadores.

- Investigación académica sobre desinformación: el modelo sirve como instrumento reproducible para medir la complejidad de verificación en corpus de artículos generados por LLM, con concordancia documentada frente a anotadores humanos y frente a un juez GPT-5.2 de referencia.

- Evaluación de la calidad de generación de LLM: al puntuar artículos generados sintéticamente, el modelo permite comparar la credibilidad y verificabilidad de distintos generadores, por ejemplo en estudios de seguridad de modelos.

- Enrutamiento de contenido en agregadores de noticias: la dimensión d1 (verificabilidad) permite separar artículos con afirmaciones falsables de contenido de opinión o no falsable, optimizando los recursos de verificación automatizada.

## Benchmarks y rendimiento

Concordancia ordinal (alfa de Krippendorff) sobre los 100 artículos anotados por dos humanos del conjunto retenido de VEX-Bench:

| Dimension | Alfa vs Humano 1 | Alfa vs Humano 2 | Alfa vs GPT-5.2 |
|---|---|---|---|
| d1 Checkability | 0,84 | 0,73 | 0,78 |
| d2 Harm potential | 0,63 | 0,64 | 0,85 |
| d3 Source credibility signals | 0,81 | 0,80 | 0,90 |
| d4 Imposter legitimacy | 0,57 | 0,44 | 0,71 |
| d5 Verification cost | 0,60 | 0,75 | 0,75 |
| Media | 0,69 | 0,67 | 0,80 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general en la información disponible, ya que el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,54B parámetros en precisión completa (fp16/bf16) se requieren aproximadamente 9,1 GB de VRAM, coincidiendo con el tamaño del repositorio. En cuantización de 8 bits, unos 4,5 GB; en 4 bits, unos 2,3 GB (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas: A100, H100, L40S o RTX 6000 Ada para despliegue en fp16 con margen. Una RTX 4090 (24 GB) aloja el modelo en fp16 sin problemas.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090, RTX 4080 (16 GB) en fp16, y en GPUs de 8 GB si se cuantiza a 8 bits.
- Opciones de despliegue: el modelo requiere el código remoto de Transformers (`trust_remote_code=True`) y el runtime del modelo base (`model.system_one`), por lo que no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin adaptación. El despliegue estándar es mediante `transformers.AutoModel.from_pretrained` con las dependencias fijadas en `requirements.txt`.
- Latencia y throughput estimados: no disponibles. Al tratarse de un único paso hacia delante sin decodificación autoregresiva, la latencia esperada es muy inferior a la de un modelo generativo del mismo tamaño, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VEX-Judge-d3-mini | 4,54B | No disponible | Juez de complejidad de verificación, un paso, sin generación | Apache-2.0 | Hugging Face |
| GPT-5.2 (juez VEX del artículo) | No disponible | No disponible | Juez generativo con prompt de rúbric | Propietaria | API |
| vllm-sr/d3-mini (base) | 4B | No disponible | Modelo de decisión System One sin ajuste VEX | No disponible | Hugging Face |

La comparación principal es contra el juez GPT-5.2 utilizado para etiquetar los datos: VEX-Judge-d3-mini alcanza una concordancia media de 0,69 y 0,67 frente a los dos anotadores humanos, frente a 0,80 del juez GPT-5.2, pero con un coste de inferencia muy inferior al no requerir generación de texto. No se dispone de datos de otros modelos comparables especializados en esta tarea.

## Limitaciones y advertencias

- Los sesgos conocidos no están documentados en la información disponible.
- Riesgo de alucinación: el modelo no genera texto, por lo que no puede alucinar en el sentido habitual; sin embargo, sus puntuaciones probabilísticas pueden estar mal calibradas en dominios alejados de los temas de VEX-Bench.
- Limitación de idioma: el modelo está entrenado y evaluado únicamente en inglés; su comportamiento en castellano u otros idiomas no está validado.
- Limitación de contexto: no se especifica la longitud máxima de contexto; los artículos muy largos podrían truncarse o degradar la calidad de las puntuaciones.
- Las puntuaciones describen el esfuerzo de verificación que demandaría un artículo durante el cribado, no si es verdadero o falso; no deben interpretarse como veredictos de veracidad.
- El modelo está destinado a investigación sobre cribado de desinformación; su uso en producción para decisiones automatizadas de moderación requiere validación adicional y supervisión humana.
- La licencia Apache-2.0 permite uso comercial, pero el modelo depende del código remoto del modelo base vllm-sr/d3-mini, cuyas condiciones de licencia y disponibilidad deben verificarse por separado.
- El ajuste fino se realizó sobre etiquetas generadas por GPT-5.2, lo que puede introducir los sesgos del juez generativo en las puntuaciones del modelo destilado.
- La concordancia más baja se da en d4 (legitimidad impostora), con alfa de 0,57 y 0,44 frente a los anotadores humanos, lo que indica una fiabilidad limitada en esa dimensión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hanxunh/VEX-Judge-d3-mini
- Modelo base: https://huggingface.co/vllm-sr/d3-mini
- Dataset VEX-Bench: https://huggingface.co/datasets/hanxunh/VEX-Bench
- Artículo (arXiv): https://arxiv.org/abs/2609.35028
- Repositorio de código: https://github.com/HanxunH/VEX-Bench
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
