# baai-brain/braintoken-1221-monkey

## Resumen

BrainToken Monkey es un tokenizador neuronal de 783 millones de parametros desarrollado por BAAI (Beijing Academy of Artificial Intelligence) dentro de su grupo Brain-Inspired. Su funcion es convertir registros cerebrales de mono en tokens discretos, mediante cuantizacion vectorial con ocho codebooks, para su uso en el formato BrainMU 1.0. No es un modelo generativo de texto, sino un componente de extraccion de caracteristicas que permite tokenizar senales de EEG, iEEG, fMRI, trenes de spikes y eventos de calcio inferidos.

La relevancia del modelo radica en que unifica modalidades neurofisiologicas muy distintas bajo una misma representacion discreta: cada token agrupa ocho indices, uno por codebook, lo que facilita entrenar modelos posteriores sobre secuencias de tokens cerebrales de forma analoga a como se trabaja con tokens de lenguaje. Se publica bajo licencia Apache 2.0 y con pesos en safetensors en FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de 24 capas por componente, hidden size 1.024, 16 cabezas de atencion, con cuantizador vectorial de 8 codebooks |
| Parametros totales | 783.440.315 (783M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32) |
| Idiomas soportados | No disponible (modelo de senales neuronales, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (3,13 GB, FP32, media exponencial de los pesos) |

Desglose de parametros: encoder y capas de entrada 355.237.664; proyecciones pre y post-cuantizacion 10.862.528; ocho codebooks 262.144; decoder y capas de salida 417.077.979.

## Arquitectura y entrenamiento

El modelo combina un encoder y un decoder Transformer de 24 capas cada uno, con hidden size de 1.024 y 16 cabezas de atencion por capa. La entrada se organiza en parches: ocho sitios por cuatro bins para conteos de spikes o tasas de disparo; ocho electrodos por ocho muestras para EEG o iEEG; ocho celulas en un punto temporal para eventos de calcio; y bloques de 8 x 8 x 8 voxeles en dos frames BOLD o un conjunto de mapas a nivel de run para fMRI.

El encoder contextualiza cada parche y una proyeccion aprendida reduce su representacion a 64 valores. El cuantizador divide esos 64 valores en ocho grupos y empareja cada grupo con el vector mas cercano entre 4.096 de su codebook correspondiente. Los ocho indices resultantes constituyen un unico token. El decoder reconstruye la senal a partir de los tokens y sus posiciones.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Tokenizacion discreta de registros neuronales de mono en cinco modalidades: EEG, iEEG, fMRI, trenes de spikes y eventos de calcio inferidos.
- Codificacion y decodificacion de senales: el modelo expone `encode` y `decode` para transformar senales en tokens y reconstruirlas.
- Representacion unificada: las ocho modalidades comparten los mismos ocho codebooks, lo que permite tratar senales heterogeneas con un vocabulario comun.
- Manejo de parches multidimensionales adaptados a cada modalidad (sitios x bins, electrodos x muestras, celulas, voxeles).
- Conversion a unidades fisicas mediante `to_physical` tras la decodificacion.
- Soporte de mascaras en la decodificacion (`masks=window`, `tiled=True`).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Reconstruccion y compresion de registros de spikes: el modelo codifica matrices de conteos por bin (hasta 1.024 sitios x 120 bins) en secuencias de tokens y las reconstruye con `decode`, util para almacenar o transmitir registros de forma compacta.
- Preprocesado para modelos downstream de neurociencia: al convertir EEG, iEEG o fMRI en tokens discretos, se pueden entrenar modelos de lenguaje o transformers sobre secuencias cerebrales sin disenar encoders especificos por modalidad.
- Analisis multimodal de experimentos: al compartir codebooks entre modalidades, un mismo pipeline puede procesar spikes, EEG y fMRI de un mismo experimento en un espacio comun.
- Deteccion de patrones en senales de calcio: la tokenizacion de eventos de calcio por celula y punto temporal facilita tareas de clasificacion o segmentacion sobre datos de imagen de calcio.
- Investigacion en interfaces cerebro-maquina: la representacion tokenizada de actividad cortical (iEEG, spikes) sirve como entrada a decodificadores de intencion o de movimiento.
- Integracion en pipelines de extraccion de caracteristicas: el pipeline declarado es `feature-extraction`, por lo que el modelo puede usarse como extractor de embeddings o tokens dentro de un flujo mayor de analisis neurocientifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP32 ocupan aproximadamente 3,13 GB, por lo que se necesita al menos ese espacio mas el overhead de activaciones; no se dispone de cifras oficiales de VRAM pico.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo cabe en GPUs consumer con 8 GB o mas de VRAM en FP32, aunque no hay confirmacion oficial.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB o mas, aunque no se especifica.
- Opciones de despliegue: libreria `braintoken` (carga con `bt.load("monkey")` desde el Hub); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de tokenizacion neuronal en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta especializado en registros cerebrales de mono; no es un modelo de lenguaje ni de proposito general.
- No se dispone de informacion sobre sesgos, calidad de reconstruccion ni evaluacion cuantitativa.
- La longitud de contexto no esta documentada, lo que limita saber el maximo de tokens procesables de una vez.
- Los pesos se publican en FP32 (3,13 GB), lo que incrementa el coste de almacenamiento y memoria frente a versiones cuantizadas, que no se ofrecen.
- La libreria `braintoken` es especifica del proyecto; la integracion con frameworks estandar de inferencia no esta documentada.
- Aunque la licencia Apache 2.0 permite uso comercial, no hay informacion sobre restricciones adicionales de los datos de entrenamiento ni sobre el uso clinico o diagnostico.
- El numero de descargas y likes en el Hub es muy bajo (2 descargas, 0 likes), lo que indica un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/baai-brain/braintoken-1221-monkey
- Repositorio GitHub: https://github.com/BAAI-Brain-Inspired-Group/braintoken
- Coleccion de modelos BrainToken: https://huggingface.co/collections/baai-brain/braintoken-1221-6b267adf9fb1ac3abf066658
- Documentacion de la API Python: https://github.com/BAAI-Brain-Inspired-Group/braintoken/blob/main/docs/usage.md
- Guia de entradas: https://github.com/BAAI-Brain-Inspired-Group/braintoken/blob/main/docs/inputs.md
- Seccion de arquitectura: https://github.com/BAAI-Brain-Inspired-Group/braintoken#architecture
- Notebooks de ejemplo: https://github.com/BAAI-Brain-Inspired-Group/braintoken#notebooks
- Citacion: https://github.com/BAAI-Brain-Inspired-Group/braintoken#citation
