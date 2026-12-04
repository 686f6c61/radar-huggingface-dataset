# Baonenha1/whisper-tiny-minds14-en-us

## Resumen

whisper-tiny-minds14-en-us es un ajuste fino (fine-tuning) del modelo openai/whisper-tiny, especializado en el reconocimiento automatico del habla (ASR) para consultas bancarias en ingles estadounidense. Lo desarrolla el usuario Baonenha1 como parte de la Unidad 5 del curso de audio de Hugging Face, y parte del checkpoint original de OpenAI, un modelo transformer encoder-decoder de 37,76 millones de parametros.

El objetivo es acotar el rendimiento de Whisper Tiny a un dominio muy concreto: grabaciones telefonicas del corpus MINDS-14 (PolyAI) en su variante en-US, que recoge interacciones de usuarios con servicios bancarios. Frente al modelo base, este ajuste busca mejorar la transcripcion de ese tipo de audio de banda estrecha y vocabulario especifico, a costa de perder generalidad fuera de ese dominio.

Es relevante ahora como ejemplo didactico y como pieza ligera de despliegue: con solo 0,2 GB de repositorio y licencia Apache 2.0, puede ejecutarse en CPU o GPUs de consumo muy modestas para prototipos de transcripcion de call centers. No obstante, su WER en el split de evaluacion (0,312869) refleja que se trata de un experimento academico, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 37.760.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper Tiny) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors de precision completa) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI en su variante tiny: un transformer encoder-decoder con atencion multi-cabeza estandar, disenado para recibir espectrogramas Mel de audio remuestreado a 16 kHz y generar tokens de texto. No incorpora innovaciones propias respecto al modelo base; el valor anadido esta en el ajuste fino sobre un subconjunto concreto del dataset PolyAI/minds14 (en-US).

El entrenamiento se realizo durante 3 epocas y 171 pasos de optimizador, con un preprocesado que remuestrea el audio a 16 kHz y procesa los dos splits con un unico proceso. Se usaron etiquetas de referencia con teacher forcing. El split empleado asigna las primeras 450 grabaciones (en orden de origen) al entrenamiento y las 113 restantes a evaluacion, con decodificacion greedy. No se documenta el uso de RLHF ni DPO; el autor publica el script de reproduccion (`train.py`) con las revisiones de origen fijadas.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles estadounidense sobre audio telefonico.
- Transcripcion de consultas bancarias del dominio MINDS-14 (en-US).
- Generacion de texto a partir de audio mediante decodificacion greedy.
- No soporta tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni uso como agente.
- Capacidad multilingue limitada al ingles (el modelo base soporta mas idiomas, pero este ajuste se ha especializado en en-US).
- No incluye vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Prototipado de transcripcion en call centers bancarios: permite validar rapidamente un pipeline ASR sobre grabaciones telefonicas en ingles de EE. UU. antes de invertir en modelos mayores, gracias a su tamano reducido.
- Demostraciones docentes de fine-tuning ASR: sirve como ejemplo reproducible de la Unidad 5 del curso de audio de Hugging Face, con scripts y splits incluidos.
- Clasificacion previa de intenciones en atencion al cliente: la transcripcion generada puede alimentar un modulo de NLP que detecte el motivo de la llamada (saldo, transferencia, tarjeta) en un entorno controlado.
- Pruebas de concepto en dispositivos con recursos limitados: al ocupar 0,2 GB, puede ejecutarse en CPU o en GPUs de gama baja para experimentos offline.
- Generacion de subtitulos de prueba en ingles para audios telefonicos de dominio bancario, siempre con revision humana posterior.
- Evaluacion comparativa de tecnicas de normalizacion de texto (WER normalizado frente a ortografico) en investigacion sobre metricas ASR.
- Base para un segundo ajuste fino con datos propios del mismo dominio, aprovechando que la licencia Apache 2.0 permite modificacion y redistribucion.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados por un tercero):

| Benchmark | Dataset | Metrica | Valor |
|---|---|---|---|
| ASR | MINDS-14 US English (en-US) | WER (normalizado) | 0,312869 |
| ASR | MINDS-14 US English (en-US) | WER ortografico | 0,310919 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K no aplican a esta tarea).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (37,76 M de parametros); menos de 0,5 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso en Raspberry Pi para audios cortos.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), ademas de exportaciones habituales a ONNX o llama.cpp/whisper.cpp si se convierten los pesos (no documentado por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera inferencia en tiempo real o mas rapida en CPU moderna para clips de hasta 30 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idioma | Licencia | WER en MINDS-14 en-US |
|---|---|---|---|---|---|
| Baonenha1/whisper-tiny-minds14-en-us | 37,76 M | 30 s (Whisper Tiny) | en | apache-2.0 | 0,312869 (declarado) |
| openai/whisper-tiny | 37,76 M | 30 s | multilingue | apache-2.0 | no disponible |
| openai/whisper-base | 74,4 M | 30 s | multilingue | apache-2.0 | no disponible |
| openai/whisper-small | 244 M | 30 s | multilingue | apache-2.0 | no disponible |

No se dispone de resultados publicados de los modelos base de OpenAI sobre este split concreto en la informacion proporcionada, por lo que la comparacion cuantitativa directa no es posible.

## Limitaciones y advertencias

- WER elevado (0,312869) incluso en el dominio de evaluacion: aproximadamente una de cada tres palabras se transcribe mal, lo que lo hace inadecuado para produccion sin revision humana.
- Especializado en un unico dominio (consultas bancarias telefonicas en ingles de EE. UU.); su rendimiento fuera de ese ambito sera previsiblemente peor.
- Solo soporta ingles; no debe usarse con otros idiomas aunque el modelo base los soporte.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar palabras o frases en audios ruidosos o con silencios.
- Sesgos inheridos del dataset MINDS-14 y del modelo base Whisper Tiny, no evaluados por el autor.
- Los resultados son declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar los terminos del dataset MINDS-14 para usos derivados.
- No hay informacion sobre cuantizaciones oficiales ni sobre el comportamiento en audio de mas de 30 s (requiere segmentacion manual).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Baonenha1/whisper-tiny-minds14-en-us
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset: https://huggingface.co/datasets/PolyAI/minds14
- Curso de audio de Hugging Face (Unidad 5): https://huggingface.co/learn/audio-course
- Repositorio oficial de Whisper (OpenAI): https://github.com/openai/whisper
