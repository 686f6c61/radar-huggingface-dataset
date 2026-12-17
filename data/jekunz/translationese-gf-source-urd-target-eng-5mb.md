# jekunz/translationese-gf-source-urd-target-eng-5mb

## Resumen

`translationese-gf-source-urd-target-eng-5mb` es un modelo de lenguaje de tipo GPT-2 (aproximadamente 125 millones de parametros y 512 tokens de contexto) desarrollado por Jenny Kunz (usuario `jekunz`). Forma parte de un estudio academico sobre "dialectos del translationese": el modelo se ha entrenado con 5 MB de texto en ingles que ha sido traducido automaticamente desde urdu (`urd`) mediante Gemma-3-27B, a partir del dataset FineTranslations (FineWeb-2 traducido al ingles).

El objetivo del modelo no es resolver una tarea de produccion, sino servir como objeto de estudio para investigar como las caracteristicas del texto traducido ("translationese") moldean el aprendizaje de modelos de lenguaje pequenos. El estudio compara modelos entrenados con traducciones procedentes de 24 idiomas fuente en distintos volumenes de datos (5 MB, 10 MB, 100 MB y 1 GB); esta variante concreta corresponde al tramo de 5 MB y al par urdu-ingles.

Es relevante ahora como evidencia empirica en lingüistica computacional sobre sesgos inducidos por datos traducidos, y como ejemplo reproducible de un setup "Goldfish" (tokenizador ingles de Goldfish y configuracion asociada) para experimentos controlados de entrenamiento. El propio autor lo describe explicitamente como un modelo de investigacion no destinado a aplicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2 (decoder-only, estilo Goldfish) |
| Parametros totales | 38.472.704 (metadatos del Hub; la model card indica ~125M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 4,6 GB |
| Tokenizador | SentencePiece (`tokenizer.model`, cargar con `sentencepiece`) |
| Libreria / pipeline | transformers / text-generation |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de tipo GPT-2, con configuracion y tokenizador ingleses del setup Goldfish. La longitud de contexto es de 512 tokens, coherente con un modelo pequeno orientado a experimentos controlados mas que a despliegue real.

El entrenamiento se realizo sobre 5 MB de texto en ingles obtenido por traduccion automatica desde urdu, generado con Gemma-3-27B a partir de FineTranslations (FineWeb-2 traducido al ingles). No se documentan en la informacion disponible detalles sobre numero total de tokens de entrenamiento, composicion exacta del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La innovacion principal no es arquitectonica sino metodologica: aislar el efecto del "translationese" de un idioma fuente concreto (urdu) manteniendo constante el volumen de datos y el setup de entrenamiento, de forma que las diferencias observadas entre modelos puedan atribuirse a las caracteristicas del texto traducido.

## Capacidades

- Generacion de texto autoregresiva en ingles, en el rango habitual de un modelo GPT-2 pequeno.
- Modelado de lenguaje y continuacion de texto condicionada por prompt.
- Capacidad teorica de razonamiento, codigo y matematicas limitada por el tamano (decenas de millones de parametros reales segun metadatos) y el contexto de 512 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: solo ingles; el urdu aparece unicamente como idioma fuente de las traducciones, no como idioma de inferencia.
- No se documentan capacidades especiales (modo thinking, vision, audio).

## Casos de uso

- Investigacion sobre translationese: comparar las salidas y las metricas de este modelo con las de modelos entrenados con traducciones de otros idiomas fuente (por ejemplo, aleman o frances) para medir el efecto del idioma de origen en el aprendizaje.
- Experimentos de linguistica computacional reproducibles: usar el modelo como linea base de 5 MB dentro de la matriz de 24 idiomas x 4 volumenes del estudio, replicando el pipeline del repositorio `dialects-translationese`.
- Analisis de sesgos inducidos por datos traducidos: evaluar si el modelo reproduce artefactos de traduccion (calcos sintacticos, distribuciones lexicas atipicas) en tareas controladas de generacion.
- Docencia y formacion: servir como ejemplo didactico de entrenamiento de un LM pequeno con tokenizador SentencePiece y pesos en safetensors.
- Pruebas de infraestructura de inferencia: validar pipelines de `transformers` o `text-generation-inference` con un modelo de baja huella de memoria antes de escalar a modelos mayores.
- Estudio de tokenizacion: analizar el comportamiento del tokenizador Goldfish ingles sobre texto traducido desde urdu, comparandolo con tokenizadores multilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 150 MB para los ~38,5 M de parametros de los metadatos; si se toma la cifra de ~125 M de la model card, alrededor de 500 MB. En fp16/bf16, aproximadamente la mitad.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GPU integrada con unos pocos GB de VRAM puede ejecutarlo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`), y conversion a GGUF para llama.cpp u Ollama si se desea.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; por el tamano, se espera baja latencia en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translationese-gf-source-urd-target-eng-5mb | 38,5 M (metadatos) / ~125 M (model card) | 512 | 5 MB ingles traducido desde urdu | no disponible | Hugging Face (jekunz) |
| GPT-2 small (OpenAI) | 124 M | 1024 | WebText en ingles | MIT (segun publicacion original) | Hugging Face, ampliamente disponible |
| Modelos del mismo estudio (otros idiomas fuente y volumenes) | mismo orden (~125 M) | 512 | 5 MB / 10 MB / 100 MB / 1 GB desde 24 idiomas | no disponible | Coleccion `translationese-english-models` de jekunz |

La comparativa con GPT-2 small es la mas directa por tamano y arquitectura; la diferencia clave es el corpus de entrenamiento (texto traducido desde urdu frente a texto nativo de WebText) y el contexto reducido a 512 tokens. Frente a los demas modelos del estudio, la unica variable que cambia es el idioma fuente o el volumen de datos.

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que no esta destinado a aplicaciones.
- Sesgos conocidos: al entrenarse con texto traducido automaticamente desde urdu, puede heredar artefactos de traduccion y sesgos del traductor (Gemma-3-27B) y del corpus FineWeb-2.
- Riesgo de alucinacion: alto en terminos relativos, dado el tamano reducido y el volumen de entrenamiento de solo 5 MB.
- Limitaciones de contexto: ventana de 512 tokens, insuficiente para tareas que requieran contexto largo.
- Limitaciones de idioma: solo ingles; no debe usarse para generar urdu ni otros idiomas.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no puede asumirse uso comercial permitido.
- Caveat para produccion: el numero de parametros de los metadatos del Hub (38,5 M) no coincide con los ~125 M indicados en la model card; conviene verificar la configuracion real antes de cualquier uso tecnico.
- El tokenizador requiere cargar `tokenizer.model` con `sentencepiece`, no el tokenizador por defecto de GPT-2.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/translationese-gf-source-urd-target-eng-5mb
- Coleccion del estudio: https://huggingface.co/collections/jekunz/translationese-english-models-6995af70f5e518cbb7ae25e0
- Codigo: https://github.com/jekunz/dialects-translationese
- Paper (ACL Anthology): https://aclanthology.org/2026.findings-emnlp.2272/
- Preprint (arXiv): https://arxiv.org/abs/2602.16469
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/finetranslations
