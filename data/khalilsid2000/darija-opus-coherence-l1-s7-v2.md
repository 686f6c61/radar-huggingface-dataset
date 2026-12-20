# KhalilSid2000/darija-opus-coherence-l1-s7-v2

## Resumen

`darija-opus-coherence-l1-s7-v2` es un modelo de traduccion automatica neuronal desarrollado por el usuario KhalilSid2000, obtenido mediante fine-tuning de `Helsinki-NLP/opus-mt-ar-en`. Se trata de un modelo Marian (transformer encoder-decoder) orientado a text2text-generation, con 76,4 millones de parametros, entrenado para tareas de traduccion relacionadas con darija (arabe marroqui) y coherencia textual, segun sugiere el nombre del repositorio.

El modelo parte de la arquitectura OPUS-MT de Helsinki-NLP, especializada en traduccion multilingue, y ha sido ajustado durante 10 epocas con un learning rate de 5e-05 y precision mixta nativa (AMP). En la evaluacion final alcanza una perdida de validacion de 1,7431, un ChrF de 49,51 y un BLEU de 32,04, lo que indica una calidad de traduccion razonable dentro del dominio de entrenamiento.

Es relevante porque los modelos OPUS-MT son ligeros y faciles de desplegar en entornos con recursos limitados, y este fine-tuning concreto apunta a un nicho poco cubierto: el tratamiento de darija y la coherencia en la salida de traduccion. Sin embargo, la model card esta practicamente vacia y no documenta el dataset de entrenamiento ni los idiomas exactos, lo que limita su evaluacion rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarianMT (transformer encoder-decoder seq2seq) |
| Parametros totales | 76.372.338 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo base: ar-en; nombre sugiere darija) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MarianMT de `Helsinki-NLP/opus-mt-ar-en`, un transformer encoder-decoder disenado para traduccion automatica neuronal, con 76,4 millones de parametros. El fine-tuning se realizo con el Trainer de Hugging Face usando AdamW (betas 0.9 y 0.999, epsilon 1e-08), scheduler lineal con 609 pasos de warmup, batch size de 32 tanto en entrenamiento como en evaluacion, semilla 7 y 10 epocas con precision mixta nativa (AMP).

El entrenamiento se ejecuto sobre 12.190 pasos totales (1.219 pasos por epoca). La perdida de entrenamiento descendio de 2,2717 en la epoca 1 a 0,7926 en la epoca 10, mientras que la perdida de validacion alcanzo su minimo en la epoca 5 (1,6970) y luego repunto ligeramente hasta 1,7431 en la epoca 10, lo que sugiere un inicio de sobreajuste en las ultimas epocas. El BLEU de validacion crecio de 23,80 a 32,04 y el ChrF de 41,19 a 49,51 a lo largo del entrenamiento. El dataset de entrenamiento no esta documentado en la model card (aparece como "None dataset").

## Capacidades

- Traduccion automatica neuronal de texto (seq2seq), orientada al par arabe/darija-ingles segun el modelo base.
- Generacion de texto condicionada a una secuencia de entrada (text2text-generation).
- Fine-tuning especifico para coherencia en la salida de traduccion, segun el nombre del checkpoint.
- Compatible con la libreria `transformers` y con endpoints de Hugging Face.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- No dispone de capacidades de vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no documentadas; el modelo base cubre arabe-ingles.

## Casos de uso

- Traduccion de contenido arabe/darija a ingles en volumen: el modelo puede procesar lotes de frases con batch size 32, adecuado para pipelines de traduccion masiva de articulos, redes sociales o comentarios.
- Normalizacion y coherencia de traducciones existentes: el fine-tuning orientado a coherencia permite usarlo como segunda pasada para corregir salidas incoherentes de otros sistemas de traduccion.
- Subtitulado y localizacion de contenido audiovisual: al ser un modelo ligero de 76 millones de parametros, puede desplegarse en servidores modestos para traducir subtitulos en tiempo casi real.
- Analisis de sentimiento y mineria de opiniones en darija: traduciendo primero al ingles, se habilita el uso de modelos de analisis de sentimiento entrenados en ingles sobre texto marroqui.
- Sistemas de atencion al cliente bilingues: integrado en un pipeline de chat, puede traducir mensajes de usuarios en darija a ingles para que un bot o agente los procese.
- Investigacion linguistica sobre darija: util como herramienta de preprocesamiento para corpus de arabe marroqui en estudios de traduccion automatica de bajos recursos.
- Generacion de datos paralelos sinteticos: puede emplearse para crear pares de frases darija-ingles que alimenten el entrenamiento de otros modelos.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card (conjunto de evaluacion) son los siguientes:

| Metrica | Valor |
|---|---|
| Loss (validacion) | 1,7431 |
| ChrF | 49,5111 |
| BLEU | 32,0398 |

Evolucion por epocas segun la model card:

| Epoca | Loss entrenamiento | Loss validacion | ChrF | BLEU |
|---|---|---|---|---|
| 1 | 2,2717 | 1,9983 | 41,1860 | 23,7979 |
| 2 | 1,8082 | 1,7864 | 44,8828 | 27,5159 |
| 3 | 1,5495 | 1,7179 | 46,6957 | 29,2477 |
| 4 | 1,3414 | 1,6974 | 47,6722 | 30,6852 |
| 5 | 1,2058 | 1,6970 | 49,0234 | 31,5455 |
| 6 | 1,0603 | 1,7048 | 49,3078 | 31,9007 |
| 7 | 0,9849 | 1,7158 | 49,1811 | 31,2819 |
| 8 | 0,9004 | 1,7306 | 49,4682 | 31,7520 |
| 9 | 0,8277 | 1,7352 | 49,3836 | 32,1702 |
| 10 | 0,7926 | 1,7431 | 49,5111 | 32,0398 |

El `model-index` del autor no incluye resultados adicionales (`results: []`). No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 300 MB para los pesos (76,4 millones de parametros), mas overhead de activaciones y tokenizador; en la practica, menos de 1 GB.
- VRAM estimada en FP16/BF16: aproximadamente 150-200 MB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU consumer y tambien en CPU: al ser un modelo de 76 millones de parametros, la inferencia en CPU es viable para cargas moderadas.
- Opciones de despliegue: `transformers` (pipeline de text2text-generation), servidores de inferencia compatibles con Hugging Face Endpoints, y potencialmente `llama.cpp` si se convierte a GGUF (no documentado). Tambien es posible exportarlo a ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada; con batch size 32 y hardware consumer se espera un throughput alto por el reducido tamano del modelo, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| darija-opus-coherence-l1-s7-v2 | 76,4 M | no disponible | BLEU 32,04 / ChrF 49,51 (validacion propia) | apache-2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-ar-en (base) | ~77 M | no disponible | no disponible en esta ficha | apache-2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-en-ar | ~77 M | no disponible | no disponible en esta ficha | apache-2.0 | Hugging Face |
| Otros fine-tunings OPUS-MT para darija | ~77 M | no disponible | no disponible | variable | Hugging Face |

La comparativa se limita a la familia OPUS-MT porque no se dispone de datos de benchmarks de alternativas en la informacion proporcionada. El modelo base `Helsinki-NLP/opus-mt-ar-en` es la referencia directa; este checkpoint anade un fine-tuning de 10 epocas orientado a coherencia y darija, con metricas de validacion declaradas por el autor.

## Limitaciones y advertencias

- La model card esta practicamente vacia: no documenta el dataset de entrenamiento, los idiomas exactos, la longitud de contexto ni el procedimiento de evaluacion detallado.
- El nombre sugiere un enfoque en darija, pero el modelo base es arabe-ingles; no hay confirmacion de que el fine-tuning cubra realmente darija ni de la direccion de traduccion.
- Riesgo de sobreajuste: la perdida de validacion empeora a partir de la epoca 5, lo que sugiere que las ultimas epocas no generalizan mejor.
- Riesgo de alucinacion en traduccion: como todo modelo seq2seq, puede generar traducciones fluidas pero incorrectas en dominios no vistos.
- Sesgos conocidos: no documentados; los modelos OPUS-MT heredan sesgos de los corpus paralelos de OPUS.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento no documentados.
- El repositorio ocupa 9,2 GB, muy por encima de lo esperado para 76 millones de parametros, lo que sugiere la presencia de checkpoints intermedios u otros artefactos; conviene revisar el contenido antes de desplegarlo.
- Solo 2 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion por la comunidad.
- No hay soporte documentado de tool calling, agentes ni capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/KhalilSid2000/darija-opus-coherence-l1-s7-v2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ar-en
- Documentacion de MarianMT en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/OPUS-MT
