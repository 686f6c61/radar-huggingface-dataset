# espetro/comilla-vsr-it

## Resumen
Comilla VSR Italian es un checkpoint de referencia para reconocimiento visual del habla (lip-reading o VSR) en italiano, publicado por el usuario espetro bajo licencia Apache-2.0. El modelo recibe unicamente video de la zona de la boca, sin audio, y fue entrenado sobre 574 clips (118,9 minutos) procedentes de 31 hablantes. Es un experimento de investigacion, no un sistema utilizable en produccion: en el hablante de test, que no aparece en entrenamiento, obtiene un WER del 99,6% y omite 882 de las 919 palabras de referencia.

La arquitectura sigue la de auto_avsr: un front-end 3D de convolucion, ResNet-18, un encoder Conformer y un decoder Transformer con CTC. El encoder se preentreno con 10,9 horas de video sin etiquetar y despues se ajusto con los clips italianos. Su interes actual es documentar el estado del VSR italiano con un presupuesto de datos muy reducido, y servir como referencia reproducible junto al decoder de evaluacion del proyecto Comilla.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | 3D convolution front-end + ResNet-18 + Conformer encoder + Transformer decoder con CTC |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Entrada de hasta 16 segundos (25 fps, 88x88, escala de grises) |
| Tipos de cuantizacion | int8 (encoder y cabeza CTC en ONNX); PyTorch en `model.pth` |
| Idiomas soportados | Italiano |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pth`) y ONNX (`encoder_ctc.int8.onnx`, `decoder_step.onnx`) |
| Tarea | Automatic speech recognition / visual speech recognition (lip-reading) |
| Vocabulario | SentencePiece unigram en italiano (`tokens.json`, `spm.model`) |
| Tamano del repo | 1,4 GB |

## Arquitectura y entrenamiento
El modelo adopta la arquitectura de auto_avsr: un front-end de convolucion 3D sobre fotogramas de boca en escala de grises a 25 fps y 88x88, seguido de ResNet-18, un encoder Conformer y un decoder Transformer con cabeza CTC. Los pesos no provienen de auto_avsr: el encoder se preentreno con 10,9 horas de video no etiquetado con licencia Creative Commons y luego se ajusto con 574 clips italianos (118,9 minutos) de 31 hablantes, verificado el encoder sobre el hablante de test excluido del conjunto de entrenamiento.

Los datos se obtuvieron mediante YouTube-Commons, con videos y subtitulos marcados por sus subidores como Creative Commons Attribution. Las transcripciones son subtitulos de YouTube que coincidieron con el reconocedor NVIDIA Parakeet TDT 0.6b v3, por lo que no estan verificadas manualmente. No se uso ningun checkpoint ni teacher de investigacion restringida. La inferencia ONNX esta pensada para ejecutarse con el decoder de evaluacion del proyecto Comilla.

## Capacidades
- Reconocimiento visual del habla en italiano a partir de video de labios, sin usar audio.
- Acepta clips de hasta 16 segundos a 25 fps con recorte de boca de 88x88 en escala de grises.
- Salida de transcripcion mediante vocabulario SentencePiece unigram en italiano.
- Exportacion ONNX: encoder con cabeza CTC en int8 y decoder de un paso, aptos para despliegue liviano.
- No soporta audio, vision general, generacion de texto libre ni razonamiento.
- No se documenta tool calling, function calling, agentes ni modo de razonamiento extendido.

## Casos de uso
- Verificacion de pipelines de lip-reading: sirve como referencia de evaluacion de WER reproducible con el decoder de Comilla para comprobar que una nueva exportacion ONNX funciona correctamente.
- Investigacion comparativa de VSR con datos limitados: permite medir el efecto de usar 118,9 minutos de video en un idioma concreto frente a corpus mayores.
- Estudio de preentrenamiento no supervisado: el encoder preentrenado con 10,9 horas puede usarse como punto de partida para ajustes experimentales en italiano u otros idiomas.
- Pruebas de infraestructura ONNX: el par `encoder_ctc.int8.onnx` y `decoder_step.onnx` permite validar latencia y portabilidad de un pipeline VSR en CPU o GPU sin dependencias de PyTorch.
- Analisis de privacidad de la lectura de labios: documentar el estado real de la tecnologia (WER del 99,6%) es util en discusiones sobre riesgos de vigilancia y vigilancia masiva.
- Uso academico como linea base negativa: fija un suelo de rendimiento con entrenamiento pequeño para contrastar trabajos de VSR italiano con mas datos.

## Benchmarks y rendimiento
| Metrica | Valor |
|---|---|
| Word error rate (WER) | 99,6% |
| Clips de test | 37 (7,5 minutos) |
| Hablantes de test | 1 |
| Clips de entrenamiento | 574 (118,9 minutos) |
| Hablantes de entrenamiento | 31 |
| Palabras de referencia | 919 (882 omitidas en la salida) |

El hablante de test no aparece en los clips de entrenamiento y todas las muestras de test proceden de esa misma persona, por lo que el numero tiene poca validez externa. No hay resultados publicados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware
- El checkpoint int8 en ONNX (`encoder_ctc.int8.onnx`) es pequeno y cabe con holgura en VRAM de cualquier GPU consumer; el tamano del repo (1,4 GB) incluye pesos PyTorch y archivos auxiliares.
- GPU recomendadas: cualquier RTX 3060 o superior para pruebas; en CPU el pipeline es viable pero lento para clips largos.
- Despliegue: runtime ONNX del proyecto Comilla; no se documenta soporte con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de comparativas publicadas en la informacion suministrada. Como referencias conceptuales del mismo ambito:
- auto_avsr: arquitectura base de este modelo, con corpus de lip-reading en ingles y licencia Apache-2.0; sin datos de rendimiento comparables en la informacion disponible.
- NVIDIA Parakeet TDT 0.6b v3: reconocedor de audio usado para depurar las transcripciones; no es un modelo de lip-reading.
- Otros checkpoints VSR italianos: no disponibles en la informacion suministrada.

## Limitaciones y advertencias
- El modelo produce casi ninguna palabra en hablantes no vistos (WER 99,6%), por lo que no es apto para dictado ni transcripcion real.
- Evaluado con un unico hablante de test, por lo que el WER no permite generalizar a otros hablantes.
- Las transcripciones de referencia provienen de subtitulos de YouTube y no estan revisadas manualmente.
- Requiere video de boca en escala de grises, 25 fps y 88x88; el recorte debe estar bien alineado.
- Solo trabaja en italiano y solo con video; no incorpora audio.
- Riesgo de alucinacion bajo en la practica por la sedicion de salida, pero el modelo puede sintetizar texto incorrecto cuando la calidad del recorte es baja.
- Advertencia etica explicita: no debe usarse para leer los labios de personas que no hayan dado su consentimiento.
- Licencia Apache-2.0 para los pesos; los videos originales conservan su licencia Creative Commons Attribution, lo que puede afectar a la redistribucion de datos de entrenamiento.

## Enlaces
- Hugging Face: https://huggingface.co/espetro/comilla-vsr-it
- Repositorio de evaluacion Comilla: https://github.com/espetro/comilla
- Arquitectura auto_avsr: https://github.com/mpc001/auto_avsr
- Dataset YouTube-Commons: https://huggingface.co/datasets/PleIAs/YouTube-Commons
- NVIDIA Parakeet TDT 0.6b v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
