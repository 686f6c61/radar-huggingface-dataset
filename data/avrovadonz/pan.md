# AvrovaDonz/Pan

## Resumen

Pan es un modelo de traduccion automatica neuronal (NMT) desarrollado por AvrovaDonz, disenado especificamente para traducir de ingles a chino simplificado en dispositivos locales con CPU. Con 11,5 millones de parametros unicos, se posiciona como una alternativa ultraligera frente a los grandes modelos multilingues, priorizando la eficiencia en inferencia sobre la versatilidad general.

La arquitectura, denominada `DeepThinNMT`, combina un codificador de 10 capas con un decodificador de una sola capa basado en SSRU (Simple Recurrent Unit) con atencion cruzada y cache KV. El modelo utiliza una ventana de contexto maxima de 192 tokens y un vocabulario compartido de 16.384 tokens mediante SentencePiece Unigram, lo que permite un despliegue sencillo con solo PyTorch y SentencePiece como dependencias.

Su relevancia actual radica en la combinacion de un tamano minimo (46 MB en FP32), una licencia permisiva con clausula restrictiva especifica (WTFPLNC v1, que incluye una clausula "No Claude"), y un enfoque claro en inferencia en CPU sin GPU. El modelo se distribuye como un checkpoint congelado (`mix-v1`) entrenado durante 24.000 pasos sobre 380.000 lineas de corpus mixto, con resultados publicados en FLORES-200 dev.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepThinNMT: 10 capas de codificador + 1 capa de decodificador SSRU con atencion cruzada y cache KV |
| Parametros totales | 11.541.248 (parametros unicos) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 192 tokens (longitud maxima de frase fuente y de generacion) |
| Tipos de cuantizacion | FP32 (pesos EMA); no se distribuyen versiones cuantizadas |
| Idiomas soportados | Ingles (`eng_Latn`) como origen, chino simplificado (`zho_Hans`) como destino |
| Licencia | WTFPLNC v1 (con clausula "No Claude") |
| Formato de pesos | PyTorch `.pt` (weights-only, FP32 EMA) |
| Dimension de modelo | d_model=256, d_ff=512, n_heads=4, qk_norm=true |
| Vocabulario | 16.384 tokens (SentencePiece Unigram compartido) |
| Tamano del repositorio | 0,0 GB (46 MB de checkpoint principal) |

## Arquitectura y entrenamiento

`DeepThinNMT` es una arquitectura de traduccion neuronal secuencia-a-secuencia que combina un codificador transformer de 10 capas con un decodificador reducido a una sola capa SSRU (Simple Recurrent Unit). El decodificador emplea atencion cruzada sobre las representaciones del codificador y mantiene una cache KV para acelerar la generacion autoregresiva. La dimension oculta es de 256 con 4 cabezas de atencion, dimension feed-forward de 512 y normalizacion QK. Los pesos de la capa de salida estan atados a los embeddings de entrada (`lm_head.weight is embed.weight`), lo que reduce el numero total de parametros.

El entrenamiento se realizo sobre el corpus Pan-Pretrain, con un checkpoint congelado (`mix-v1`) entrenado durante 24.000 pasos (epoca 9) usando 380.000 lineas de un corpus mixto en la segunda fase. El checkpoint distribuido es un promedio exponencial de pesos (EMA) en FP32, sin estados de optimizador ni scheduler. El modelo no incorpora tecnicas de alineacion por preferencias como RLHF o DPO; es un NMT puro entrenado con objetivos de traduccion supervisada. Se ha documentado un experimento posterior de mezcla de datos con 172.208 pares sinteticos adicionales, pero no ha completado su entrenamiento formal.

El modelo incluye una tabla de Shortlist lexica (`shortlist_k512_v2.json`) que restringe el espacio de busqueda en la capa de salida a un subconjunto de tokens candidatos (top_k=64 por token fuente, global_top_k=256), acelerando la decodificacion en CPU a costa de una ligera perdida de cobertura.

## Capacidades

- Traduccion automatica de ingles a chino simplificado en una sola direccion.
- Generacion autoregresiva con decodificacion greedy (`translate_greedy`).
- Soporte de cache KV en el decodificador para acelerar la generacion.
- Uso opcional de Shortlist lexica para reducir el coste computacional de la capa de salida.
- Inferencia en CPU sin necesidad de GPU.
- Modelo autocontenido: el repositorio incluye codigo de modelado, tokenizador y configuracion.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta vision, audio ni otras modalidades.
- No es multilingue: solo en->zh simplificado.

## Casos de uso

- Traduccion de interfaces de usuario en aplicaciones de escritorio o moviles: el modelo cabe en 46 MB en FP32 y puede ejecutarse en CPU, lo que permite traducir cadenas de interfaz de forma local sin depender de APIs en la nube.
- Preprocesado de documentacion tecnica en pipelines de CI/CD: el modelo puede traducir automaticamente articulos o README de ingles a chino simplificado como paso previo a procesos de revision, con coste cero en GPU.
- Traduccion de correos o mensajes en herramientas de productividad local: el modelo puede integrarse en un cliente de correo para traducir mensajes en ingles a chino simplificado manteniendo la privacidad, ya que no envia datos a servidores externos.
- Sistemas de atencion al cliente en entornos con recursos limitados: dado su bajo consumo de memoria, puede desplegarse en servidores modestos o dispositivos edge para traducir consultas de usuarios inglesas a chino simplificado antes de pasarlas a un agente o base de conocimiento.
- Generacion de subtitulos en tiempo casi real para video en ingles: la ventana de 192 tokens cubre frases tipicas de subtitulos, y el modelo puede procesar segmentos cortos en CPU con baja latencia.
- Prototipado e investigacion en NMT de bajo coste: el codigo de modelado (`model.py`) y la configuracion son autocontenidos, lo que permite usarlo como linea base reproducible para experimentos de compresion, destilacion o mezcla de datos.
- Traduccion de logs o mensajes de error en herramientas de monitorizacion: puede integrarse en un proceso en segundo plano que traduzca cadenas en ingles a chino simplificado para equipos internos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| FLORES-200 dev (eng_Latn -> zho_Hans, 997 frases) | BLEU | 18,02 |
| FLORES-200 dev (eng_Latn -> zho_Hans, 997 frases) | chrF++ | 13,07 |

Condiciones de evaluacion: checkpoint `ema.pt` (step 24.000), tokenizador `pan_16k_v2.model`, Shortlist `shortlist_k512_v2.json`, `max_new_tokens=192`, CPU en un solo hilo.

No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, que no son aplicables a un modelo de traduccion) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica (inferencia en CPU; el checkpoint FP32 ocupa aproximadamente 46 MB en disco y una cantidad similar en memoria RAM).
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU.
- Cabe en consumer GPU y en CPUs de gama baja: si, el modelo es de 11,5 M de parametros y funciona en CPU monohilo.
- Opciones de despliegue: PyTorch nativo con SentencePiece (dependencias `torch` y `sentencepiece`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican datos numericos de latencia o throughput; la evaluacion se realizo en CPU monohilo con `max_new_tokens=192`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pan (AvrovaDonz) | 11,5 M | 192 tokens | en -> zh simplificado | WTFPLNC v1 (con clausula "No Claude") | Hugging Face, codigo en GitHub |
| No disponible | - | - | - | - | - |

No se dispone de informacion sobre modelos comparables directos en la informacion proporcionada. Los modelos NMT de este tamano (como variantes ligeras de MarianMT o Helsinki-NLP) no se han incluido en la documentacion del autor, por lo que no se presentan datos comparativos.

## Limitaciones y advertencias

- Solo traduce de ingles a chino simplificado; no soporta otras direcciones ni otros pares de idiomas.
- La ventana de contexto esta limitada a 192 tokens, lo que restringe la traduccion de documentos largos sin segmentacion previa.
- La decodificacion es greedy; no se documentan opciones de beam search ni muestreo.
- El uso de Shortlist lexica puede degradar la calidad en dominios con vocabulario especializado fuera de la lista.
- Riesgo de alucinacion en terminos tecnicos o nombres propios no cubiertos por el vocabulario de 16.384 tokens.
- La licencia WTFPLNC v1 incluye una clausula "No Claude" que puede restringir el uso del modelo en productos o servicios asociados a determinadas entidades; debe revisarse el texto completo en el repositorio de licencias antes de su uso comercial.
- El modelo no ha sido evaluado en dominios especializados (medico, legal, financiero) mas alla del benchmark FLORES-200 dev.
- El experimento posterior con 172.208 pares sinteticos no ha completado su entrenamiento formal, por lo que no hay mejoras verificadas sobre el baseline `mix-v1`.
- El checkpoint es FP32 sin cuantizacion oficial; la conversion a otros formatos requiere trabajo adicional del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AvrovaDonz/Pan
- Repositorio de codigo (GitHub): https://github.com/AvrovaDonz2026/pan
- Dataset de preentrenamiento: https://huggingface.co/datasets/AvrovaDonz/Pan-Pretrain
- Licencia WTFPLNC v1: https://github.com/AvrovaDonz2026/WTFPLNC/blob/main/LICENSE
- Documentacion de experimentos de mezcla (STAGE2_MIXES): https://github.com/AvrovaDonz2026/Pan/blob/main/docs/STAGE2_MIXES.md
- Corpus sintetico (carpeta en el dataset): https://huggingface.co/datasets/AvrovaDonz/Pan-Pretrain/tree/main/data/parallel/synthetic_en_zh
