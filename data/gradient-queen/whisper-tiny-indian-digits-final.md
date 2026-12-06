# gradient-queen/whisper-tiny-indian-digits-final

## Resumen

Whisper-tiny-indian-digits-final es un ajuste fino (fine-tuning) del modelo openai/whisper-tiny, desarrollado por el usuario gradient-queen. Se trata de un modelo de reconocimiento automatico del habla (ASR) especializado en la transcripcion de digitos hablados del 1 al 10 en ingles con acento indio. El modelo parte de la arquitectura encoder-decoder transformer de Whisper, con 37,7 millones de parametros totales, y ha sido entrenado sobre el dataset gradient-queen/spoken-digits-indian-english.

El problema que resuelve es muy acotado: la transcripcion fiable de numeros aislados pronunciados por hablantes de ingles indio, un escenario comun en sistemas de atencion telefonica, verificacion de identidad por voz o formularios dictados por telefono. Al especializarse en un vocabulario tan reducido, el modelo puede ofrecer una precision superior a la del Whisper-tiny original en esa tarea concreta, a costa de perder cualquier capacidad general de transcripcion.

Es relevante ahora por su tamano minimo (0,3 GB de repositorio, apto para dispositivos con recursos limitados) y su licencia MIT, que permite uso comercial sin restricciones. No obstante, su alcance funcional es extremadamente limitado y no debe confundirse con un modelo ASR de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 37.760.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (repo incluye safetensors y onnx) |
| Idiomas soportados | en (ingles, especificamente acento indio) |
| Licencia | MIT |
| Formato de pesos | safetensors, onnx |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura original de Whisper-tiny: un transformer encoder-decoder con atencion multi-cabeza, entrenado originalmente por OpenAI para ASR multilingue y traduccion de voz. El ajuste fino se realizo sobre el dataset gradient-queen/spoken-digits-indian-english, con audio remuestreado a 16.000 Hz, mono, PCM, y transcripciones normalizadas en minusculas con etiquetas textuales ("zero", "one", ..., "ten").

Los hiperparametros de entrenamiento documentados son: tasa de aprendizaje 1e-4, tamano de lote 16, optimizador AdamW, 50 pasos de warmup, 500 pasos maximos y precision mixta fp16. No se documenta el numero total de tokens de audio ni la composicion exacta del dataset. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales. La innovacion tecnica es minima: se trata de un fine-tuning estandar sobre un vocabulario cerrado de once clases.

## Capacidades

- Reconocimiento de digitos hablados del 1 al 10 (incluyendo "zero") en ingles con acento indio.
- Transcripcion de audio corto y aislado mediante pipeline automatic-speech-recognition de Transformers.
- Salida en texto normalizado en minusculas.
- Exportacion a ONNX para despliegue en entornos sin PyTorch.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta vision ni audio mas alla de la transcripcion de digitos.
- Capacidad multilingue limitada exclusivamente al ingles (acento indio).

## Casos de uso

- Verificacion de identidad por voz en call centers: el modelo transcribe los digitos dictados por el usuario (por ejemplo, los ultimos cuatro digitos de una tarjeta) para compararlos con el registro, gracias a su especializacion en numeros aislados.
- Formularios telefonicos automatizados: integrado en un IVR, convierte respuestas numericas dictadas (edad, codigo postal parcial, cantidad) en texto para su procesamiento posterior.
- Encuestas de satisfaccion por telefono: recoge puntuaciones numericas del 1 al 10 pronunciadas por el encuestado y las registra en la base de datos.
- Sistemas de acceso por codigo numerico dictado: en aplicaciones de baja criticidad donde el usuario pronuncia un codigo de digitos y el modelo lo transcribe para validacion.
- Preprocesamiento en pipelines de datos: etiquetado automatico de audios cortos con numeros para construir datasets de ASR de mayor tamano.
- Despliegue en dispositivos edge: su tamano de 37,7 millones de parametros y su exportacion ONNX permiten ejecutarlo en Raspberry Pi o moviles para tareas de dictado numerico sin conexion.
- Prototipado rapido de interfaces de voz: al ser un modelo pequeno y con licencia MIT, sirve como base para experimentar con fine-tunings sobre vocabularios cerrados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara la metrica WER como metrica de evaluacion, pero no proporciona valores numericos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,1 GB (37,7 millones de parametros), mas overhead de activaciones y del pipeline.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060, RTX 2060, RTX 3060, RTX 4090) o incluso CPU.
- Cabe holgadamente en GPU consumer e incluso en dispositivos de gama baja.
- Opciones de despliegue: pipeline de Transformers (PyTorch), ONNX Runtime, y potencialmente llama.cpp/Ollama no aplican al no ser un modelo de lenguaje; vLLM y TGI no estan orientados a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia muy baja en GPU y aceptable en CPU para audios cortos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gradient-queen/whisper-tiny-indian-digits-final | 37,7 M | ventanas de 30 s | en (acento indio) | MIT | Hugging Face |
| openai/whisper-tiny | 39 M | ventanas de 30 s | multilingue | MIT | Hugging Face |
| openai/whisper-base | 74 M | ventanas de 30 s | multilingue | MIT | Hugging Face |
| openai/whisper-small | 244 M | ventanas de 30 s | multilingue | MIT | Hugging Face |

El modelo ajustado sacrifica la cobertura multilingue y la transcripcion general de Whisper-tiny a cambio de una especializacion en digitos con acento indio. Whisper-base y Whisper-small ofrecen mayor capacidad general y precision en ASR abierto, pero no estan especializados en este dominio concreto. No se dispone de datos de rendimiento comparativo (WER) para cuantificar la mejora.

## Limitaciones y advertencias

- Optimizado exclusivamente para pronunciaciones cortas y aisladas de digitos; el rendimiento se degrada en frases conversacionales, digitos continuos o audio no ingles.
- No debe usarse como modelo ASR de proposito general.
- Riesgo de alucinacion: como todo modelo Whisper, puede generar texto no presente en el audio, especialmente con ruido o silencios.
- Sesgos potenciales derivados del dataset de entrenamiento (hablantes de ingles indio), con posible peor rendimiento en otros acentos o condiciones acusticas.
- Limitacion de idioma: solo ingles; no soporta castellano ni otras lenguas.
- Licencia MIT: permite uso comercial sin restricciones, pero el autor no ofrece garantias sobre la precision en produccion.
- El modelo tiene muy pocas descargas (96) y ningun "like", lo que sugiere escasa validacion por parte de la comunidad.
- No se documentan resultados de evaluacion numericos, lo que dificulta estimar su calidad real frente al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gradient-queen/whisper-tiny-indian-digits-final
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset de entrenamiento: https://huggingface.co/datasets/gradient-queen/spoken-digits-indian-english
