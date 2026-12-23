# billingsmoore/qwen3-vl-2b-qlora-tibetan-ocr-betsug

## Resumen

`billingsmoore/qwen3-vl-2b-qlora-tibetan-ocr-betsug` es un adaptador LoRA entrenado con QLoRA de 4 bits sobre el modelo multimodal Qwen3-VL-2B-Instruct, especializado en OCR a nivel de linea de tibetano manuscrito semi-cursivo (estilo *betsug*). Lo desarrolla Jacob Moore (usuario `billingsmoore`) como parte de un estudio academico sobre evaluacion de OCR tibetano a nivel de silaba y palabra (arXiv:2611.21303).

El problema que resuelve es concreto: el tibetano es un idioma de bajos recursos con escritura compleja (bloque Unicode U+0F00-0FFF) y practicamente no existen modelos de OCR especificos para variantes manuscritas como el betsug. En lugar de entrenar un modelo desde cero, el autor adapta un VLM de 2.130 millones de parametros con un LoRA de 8,7 millones de parametros entrenables, manteniendo el tokenizador BPE original de Qwen, que cubre el bloque tibetano a aproximadamente 1,33 tokens por caracter.

Su relevancia radica en que demuestra que un adaptador pequeno y barato de entrenar sobre un VLM generalista puede abordar una tarea de nicho con metricas publicadas y reproducibles (CER 0,1824; SER 0,3284 en el split de test de 2.833 lineas), y libera tanto los pesos del adaptador como el codigo de entrenamiento e inferencia bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3-VL-2B-Instruct (transformer multimodal vision-language) |
| Parametros totales | 2,13B (modelo base); 8,7M entrenables en el adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion y computo en bf16 durante el entrenamiento; el adaptador se distribuye en safetensors (sin cuantizar) |
| Idiomas soportados | Tibetano (`bo`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors` + `adapter_config.json`), libreria PEFT |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=8, alpha=16, dropout 0,1) aplicado sobre las proyecciones q/k/v/o y gate/up/down de Qwen3-VL-2B-Instruct. El entrenamiento emplea QLoRA de 4 bits con cuantizacion NF4, doble cuantizacion y computo en bf16. No se modifica el vocabulario: se aprovecha el BPE a nivel de byte de Qwen, que cubre el bloque tibetano con una ratio de aproximadamente 1,33 tokens por caracter. La tarea se formula como image-to-text con el prompt *"Transcribe the Tibetan text in this line image. Output only the text."* y decodificacion greedy.

Los datos provienen del dataset `openpecha/OCR-Betsug` (currado por el Buddhist Digital Resource Center y publicado por OpenPecha, licencia ODC-By 1.0), con 25.485 lineas de entrenamiento y 2.833 lineas de test, divididas 90/10 agrupadas por pagina de origen para evitar fuga de datos entre splits. El entrenamiento duro 4.000 pasos con warmup del 12,5% (500 pasos), learning rate de 1e-4, batch efectivo de 8 (1 x 8 de acumulacion de gradiente) y semilla 42.

## Capacidades

- Transcripcion OCR a nivel de linea de tibetano manuscrito semi-cursivo (betsug), con salida de solo texto.
- Procesamiento de imagenes de linea como entrada (pipeline `image-to-text`).
- Manejo nativo del bloque Unicode tibetano U+0F00-0FFF sin tokenizador adicional.
- Evaluacion a nivel de caracter (CER), silaba (SER) y palabra tras segmentacion con BoTok, BERT tibetano y Gemini 2.5 Flash Lite.
- No dispone de tool calling, modo de razonamiento, soporte de agentes ni capacidades multilingues mas alla del tibetano para esta tarea.
- Capacidades de vision generales heredadas del modelo base Qwen3-VL-2B-Instruct, aunque el adaptador esta especializado exclusivamente en OCR tibetano.

## Casos de uso

- Digitalizacion de manuscritos budistas tibetanos: el adaptador transcribe lineas de texto semi-cursivo directamente desde imagenes escaneadas, reduciendo el trabajo manual de catalogacion en archivos como los del BDRC.
- Construccion de corpus para investigacion linguistica: permite convertir paginas manuscritas en texto plano alineado por linea, util para estudios de variantes ortograficas o dialectales del tibetano.
- Evaluacion comparativa de sistemas OCR: al publicarse junto a un paquete de metricas (`tibetan-wer`) y salidas de test, sirve como referencia reproducible para comparar otros modelos de OCR tibetano.
- Preservacion cultural y archivistica: instituciones con colecciones tibetanas pueden desplegar el adaptador sobre el modelo base en hardware modesto para digitalizar fondos no catalogados.
- Pipeline de anotacion asistida: el texto generado puede servir como borrador que un revisor humano corrige, acelerando la transcripcion de grandes volumenes de lineas.
- Investigacion en adaptacion de bajo coste: el adaptador es un ejemplo replicable de QLoRA sobre un VLM de 2B para un idioma de bajos recursos, util como plantilla metodologica para otras escrituras.
- Integracion en herramientas de lectura de documentos: combinado con un detector de lineas previo, puede formar parte de un sistema completo de OCR para paginas tibetanas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de `openpecha/OCR-Betsug` (2.833 lineas), con intervalos de confianza bootstrap del 95% (10.000 remuestreos) entre corchetes. Las metricas de palabra se calculan tras segmentacion con BoTok, un BERT tibetano y Gemini 2.5 Flash Lite (esta ultima sobre un subconjunto aleatorio de 500 lineas).

| Configuracion | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| Qwen3-VL-2B (4-bit QLoRA) | 0,1824 [0,1749, 0,1905] | 0,3284 [0,3212, 0,3357] | 0,4115 [0,4035, 0,4197] | 0,4985 [0,4870, 0,5115] | 1,0023 [0,9190, 1,0963] |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos de OCR tibetano.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4-6 GB en cuantizacion de 4 bits del modelo base de 2B, mas el adaptador LoRA (8,7M parametros, despreciable en memoria).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070); para mayor throughput, A10, L4 o A100.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores usando cuantizacion de 4 bits.
- Opciones de despliegue: la libreria PEFT sobre transformers es la via oficial; el autor publica un script `inference.py` con el preprocesado y la decodificacion greedy del paper. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos de OCR tibetano. Como referencia estructural, el adaptador se apoya en Qwen3-VL-2B-Instruct (2,13B parametros, licencia Apache 2.0, multimodal), pero no se dispone de datos de rendimiento de ese modelo base ni de alternativas especializadas en OCR tibetano para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| billingsmoore/qwen3-vl-2b-qlora-tibetan-ocr-betsug | 2,13B base + 8,7M adaptador | No disponible | OCR tibetano betsug | Apache 2.0 | Hugging Face (PEFT) |
| Qwen/Qwen3-VL-2B-Instruct | 2,13B | No disponible | VLM generalista | Apache 2.0 | Hugging Face |
| Alternativas de OCR tibetano | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en tibetano manuscrito semi-cursivo (betsug); su rendimiento en otros estilos (impreso, cursivo, uchen) no esta documentado.
- Las metricas de palabra (BoTok-SWER, BERT-SWER, Gem-SWER) dependen del segmentador utilizado; Gem-SWER supera 1,0, lo que indica una discrepancia muy alta con la segmentacion de Gemini 2.5 Flash Lite y sugiere fragilidad en la evaluacion a nivel de palabra.
- Riesgo de alucinacion inherente a los VLM generativos: el modelo puede producir texto plausible pero incorrecto en lineas danadas, borrosas o con escritura inusual.
- Los resultados no estan verificados (`verified: false` en el model-index); son datos declarados por el autor.
- La licencia Apache 2.0 del adaptador no cubre automaticamente el dataset de entrenamiento, que tiene licencia ODC-By 1.0 y requiere atribucion al BDRC.
- No se documenta la longitud de contexto del modelo base ni el comportamiento con lineas muy largas o imagenes de baja resolucion.
- El modelo solo soporta tibetano (`bo`); no debe esperarse calidad en otros idiomas.
- El repositorio tiene un tamano de 0,0 GB y solo 19 descargas, lo que indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/qwen3-vl-2b-qlora-tibetan-ocr-betsug
- Dataset de entrenamiento: https://huggingface.co/datasets/openpecha/OCR-Betsug
- Salidas de evaluacion en test: https://huggingface.co/datasets/billingsmoore/tibetan-ocr-eval-outputs
- Coleccion de checkpoints de OCR tibetano: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Codigo de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-bundle
- Paper: https://arxiv.org/abs/2611.21303
- Informe tecnico de Qwen3-VL: https://arxiv.org/abs/2511.21631
- Paquete de metricas `tibetan-wer`: https://pypi.org/project/tibetan-wer/
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
