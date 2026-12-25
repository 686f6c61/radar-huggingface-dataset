# KhalilSid2000/darija-opus-coherence-l1-multi-conventions-s123-v2

## Resumen

El modelo `darija-opus-coherence-l1-multi-conventions-s123-v2` es un ajuste fino de traduccion automatica neuronal desarrollado por KhalilSid2000 a partir de Helsinki-NLP/opus-mt-ar-en. Se trata de un modelo Marian (arquitectura encoder-decoder de tipo transformer para traduccion) entrenado para la tarea text2text-generation, orientado a la traduccion entre darija (arabe marroqui) e ingles segun se deduce del nombre del identificador y del modelo base.

El ajuste se realizo con 76.372.338 parametros, un tamaño de repositorio de 0.3 GB y pesos en formato safetensors, compatible con la libreria transformers y con endpoints. El entrenamiento se ejecuto durante 10 epocas con un pico de BLEU de 31,5899 y chrF de 49,0313 en la evaluacion, aunque el autor no detalla el conjunto de datos ni la descripcion del modelo.

Es relevante como ejemplo de ajuste fino de bajo coste sobre un modelo de traduccion ya existente para un par linguistico de recursos limitados (arabe dialectal). No obstante, la documentacion publicada es minima y no permite validar el alcance real del entrenamiento ni sus condiciones de uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder para traduccion) |
| Parametros totales | 76.372.338 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el nombre del modelo indica darija; el modelo base es arabigo-ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Marian de Helsinki-NLP/opus-mt-ar-en, un transformer encoder-decoder disenado para traduccion automatica neuronal. El ajuste fino se realizo con el Trainer de Hugging Face (tag `generated_from_trainer`) con los siguientes hiperparametros: learning rate de 5e-05, batch de entrenamiento y evaluacion de 32, semilla 7, optimizador AdamW (betas 0.9 y 0.999, epsilon 1e-08), scheduler lineal con 609 pasos de warmup, 10 epocas y precision mixta Native AMP.

No se dispone de informacion sobre el conjunto de datos utilizado (la model card indica "None dataset" y deja "More information needed" en la descripcion y en los datos de entrenamiento). La evaluacion registra una perdida de validacion de 1,7228, con BLEU y chrF por epoca; el mejor valor de BLEU se alcanza en la epoca 6 (31,9395) y el mejor chrF en la epoca 6 (49,2715), con una ligera degradacion posterior hasta la epoca 8 (BLEU 31,5899, chrF 49,0313). No consta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Traduccion automatica de texto en la direccion o direcciones entrenadas sobre el modelo base arabe-ingles, con especializacion declarada en darija segun el nombre del identificador.
- Generacion de texto secuencia a secuencia (text2text-generation).
- Comprension y generacion de textos en arabe e ingles heredada del modelo base (no verificable con los datos publicados).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte para agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue adicional mas alla del par heredado.
- No se documentan capacidades especiales como modo de razonamiento, vision o audio.

## Casos de uso

- Traduccion de comunicaciones de clientes en darija al ingles: el modelo puede utilizarse en un pipeline de atencion al cliente para traducir mensajes escritos en arabe marroqui y dirigirlos a equipos angloparlantes, aprovechando su ajuste sobre el par arabe-ingles.
- Localizacion de contenidos digitales: traduccion de descripciones de producto, resenas o publicaciones en redes sociales del dialecto marroqui al ingles en plataformas de comercio electronico.
- Subtitulado y transcripcion multilingue: integracion en un flujo previo de reconocimiento de voz para generar subtitulos en ingles a partir de audio en darija.
- Analisis de opinion en redes sociales: traduccion de comentarios en dialecto para alimentar modelos de clasificacion de sentimiento o de topicos entrenados en ingles.
- Apoyo a la investigacion linguistica: generacion de referencias de traduccion para estudios comparativos entre darija y ingles, siempre con revision humana dado el escaso detalle de entrenamiento.
- Prototipado idiomatico en entornos de bajo coste: al tratarse de un modelo de 76 millones de parametros y 0,3 GB, puede desplegarse en CPU o en GPUs modestas para pruebas de concepto de traduccion antes de escalar a modelos mayores.
- Moderacion de contenidos: traduccion automatizada al ingles de mensajes en dialecto para aplicar filtros de contenido entrenados en ingles, con umbrales de confianza conservadores.

## Benchmarks y rendimiento

Los resultados publicados por el autor en la model card son los siguientes (evaluacion declarada por el autor, no verificada de forma independiente):

| Epoca | Step | Validation loss | chrF | BLEU |
|---|---|---|---|---|
| 1.0 | 1219 | 2.0051 | 41.1485 | 23.0871 |
| 2.0 | 2438 | 1.7864 | 44.7198 | 27.4648 |
| 3.0 | 3657 | 1.7143 | 46.9415 | 29.5330 |
| 4.0 | 4876 | 1.6961 | 47.5695 | 30.6089 |
| 5.0 | 6095 | 1.6892 | 48.4819 | 30.8784 |
| 6.0 | 7314 | 1.6942 | 49.2715 | 31.9395 |
| 7.0 | 8533 | 1.7103 | 49.2421 | 31.0222 |
| 8.0 | 9752 | 1.7228 | 49.0313 | 31.5899 |

El bloque model-index del autor no declara resultados adicionales (lista `results` vacia). No se han publicado resultados de MMLU, HumanEval, GSM8K ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,31 GB solo de pesos (76,37 millones de parametros), mas activaciones y memoria de trabajo; en la practica suele requerir entre 0,5 y 1 GB segun la longitud de secuencia.
- VRAM estimada en fp16/bf16: aproximadamente 0,15 GB de pesos; cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPUs recomendadas: no disponible; el modelo es lo bastante pequeño para ejecutarse en tarjetas consumer como RTX 3060, RTX 4070 o RTX 4090, y tambien en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 2 GB o mas, y en CPU con latencia aceptable para uso por lotes.
- Opciones de despliegue: transformers (libreria declarada), con soporte de endpoints segun los tags del Hub; vLLM, llama.cpp, Ollama y TGI no estan documentados como compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| darija-opus-coherence-l1-multi-conventions-s123-v2 | 76.372.338 | no disponible | apache-2.0 | Hugging Face (4 descargas) | Ajuste fino de opus-mt-ar-en, BLEU 31,5899 en la evaluacion del autor |
| Helsinki-NLP/opus-mt-ar-en | no disponible | no disponible | CC-BY-4.0 (segun el repositorio base) | Hugging Face | Modelo base oficial de traduccion arabe-ingles |
| Helsinki-NLP/opus-mt-es-ar | no disponible | no disponible | CC-BY-4.0 (segun el repositorio base) | Hugging Face | Alternativa del mismo ecosistema Marian para otro par linguistico |
| Modelos Marian ajustados para darija de otros autores | no disponible | no disponible | no disponible | Hugging Face | No disponible informacion detallada para comparar |

No se conocen modelos comparables directos con datos verificables en la informacion proporcionada; la comparativa se limita a la familia Opus-MT de Helsinki-NLP.

## Limitaciones y advertencias

- La model card no describe el conjunto de datos de entrenamiento ni la direccion exacta de traduccion; la especializacion en darija solo se puede inferir del nombre del identificador.
- Los resultados de BLEU y chrF proceden del autor y no han sido verificados de forma independiente; el aviso de la model card indica que aun requiere revision y esta el texto "More information needed" en la descripcion, casos de uso y datos de entrenamiento.
- Riesgo de alucinacion en traduccion no evaluado; al ser un modelo de traduccion secuencia a secuencia, errores de fidelidad son posibles en frases largas o con vocabulario dialectal escaso.
- La vocabulario del tokenizador del modelo base puede cubrir mal la darija escrita en alfabeto arabe, lo que puede degradar la calidad.
- El idioma y la direccion de traduccion no estan documentados en las etiquetas del modelo; no se recomienda su uso en produccion sin una evaluacion propia.
- Licencia apache-2.0: permite uso comercial con atribucion, pero la ausencia de documentacion sobre datos de entrenamiento impide confirmar que no existan restricciones derivadas del corpus.
- Solo 4 descargas y 0 likes en el Hub: no hay evidencia de uso comunitario ni de validacion por terceros.
- La perdida de validacion se degrada ligeramente a partir de la epoca 6, lo que sugiere sobreajuste en las ultimas epocas; conviene evaluar el checkpoint de la epoca 6 si se dispone de el.

## Enlaces

- Hugging Face: https://huggingface.co/KhalilSid2000/darija-opus-coherence-l1-multi-conventions-s123-v2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ar-en
- Repositorio del perfil del autor: https://huggingface.co/KhalilSid2000
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la busqueda web disponible.
