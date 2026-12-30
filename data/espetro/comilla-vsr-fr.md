# espetro/comilla-vsr-fr

## Resumen

Comilla VSR French reference checkpoint es un modelo experimental de reconocimiento visual del habla (VSR, *visual speech recognition*) desarrollado por espetro, diseñado para transcribir frances a partir de video de la boca sin utilizar informacion de audio. Resuelve el problema generico de lectura de labios automatica sobre un caso concreto de bajo regimen de datos: 36 minutos de video etiquetado procedente de YouTube-Commons con licencias Creative Commons Attribution.

El checkpoint se publica como referencia del estado de la tarea en frances con ese volumen de datos de entrenamiento, y no como un modelo utilizable en produccion. El autor indica explicitamente que en hablantes no vistos el modelo apenas genera texto: la tasa de error por palabra (WER) es del 100,0 % y 2423 de las 2480 palabras de referencia no aparecen en la salida. La arquitectura es la de auto_avsr (convoluciones 3D, ResNet-18, encoder Conformer, decoder Transformer y cabezal CTC), con 1,4 GB de pesos en el repositorio y distribucion de pesos en PyTorch y ONNX int8.

Su relevancia actual es metodologica: documenta una linea base negativa reproducible, con atribucion completa de cada video fuente y con un pipeline de inferencia asociado (ComillaVSR), lo que permite a investigadores medir mejoras en VSR frances sin partir de checkpoint propietarios ni de modelos "research only".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Convoluciones 3D + ResNet-18 + encoder Conformer + decoder Transformer con CTC (esquema auto_avsr) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; las entradas son clips de hasta 16 segundos a 25 fps |
| Tipos de cuantizacion | ONNX int8 para el encoder y el cabezal CTC; pesos PyTorch en precision original no especificada |
| Idiomas soportados | Frances |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pth`), ONNX (`encoder_ctc.int8.onnx`, `decoder_step.onnx`) y vocabulario SentencePiece (`spm.model`, `tokens.json`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura propuesta en auto_avsr: una entrada de video de la zona bucal a 25 fps, en escala de grises y con recorte de 88x88 pixeles, pasa por un frontend de convoluciones 3D, un backbone ResNet-18, un encoder tipo Conformer y un decoder Transformer entrenado con CTC. La tokenizacion es una vocabulario SentencePiece unigram de frances. Los pesos no provienen de auto_avsr: el autor indica que el encoder se preentreno con 10,9 horas de video sin etiquetar bajo licencias Creative Commons y despues se ajusto sobre los clips franceses etiquetados. No se empleo ningun checkpoint o profesor "research only".

El conjunto de entrenamiento consta de 177 clips (35,7 minutos) de 27 hablantes, obtenidos a traves del dataset YouTube-Commons y marcados por sus subidores como Creative Commons Attribution. Las transcripciones no son manuales: se obtuvieron de subtitulos de YouTube que coincidian con las salidas de NVIDIA Parakeet TDT 0.6b v3. El conjunto de test contiene 57 clips (12,1 minutos) de 5 hablantes que no aparecen en los clips de entrenamiento franceses; el mayor aporta 45 clips. No se informa de RLHF, DPO ni otras fases de alineacion.

## Capacidades

- Lectura de labios automatica sobre video de la zona bucal en frances, sin audio.
- Entrada restringida a clips de hasta 16 segundos, 25 fps, 88x88 en escala de grises.
- Transcripcion a texto en frances mediante tokens SentencePiece unigram.
- Inferencia en ONNX int8 para el encoder y el cabezal CTC, y en PyTorch para los pesos completos.
- Pipeline de decoder de un paso (`decoder_step.onnx`) pensado para el decodificador ComillaVSR.
- No se documentan capacidades de tool calling, agentes, razonamiento multiturno, vision general, audio, ni modo de razonamiento tipo etiquetas think.

## Casos de uso

- Linea base academica para VSR en frances: sirve para cuantificar la mejora de nuevos experimentos sobre un corpus de 35,7 minutos y con una particion de test documentada de 57 clips y 5 hablantes.
- Auditoria y reproducibilidad de corpus: el archivo `ATTRIBUTION.csv` permite rastrear cada video y canal de YouTube-Commons utilizado, lo que facilita estudios de licencias y de sesgo geografico en datos audiovisuales abiertos.
- Evaluacion comparativa de arquitecturas: la combinacion Conformer con CTC y decoder Transformer permite comparar frente a variantes como Transformers puros de video o enfoques híbridos sobre el mismo test set de 12,1 minutos.
- Desarrollo y prueba de decodificadores: los archivos `encoder_ctc.int8.onnx` y `decoder_step.onnx` permiten integrar y depurar el decodificador ComillaVSR en una tuberia ONNX sin necesidad de GPU dedicada.
- Investigacion en cuantizacion de modelos de video: el contraste entre pesos PyTorch y encoder int8 ofrece un caso concreto para medir perdida de calidad por cuantizacion en tareas VSR.
- Docencia y estudios de caso sobre limites de datos: el rendimiento de WER 100,0 % con 36 minutos de video es un ejemplo cuantificado de por que las tareas de lectura de labios requieren ordenes de magnitud mas de datos etiquetados por hablante.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER (word error rate) | 100,0 % |
| Clips de test | 57 (12,1 minutos) |
| Hablantes de test | 5 (el mayor con 45 clips) |
| Clips de entrenamiento | 177 (35,7 minutos) |
| Hablantes de entrenamiento | 27 |
| Palabras de referencia | 2480 |
| Palabras ausentes en la salida | 2423 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte que, con tan pocos hablantes en test, la cifra debe tratarse como una indicacion aproximada, y que las transcripciones de referencia no estan revisadas manualmente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 1,4 GB y el encoder y el cabezal CTC se distribuyen en int8, lo que reduce el requisito de memoria frente a los pesos PyTorch completos.
- GPU recomendadas: no disponibles; el modelo procesa clips de hasta 16 segundos a 25 fps en 88x88, con encoder ResNet-18 y Conformer, por lo que se espera que cualquier GPU consumer reciente pueda ejecutarlo, si bien no hay mediciones publicadas.
- Cabe en GPU consumer: si, segun el tamano del repositorio (1,4 GB) y la disponibilidad de un encoder ONNX int8; no se especifica el modelo concreto de GPU.
- Opciones de despliegue: PyTorch (`.pth`) y ONNX Runtime con el decoder ComillaVSR (`encoder_ctc.int8.onnx` y `decoder_step.onnx`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Comilla VSR French reference checkpoint | VSR frances | no disponible | clips de hasta 16 s, 25 fps, 88x88 gris | WER 100,0 % en 57 clips de test | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| auto_avsr | VSR/ASR audiovisual (ingles) | no disponible | video + audio | no disponible en la informacion | Apache-2.0 | github.com/mpc001/auto_avsr |
| NVIDIA Parakeet TDT 0.6b v3 | ASR audio (multilingue) | 0,6B | audio | usado como verificador de transcripciones | CC BY 4.0 | Hugging Face (nvidia) |

La comparacion con auto_avsr es de arquitectura, no de rendimiento: Comilla VSR reutiliza su diseno pero no sus pesos. Parakeet TDT 0.6b v3 se incluye como referencia porque se empleo para validar los subtitulos usados en el entrenamiento, no como alternativa de VSR.

## Limitaciones y advertencias

- Rendimiento nulo en la practica: WER del 100,0 % en hablantes no vistos y 2423 de 2480 palabras de referencia ausentes; el autor declara que no sirve para dictado ni transcripcion.
- Sesgo y generalizacion limitados: solo 27 hablantes de entrenamiento y 5 de test, con un maximo de 45 clips en un unico hablante; no hay garantia de cobertura de acentos, edades o condiciones de grabacion.
- Etiquetas ruidosas: las transcripciones de referencia provienen de subtitulos de YouTube verificados con Parakeet TDT 0.6b v3, sin revision manual, por lo que pueden contener errores que afectan a la evaluacion.
- Restriccion de entrada estricta: solo clips de hasta 16 segundos, 25 fps, 88x88 en escala de grises y centrados en la boca; cualquier desviacion exige preprocesado adicional.
- Licencia: los pesos son Apache-2.0, pero los videos fuente conservan su propia licencia Creative Commons Attribution, lo que condiciona la redistribucion de datos derivados.
- Uso etico: el autor prohibe explicitamente usar el modelo para leer los labios de personas que no hayan dado su consentimiento; en la Union Europea esto puede entrar en conflicto con normativa de proteccion de datos y de derechos de imagen.
- No es un modelo de produccion: no hay informacion sobre latencia, throughput, estabilidad ni soporte; el repositorio figura con 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/espetro/comilla-vsr-fr
- Repositorio del decodificador ComillaVSR: https://github.com/espetro/comilla-vsr
- Arquitectura de referencia auto_avsr: https://github.com/mpc001/auto_avsr
- Dataset YouTube-Commons: https://huggingface.co/datasets/PleIAs/YouTube-Commons
- Verificador de transcripciones NVIDIA Parakeet TDT 0.6b v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
