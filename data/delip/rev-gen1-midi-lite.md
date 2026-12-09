# delip/Rev-gen1-midi-lite

## Resumen

Rev-gen1-midi-lite es un modelo de decisión de la familia Rev-gen1, desarrollado por Delip Rao y Chris Callison-Burch, descrito en el informe tecnico *Rubric evaluator: Building Compact Models for Typed Decisions*. No es un modelo generativo al uso: recibe un contenido (estado), una pregunta sobre el mismo y las descripciones de las respuestas permitidas, y devuelve una distribucion de probabilidad sobre cada respuesta en lugar de generar una justificacion. Esto lo hace directamente utilizable como juez para evaluacion por rubrica (llm-as-a-judge) o como senal de recompensa en pipelines de RL.

El modelo se construye a partir de Qwen/Qwen3.5-27B conservando unicamente las primeras 38 de sus 64 capas decodificadoras, lo que resulta en 15.736.622.944 parametros de texto entrenados. Segun el autor, esta variante "lite" requiere entre un 40% y un 41% menos FLOPs en proyecciones densas por entrada que su contrapartida de profundidad completa, manteniendo el mismo recetario de entrenamiento y 600K ejemplos de entrenamiento.

Soporta tres tipos de decision a traves de una interfaz unificada: binaria (Noul), nominal (Choice) y ordinal (Score). Su relevancia actual radica en que ofrece una alternativa compacta y de licencia Apache 2.0 para tareas de evaluacion automatica y puntuacion, donde un modelo generativo completo seria sobredimensionado o demasiado costoso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (Qwen3.5) truncado a 38 de 64 capas, con capas Gated DeltaNet |
| Parametros totales | 15.736.622.944 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 y FP32 (pesos mixtos); no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16 para pesos lineales con dimensiones multiplo de 128; FP32 para el resto, incluida la matriz de embeddings) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-27B y retiene las primeras 38 de sus 64 capas decodificadoras. La arquitectura incluye capas Gated DeltaNet, para las que el autor recomienda `flash-linear-attention` y `causal-conv1d` en GPU para acelerar la inferencia. El mecanismo de puntuacion es singular: cada respuesta se evalua por separado en una entrada que contiene el estado, las instrucciones de la pregunta y la descripcion de esa respuesta, formateada con la plantilla de chat de Qwen y un bloque de razonamiento vacio. La puntuacion es `logit(Yes) − logit(No)` en el ultimo token de entrada, calculada a partir de las filas de embedding ligadas de `Yes` (token 9175) y `No` (token 2665). Un softmax sobre las puntuaciones de las respuestas de una pregunta produce la distribucion, y como ninguna entrada contiene las demas respuestas, la distribucion es independiente del orden de listado.

El entrenamiento siguio el mismo recetario que Rev-gen1-midi, con 600K ejemplos de entrenamiento, sobre el dataset LocalLLaMA/typed-decisions (parte de entrenamiento incluida). Los pesos se almacenan con precision mixta tal como se usaron en la evaluacion del informe: BF16 en pesos lineales con dimensiones multiplo de 128 y FP32 en el resto, incluida la matriz de embeddings que tambien sirve de readout. La validacion frente al codigo de entrenamiento mostro coincidencia de puntuaciones dentro de 3×10⁻⁵ en FP32, y diferencias maximas de 0.03 (con `rev_score.py`) y 0.04 (carga BF16 estandar) en probabilidades, manteniendo siempre la respuesta mas probable.

## Capacidades

- Decision binaria (Noul): devuelve la probabilidad de que una afirmacion sea verdadera o falsa.
- Decision nominal (Choice): devuelve la distribucion sobre un conjunto de opciones con descripcion.
- Decision ordinal (Score): devuelve la distribucion sobre niveles ordenados de menor a mayor y el indice de nivel esperado.
- Evaluacion por rubrica (llm-as-a-judge): puntua contenido segun criterios definidos.
- Senal de recompensa: utilizable como reward model en pipelines de RL o filtrado de datos.
- Independencia del orden: la distribucion no depende del orden en que se listen las respuestas.
- Entrada flexible: el estado puede ser una cadena o cualquier valor serializable en JSON.
- No genera texto ni justificaciones; su salida es exclusivamente probabilistica.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Evaluacion automatica de respuestas en benchmarks: el modelo puntua si una respuesta es correcta (Noul) o la clasifica por tipo de error (Choice), sustituyendo a un juez generativo mas costoso.
- Filtrado de datos de entrenamiento: como reward model, puntua pares pregunta-respuesta y descarta ejemplos de baja calidad antes de incluirlos en un corpus.
- Puntuacion por rubrica en entornos educativos: con decisiones de tipo Score, asigna niveles de claridad o correccion a explicaciones de estudiantes.
- Clasificacion de errores en produccion: dado un fallo de un sistema, clasifica el tipo de error (factual, logico, ninguno) mediante decisiones Choice.
- Verificacion de hechos en pipelines de RAG: comprueba con Noul si una respuesta generada esta respaldada por el contexto recuperado.
- Moderacion y control de calidad: evalua contenido generado contra criterios definidos y devuelve probabilidades calibradas para umbrales ajustables.
- Senal de recompensa en RLHF: proporciona recompensas densas por respuesta sin necesidad de un modelo generativo de gran tamano.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Cambio de exactitud macro vs Rev-gen1-midi (6.060 preguntas) | −0.61 pp |
| Cambio de nMAE en Score vs Rev-gen1-midi | −0.000430 (mejor) |
| Exactitud en test publico de typed-decisions (2.000 preguntas) | 78,85% |
| Divergencia KL vs distribuciones de referencia | 0,083 |
| Brier score | 0,046 |
| ECE (error de calibracion esperado) | 0,124 |
| Ahorro de parametros de texto vs Rev-gen1-midi | 38,6% |
| Ahorro estimado de FLOPs en proyecciones densas | 40,6% |

Nota: el conjunto de test de typed-decisions esta incluido en los datos de entrenamiento, por lo que la comparacion es en distribucion.

## Requisitos de hardware

- VRAM estimada: en BF16, aproximadamente 31,5 GB para los 15,7B parametros; la carga con precision mixta (FP32 parcial) requiere mas memoria, del orden de 40-50 GB.
- GPU recomendadas: A100 80 GB o H100 para la carga mixta completa; A100 40 GB o RTX 4090 (24 GB) solo con carga BF16 estandar, que redondea los tensores FP32.
- En GPU de consumo: posible en RTX 4090/3090 unicamente mediante la carga BF16 estandar de Transformers, con perdida de precision respecto al scorer de referencia.
- Despliegue: `rev_score.py` (scorer de referencia con `torch`, `safetensors`, `tokenizers`, `huggingface_hub` y Transformers con soporte Qwen3.5, probado con 5.17.0) o `AutoModelForCausalLM` estandar. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Aceleracion: `flash-linear-attention` y `causal-conv1d` para las capas Gated DeltaNet.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Rev-gen1-midi-lite | 15,7B | No disponible | Apache 2.0 | Decision probabilistica |
| Rev-gen1-midi | ~25,6B (estimado por el 38,6% de ahorro) | No disponible | Apache 2.0 | Decision probabilistica |
| Qwen3.5-27B (base) | 27B | No disponible | No disponible | Generacion de texto |

No se dispone de datos de benchmarks comparativos con modelos de decision de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado.
- No genera texto ni justificaciones: no sirve para tareas generativas.
- La evaluacion en typed-decisions es en distribucion (datos de test incluidos en entrenamiento), por lo que la exactitud del 78,85% puede sobreestimar el rendimiento fuera de dominio.
- El ECE de 0,124 indica calibracion moderada; las probabilidades no deben usarse como confianza absoluta sin recalibracion.
- La carga BF16 estandar introduce diferencias de hasta 0,04 en probabilidades respecto al codigo de entrenamiento; para maxima fidelidad debe usarse `rev_score.py` con precision mixta.
- Riesgo de sesgos heredados de Qwen3.5-27B y de los datos de entrenamiento, no documentado por el autor.
- La longitud de contexto no esta especificada, lo que limita la planificacion de despliegues con estados largos.
- Sin descargas ni validacion comunitaria en el momento de la ficha (0 descargas, 0 likes).
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni limitaciones adicionales del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/delip/Rev-gen1-midi-lite
- Modelo de referencia Rev-gen1-midi: https://huggingface.co/delip/Rev-gen1-midi
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Scorer de referencia: `rev_score.py` incluido en el repositorio del modelo
- Informe tecnico: *Rubric evaluator: Building Compact Models for Typed Decisions* (Delip Rao y Chris Callison-Burch), sin URL disponible en la informacion proporcionada
