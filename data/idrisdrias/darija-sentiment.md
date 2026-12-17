# idrisdrias/darija-sentiment

## Resumen

`idrisdrias/darija-sentiment` es un modelo de clasificacion de sentimiento en tres clases (negativo, neutro, positivo) para darija argelina, es decir, arabe dialectal de Argelia. Lo desarrolla el usuario de Hugging Face idrisdrias y se obtiene mediante fine-tuning de `alger-ia/dziribert`, un BERT preentrenado especificamente para dialecto argelino, sobre comentarios de YouTube en escritura arabe.

El modelo resuelve una tarea de nicho: el analisis de sentimiento en un dialecto arabe con escasa cobertura en los modelos multilingues generalistas. Con 124,4 millones de parametros, una ventana de contexto tipica de BERT y pesos disponibles en safetensors, ONNX y una version cuantizada de 8 bits, puede ejecutarse en navegador con Transformers.js, lo que facilita su integracion en demos y aplicaciones web ligeras.

Su relevancia actual radica en que demuestra que un modelo pequeño y especializado supera a alternativas genericas como AraBERT o a clasicos TF-IDF + regresion logistica en el dominio argelino, con un macro-F1 de 0,7970 en su conjunto de test interno y de 0,5845 en el conjunto externo AfriSenti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), fine-tuning de `alger-ia/dziribert` |
| Parametros totales | 124.443.651 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la model card; corresponde a la del modelo base DziriBERT) |
| Tipos de cuantizacion | ONNX cuantizado de 8 bits (`onnx/model_quantized.onnx`); pesos completos en safetensors |
| Idiomas soportados | ar (arabe), arq (darija argelina) |
| Licencia | no disponible |
| Formato de pesos | safetensors, ONNX (incluida version cuantizada de 8 bits) |
| Libreria | transformers.js |
| Tarea | text-classification (sentiment-analysis) |
| Tamano del repositorio | 2,7 GB |
| Modelo base | alger-ia/dziribert |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 124,4 millones de parametros obtenido por fine-tuning de `alger-ia/dziribert`, un modelo preentrenado sobre texto en dialecto argelino. La cabeza de clasificacion produce tres etiquetas: negativo, neutro y positivo. No se trata de un modelo generativo ni de un MoE: es un clasificador de secuencia completo, con la longitud de contexto heredada del modelo base (no detallada en la informacion disponible).

Los datos de entrenamiento proceden del conjunto *Algerian Dialect* de Z. Benmounah y A. Boulesnane (Mendeley Data, doi:10.17632/zzwg3nnhsz.2, CC BY 4.0), que originalmente tiene cinco clases y se remapea a tres: muy negativo y negativo pasan a negativo, positivo y muy positivo pasan a positivo. El test interno corresponde al 10 % de los comentarios, extraidos de videos nunca vistos en entrenamiento. Como evaluacion externa se emplea el conjunto de test de darija argelina de AfriSenti (SemEval-2023 Task 12, CC BY 4.0), con 958 tuits. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo esperable en un clasificador.

## Capacidades

- Clasificacion de sentimiento en tres clases (negativo, neutro, positivo) sobre texto en darija argelina.
- Procesamiento de texto en escritura arabe, principalmente comentarios de YouTube bajo videos de noticias.
- Ejecucion en navegador mediante Transformers.js con el modelo ONNX cuantizado de 8 bits.
- Inferencia local en CPU o GPU sin dependencia de APIs externas.
- Integracion sencilla con las pipelines de Hugging Face (`pipeline("text-classification", ...)`).
- No dispone de generacion de texto, razonamiento multi-paso, tool calling, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Moderacion de comentarios en plataformas de video: el modelo permite filtrar automaticamente comentarios negativos en darija argelina bajo videos de noticias, aprovechando que fue entrenado precisamente con ese tipo de texto.
- Analisis de opinion en redes sociales argelinas: clasificacion de tuits y comentarios para medir la percepcion publica de marcas, eventos o figuras politicas, con la advertencia de que el rendimiento cae en dominios distintos al de entrenamiento (macro-F1 de 0,5845 en AfriSenti).
- Demo interactiva en navegador: la version ONNX de 8 bits permite ofrecer un analizador de sentimiento en una pagina web sin servidor, como el Space publicado por el autor.
- Enriquecimiento de datasets de investigacion: etiquetado automatico de grandes volumenes de comentarios en darija para construir corpus anotados o prefiltrar datos antes de una revision humana.
- Monitorizacion de campanas de marketing en Argelia: seguimiento de la reaccion del publico a lanzamientos o promociones en canales donde predomina la escritura arabe.
- Sistemas de atencion al cliente con enrutamiento por sentimiento: deteccion de clientes insatisfechos en conversaciones en darija para priorizar su atencion, siempre que el texto use escritura arabe y no Arabizi.
- Investigacion en PLN de dialectos arabes: linea base reproducible para comparar con AraBERT, DziriBERT o clasificadores clasicos en tareas de sentimiento argelino.

## Benchmarks y rendimiento

Resultados publicados en la model card. Test interno: 10 % de los comentarios, de videos no vistos en entrenamiento. AfriSenti: 958 tuits argelinos de un conjunto externo.

| Modelo | Validation macro-F1 | Test macro-F1 | Test accuracy | AfriSenti macro-F1 |
|---|---|---|---|---|
| TF-IDF + regresion logistica | 0,7614 | 0,7598 | 0,7795 | 0,4584 |
| DziriBERT (este modelo) | 0,8045 | 0,7970 | 0,8166 | 0,5845 |
| AraBERT | 0,7927 | 0,7776 | 0,8012 | 0,5760 |

La version cuantizada de 8 bits obtiene 0,5876 de macro-F1 en AfriSenti, ligeramente por encima del modelo completo (0,5845) segun la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5 GB en fp32 para los 124,4 millones de parametros, y aproximadamente 0,15 GB con la version ONNX cuantizada de 8 bits.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) ejecuta la inferencia con holgura. En entornos de servidor, A100 o H100 son innecesarias para este tamano.
- Cabe en GPU consumer y tambien en CPU, e incluso en navegador mediante Transformers.js.
- Opciones de despliegue: Transformers.js (navegador y Node.js), pipeline de Hugging Face con PyTorch, ONNX Runtime. No se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI, que no son adecuadas para un clasificador BERT de este tamano.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Test macro-F1 (interno) | AfriSenti macro-F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| idrisdrias/darija-sentiment | 124,4 M | no disponible | 0,7970 | 0,5845 | no disponible | Hugging Face, ONNX, Transformers.js |
| AraBERT (fine-tuned) | no disponible | no disponible | 0,7776 | 0,5760 | no disponible | Hugging Face |
| TF-IDF + regresion logistica | no aplica | no aplica | 0,7598 | 0,4584 | no disponible | implementacion propia |
| DziriBERT (base sin fine-tuning de sentimiento) | no disponible | no disponible | no aplica | no aplica | no disponible | Hugging Face (`alger-ia/dziribert`) |

El modelo supera a AraBERT y al clasificador clasico tanto en el test interno como en el conjunto externo AfriSenti, con una ventaja mas marcada en el dominio externo (0,5845 frente a 0,5760 y 0,4584).

## Limitaciones y advertencias

- Entrenado mayoritariamente con comentarios de YouTube en escritura arabe bajo videos de noticias; se espera un rendimiento inferior en darija escrita en caracteres latinos (Arabizi).
- Peor desempeno en sarcasmo y en temas muy distintos a los del entrenamiento, como refleja la caida de macro-F1 de 0,7970 a 0,5845 al pasar al conjunto externo AfriSenti.
- No debe usarse para tomar decisiones sobre personas individuales, segun advierte la propia model card.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar si el uso comercial esta permitido; conviene verificarla antes de desplegarlo en produccion.
- La longitud de contexto no esta documentada en la ficha; depende del modelo base DziriBERT.
- El modelo solo cubre tres clases de sentimiento y no ofrece puntuaciones de confianza calibradas ni explicaciones.
- No se han documentado sesgos especificos, pero al entrenarse con comentarios de noticias puede heredar el sesgo tematico y editorial de esa fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/idrisdrias/darija-sentiment
- Modelo base DziriBERT: https://huggingface.co/alger-ia/dziribert
- Demo en navegador (Space): https://huggingface.co/spaces/idrisdrias/darija-sentiment-analyzer
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- Dataset *Algerian Dialect* (Benmounah y Boulesnane, Mendeley Data): doi:10.17632/zzwg3nnhsz.2
- AfriSenti, SemEval-2023 Task 12: no se proporciona URL directa en la informacion disponible
