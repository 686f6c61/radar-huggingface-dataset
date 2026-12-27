# Flo976/w2v-bert-malagasy-onnx-int8

## Resumen

w2v-bert-malagasy-onnx-int8 es la versión cuantizada a int8 y exportada a ONNX del modelo de reconocimiento automático del habla (ASR) en malgache Flo976/w2v-bert-malagasy, publicado por el usuario Flo976. Está pensado para inferencia en CPU sin dependencia de PyTorch, y reduce el peso en disco de 2,4 GB a 612 MB y el pico de RAM de 3,2 GB a 1,6 GB respecto al original en fp32.

El modelo se basa en la arquitectura w2v-BERT 2.0 (familia wav2vec2-bert) con cabecera CTC y un vocabulario de caracteres. Sobre un conjunto fijo de 1.497 enunciados de test (frases de 2 a 8 s) obtiene un WER del 12,65 % en modo greedy y del 11,46 % con el modelo de lenguaje KenLM 4-gram, frente al 12,47 % y 11,56 % del original fp32, es decir, una pérdida no significativa con KenLM.

Su relevancia práctica es que permite desplegar ASR en malgache en entornos sin GPU y con presupuesto de memoria reducido, siempre que la CPU objetivo tenga instrucciones VNNI (AVX-VNNI); en procesadores sin ellas el int8 puede ser más lento que fp32, como ocurre en el hardware cpu-basic de Hugging Face Spaces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | w2v-BERT 2.0 (wav2vec2-bert) con cabecera CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio; evaluado con frases de 2 a 8 s, clips >8 s no medidos) |
| Tipos de cuantizacion | int8 dinamica per-channel (QInt8 en nodos MatMul, Gemm y Conv) |
| Idiomas soportados | malgache (mg) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (opset 17, ejes dinamicos); repo de 1,2 GB con model.onnx de 612 MB |

## Arquitectura y entrenamiento

El modelo es una exportacion ONNX del checkpoint Flo976/w2v-bert-malagasy, que emplea la arquitectura w2v-BERT 2.0: un codificador auto-supervisado de representaciones de audio con prediccion contrastiva y enmascarado, al que se anade una cabeza de clasificacion CTC sobre un vocabulario de caracteres. El grafo se genero con `torch.onnx.export` (opset 17, ejes dinamicos), y el grafo fp32 resultante coincide con las salidas de PyTorch hasta 2e-5 en los logits, comprobado con tres longitudes de entrada distintas.

La cuantizacion se aplico con `onnxruntime.quantization.quantize_dynamic` en modo QInt8 per-channel sobre los nodos MatMul, Gemm y Conv. El autor probo tambien una variante per-tensor y la cuantizacion dinamica nativa de PyTorch; esta ultima perdia 0,74 puntos de forma significativa, por lo que se descarto. Los detalles concretos del corpus de entrenamiento (numero de horas, composicion del dataset, uso de RLHF o de decodificacion especulativa) no estan disponibles en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla en malgache a partir de audio mono a 16 kHz.
- Decodificacion greedy mediante CTC (argmax sobre los logits).
- Decodificacion con modelo de lenguaje externo compatible con pyctcdecode, concretamente malagasy-kenlm-4gram-v2, que mejora el WER de 12,65 % a 11,46 % en test.
- Inferencia en CPU con ONNX Runtime, sin PyTorch ni GPU.
- Script de linea de comandos `infer_int8.py` para transcripcion (greedy o con KenLM).
- Uso con el `Wav2Vec2BertProcessor` de Transformers para la extraccion de caracteristicas y la tokenizacion.
- No se mencionan capacidades de tool calling, agentes, vision, audio general ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de notas de voz en malgache en dispositivos de borde: con 612 MB en disco y 1,6 GB de RAM pico, el modelo cabe en portatiles y mini-PC sin GPU.
- Servicios de subtitulado offline para radios o televisiones locales en malgache: el procesamiento por lotes en CPU con ONNX Runtime evita costes de GPU.
- Archivo y digitalizacion de grabaciones historicas de 2 a 8 s: el modelo esta evaluado especificamente en frases cortas de esa duracion, con WER del 11,46 % usando KenLM.
- Integracion en aplicaciones de escritorio o movil basadas en ONNX Runtime, donde la dependencia de PyTorch no es viable.
- Transcripcion en entornos con restricciones de memoria (contenedores de 2 GB de RAM o menos), donde la version fp32 de 3,2 GB de pico no arrancaria.
- Pipeline de post-procesado con KenLM: el autor documenta el uso de pyctcdecode con log-probabilidades (log-softmax de los logits), util para corregir grafias y mejorar la calidad sin GPU.
- Evaluacion comparativa en investigacion sobre cuantizacion de modelos ASR: el autor aporta intervalos de confianza por bootstrap emparejado para medir la perdida de precision, lo que sirve de referencia metodologica.

## Benchmarks y rendimiento

Resultados de version 2 (diciembre de 2026) sobre 1.497 enunciados fijos de test (2-8 s) y 1.496 de validacion, con referencias y hipotesis normalizadas (minusculas, acentos plegados, puntuacion eliminada) e intervalos de confianza al 95 % por bootstrap emparejado. KenLM: malagasy-kenlm-4gram-v2.

| Modelo | Test greedy | Test KenLM | Validacion greedy | Validacion KenLM |
|---|---|---|---|---|
| fp32 (original) | 12,47 % | 11,56 % | 12,07 % | 11,50 % |
| int8 ONNX (este) | 12,65 % | 11,46 % | 12,38 % | 11,56 % |
| Diferencia | +0,18 [-0,06, +0,41] | -0,10 [-0,35, +0,15] | +0,31 [+0,07, +0,56] | +0,06 [-0,17, +0,30] |

Rendimiento medido en version 1 (mismo grafo y tamano que la version 2), un enunciado cada vez (4,8 s de media), Intel Core Ultra 7 265K con `CUDA_VISIBLE_DEVICES=""`:

| Metrica | fp32 PyTorch | int8 ONNX |
|---|---|---|
| Latencia mediana, 2 hilos | 1.695 ms | 625 ms (2,7x) |
| Latencia mediana, 4 hilos | 1.133 ms | 487 ms (2,3x) |
| RAM pico | 3,2 GB | 1,6 GB |
| Tamano en disco | 2,4 GB | 612 MB |

En una maquina de 2 vCPU de Hugging Face Space (cpu-basic), la version int8 tardo 3,0 s para una frase de 5 s, frente a 1,85 s del modelo fp32: es mas lenta. El propio autor indica que este comportamiento no esta verificado y atribuye el beneficio del int8 a las instrucciones VNNI de las CPU modernas.

## Requisitos de hardware

- RAM/VRAM: 1,6 GB de pico en modo CPU int8 (frente a 3,2 GB del fp32 en PyTorch). No requiere GPU.
- GPU recomendadas: no aplican; el artefacto es exclusivamente de inferencia en CPU con ONNX Runtime (`CPUExecutionProvider`).
- Cabida en GPU de consumo: no procede; el modelo esta disenado para CPU.
- CPU recomendadas: procesadores con VNNI (por ejemplo, Intel Core Ultra 7 265K), donde se observa la aceleracion de hasta 2,6-2,7x. En CPUs sin VNNI (p. ej. el cpu-basic de Hugging Face Spaces) puede ser mas lento que fp32.
- Opciones de despliegue: ONNX Runtime (`onnxruntime`), con `Wav2Vec2BertProcessor` de Transformers y, opcionalmente, pyctcdecode + KenLM. No es compatible con vLLM, TGI, llama.cpp ni Ollama (no son formatos para este tipo de modelo ASR).
- Latencia estimada: 625 ms (2 hilos) y 487 ms (4 hilos) por enunciado de 4,8 s en Core Ultra 7 265K.
- Ajuste de hilos: se recomienda fijar `intra_op_num_threads` al numero real de nucleos disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Cuantizacion | Tamano en disco | WER test (KenLM) | Licencia |
|---|---|---|---|---|---|
| Flo976/w2v-bert-malagasy-onnx-int8 | ONNX | int8 per-channel | 612 MB | 11,46 % | CC-BY-4.0 |
| Flo976/w2v-bert-malagasy (fp32) | PyTorch | sin cuantizar | 2,4 GB | 11,56 % | CC-BY-4.0 |
| Otros modelos ASR w2v-BERT 2.0 en malgache | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base fp32 del mismo autor, ya que no se dispone de datos de otros modelos comparables de ASR en malgache en la informacion proporcionada.

## Limitaciones y advertencias

- La perdida de precision en modo greedy es estadisticamente significativa en validacion (+0,31 puntos, IC [+0,07, +0,56]). El autor recomienda usar KenLM o la version fp32 si cada decima de punto importa.
- No se han medido clips de mas de 8 s con esta version; el rendimiento en audios largos no esta validado.
- La aceleracion depende del procesador: en CPUs sin VNNI puede ser mas lento que fp32, como se comprobo en el hardware cpu-basic de Hugging Face Spaces (3,0 s frente a 1,85 s para una frase de 5 s). Hay que medir en el hardware objetivo antes de migrar.
- Solo soporta malgache (mg) y entrada de audio a 16 kHz en mono; no hay soporte multilingue.
- Al ser un modelo CTC con vocabulario de caracteres, puede cometer errores ortograficos o de acentos sin el modelo de lenguaje; se debe pasar log-probabilidades (log-softmax de los logits) a pyctcdecode y no los logits en bruto.
- Riesgo de alucinacion en audio con ruido o fuera de dominio no cuantificado en la model card.
- Licencia CC-BY-4.0: permite uso comercial con atribucion al autor y a la licencia; no se indican restricciones adicionales, pero conviene verificar el cumplimiento de atribucion en productos derivados.
- La cuantizacion se aplico solo a MatMul, Gemm y Conv; las capas no cuantizadas pueden limitar el ahorro real en ciertas cargas.
- El repositorio tiene 63 descargas y 0 likes en el momento de la consulta: es un artefacto con poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Flo976/w2v-bert-malagasy-onnx-int8
- Modelo base: https://huggingface.co/Flo976/w2v-bert-malagasy
- Modelo de lenguaje KenLM: https://huggingface.co/Flo976/malagasy-kenlm-4gram-v2
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Flo976/malagasy-asr-demo
- KenLM (repositorio): https://github.com/kpu/kenlm
