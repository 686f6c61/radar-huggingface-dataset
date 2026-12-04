# bili-whale-filter/ritrieve-zh-v1-m2v

## Resumen

ritrieve-zh-v1-m2v es un modelo de embeddings estaticos en chino desarrollado por el proyecto bili-whale-filter, obtenido mediante destilacion del modelo denso richinfoai/ritrieve_zh_v1 (licencia MIT) con el framework Model2Vec de MinishLab. No es un modelo generativo: produce vectores de 256 dimensiones en precision float16 a partir de una matriz de embeddings de tokens de 21.026 entradas y una operacion de mean pooling seguida de normalizacion L2. El resultado es un artefacto de 10,27 MiB que se ejecuta integramente en CPU o incluso en el navegador, sin PyTorch ni GPU.

Su relevancia practica esta en el coste de inferencia: al eliminar el transformer y sustituirlo por una tabla de embeddings consultada por token, la latencia baja a orden de milisegundos y el consumo de memoria a decenas de megabytes. Esto lo hace adecuado para filtrado semantico en clientes ligeros, scripts de navegador y pipelines de recuperacion donde el presupuesto de computo es minimo. El modelo se publica como pieza compartida del proyecto bili-whale-filter, que lo combina con clasificadores ligeros alojados en el dataset bili-whale-filter-data.

La contrapartida es la habitual en embeddings estaticos: no modela contexto posicional ni interacciones entre tokens mas alla del promedio ponderado, por lo que su calidad en similitud semantica queda por debajo de un encoder denso completo. No se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Model2Vec StaticModel (mean pooling + normalizacion L2) |
| Parametros totales | 5.382.656 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo estatico sin ventana de atencion; procesa secuencias token a token) |
| Tipos de cuantizacion | float16 (pesos publicados); no se documentan otras variantes |
| Idiomas soportados | chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors, 10,27 MiB) + tokenizer.json (260,8 KB) |
| Dimension del embedding | 256 (PCA=256) |
| Vocabulario | 21.026 tokens WordPiece |
| Coeficiente SIF | 0,0001 |
| Modelo base | richinfoai/ritrieve_zh_v1 |

## Arquitectura y entrenamiento

El modelo no contiene capas transformer. Se compone de una unica matriz de embeddings de tokens de 21.026 x 256 en float16, consultada por cada token de la entrada; el vector de la frase se obtiene por mean pooling de los vectores de sus tokens, ponderacion SIF con coeficiente 0,0001 y normalizacion L2 final. Esta estructura corresponde al formato StaticModel de Model2Vec, pensado para inferencia sin dependencias de deep learning en tiempo de ejecucion.

El proceso de destilacion, reproducible con scripts/distill_model.py del repositorio bili-whale-filter, parte del SentenceTransformer richinfoai/ritrieve_zh_v1 y conserva sus capas densas de proyeccion (por ejemplo 2_Dense) antes de aplicar PCA hasta 256 dimensiones, la ponderacion SIF y la cuantizacion a float16. No se documentan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del corpus ni si hubo fases de RLHF o DPO; al tratarse de una destilacion de embeddings, esos pasos no aplican en el sentido habitual.

## Capacidades

- Generacion de embeddings de frases en chino para similitud semantica y recuperacion de informacion.
- Codificacion en CPU pura con latencia de milisegundos y sin PyTorch.
- Ejecucion en navegador: el userscript descarga tokenizer.json y model.safetensors, los cachea en IndexedDB y ejecuta la inferencia en cliente.
- Integracion con model2vec (StaticModel) y con sentence-transformers (SentenceTransformer).
- Vectores normalizados L2, aptos para busqueda por similitud coseno con indices vectoriales ligeros.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision ni audio: es exclusivamente un encoder de texto.
- Capacidad multilingue limitada al chino; no se documenta soporte para otras lenguas.

## Casos de uso

- Filtrado semantico en el navegador: el userscript de bili-whale-filter descarga los 10,27 MiB de pesos y ejecuta la codificacion en cliente, lo que permite clasificar o filtrar contenido sin enviar texto a un servidor.
- Deduplicacion y agrupacion de textos cortos en chino: con vectores de 256 dimensiones y similitud coseno se pueden agrupar comentarios o titulos casi identicos con un coste de CPU minimo.
- Recuperacion semantica en dispositivos de bajos recursos: el modelo cabe en decenas de megabytes de RAM y puede acompanar a un indice vectorial pequeno en entornos sin GPU.
- Prefiltrado en pipelines RAG: dado su bajo coste, sirve como primera etapa que reduce candidatos antes de un reranker denso mas caro.
- Moderacion y clasificacion de contenido en chino: combinado con los clasificadores ligeros de bili-whale-filter-data, permite puntuar textos por similitud con prototipos etiquetados.
- Etiquetado y busqueda en herramientas CLI: la CLI en Python del proyecto usa el modelo para busquedas semanticas locales sin instalar dependencias pesadas.
- Prototipado rapido de sistemas de recomendacion o busqueda en chino cuando no se dispone de GPU ni de presupuesto de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es exclusivamente en CPU (o en el hilo del navegador).
- Memoria RAM estimada: en torno a 10-20 MB para los pesos en float16 mas el overhead del tokenizador y del runtime.
- GPU recomendadas: ninguna; no aplica.
- Cabe en cualquier GPU consumer, pero no la necesita; tambien cabe en navegadores y entornos embebidos.
- Opciones de despliegue: model2vec (StaticModel.from_pretrained), sentence-transformers, userscript de navegador con IndexedDB, CLI en Python del proyecto bili-whale-filter.
- Latencia y throughput: no se documentan cifras concretas; la model card afirma inferencia en milisegundos en CPU y navegador, sin valores medidos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Licencia | Ejecucion |
|---|---|---|---|---|---|
| ritrieve-zh-v1-m2v | 5,38 M | 256 | no aplica (estatico) | MIT | CPU / navegador |
| richinfoai/ritrieve_zh_v1 (base) | no disponible | no disponible | no disponible | MIT | GPU / CPU con transformer |
| Otros Model2Vec destilados de encoders chinos | no disponible | variable | no aplica (estatico) | variable | CPU / navegador |

No se dispone de datos de rendimiento comparado entre estas alternativas en la informacion proporcionada; la comparacion se limita a parametros, dimension, licencia y modo de ejecucion.

## Limitaciones y advertencias

- Al ser un modelo estatico, no captura orden de palabras ni contexto: frases con los mismos tokens en distinto orden producen embeddings identicos o muy proximos.
- La calidad de similitud semantica es inferior a la del encoder denso del que se destila; la PCA a 256 dimensiones y la cuantizacion float16 introducen perdida adicional.
- Solo soporta chino; el rendimiento en otros idiomas no esta documentado y previsiblemente sera deficiente.
- No se han publicado evaluaciones cuantitativas (MTEB u otras), por lo que no hay evidencia publica de su calidad frente a alternativas.
- Riesgo de sesgos heredados del corpus de entrenamiento del modelo base richinfoai/ritrieve_zh_v1, no documentados.
- Uso comercial permitido por licencia MIT, tanto del modelo como del base; conviene conservar la atribucion a richinfoai/ritrieve_zh_v1 y a Model2Vec.
- El modelo tiene 30 descargas y 0 likes en el momento de la consulta: es un artefacto de proyecto con poca validacion externa, adecuado para experimentacion pero sin garantias de produccion a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bili-whale-filter/ritrieve-zh-v1-m2v
- Modelo base: https://huggingface.co/richinfoai/ritrieve_zh_v1
- Repositorio del proyecto: https://github.com/bili-whale-filter/bili-whale-filter
- Dataset de calibracion y clasificadores: https://huggingface.co/datasets/bili-whale-filter/bili-whale-filter-data
- Framework Model2Vec: https://github.com/MinishLab/model2vec
- Script de destilacion: https://github.com/bili-whale-filter/bili-whale-filter/blob/main/scripts/distill_model.py
