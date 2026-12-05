# Anadilorg/Anadil_Uyghur_TTS

## Resumen

AnadilUyghurTTS es un adaptador LoRA de síntesis de voz (text-to-speech) para uigur (ISO 639-3: `ug`), desarrollado por Anadilorg sobre el modelo base openbmb/VoxCPM2. Su objetivo es dotar de voz sintética a una lengua de bajos recursos y de la familia túrquica hablada principalmente en la región autónoma de Xinjiang (China), donde las herramientas TTS comerciales apenas ofrecen cobertura. Forma parte de la familia "Anadil" de adaptadores para lenguas minoritarias (laz, zazaki, adigué, kurmancí, armenio, ladino, kirguís) y es el miembro con mayor volumen de datos de entrenamiento de esa familia.

El adaptador se ha entrenado sobre 209.906 segmentos de un único hablante extraídos de Mozilla Common Voice 26.0 en uigur, con 5.000 pasos de ajuste fino y un tamaño de apenas 72 MB (384 tensores, unos 18,1 millones de parámetros en F32). La inferencia requiere descargar el modelo base VoxCPM2 y aplicar el adaptador encima, generando audio a 48 kHz. La licencia MIT facilita su integración en productos y su reutilización por parte de la comunidad.

El modelo es relevante ahora porque demuestra que el ajuste fino con LoRA sobre modelos TTS multilingües permite crear voces funcionales para lenguas de bajos recursos con un coste computacional reducido, aunque la ausencia de métricas objetivas de calidad (WER, UTMOS) y el hecho de que las muestras publicadas sean frases vistas durante el entrenamiento limitan la evaluación rigurosa de su rendimiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=32, α=32) sobre el modelo TTS openbmb/VoxCPM2; se ajustan capas LM y DiT |
| Parametros totales | ~18,1 M en el adaptador (384 tensores, F32); el modelo base VoxCPM2 no declara su recuento en la informacion disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en F32; el modelo base se ejecuta en fp32 segun la model card) |
| Idiomas soportados | uigur (`ug`); la etiqueta de idioma incluye tambien `tr` (turco) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA); el modelo base VoxCPM2 se descarga por separado |
| Frecuencia de muestreo de salida | 48 kHz |
| Metodo de ajuste | LoRA, 5.000 pasos de entrenamiento |
| Datos de entrenamiento | 209.906 segmentos, un solo hablante (`spk_tmp_001`), Mozilla Common Voice 26.0 `ug` |
| Tamano del repositorio | 0,2 GB |
| Libreria | voxcpm |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 32 aplicado sobre VoxCPM2, un sistema TTS de openbmb que combina un modelo de lenguaje y un transformador de difusion (DiT) para la generacion de audio. El ajuste afecta tanto a las capas del LM como a las del DiT, lo que permite adaptar el estilo prosodico y la pronunciacion al uigur sin reentrenar el modelo completo. El adaptador resultante ocupa unos 72 MB en precision F32 y se distribuye como safetensors, mientras que los pesos del modelo base deben obtenerse del repositorio original.

El entrenamiento se realizo durante 5.000 pasos sobre 209.906 emisiones de un unico hablante provenientes de Mozilla Common Voice 26.0 en uigur. No se documenta el uso de RLHF, DPO ni de datos adicionales de otros corpus. La model card indica que la sintesis emplea clonacion de voz de cero ejemplos mediante un clip de referencia (reference wav), con parametros de inferencia como `cfg_value=2.0` e `inference_timesteps=10`. No se especifican innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Sintesis de voz (text-to-speech) en uigur a partir de texto en escritura arabe-uigur.
- Clonacion de voz de cero ejemplos: permite aproximar timbres distintos al del hablante de entrenamiento proporcionando un clip de referencia en formato WAV.
- Salida de audio a 48 kHz.
- Ajuste especifico de prosodia y pronunciacion uigur gracias al LoRA sobre capas LM y DiT.
- Interfaz de linea de comandos (`inference.py`) y API de Python (`AnadilUyghurTTS.synthesize`).
- Demo local con Gradio (`demo.py`) accesible en el puerto 7860.
- Script de validacion (`test_smoke.py`) para comprobar la integridad de los pesos y ejecutar una sintesis de prueba.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision ni audio de entrada.

## Casos de uso

- Accesibilidad para personas con discapacidad visual: lectura en voz alta de textos en uigur (noticias, documentos, interfaces) usando el modelo como motor TTS local, con la ventaja de que la licencia MIT permite integrarlo en aplicaciones de escritorio sin coste de licencia.
- Digitalizacion de contenido editorial: conversion de articulos, libros o materiales educativos en uigur a audio para su publicacion como podcast o audiolibro, aprovechando el unico hablante estable del adaptador para mantener una voz consistente en toda la serie.
- Preservacion linguistica: generacion de corpus de audio sintetico en uigur para proyectos de documentacion y ensenanza de la lengua, dado el escaso soporte comercial de TTS para esta lengua.
- Interfaces de voz para servicios publicos locales: integracion del adaptador en sistemas de informacion o kioscos que atiendan a poblacion uiguroparlante, con sintesis en el dispositivo o en servidor segun los recursos disponibles.
- Prototipado de asistentes conversacionales en uigur: combinacion del TTS con un LLM para construir un asistente de voz; el modelo aporta la capa de sintesis y la clonacion permite personalizar la voz del asistente con un clip de referencia autorizado.
- Investigacion en TTS de bajos recursos: uso del adaptador como linea base reproducible para comparar estrategias de ajuste fino (LoRA frente a ajuste completo) en lenguas con pocos datos, gracias a la publicacion del metodo y del tamano del corpus.
- Doblaje y locucion de bajo coste: generacion de voces para videos divulgativos o material formativo en uigur, sustituyendo la locucion manual cuando no se dispone de hablantes nativos disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han calculado metricas automaticas de calidad (WER, UTMOS u otras) y que las cinco muestras de audio publicadas corresponden a frases vistas durante el entrenamiento, por lo que no constituyen una evaluacion de generalizacion.

## Requisitos de hardware

- Memoria recomendada: unos 9 GB para inferencia en fp32, segun la model card.
- GPU: se recomienda CUDA; no se especifican modelos concretos de GPU (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Apple Silicon: compatible pero con rendimiento mas lento que CUDA.
- GPU de consumo: no se confirma que quepa en GPU de consumo concreta; los 9 GB de memoria sugeridos apuntan a tarjetas con al menos 12 GB de VRAM para operar con holgura, pero el dato no esta documentado.
- Despliegue: libreria `voxcpm` con PyTorch y torchaudio; scripts `inference.py` (CLI), `demo.py` (Gradio) y `test_smoke.py` (validacion). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AnadilUyghurTTS | ~18,1 M (adaptador LoRA) + VoxCPM2 | no disponible | ug, tr | MIT | Hugging Face |
| VoxCPM2 (base) | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face (openbmb) |
| Otros adaptadores de la familia Anadil (laz, zazaki, adigue, kurmanci, armenio, ladino, kirguis) | tamano no disponible | no disponible | lenguas minoritarias respectivas | no disponible | Hugging Face (Anadilorg) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, idioma y licencia.

## Limitaciones y advertencias

- Un solo hablante: el adaptador esta entrenado sobre la etiqueta `spk_tmp_001`; otras voces solo pueden aproximarse mediante clonacion con clip de referencia, con calidad no garantizada.
- Entrenamiento corto: 5.000 pasos, el estandar de la familia Anadil; la model card reconoce que entrenamientos mas largos podrian mejorar la calidad.
- Sin metricas objetivas: no se han calculado WER, UTMOS ni otras medidas; las muestras publicadas son frases vistas en entrenamiento, por lo que no demuestran generalizacion a texto nuevo.
- Dependencia del modelo base: requiere descargar VoxCPM2 por separado; el adaptador no es autonomo.
- Cobertura limitada de idioma: solo uigur (con etiqueta secundaria `tr`); no se documenta calidad en otros idiomas.
- Riesgo de alucinacion acustica: como todo TTS generativo, puede producir pronunciaciones incorrectas o artefactos en palabras fuera del dominio de entrenamiento.
- Uso responsable: el modelo permite clonacion de voz; debe usarse unicamente con clips de referencia de personas que hayan dado su consentimiento explicito.
- Licencia MIT: permite uso comercial, pero no exime del cumplimiento de la normativa sobre sintesis de voz y proteccion de datos personales en la jurisdiccion de despliegue.
- Sin soporte documentado para motores de inferencia de alto rendimiento (vLLM, TGI, llama.cpp); el despliegue en produccion depende de la libreria `voxcpm` y de PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anadilorg/Anadil_Uyghur_TTS
- Modelo base VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Organizacion Anadilorg en Hugging Face: https://huggingface.co/Anadilorg
- Mozilla Common Voice (corpus de entrenamiento): https://commonvoice.mozilla.org/
- Muestras de audio originales y sintetizadas: https://huggingface.co/Anadilorg/Anadil_Uyghur_TTS/tree/main/samples
