# ampixa/gurung-tts

## Resumen

gurung-tts es un modelo de sintesis de voz (text-to-speech) desarrollado por el usuario ampixa y publicado en Hugging Face bajo el identificador `ampixa/gurung-tts`. El modelo convierte texto en gurung (codigo ISO 639-3 `gvr`), una lengua tibetano-birmana hablada principalmente en Nepal, tambien conocida como tamu-kyi. Se trata de un modelo orientado a un idioma de bajos recursos, un ambito donde la mayoria de los sistemas TTS comerciales no ofrecen cobertura.

Tecnicamente, el repositorio se distribuye en formato ONNX y esta etiquetado como una implementacion Piper basada en la arquitectura VITS. Piper es un motor de sintesis neuronal ligero pensado para inferencia en tiempo real incluso en hardware modesto (CPU, Raspberry Pi), lo que encaja con el objetivo de dar soporte a una lengua de bajos recursos sin infraestructura de GPU dedicada.

El modelo tiene un tamano de repositorio de apenas 0.1 GB, lo que confirma su naturaleza compacta. Su relevancia actual radica en la escasez de herramientas de voz para lenguas minoritarias del Himalaya y en el uso de un pipeline estandar (Piper/VITS + ONNX) que facilita el despliegue en aplicaciones locales y de bajo coste. El acceso esta restringido (gated) y la licencia es CC BY-NC-ND 4.0, lo que limita el uso comercial y la creacion de obras derivadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (via Piper) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS, no aplica ventana de contexto de LLM) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | gurung (gvr) |
| Licencia | CC BY-NC-ND 4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo se basa en VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), una arquitectura de sintesis neuronal end-to-end que combina un codificador de texto, un predictor de duracion basado en alineamiento monotonico y un decodificador generativo con discriminadores adversariales. Piper es el runtime que empaqueta estos modelos VITS para inferencia eficiente, con soporte para phonemization y exportacion a ONNX.

No se dispone de informacion sobre el corpus de entrenamiento: numero de horas de audio, composicion del dataset, hablantes, calidad de grabacion ni proceso de alineamiento. Tampoco se documenta si hubo ajuste fino sobre un modelo multilingue previo o entrenamiento desde cero. El unico dato tecnico confirmado es la exportacion a ONNX y la integracion con el ecosistema Piper, lo que implica un pipeline de fonemizacion especifico para gurung que no se detalla en la informacion disponible.

## Capacidades

- Sintesis de voz a partir de texto en gurung (gvr).
- Generacion de audio mediante el runtime Piper, con salida tipica en formato WAV.
- Inferencia en CPU gracias a la exportacion ONNX, sin requerir GPU.
- Modelo monohablante y monoidioma: no se documenta soporte multilingue ni cambio de voz.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento (no es un modelo de lenguaje).
- No se documenta control de prosodia, emocion, velocidad ni estilo mas alla de los parametros estandar de Piper.
- No se documenta capacidad de clonacion de voz ni zero-shot voice cloning.

## Casos de uso

- Accesibilidad para hablantes de gurung: conversion de textos escritos (noticias, avisos, documentos) a audio para personas con dificultades de lectura o baja alfabetizacion, aprovechando que el modelo funciona en CPU y puede desplegarse en dispositivos locales.
- Preservacion linguistica: generacion de material audio para diccionarios, cursos y archivos de lengua gurung, dado que existen muy pocas herramientas TTS para esta lengua.
- Lectura de contenido web y aplicaciones: integracion en lectores de pantalla o navegadores que necesiten sintetizar texto en gurung, mediante el runtime Piper embebido en la aplicacion.
- Sistemas de anuncios y megafonia local: generacion de avisos pregrabados en gurung para comunidades, transporte o servicios publicos en zonas de Nepal, con inferencia offline en hardware de bajo coste.
- Asistentes de voz embebidos: despliegue en dispositivos tipo Raspberry Pi para interacciones basicas de voz en gurung, gracias al tamano reducido (0.1 GB) y la ejecucion en CPU.
- Investigacion en TTS de bajos recursos: uso como linea base o punto de comparacion en estudios sobre sintesis para lenguas tibetano-birmanas, al ser uno de los pocos modelos publicos para gvr.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; al ser ONNX y ejecutarse con Piper, la inferencia es principalmente en CPU. El repositorio ocupa 0.1 GB, por lo que la huella de memoria es muy reducida (del orden de cientos de MB incluyendo el runtime).
- GPU recomendadas: no necesarias. Piper esta disenado para CPU; cualquier GPU moderna podria acelerar la inferencia via ONNX Runtime, pero no se documenta.
- Cabe en GPU de consumo: si, aunque no es su objetivo; el modelo esta pensado para CPU y dispositivos embebidos.
- Opciones de despliegue: Piper (runtime nativo), ONNX Runtime, integraciones de Piper en Home Assistant y aplicaciones de escritorio. No se documenta soporte para vLLM, TGI ni llama.cpp (no aplican a TTS).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ampixa/gurung-tts | gurung (gvr) | VITS / Piper | ONNX | CC BY-NC-ND 4.0 | Gated en Hugging Face |
| Piper (voces oficiales) | Multiples (en, es, de, etc.) | VITS | ONNX | MIT (runtime) / varias por voz | Publico |
| Coqui TTS | Multiples | Varias (VITS, Tacotron, etc.) | PyTorch | MPL 2.0 (framework) | Publico |
| MMS-TTS (Meta) | Mas de 1000 lenguas | VITS | PyTorch | CC BY-NC 4.0 | Publico |

No se dispone de datos de rendimiento comparativo (MOS, WER, latencia) para gurung-tts frente a estas alternativas. La comparativa se limita a aspectos de licencia, formato y cobertura idiomatica.

## Limitaciones y advertencias

- Licencia CC BY-NC-ND 4.0: prohibe el uso comercial, la creacion de obras derivadas y requiere atribucion; es una de las licencias mas restrictivas para produccion.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que anade friccion al despliegue automatizado.
- Modelo monohablante y monoidioma: no cubre variantes dialectales del gurung ni cambio de voz.
- Sin datos publicos de calidad: no hay benchmarks, evaluaciones MOS ni informacion sobre el corpus de entrenamiento, por lo que la calidad de sintesis no puede verificarse a priori.
- Riesgo de errores de pronunciacion: al ser una lengua de bajos recursos, la fonemizacion y el alineamiento pueden ser imperfectos en palabras poco frecuentes o prestamos.
- Sin soporte documentado de prosodia ni emocion: la salida sera plana en cuanto a estilo.
- Uso limitado en investigacion y aplicaciones no comerciales; cualquier despliegue comercial requeriria negociar una licencia alternativa con el autor.
- El modelo no es un LLM: no procesa instrucciones, no razona y no admite tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ampixa/gurung-tts
- Piper (runtime): https://github.com/rhasspy/piper
- VITS (paper original): https://arxiv.org/abs/2106.06103
- ONNX Runtime: https://onnxruntime.ai/
