# billingsmoore/tibetan-asr-xbmu-amdo31-hubert-base

## Resumen

`tibetan-asr-xbmu-amdo31-hubert-base` es un checkpoint de reconocimiento automatico del habla (ASR) para tibetano amdo (བོད་སྐད), desarrollado por Jacob Moore (usuario `billingsmoore`) mediante ajuste fino de `facebook/hubert-base-ls960`. El modelo convierte audio en tibetano amdo a texto y esta pensado como material de investigacion para reproducir y auditar los resultados de un estudio academico sobre ASR en lenguas tibeticas de bajos recursos, no como un modelo listo para produccion.

Se trata de un transformer HuBERT Base con 94.419.390 parametros y pesos en formato safetensors, entrenado en dominio sobre el corpus XBMU-AMDO31 (amdo tibetano, procedente de OpenSLR SLR133). Su relevancia radica en que documenta de forma reproducible el rendimiento de ASR en un dialecto tibetico poco representado, con metricas a varios niveles de granularidad (caracter, silaba, palabra segmentada y fonologia), un enfoque poco comun en la literatura de lenguas de bajos recursos.

El autor advierte explicitamente de que es un checkpoint de investigacion: el rendimiento en otros hablantes, dialectos o condiciones de grabacion sera peor que en el conjunto de test del estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT Base (transformer, `facebook/hubert-base-ls960`) |
| Parametros totales | 94.419.390 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; no se especifica ventana de entrada) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | tibetano (`bo`), variante amdo |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (libreria `transformers`) |
| Tarea | automatic-speech-recognition |
| Dataset de entrenamiento | XBMU-AMDO31 (`syzym/xbmu_amdo31`, OpenSLR SLR133) |
| Tamano del repositorio | 0,4 GB |
| Descargas / likes | 26 / 0 |

## Arquitectura y entrenamiento

El modelo parte de `facebook/hubert-base-ls960`, un transformer HuBERT Base preentrenado de forma auto-supervisada sobre audio (prediccion de unidades ocultas enmascaradas). Sobre esa base se realizo un ajuste fino en dominio con el corpus XBMU-AMDO31 de tibetano amdo, construido por el grupo de investigacion de Li Guanyu en la Northwest Minzu University y distribuido en OpenSLR SLR133 y en Hugging Face.

El entrenamiento se realizo con un presupuesto fijo y se publicaron los pesos finales sin seleccion de checkpoint, lo que forma parte del diseno experimental del estudio. El modelo se evaluo en el conjunto de test propio de XBMU-AMDO31 (2041 enunciados, particion disjunta por hablante, metricas micro-promediadas). No se documentan en la informacion disponible detalles sobre numero de tokens de audio, composicion exacta del dataset, tecnicas de regularizacion ni si hubo etapas de RLHF o DPO (en ASR no son habituales). El estudio asociado analiza tambien regimenes de adaptacion (incluida una ablacion de rango LoRA frente a cantidad de datos) y compara cinco subconjuntos de corpus tibetanos (amdo, kham, lhasa y shigatse).

## Capacidades

- Transcripcion de voz a texto en tibetano amdo (caracteres y silabas tibetanas).
- Reconocimiento de habla en un dialecto tibetico de bajos recursos, con metricas reportadas a nivel de caracter, silaba y palabra segmentada.
- Evaluacion multi-granularidad: el modelo se publica junto a metricas CER, SER, BoTok-SWER, BERT-SWER y PER (tasa de error fonologica).
- Integracion directa con la libreria `transformers` mediante el pipeline `automatic-speech-recognition`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio generativo ni modo thinking.
- Capacidad multilingue: limitada al tibetano (`bo`); no se declara soporte para otros idiomas.

## Casos de uso

- Reproduccion de resultados de investigacion: cargar el checkpoint con el pipeline de `transformers` y evaluarlo sobre el split de test de XBMU-AMDO31 para verificar las metricas publicadas (CER 0,1631; SER 0,3645).
- Linea base en estudios comparativos de ASR tibetano: usar este checkpoint como referencia al evaluar otros modelos o tecnicas de adaptacion (por ejemplo, LoRA con distinto rango) sobre el mismo corpus.
- Analisis de metricas mas alla del caracter: emplear las transcripciones del modelo para calcular BoTok-SWER, BERT-SWER o PER y estudiar donde falla el reconocimiento a nivel de silaba o palabra.
- Prototipado de herramientas de transcripcion para tibetano amdo: integrar el modelo en un script de linea de comandos o en una demo local para transcribir grabaciones de campo y medir su viabilidad antes de invertir en un modelo en produccion.
- Investigacion linguistica asistida: generar transcripciones preliminares de corpus orales en amdo para anotacion humana posterior, teniendo en cuenta la tasa de error esperada.
- Evaluacion de dominio cruzado: probar el modelo en grabaciones de otros hablantes o condiciones acusticas para cuantificar la degradacion respecto al conjunto de test original, tal como sugiere el autor.
- Docencia y formacion en ASR de bajos recursos: utilizar el checkpoint y su model card como ejemplo completo de ajuste fino de HuBERT y de evaluacion con metricas especificas para lenguas tibeticas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`), evaluados en el split de test de XBMU-AMDO31 (2041 enunciados, particion disjunta por hablante, micro-promediado):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1631 |
| SER (Syllable Error Rate) | 0,3645 |
| BoTok-SWER (Segmented Word Error Rate) | 0,5568 |
| BERT-SWER | 0,6093 |
| PER (Phonological Error Rate) | 0,1444 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en la model card; las cifras anteriores corresponden unicamente a este checkpoint sobre su propio conjunto de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-1 GB en precision completa (fp32) para los 94,4 millones de parametros, mas el overhead de activaciones y del pipeline de audio; en fp16/bf16 el peso ronda los 190 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090, y tambien en CPU para inferencia por lotes pequenos.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna; tambien es viable en CPU.
- Opciones de despliegue: pipeline de `transformers` (documentado por el autor), servidores de inferencia compatibles con `transformers` (por ejemplo TGI o vLLM con soporte de audio), y exportacion a ONNX si se necesita optimizacion; no se documentan conversiones oficiales a GGUF ni integracion con Ollama o llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al tratarse de HuBERT Base, el coste por segundo de audio es bajo, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros modelos de ASR tibetano para comparar directamente. La model card menciona que todos los checkpoints tibetanos del autor estan en una coleccion de Hugging Face ("Tibetan ASR collection"), pero no incluye sus metricas. Como referencia estructural:

| Modelo | Parametros | Contexto / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| `billingsmoore/tibetan-asr-xbmu-amdo31-hubert-base` | 94,4 M | ASR tibetano amdo | Apache 2.0 | Hugging Face, `transformers` |
| `facebook/hubert-base-ls960` (modelo base) | 94,4 M | Preentrenamiento auto-supervisado de audio (no ASR directo) | Apache 2.0 | Hugging Face, `transformers` |
| Otros checkpoints de la coleccion Tibetan ASR del autor | no disponible | ASR tibetano (otros dialectos/regimenes) | no disponible | Hugging Face (coleccion) |

No se dispone de datos de benchmarks de los modelos alternativos para una comparacion cuantitativa.

## Limitaciones y advertencias

- Checkpoint de investigacion, no de produccion: el autor lo indica explicitamente; su objetivo es permitir la reproduccion y verificacion del estudio.
- Rendimiento degradado fuera del dominio: se esperan mas errores con otros hablantes, dialectos (kham, lhasa, shigatse) o condiciones de grabacion distintas a las de XBMU-AMDO31.
- Sin seleccion de checkpoint: los pesos publicados son los finales de un presupuesto fijo de entrenamiento, no los mejores segun validacion.
- Sesgos conocidos: no se documentan sesgos especificos, pero el corpus de entrenamiento es limitado y de un unico dominio, lo que puede introducir sesgos de hablante, genero y condiciones acusticas.
- Riesgo de alucinacion en ASR: como todo modelo de reconocimiento, puede producir transcripciones plausibles pero incorrectas, especialmente en audio ruidoso o con vocabulario fuera del corpus.
- Limitacion de idioma: solo tibetano (`bo`), variante amdo; no se declara soporte para otros idiomas ni para otras variantes tibeticas.
- Licencia: Apache 2.0 para el modelo, pero el dataset de entrenamiento XBMU-AMDO31 se distribuye bajo CC BY-SA 4.0, lo que conviene revisar si se redistribuyen datos derivados.
- Metricas no verificadas: los resultados del model-index tienen `verified: false` y proceden del propio autor.
- Sin datos de cuantizacion oficial, latencia ni throughput, por lo que cualquier despliegue en produccion requeriria una evaluacion propia previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-xbmu-amdo31-hubert-base
- Modelo base: https://huggingface.co/facebook/hubert-base-ls960
- Dataset XBMU-AMDO31: https://huggingface.co/datasets/syzym/xbmu_amdo31
- Repositorio del dataset: https://github.com/sendream/xbmu_amdo31
- OpenSLR SLR133: https://www.openslr.org/133/
- Preprint arXiv:2610.27002: https://arxiv.org/abs/2610.27002
- Articulo IEEE Access (doi:10.1109/ACCESS.2026.3709206): https://doi.org/10.1109/ACCESS.2026.3709206
- Coleccion Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
