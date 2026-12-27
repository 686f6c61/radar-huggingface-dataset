# espetro/comilla-vsr-fr

## Resumen

Comilla VSR fr es un punto de control de referencia para reconocimiento visual del habla (lip-reading) en frances, desarrollado por el usuario espetro y publicado en Hugging Face. El modelo recibe exclusivamente video de la boca (sin audio) y trata de producir texto en frances; no incluye componente de audio ni fue entrenado con el. Su relevancia no es practica sino documental: sirve como registro del estado del lip-reading en frances con un presupuesto de entrenamiento muy reducido.

El resultado publicado es un word error rate del 100,0% sobre hablantes no vistos, con 2423 de las 2480 palabras de referencia ausentes en la salida. El autor lo declara explicitamente inutilizable para dictado o transcripcion. La arquitectura sigue el diseno de auto_avsr: front end de convoluciones 3D, ResNet-18, encoder Conformer y decoder Transformer con CTC, con un total de 36 minutos de video de entrenamiento procedente de YouTube-Commons bajo licencia Creative Commons Attribution.

El checkpoint se distribuye en PyTorch (`model.pth`) y en ONNX cuantizado a int8 para el encoder, pensado para el decoder de evaluacion del proyecto Comilla. La licencia de los pesos es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Convoluciones 3D + ResNet-18 + encoder Conformer + decoder Transformer con CTC (diseno auto_avsr) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 16 segundos de video (25 fps, 88x88 en escala de grises) |
| Tipos de cuantizacion | int8 (encoder y cabeza CTC en ONNX); pesos PyTorch sin cuantizar en `model.pth` |
| Idiomas soportados | frances (fr) |
| Licencia | Apache-2.0 (pesos); los videos fuente conservan su licencia Creative Commons Attribution |
| Formato de pesos | PyTorch (`model.pth`), ONNX (`encoder_ctc.int8.onnx`, `decoder_step.onnx`), vocabulario SentencePiece (`spm.model`, `tokens.json`) |

## Arquitectura y entrenamiento

El modelo replica la arquitectura de auto_avsr: un front end de convoluciones 3D seguido de ResNet-18 extrae caracteristicas espacio-temporales del recorte de boca, un encoder Conformer modela la secuencia y un decoder Transformer con cabeza CTC produce los tokens. La entrada es un recorte de boca en escala de grises a 25 fps y 88x88 pixeles, con una duracion maxima de 16 segundos. La tokenizacion emplea un vocabulario SentencePiece unigram en frances.

Los pesos no provienen de auto_avsr ni de ningun checkpoint o teacher de uso exclusivamente investigador. El encoder se preentreno con 10,9 horas de video sin etiquetar bajo licencia Creative Commons y despues se ajusto con 177 clips (35,7 minutos) de 27 hablantes franceses. Los videos y subtitulos se obtuvieron a traves de YouTube-Commons; los subtitulos de referencia son captions de YouTube que coincidieron con las transcripciones de NVIDIA Parakeet TDT 0.6b v3, por lo que no estan verificados manualmente. No se reporta uso de RLHF ni DPO.

## Capacidades

- Reconocimiento visual del habla (lip-reading) en frances a partir de video de boca sin audio.
- Generacion de tokens mediante CTC con vocabulario SentencePiece unigram en frances.
- Procesamiento de clips de hasta 16 segundos a 25 fps con entrada de 88x88 en escala de grises.
- Exportacion ONNX int8 del encoder y decoder de un paso para inferencia ligera.
- No dispone de soporte de audio, tool calling, function calling, agentes, vision general, audio, modo de razonamiento ni capacidades multilingues.
- En la practica, la capacidad de transcripcion util es nula segun la propia evaluacion del autor (WER 100,0%).

## Casos de uso

- Referencia de linea base en investigacion: sirve para fijar el suelo de rendimiento de un pipeline de lip-reading en frances con 35,7 minutos de video etiquetado, de modo que futuros trabajos puedan medir la mejora respecto a este punto de control.
- Validacion de pipelines de evaluacion: el checkpoint y los ONNX permiten comprobar que el decoder de Comilla y las metricas de WER funcionan correctamente sobre un caso conocido con salida casi vacia.
- Estudio de regimen de datos escaso: util para analizar como varia el WER al escalar el numero de clips y hablantes en un corpus frances.
- Pruebas de integracion ONNX: el par `encoder_ctc.int8.onnx` y `decoder_step.onnx` permite verificar flujos de exportacion, carga y ejecucion en tiempo de inferencia sin necesidad de PyTorch.
- Reproducibilidad de datos: el archivo `ATTRIBUTION.csv` documenta cada video fuente, lo que facilita auditar la procedencia del corpus y replicar el entrenamiento.
- Investigacion sobre privacidad y consentimiento: el modelo puede usarse como ejemplo de por que el lip-reading requiere consentimiento explicito, dado que su rendimiento actual no permite aplicaciones reales.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Word error rate (hablantes no vistos) | 100,0% |
| Clips de test | 57 (12,1 minutos) |
| Hablantes de test | 5 (el mayor con 45 clips) |
| Clips de entrenamiento | 177 (35,7 minutos) |
| Hablantes de entrenamiento | 27 |
| Palabras de referencia ausentes en la salida | 2423 de 2480 |

Los hablantes de test no aparecen en los clips de entrenamiento franceses. El autor advierte que, con solo 5 hablantes de test, la cifra debe tratarse como una indicacion aproximada. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el tamano del repositorio es de 1,4 GB y el encoder ONNX esta cuantizado a int8, lo que reduce el consumo frente a los pesos PyTorch.
- GPU recomendadas: no disponible; por el tamano reducido del modelo (ResNet-18 + Conformer) es previsible que quepa en cualquier GPU consumer, aunque no hay datos publicados de latencia ni throughput.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con unos pocos GB de VRAM, si bien el dato no esta confirmado en la model card.
- Opciones de despliegue: ONNX Runtime (archivos `encoder_ctc.int8.onnx` y `decoder_step.onnx`), PyTorch con `model.pth` y el decoder de evaluacion de Comilla (https://github.com/espetro/comilla). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Modalidad | Idiomas | Licencia | Rendimiento declarado |
|---|---|---|---|---|
| Comilla VSR fr (espetro) | Lip-reading en video, sin audio | Frances | Apache-2.0 | WER 100,0% |
| auto_avsr (mpc001) | Lip-reading con audio y video (AVSR) | Ingles | Apache-2.0 | no disponible en la informacion proporcionada |
| NVIDIA Parakeet TDT 0.6b v3 | Reconocimiento de voz con audio | Multiples | CC BY 4.0 | no disponible en la informacion proporcionada |

No se dispone de cifras comparativas de benchmarks entre estos modelos en la informacion proporcionada. La diferencia fundamental es modal: auto_avsr y Parakeet emplean audio, mientras que Comilla VSR fr opera solo con video de boca.

## Limitaciones y advertencias

- El modelo no puede usarse para dictado ni transcripcion: produce casi ningun texto en hablantes no vistos (WER 100,0%, 2423 de 2480 palabras ausentes).
- La evaluacion se basa en 5 hablantes de test, por lo que la metrica es una indicacion aproximada.
- Los subtitulos de referencia son captions de YouTube filtrados contra Parakeet TDT 0.6b v3, sin verificacion manual, por lo que pueden contener errores.
- El entrenamiento se limita a 35,7 minutos de video de 27 hablantes, lo que provoca un sobreajuste severo a los hablantes vistos.
- No hay componente de audio ni capacidad de aprovechar la voz, por lo que no sirve como sistema AVSR.
- Restricciones eticas: el autor indica explicitamente que no debe usarse para leer los labios de personas que no han dado su consentimiento.
- Los videos fuente conservan su licencia Creative Commons Attribution, que debe respetarse al redistribuir datos derivados.
- No hay informacion sobre sesgos demograficos, variantes dialectales del frances ni comportamiento con recortes de boca de baja calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/espetro/comilla-vsr-fr
- Repositorio del decoder de evaluacion Comilla: https://github.com/espetro/comilla
- Repositorio de la arquitectura auto_avsr: https://github.com/mpc001/auto_avsr
- Dataset YouTube-Commons: https://huggingface.co/datasets/PleIAs/YouTube-Commons
- NVIDIA Parakeet TDT 0.6b v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
