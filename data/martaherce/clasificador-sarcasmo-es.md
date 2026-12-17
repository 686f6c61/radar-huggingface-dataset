# martaherce/clasificador-sarcasmo-es

## Resumen

`martaherce/clasificador-sarcasmo-es` es un modelo de clasificación de texto en español desarrollado por la autora Marta Herce como parte de una práctica académica del Máster en Procesamiento del Lenguaje y Aplicaciones de la Inteligencia Artificial a la Lingüística de la Universidad de La Rioja. Se trata de un fine-tuning del modelo preentrenado en español Electricidad (`mrm8488/electricidad-base-discriminator`), de arquitectura ELECTRA, que resuelve una tarea de clasificación binaria: determinar si un texto en español contiene sarcasmo (`SARCASTICO`, etiqueta 1) o no (`NO_SARCASTICO`, etiqueta 0).

El modelo parte de una base ELECTRA de aproximadamente 110 millones de parámetros y se ha ajustado sobre una muestra estratificada de 1500 ejemplos de entrenamiento y 500 de validación extraídos del dataset `Ernesto-1997/Sarcastic_spanish_dataset` (19 096 ejemplos originales). La motivación declarada por la autora es la dificultad observada en clasificadores de reseñas cinematográficas para interpretar comentarios irónicos, un problema recurrente en análisis de sentimiento.

Su relevancia es limitada pero ilustrativa: demuestra que un fine-tuning ligero sobre ELECTRA en español puede separar sarcasmo de texto literal con una accuracy del 82 % en validación, superando en 21,2 puntos porcentuales a la línea base mayoritaria (60,8 %). Es un modelo experimental y académico, no un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (transformer encoder, discriminador) |
| Parametros totales | 109.852.418 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | espanol (campo `language: es` en la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | mrm8488/electricidad-base-discriminator |
| Tarea | Clasificacion binaria de texto (text-classification) |
| Etiquetas | 0 = NO_SARCASTICO, 1 = SARCASTICO |
| Tamano del repositorio | 0,4 GB |
| Libreria | transformers |
| Descargas | 28 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de ELECTRA, un transformer encoder con entrenamiento de tipo discriminador (deteccion de tokens reemplazados), sobre `mrm8488/electricidad-base-discriminator`, un checkpoint preentrenado en espanol. La cabeza de clasificacion produce dos logits correspondientes a las etiquetas `NO_SARCASTICO` y `SARCASTICO`.

El entrenamiento se realizo en Google Colab sobre CPU con la libreria Transformers, partiendo del dataset `Ernesto-1997/Sarcastic_spanish_dataset`. Tras eliminar duplicados en validacion y un texto compartido entre entrenamiento y validacion, se selecciono una muestra estratificada de 1500 ejemplos de entrenamiento (900 no sarcasticos, 600 sarcasticos) y 500 de validacion (304 no sarcasticos, 196 sarcasticos). Los hiperparametros fueron: tasa de aprendizaje 5e-05, batch size 8 en entrenamiento y evaluacion, optimizador AdamW Torch con betas (0.9, 0.999) y epsilon 1e-08, planificador lineal, semilla 42 y una unica epoca. El entrenamiento completo duro aproximadamente 12 minutos y 24 segundos, con una perdida media de entrenamiento de 0,5575. No se aplicaron tecnicas de RLHF, DPO ni decodificacion especulativa; es un ajuste supervisado clasico.

## Capacidades

- Clasificacion binaria de texto en espanol: devuelve la probabilidad de que un texto sea sarcastico o no.
- Deteccion de sarcasmo en textos cortos y medios, orientada a comentarios y resenas.
- Salida compatible con el pipeline `text-classification` de Hugging Face (`endpoints_compatible`).
- Uso mediante `AutoModelForSequenceClassification` y `AutoTokenizer` de Transformers.
- No dispone de generacion de texto, razonamiento multi-paso, tool calling, function calling, agentes, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al espanol; no hay evidencia de soporte para otros idiomas.
- No hay etiquetas think ni modos de razonamiento extendido.

## Casos de uso

- Moderacion de comentarios en comunidades online: el modelo puede prefiltrar comentarios potencialmente ironicos o sarcasticos en foros y redes sociales en espanol, marcandolos para revision humana antes de aplicar reglas de moderacion.
- Analisis de sentimiento en resenas de productos o cine: permite separar resenas literales de resenas ironicas que, de otro modo, invertirian la polaridad del sentimiento detectado por un clasificador estandar.
- Enriquecimiento de datasets de opinion: util para etiquetar automaticamente grandes volumenes de texto en espanol con una senal adicional de sarcasmo antes de entrenar modelos de analisis de sentimiento.
- Sistemas de atencion al cliente: como filtro previo para detectar clientes que expresan frustracion de forma ironica, permitiendo escalar la conversacion a un agente humano con contexto adicional.
- Investigacion linguistica: como herramienta de anotacion asistida en estudios sobre pragmatica, ironia y sarcasmo en corpus en espanol.
- Deteccion de discurso toxico encubierto: el sarcasmo suele acompanar ataques indirectos; el clasificador puede servir como senal auxiliar en pipelines de moderacion junto a modelos de toxicidad.
- Prototipado academico: base para experimentos de fine-tuning adicional con datasets mas grandes o para comparar arquitecturas en tareas de pragmatica computacional.

## Benchmarks y rendimiento

Los unicos resultados publicados corresponden al conjunto de validacion de 500 ejemplos de la muestra utilizada:

| Metrica | Valor |
|---|---|
| Accuracy (validacion) | 0,8200 |
| F1 (clase sarcastico) | 0,7783 |
| Validation loss | 0,4131 |
| Perdida media de entrenamiento | 0,5575 |
| Linea base mayoritaria (accuracy) | 0,6080 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) ni evaluacion sobre un conjunto de test independiente en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB solo para pesos (110 M de parametros x 4 bytes), mas overhead de activaciones y tokenizador; en la practica, menos de 1 GB para batch pequeno.
- VRAM estimada en fp16/bf16: aproximadamente 0,22 GB de pesos, con overhead total por debajo de 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente, incluidas GTX 1060 6 GB, RTX 3060, RTX 4090; tambien funciona en CPU, como demuestra el propio entrenamiento realizado en CPU en Google Colab.
- Cabe holgadamente en GPU consumer y en entornos sin GPU.
- Opciones de despliegue: pipeline `text-classification` de Transformers, `AutoModelForSequenceClassification`, servidores de inferencia compatibles con Transformers (por ejemplo, TGI o endpoints de Hugging Face), y exportacion a ONNX si se requiere. No se ha publicado soporte GGUF ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; al tratarse de un modelo ELECTRA base de 110 M de parametros, la inferencia es rapida en CPU y muy rapida en GPU, pero no hay cifras medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| martaherce/clasificador-sarcasmo-es | 109,85 M | no disponible | Clasificacion de sarcasmo en espanol | no disponible | Hugging Face, 28 descargas |
| mrm8488/electricidad-base-discriminator | ~110 M | no disponible | Modelo base preentrenado en espanol | no disponible | Hugging Face |
| BETO (dccuchile/bert-base-spanish-wwm-cased) | ~110 M | 512 tokens | Modelo base BERT en espanol | no disponible | Hugging Face |
| RoBERTa-base-bne (Plan TL) | ~125 M | 512 tokens | Modelo base en espanol | no disponible | Hugging Face |

La comparativa directa con otros clasificadores especificos de sarcasmo en espanol no esta disponible en la informacion proporcionada. Frente a los modelos base, este checkpoint aporta una cabeza de clasificacion especifica para sarcasmo, pero con un entrenamiento mucho mas limitado (una epoca, 1500 ejemplos) que otros fine-tunings publicados.

## Limitaciones y advertencias

- Entrenado sobre una muestra reducida: 1500 ejemplos de entrenamiento y 500 de validacion, frente a los 19 096 originales del dataset; la autora reconoce que usar el dataset completo podria mejorar el rendimiento.
- Entrenamiento de una sola epoca, lo que limita la convergencia del modelo.
- Sin evaluacion sobre un conjunto de test independiente: los resultados de 82 % de accuracy y 77,83 % de F1 corresponden solo a validacion y no garantizan generalizacion a otros dominios o registros.
- La deteccion de sarcasmo depende fuertemente del contexto conversacional, la relacion entre interlocutores y la entonacion, informacion que el modelo no recibe; esto provoca falsos positivos y falsos negativos sistematicos en textos ambiguos.
- Sesgos conocidos: no se han publicado analisis de sesgos; el dataset de origen puede estar sesgado hacia ciertos dominios (comentarios y resenas), lo que limitaria su rendimiento en otros generos textuales.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas confiadas (falsos positivos de sarcasmo) en textos literales con marcas ironicas.
- Licencia no disponible: no se especifica la licencia del modelo, por lo que no se puede confirmar el uso comercial; debe consultarse con la autora antes de cualquier despliegue en produccion.
- Modelo de caracter academico y experimental segun la propia model card; no se recomienda su uso en produccion sin validacion adicional.
- Soporte limitado al espanol; no hay evidencia de funcionamiento en otros idiomas.
- Longitud de contexto no especificada; al derivar de ELECTRA, es previsible que herede la ventana estandar del modelo base, pero no esta documentado en la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/martaherce/clasificador-sarcasmo-es
- Modelo base Electricidad: https://huggingface.co/mrm8488/electricidad-base-discriminator
- Dataset de entrenamiento: https://huggingface.co/datasets/Ernesto-1997/Sarcastic_spanish_dataset
- Universidad de La Rioja (contexto academico): https://www.unirioja.es/
