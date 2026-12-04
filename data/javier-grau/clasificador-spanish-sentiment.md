# Javier-grau/clasificador-spanish-sentiment

## Resumen

El modelo `clasificador-spanish-sentiment` es un clasificador binario de sentimiento para textos en castellano, desarrollado por el usuario Javier-grau como ejercicio de curso para el Master en Procesamiento del Lenguaje y Aplicaciones de la IA a la Linguistica de la Universidad de La Rioja. Se trata de un fine-tuning del modelo base `mrm8488/electricidad-base-discriminator`, un ELECTRA preentrenado en castellano, sobre el dataset `sepidmnorozy/Spanish_sentiment`, compuesto por resenas cortas de hoteles y alojamientos turisticos.

El modelo resuelve una tarea acotada: asignar a un texto la etiqueta `LABEL_0` (negativo) o `LABEL_1` (positivo). Con 109,85 millones de parametros, se situa en la categoria de modelos encoder de tamano base, adecuados para clasificacion de secuencias con bajo coste computacional. Su relevancia es limitada: el propio autor lo describe como un ejercicio de aprendizaje sin vocacion de produccion, y su utilidad real esta restringida al dominio de resenas turisticas y a contextos didacticos o de evaluacion de pipelines.

No se dispone de informacion sobre licencia, idiomas declarados ni arquitectura detallada mas alla de la derivada del modelo base ELECTRA. El repositorio ocupa 0,4 GB y acumula 18 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (encoder transformer, discriminador) |
| Parametros totales | 109.852.418 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | castellano (inferido del modelo base y del dataset; no declarado explicitamente) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `mrm8488/electricidad-base-discriminator`, un ELECTRA base preentrenado en castellano. ELECTRA utiliza un esquema de preentrenamiento con un discriminador que distingue tokens originales de tokens reemplazados por un generador, lo que suele ofrecer buena relacion calidad/coste en tareas de comprension de lenguaje. Sobre esta base se anade una cabeza de clasificacion para dos etiquetas.

El fine-tuning se realizo sobre el dataset `sepidmnorozy/Spanish_sentiment`, con 1.029 ejemplos de entrenamiento, 147 de validacion y 296 de test, durante 3 epocas, con learning rate 5e-5, batch size 64, optimizador AdamW fused, scheduler lineal y semilla 42. El dataset contiene resenas cortas de hoteles y alojamientos turisticos, con mas del 80 % de ejemplos positivos, lo que introduce un desbalanceo de clase considerable. No se documenta el uso de RLHF, DPO ni tecnicas de aumentacion de datos. La evaluacion reportada durante el entrenamiento se realizo sobre el split de test, lo que constituye una mala practica metodologica y puede inflar la estimacion de rendimiento.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en textos cortos en castellano.
- Especializado en el dominio de resenas de hoteles y alojamientos turisticos.
- Inferencia ligera: 109,85 millones de parametros permiten ejecucion en CPU o GPU de gama baja.
- Integracion directa con la libreria `transformers` mediante `pipeline("text-classification")`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo de razonamiento extendido ni etiquetas think.
- No soporta vision, audio ni otras modalidades.
- Capacidad multilingue no documentada; el modelo base es monolingue en castellano.

## Casos de uso

- Clasificacion de resenas turisticas: el modelo puede etiquetar resenas de hoteles como positivas o negativas para alimentar paneles de satisfaccion, aunque con la cautela de que su entrenamiento se limita a ese dominio y presenta sesgo hacia la clase positiva.
- Ejercicio didactico de fine-tuning: sirve como ejemplo reproducible de entrenamiento de un clasificador con `Trainer` de Hugging Face, util en cursos de PLN.
- Prototipado rapido de pipelines de analisis de sentimiento: permite montar una demo funcional con `pipeline("text-classification")` en pocas lineas, antes de sustituirla por un modelo de produccion.
- Filtrado preliminar de resenas en herramientas internas: puede usarse como primera pasada para separar resenas claramente positivas, dado que estas reciben puntuaciones superiores a 0,95.
- Benchmark de referencia en experimentos academicos: util como linea base para comparar con clasificadores mas robustos en trabajos de evaluacion.
- Pruebas de integracion en entornos de inferencia ligeros: por su tamano reducido, es adecuado para validar despliegues en CPU o en GPUs de gama baja con `transformers` y `safetensors`.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son los del conjunto de test (296 ejemplos) durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Loss (test) | 0,2583 |
| Accuracy (test) | 0,8682 |

Resultados por epoca reportados en la model card:

| Epoca | Validation loss | Accuracy |
|---|---|---|
| 1 | 0,4466 | 0,8243 |
| 2 | 0,3366 | 0,8243 |
| 3 | 0,2583 | 0,8682 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB solo para pesos; en fp16, en torno a 0,22 GB. Con overhead de activaciones y tokenizador, un entorno de 1-2 GB de RAM/VRAM es suficiente.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4090) o incluso CPU para lotes pequenos.
- Cabe holgadamente en GPU consumer y en entornos sin GPU.
- Opciones de despliegue: `transformers` (pipeline de text-classification), `safetensors` para carga directa, y potencialmente `ONNX` u `optimum` si se exporta (no documentado). No hay indicios de soporte nativo en vLLM, llama.cpp u Ollama, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput alto en GPU y aceptable en CPU para textos cortos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Javier-grau/clasificador-spanish-sentiment | 109,85 M | no disponible | Clasificacion binaria de sentimiento (resenas turisticas) | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~110 M | no disponible | Modelo base ELECTRA en castellano | no disponible en la informacion | Hugging Face |
| BETO (dccuchile/bert-base-spanish-wwm-cased) | ~110 M | 512 tokens (BERT base) | Modelo base BERT en castellano | no disponible en la informacion | Hugging Face |

La comparacion se limita al modelo base y a un encoder castellano de tamano equivalente; no se dispone de datos de rendimiento de alternativas en la misma tarea concreta para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo descrito por el autor como ejercicio de aprendizaje, no destinado a produccion.
- Entrenado exclusivamente con resenas de hoteles y alojamientos turisticos; su rendimiento en otros dominios (por ejemplo, critica de cine) es menor y menos fiable.
- Dataset de entrenamiento muy pequeno (1.029 ejemplos) y con mas del 80 % de ejemplos positivos, lo que provoca un sesgo claro hacia la clase positiva. Ejemplo documentado: la frase "Estoy muy decepcionado" se clasifica como positiva con puntuacion 0,59.
- Baja confianza en negativos: las frases negativas claras reciben puntuaciones cercanas a 0,5-0,6, mientras que las positivas superan 0,95.
- La evaluacion reportada se realizo sobre el split de test durante el entrenamiento, lo que constituye una fuga metodologica y puede sobreestimar el rendimiento real.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Idiomas y contexto maximo no declarados explicitamente; se asume castellano y contexto de modelo base, pero no esta verificado.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificaciones erroneas por desbalanceo y dominio limitado.
- No apto para decisiones automatizadas de alto impacto (moderacion, atencion al cliente en produccion) sin validacion adicional y reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Javier-grau/clasificador-spanish-sentiment
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
- Dataset de entrenamiento: https://huggingface.co/datasets/sepidmnorozy/Spanish_sentiment
