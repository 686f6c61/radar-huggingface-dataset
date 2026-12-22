# alphaedge-ai/mt5-base-smo-32768

## Resumen

mt5-base-smo-32768 es una version reducida de google/mt5-base, desarrollada por alphaedge-ai, especializada en el idioma samoano (codigo ISO 639-1: sm). Se ha obtenido mediante la tecnica de trimming (recorte de vocabulario), que elimina del tokenizador original los tokens poco frecuentes en el idioma objetivo, reduciendo el vocabulario de 250.112 a 32.768 tokens. Como consecuencia, el modelo pasa de 582.401.280 a 248.560.896 parametros, lo que representa una reduccion del 57,32% en tamano.

El modelo mantiene la arquitectura original de mT5 (transformer encoder-decoder text-to-text) y conserva los 256 tokens de byte fallback y los 100 tokens sentinela `<extra_id_N>` del vocabulario original. La reduccion del vocabulario disminuye la huella de memoria y acelera la inferencia, pero el modelo pierde capacidad para otros idiomas distintos del samoano, ya que los tokens eliminados no estaban relacionados con este.

Es relevante porque demuestra una estrategia practica para adaptar modelos multilingues masivos a un solo idioma con una fraccion del coste computacional, manteniendo un rendimiento esperado similar al modelo original en la lengua objetivo. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no especifica cuantizaciones publicadas) |
| Idiomas soportados | samoano (sm) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de google/mt5-base: un transformer encoder-decoder con atencion completa, disenado para tareas text-to-text y fill-mask. No se ha realizado un reentrenamiento desde cero; se trata de un proceso de trimming sobre el modelo base, en el que se reduce el vocabulario del tokenizador y se recortan las filas correspondientes de la matriz de embeddings y de la capa de salida.

El proceso de seleccion de tokens se realizo con 106.185 textos del dataset lbourdois/fineweb-2-trimming, filtrando por frecuencia en samoano. El vocabulario final conserva 32.768 tokens (una reduccion del 86,90% respecto al original), incluyendo los 256 tokens de byte fallback y los 100 tokens sentinela `<extra_id_N>`. No se dispone de informacion sobre datos de entrenamiento adicionales, RLHF, DPO ni innovaciones tecnicas mas alla del propio procedimiento de trimming.

## Capacidades

- Generacion de texto en samoano en tareas text-to-text (traduccion, resumen, respuesta a preguntas).
- Relleno de mascaras (fill-mask) en samoano, tarea declarada en el pipeline del modelo.
- Procesamiento de secuencias con los tokens sentinela `<extra_id_N>` heredados de mT5, utiles para tareas de denoising y span corruption.
- Capacidad multilingue muy limitada: el vocabulario recortado elimina tokens de otros idiomas, por lo que el rendimiento fuera del samoano es previsiblemente pobre.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, vision ni audio.
- No se documenta soporte de razonamiento multi-paso ni capacidades de codigo o matematicas especificas.

## Casos de uso

- Traduccion automatica samoano-ingles o samoano-otro idioma: el modelo puede usarse como base fine-tuneada para pares de traduccion con samoano, aprovechando que el vocabulario esta optimizado para esa lengua y el modelo es ligero (248M parametros).
- Relleno de mascaras en textos samoanos: aplicaciones de autocompletado, correccion o analisis linguistico donde se necesita predecir tokens enmascarados en un contexto dado.
- Clasificacion de texto samoano mediante fine-tuning: al ser un encoder-decoder pequeno, puede adaptarse con pocos recursos a tareas de clasificacion (sentimiento, topicos) en corpus samoanos.
- Investigacion linguistica y preservacion de lenguas: el modelo sirve como punto de partida para proyectos de NLP en lenguas de bajos recursos como el samoano, con un coste de inferencia reducido.
- Generacion de resumenes de documentos en samoano: tareas text-to-text con secuencias moderadas, donde el menor tamano del vocabulario reduce el coste de embeddings y la memoria.
- Despliegue en entornos con recursos limitados: al ocupar aproximadamente 2,0 GB el repositorio y tener 248M parametros, puede ejecutarse en GPU consumer o incluso CPU para inferencia por lotes en aplicaciones de nicho.
- Prototipado rapido de pipelines NLP para samoano: su compatibilidad con la libreria transformers y el formato safetensors facilita la integracion en experimentos sin necesidad de infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (248M parametros x 4 bytes), mas overhead de activaciones y tokenizador; en fp16/bf16, alrededor de 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas, aunque el modelo es demasiado pequeno para aprovechar GPUs de gama alta.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (incluso integradas con suficiente memoria compartida) y en CPU.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), potencialmente llama.cpp u Ollama si se convierte a GGUF (no documentado por el autor), y TGI/vLLM para servir el modelo (compatibilidad no verificada en la informacion disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-smo-32768 | 248.560.896 | no disponible | samoano | Apache 2.0 | Hugging Face |
| google/mt5-base | 582.401.280 | no disponible | multilingue (101 idiomas) | Apache 2.0 | Hugging Face |
| google/mt5-small | 300.000.000 (aprox.) | no disponible | multilingue | Apache 2.0 | Hugging Face |

El modelo trimmed es un 57,32% mas pequeno que google/mt5-base y tiene un vocabulario un 86,90% menor, a costa de perder cobertura multilingue. Frente a mt5-small, tiene parametros similares pero un vocabulario mucho mas reducido y especializado en samoano. No se dispone de datos de rendimiento comparativo en benchmarks.

## Limitaciones y advertencias

- El modelo solo es adecuado para samoano; su rendimiento en otros idiomas es previsiblemente pobre debido al recorte de vocabulario.
- Riesgo de alucinacion inherente a los modelos generativos de este tamano; no se han publicado evaluaciones de fidelidad.
- Sesgos conocidos: no documentados por el autor; al derivar de mT5, puede heredar sesgos del corpus original de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base google/mt5-base y del dataset utilizado.
- La longitud de contexto no esta documentada en la informacion disponible; mT5-base original soporta secuencias de hasta 512 tokens en configuracion estandar, pero no se confirma para esta version.
- No se documentan cuantizaciones publicadas ni compatibilidad verificada con servidores de inferencia como vLLM o TGI.
- El modelo tiene muy pocas descargas (8) y ningun like, lo que sugiere que no ha sido ampliamente validado por la comunidad.
- El pipeline declarado es fill-mask, aunque la arquitectura mT5 es text-to-text; la tarea principal puede requerir ajuste segun el caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-smo-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
