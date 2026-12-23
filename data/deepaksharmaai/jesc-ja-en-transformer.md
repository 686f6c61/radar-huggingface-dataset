# DeepakSharmaAI/jesc-ja-en-transformer

## Resumen

`DeepakSharmaAI/jesc-ja-en-transformer` es un modelo de traduccion automatica japones-ingles desarrollado por DeepakSharmaAI como proyecto educativo. Se trata de un Transformer encoder-decoder implementado desde cero en PyTorch, sin utilizar el modulo `nn.Transformer` de la libreria, con todos los componentes escritos manualmente: embeddings, codificacion posicional sinusoidal, layer norm propio, atencion multi-cabeza y bloques residuales.

El modelo cuenta con 83,4 millones de parametros, 8 capas en encoder y 8 en decoder, dimension de modelo de 512 y 8 cabezas de atencion. Fue entrenado sobre el corpus de subtitulos JESC (Japanese-English Subtitle Corpus) durante 30 epocas en una unica GPU NVIDIA en la nube, con una longitud de secuencia de 64 tokens.

Su relevancia es fundamentalmente didactica: sirve como referencia para quienes quieren entender la implementacion completa de un Transformer sin abstracciones de alto nivel. El propio autor advierte explicitamente que no es un modelo de calidad de produccion, con un BLEU de 11,6 sobre 100 en un conjunto de test de 2000 frases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (implementacion manual en PyTorch) |
| Parametros totales | 83.402.452 (~83,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (`seq_len`) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | CC-BY-SA-4.0 (pesos); MIT (codigo) |
| Formato de pesos | PyTorch (`model_final.pt`) |

Especificaciones adicionales del modelo:

| Componente | Valor |
|---|---|
| Capas del encoder | 8 |
| Capas del decoder | 8 |
| d_model | 512 |
| Cabezas de atencion | 8 |
| d_ff | 2048 |
| Dropout | 0,1 |
| Tokenizador origen | Unigram, vocabulario 16.000 (`tokenizer_ja.json`) |
| Tokenizador destino | Unigram, vocabulario 16.000 (`tokenizer_en.json`) |
| Tokens especiales | `[UNK]`=0, `[PAD]`=1, `[SOS]`=2, `[EOS]`=3 |
| Normalizacion del tokenizador | NFKC + pre-tokenizacion Metaspace |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

La arquitectura es un Transformer clasico encoder-decoder con 8 capas en cada bloque, `d_model` de 512, 8 cabezas de atencion y `d_ff` de 2048. La codificacion posicional es sinusoidal (no aprendida), y el layer norm, la atencion multi-cabeza y los bloques residuales estan implementados manualmente en lugar de usar las clases de `torch.nn`. El tokenizador es Unigram con vocabulario de 16.000 tokens, independiente para japones e ingles, con normalizacion NFKC y pre-tokenizacion Metaspace.

El entrenamiento se realizo sobre JESC (Japanese-English Subtitle Corpus), accesible via el espejo `nntsuzu/JESC` en Hugging Face. Se uso el optimizador Adam con tasa de aprendizaje 1e-3 y epsilon 1e-9, funcion de perdida de entropia cruzada con label smoothing de 0,1, tamano de lote de 64, precision bf16 con autocast y TF32, durante 30 epocas en una unica GPU NVIDIA en la nube. No se menciona el numero exacto de tokens de entrenamiento ni el uso de tecnicas de RLHF o DPO.

Una nota tecnica relevante: los pesos liberados se guardaron cerca del final del entrenamiento, cuando los buffers de codificacion posicional estaban dimensionados para 128 posiciones. Como esos buffers son valores sinusoidales no aprendibles que `build_transformer` recalcula de forma determinista, `model_final.pt` se distribuye con ellos dimensionados para `seq_len: 64` segun `config.py`, y carga con un `load_state_dict` estricto convencional.

## Capacidades

- Traduccion japones-ingles de frases cortas (hasta 64 tokens de longitud).
- Generacion autoregresiva con busqueda por haz (beam search, tamano 3 en la evaluacion).
- Tokenizacion independiente para japones e ingles con vocabulario de 16.000 tokens cada uno.
- Implementacion completa y auditable del Transformer, util para estudio y modificacion.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de pensamiento (thinking) ni capacidades de vision o audio.
- Capacidad multilingue limitada exclusivamente al par japones-ingles.

## Casos de uso

- Estudio y docencia de arquitecturas Transformer: el codigo implementa manualmente embeddings, atencion multi-cabeza, layer norm y bloques residuales, lo que permite inspeccionar cada componente sin las abstracciones de `nn.Transformer`. Es adecuado para cursos de procesamiento de lenguaje natural y para quien quiera modificar la arquitectura a nivel de tensor.
- Prototipado de pipelines de traduccion en entornos de investigacion: con 83,4 M de parametros y pesos de 0,3 GB, el modelo cabe en cualquier GPU consumer y permite experimentar con tecnicas de decodificacion (beam search, muestreo, penalizaciones) sin coste de infraestructura.
- Generacion de subtitulos para contenido audiovisual de baja exigencia: al estar entrenado sobre JESC, un corpus de subtitulos, el dominio de aplicacion natural son dialogos breves de video. Es util para generar borradores que luego se revisan manualmente.
- Base para fine-tuning en dominios especificos: su tamano reducido y su licencia CC-BY-SA-4.0 permiten adaptarlo a vocabularios o dominios concretos (por ejemplo, dialogos tecnicos o de videojuegos) con presupuestos de computo modestos.
- Evaluacion comparativa de tokenizadores: al incluir dos tokenizadores Unigram separados con normalizacion NFKC y Metaspace, sirve como banco de pruebas para medir el impacto del tokenizador en la calidad de traduccion japones-ingles.
- Referencia para depurar problemas de carga de pesos: la nota sobre los buffers de codificacion posicional (128 frente a 64 posiciones) es un caso practico de como gestionar discrepancias entre `config.json` y los pesos guardados en PyTorch.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto de test de 2000 frases, con beam size 3 y `torchmetrics`:

| Metrica | Valor |
|---|---|
| BLEU | 0,1159 (11,6 sobre escala 0-100) |
| WER | 0,8174 |
| CER | 0,6224 |

El autor advierte que las referencias de JESC son traducciones de subtitulos poco estrictas y que algunos pares estan desalineados, por lo que las metricas de coincidencia exacta subestiman las parafrasis correctas. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB en punto flotante de 32 bits (83,4 M de parametros), y menos de 0,2 GB si se convierte a float16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 1 GB de VRAM; el entrenamiento se realizo en una unica GPU NVIDIA en la nube (modelo concreto no disponible). Funciona tambien en CPU para inferencia.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: el modelo se distribuye como `model_final.pt` de PyTorch y se carga con `build_transformer` y `load_state_dict`. No se proporcionan pesos en GGUF, safetensors ni formatos compatibles con vLLM, llama.cpp, Ollama o TGI. El script `inference.py` incluido en el repositorio implementa el bucle de decodificacion con beam search.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Con 83,4 M de parametros y secuencias de 64 tokens, la inferencia en GPU consumer deberia ser del orden de milisegundos por frase, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU (ja-en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepakSharmaAI/jesc-ja-en-transformer | 83,4 M | 64 tokens | 11,6 | CC-BY-SA-4.0 | Hugging Face, PyTorch |
| Helsinki-NLP/opus-mt-ja-en | ~74 M | ~512 tokens | no disponible en esta ficha | CC-BY-4.0 | Hugging Face, transformers |
| Facebook NLLB-200 (variante 600M) | 600 M | 512 tokens | no disponible en esta ficha | CC-BY-NC-4.0 | Hugging Face, transformers |

La comparativa se ofrece a titulo orientativo: los datos de los modelos alternativos no provienen de la informacion proporcionada en esta ficha y deben verificarse en sus respectivas model cards. La diferencia principal del modelo de DeepakSharmaAI es su naturaleza educativa (implementacion manual sin `nn.Transformer`) y su contexto muy limitado de 64 tokens, frente a los 512 tokens habituales en modelos de traduccion de la misma escala.

## Limitaciones y advertencias

- El propio autor declara que es un modelo educativo y no de calidad de produccion.
- Datos de entrenamiento ruidosos y con alineacion laxa (subtitulos de JESC).
- Los nombres poco frecuentes se traducen incorrectamente (el ejemplo de la model card muestra "Dagobah" convertido en "dougoba").
- Las frases largas se truncan: la longitud de contexto es de 64 tokens.
- El sesgo de salida corta de la busqueda por haz hace que las traducciones tiendan a ser demasiado breves.
- La tasa de aprendizaje no fue ajustada y el presupuesto de entrenamiento es reducido.
- El BLEU de 11,6 sobre 100 indica una calidad baja incluso para traduccion de subtitulos.
- La licencia CC-BY-SA-4.0 de los pesos exige atribucion y compartir igual; el codigo es MIT. La licencia de JESC no es consistente entre fuentes (CC-BY-4.0 en el espejo de Hugging Face, CC-BY-SA-4.0 en otros lugares), por lo que conviene revisar los terminos originales antes de un uso comercial.
- No hay soporte de cuantizacion ni formatos de despliegue estandar (GGUF, safetensors), lo que limita su integracion en stacks de produccion.
- La carga de pesos requiere atencion a la nota sobre los buffers de codificacion posicional (128 frente a 64 posiciones) para evitar errores de `load_state_dict`.

## Enlaces

- Hugging Face: https://huggingface.co/DeepakSharmaAI/jesc-ja-en-transformer
- GitHub del proyecto: https://github.com/Deepak200440022/Transformer_from_scratch
- Dataset JESC en Hugging Face: https://huggingface.co/datasets/nntsuzu/JESC
- Paper JESC (arXiv:1710.10639): https://arxiv.org/abs/1710.10639
- Pagina oficial de JESC: https://nlp.stanford.edu/projects/jesc/
