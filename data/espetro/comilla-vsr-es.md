# espetro/comilla-vsr-es

## Resumen

Comilla VSR es un checkpoint de referencia para lectura de labios en espanol (visual speech recognition, VSR) desarrollado por el usuario espetro. El modelo recibe unicamente video de la zona de la boca, sin audio, y fue entrenado para transcribir el habla espanola a partir de la informacion visual. Se trata de un modelo de investigacion publicado como registro del estado actual del VSR en espanol con un volumen de datos muy reducido: 346 clips (70,7 minutos) de 66 hablantes en entrenamiento.

La arquitectura sigue el diseno de auto_avsr: un frontend de convoluciones 3D, un backbone ResNet-18, un codificador Conformer y un decodificador Transformer con CTC. El codificador se preentreno con 10,9 horas de video sin etiquetar bajo licencia Creative Commons y se ajusto fino con los clips en espanol. El rendimiento es practicamente nulo: el modelo produce casi ningun texto, con una tasa de error de palabras (WER) del 99,9% y 1921 de 1927 palabras de referencia ausentes en la salida.

Su relevancia es documental y metodologica: sirve como linea base para medir la dificultad del VSR en espanol con recursos limitados y como referencia reproducible para quien quiera construir sobre la arquitectura y el pipeline de evaluacion de Comilla. El repositorio ocupa 1,4 GB e incluye pesos PyTorch y ONNX en int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Convoluciones 3D + ResNet-18 + codificador Conformer + decodificador Transformer con CTC (auto_avsr) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 16 segundos maximos de video (25 fps, recorte de boca de 88x88 en escala de grises) |
| Tipos de cuantizacion | int8 (fichero ONNX del codificador y cabecera CTC) |
| Idiomas soportados | espanol |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`model.pth`) y ONNX (`encoder_ctc.int8.onnx`, `decoder_step.onnx`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura de auto_avsr: un frontend de convoluciones 3D que extrae caracteristicas espacio-temporales del video de la boca, un backbone ResNet-18, un codificador Conformer que modela las dependencias temporales y un decodificador Transformer entrenado con CTC. Los pesos no provienen de auto_avsr: el codificador se preentreno sobre 10,9 horas de video no etiquetado con licencia Creative Commons y posteriormente se ajusto fino sobre 346 clips (70,7 minutos) de 66 hablantes en espanol. No se utilizo ningun checkpoint o profesor con licencia solo de investigacion.

La entrada es un recorte de boca en escala de grises de 88x88 a 25 fps con una duracion maxima de 16 segundos. La tokenizacion utiliza un vocabulario SentencePiece unigram en espanol (`tokens.json` y `spm.model`). Los videos y subtitulos se obtuvieron a traves de YouTube-Commons, marcados como Creative Commons Attribution por sus subidores, y las transcripciones se verificaron con NVIDIA Parakeet TDT 0.6b v3 (CC BY 4.0) en lugar de revisarse manualmente. `ATTRIBUTION.csv` lista cada video fuente y su canal.

## Capacidades

- Lectura de labios en espanol a partir de video de la boca sin audio.
- Generacion de transcripciones de texto con vocabulario SentencePiece unigram en espanol.
- Procesamiento de clips de hasta 16 segundos a 25 fps con entradas de 88x88 en escala de grises.
- Inferencia en ONNX con cuantizacion int8 del codificador y cabecera CTC.
- Evaluacion reproducible mediante el decodificador de evaluacion de Comilla.
- No soporta tool calling, agentes, razonamiento multi-paso ni multimodalidad de audio.
- El modelo no ha aprendido a transcribir de forma funcional: la salida es practicamente vacia.

## Casos de uso

- Linea base de investigacion en VSR en espanol: permite comparar el rendimiento de futuras aproximaciones frente a un WER de referencia del 99,9% con 70,7 minutos de entrenamiento.
- Reproduccion de experimentos de auto_avsr: el checkpoint y el pipeline ONNX permiten replicar la arquitectura y el flujo de evaluacion sin partir de cero.
- Evaluacion de pipelines de decodificacion: los ficheros `encoder_ctc.int8.onnx` y `decoder_step.onnx` sirven para probar decodificadores CTC y estrategias de decodificacion sobre un modelo real, aunque de baja calidad.
- Estudio de conjuntos de datos pequenos: documenta que ocurre con 346 clips y 66 hablantes, sirviendo de referencia para dimensionar futuras recogidas de datos.
- Pruebas de integracion de inferencia ONNX int8: 1,4 GB de repositorio y pesos int8 permiten validar despliegues ligeros en entornos de investigacion.
- Demostracion de etica y privacidad en VSR: el modelo ilustra los riesgos de la lectura de labios sin consentimiento y la importancia de restricciones de uso.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Word error rate (WER) | 99,9% |
| Clips de test | 56 (11,7 minutos) |
| Hablantes de test | 7 (el mayor con 30 clips) |
| Clips de entrenamiento | 346 (70,7 minutos) |
| Hablantes de entrenamiento | 66 |
| Palabras de referencia ausentes en la salida | 1921 de 1927 |

Los hablantes de test no aparecen en los clips de entrenamiento en espanol. Las transcripciones de referencia son subtitulos de YouTube que coincidieron con NVIDIA Parakeet TDT 0.6b v3, por lo que no estan verificadas manualmente. Con tan pocos hablantes de test, la cifra debe tratarse como una indicacion aproximada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los pesos ONNX en int8 del codificador y cabecera CTC reducen el requisito frente a los pesos PyTorch, pero no se publica una cifra concreta.
- GPU recomendadas: no disponible; el modelo es pequeno y cabe con holgura en GPU de consumo, aunque no se especifica un modelo concreto.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con unos pocos GB de VRAM, dado el tamano del repositorio (1,4 GB) y la cuantizacion int8; no se aporta una estimacion precisa.
- Opciones de despliegue: ONNX Runtime con los ficheros `encoder_ctc.int8.onnx` y `decoder_step.onnx`; el decodificador de evaluacion de Comilla; PyTorch con `model.pth`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Comilla VSR (espetro) | no disponible | 16 s de video | WER 99,9% en espanol | Apache-2.0 | Hugging Face |
| auto_avsr (mpc001) | no disponible | no disponible | no disponible | Apache-2.0 | GitHub |
| NVIDIA Parakeet TDT 0.6b v3 | no disponible | no disponible | usado para verificar transcripciones; no es VSR | CC BY 4.0 | Hugging Face |

No se dispone de datos comparativos de benchmarks para otros modelos de VSR en espanol en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento practicamente nulo: WER del 99,9% y 1921 de 1927 palabras de referencia ausentes en la salida. No puede usarse para dictado ni transcripcion.
- Evaluacion con solo 7 hablantes de test y 56 clips; la metrica es una indicacion aproximada y no un resultado robusto.
- Las transcripciones de referencia proceden de subtitulos de YouTube verificados con Parakeet, no revisadas manualmente, por lo que pueden contener errores.
- Entrenamiento con solo 70,7 minutos de video y 66 hablantes, insuficiente para generalizar a hablantes nuevos.
- No soporta audio; el modelo no ha aprendido a transcribir a partir de sonido.
- Limitado al espanol; no hay soporte multilingue documentado.
- Riesgo de alucinacion bajo en la practica por la ausencia de salida, pero el modelo no debe considerarse fiable en ningun escenario.
- Licencia Apache-2.0 para los pesos; los videos fuente conservan su licencia Creative Commons Attribution.
- No debe usarse para leer los labios de personas que no hayan dado su consentimiento.
- No hay datos de hardware, latencia ni throughput publicados para planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/espetro/comilla-vsr-es
- Repositorio Comilla: https://github.com/espetro/comilla
- Repositorio auto_avsr: https://github.com/mpc001/auto_avsr
- Dataset YouTube-Commons: https://huggingface.co/datasets/PleIAs/YouTube-Commons
- NVIDIA Parakeet TDT 0.6b v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
