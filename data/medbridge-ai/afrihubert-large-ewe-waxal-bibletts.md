# medbridge-ai/afrihubert-large-ewe-waxal-bibletts

## Resumen

AfriHuBERT-large-ewe-waxal-bibletts es un modelo de reconocimiento automatico del habla (ASR) para ewe, una lengua gbe hablada principalmente en Ghana y Togo. Lo desarrolla medbridge-ai partiendo de AfriHuBERT-large, un encoder HuBERT de 315 millones de parametros preentrenado sobre audio africano, que se ha afinado de forma supervisada sobre la combinacion del corpus Nuƒo WAXAL y BibleTTS en ewe.

El modelo resuelve la transcripcion de audio a texto en un idioma de bajos recursos, un escenario donde los sistemas ASR multilingues comerciales rinden mal por falta de datos. La model card reporta un WER del 38,70 % en crudo sobre el conjunto de test WAXAL de 1.443 enunciados, que baja al 34,18 % al eliminar la puntuacion y sube al 39,00 % en hablantes estrictamente no vistos, una metrica relevante porque mide la generalizacion real fuera del conjunto de entrenamiento.

Se trata de un modelo pequeno (315 M de parametros, repo de 1,3 GB en safetensors) y de nicho: cero descargas y cero likes en el momento de la consulta, licencia no especificada y un unico idioma soportado. Es relevante para investigadores en ASR de lenguas africanas y para proyectos de documentacion linguistica que necesiten una linea base afinada especificamente para ewe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT (encoder transformer de autoatencion sobre caracteristicas acusticas tipo MFCC), variante AfriHuBERT-large |
| Parametros totales | 315.542.245 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ewe (codigo `ee`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | automatic-speech-recognition |
| Tamano del repositorio | 1,3 GB |
| Metricas declaradas | WER, CER |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura HuBERT: un encoder transformer que aprende representaciones del habla mediante prediccion de unidades discretas obtenidas por clustering de caracteristicas acusticas, sin necesidad de transcripciones en la fase de preentrenamiento. La base es AfriHuBERT-large, con 315 M de parametros, preentrenada sobre audio africano, lo que proporciona representaciones mas adecuadas para lenguas del continente que un HuBERT entrenado solo con ingles.

El ajuste fino es supervisado para ASR y combina dos fuentes: el corpus Nuƒo WAXAL y BibleTTS en ewe. La evaluacion se realiza sobre un conjunto de test fijo de 1.443 enunciados de WAXAL, dividido en hablantes vistos (37 hablantes, `test_seen`) y hablantes estrictamente disjuntos (18 hablantes, `test_unseen`). No se detalla en la informacion disponible el numero de horas de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos o decodificacion con modelo de lenguaje.

## Capacidades

- Transcripcion de audio a texto en ewe (ASR mono-idioma).
- Reconocimiento sobre hablantes no vistos en entrenamiento, con una degradacion moderada del WER (39,00 % frente a 34,18 % sin puntuacion).
- Evaluacion con y sin puntuacion, lo que permite medir el impacto de la normalizacion del texto en la metrica.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multimodal (vision, audio generativo) ni modo de razonamiento explicito.
- No se documenta traduccion, diarizacion ni deteccion de idioma.

## Casos de uso

- Transcripcion de archivos de audio en ewe para documentacion linguistica: el modelo convierte grabaciones de campo en texto utilizable para corpus y anotacion, con un WER de referencia del 34-39 % que sirve como linea base para revision humana.
- Subtitulado de contenido audiovisual en ewe: integrado en un pipeline de ASR por segmentos, permite generar subtitulos aproximados que despues se corrigen manualmente, reduciendo el coste frente a la transcripcion desde cero.
- Preservacion de patrimonio oral: transcripcion de grabaciones de tradicion oral, sermones o narraciones (BibleTTS aporta este tipo de material) para su indexacion y busqueda textual.
- Investigacion en ASR de bajos recursos: el modelo sirve como punto de partida (fine-tuning) para otras lenguas gbe o para experimentos de adaptacion con pocos datos, dado su tamano manejable de 315 M de parametros.
- Evaluacion comparativa de sistemas ASR: el protocolo con particiones `test_seen` y `test_unseen` sobre 1.443 enunciados permite comparar de forma reproducible modelos entrenados con datos similares.
- Prototipado en entornos con recursos limitados: al ser un modelo de 315 M de parametros y 1,3 GB en safetensors, puede desplegarse en una unica GPU de consumo para pruebas de concepto de transcripcion en ewe.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la model card, sobre el conjunto de test WAXAL de 1.443 enunciados:

| Conjunto de evaluacion | WER |
|---|---|
| Test completo, texto en crudo (`test_full`, raw) | 38,70 % |
| Test completo, sin puntuacion (no-punct) | 34,18 % |
| Hablantes no vistos (`test_unseen`, 18 hablantes) | 39,00 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible, ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 1,3 GB solo para pesos, mas memoria de activaciones y del frontend de caracteristicas acusticas; con fp16 se reduce aproximadamente a la mitad.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para fp16, incluidas RTX 3060, RTX 4060 o superiores; A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 6 GB o mas de VRAM en fp16.
- Opciones de despliegue: el pipeline `automatic-speech-recognition` de Transformers es la via natural; no se documenta soporte especifico de vLLM, llama.cpp, Ollama ni TGI (estas herramientas estan orientadas a modelos de lenguaje y no a encoders ASR de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| afrihubert-large-ewe-waxal-bibletts | 315 M | no disponible | ewe | no disponible | Hugging Face |
| wav2vec2 / XLS-R afinado para ewe | no disponible | no disponible | ewe | no disponible | no disponible en la informacion |
| Whisper (multilingue) | no disponible en la informacion | no disponible | multilingue | no disponible | no disponible en la informacion |

No se dispone de datos numericos de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- El WER es alto en terminos absolutos (34-39 %), lo que limita su uso en produccion sin revision humana o sin un modelo de lenguaje que corrija la salida.
- Solo soporta ewe; no hay evidencia de transferencia a otras lenguas gbe ni de robustez ante acentos o dialectos no representados en el entrenamiento.
- El rendimiento empeora con hablantes no vistos (39,00 % frente a 34,18 %), lo que indica cierta dependencia de las caracteristicas de los hablantes de entrenamiento.
- La licencia no esta especificada, por lo que no se puede confirmar el uso comercial; conviene contactar con el autor antes de integrarlo en un producto.
- No se documentan sesgos demograficos ni la composicion de los hablantes del corpus, lo que impide evaluar la equidad del modelo.
- Riesgo de alucinacion en el sentido de transcripciones plausibles pero incorrectas, especialmente en audio ruidoso o con solapamiento de hablantes.
- El modelo tiene cero descargas y cero likes, y fue creado y actualizado en la misma fecha, lo que sugiere que no ha pasado por una validacion independiente de la comunidad.
- No se documentan la longitud maxima de audio por inferencia ni el preprocesamiento exacto esperado (frecuencia de muestreo, normalizacion), lo que puede provocar errores de integracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medbridge-ai/afrihubert-large-ewe-waxal-bibletts
- Dataset de referencia: https://huggingface.co/datasets/medbridge-ai/Nufo
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
