# LightTone/LightTone-TTS-v1-Nano

## Resumen

LightTone-TTS-v1-Nano es un modelo de sintesis de voz (text-to-speech) ligero de 97,7 millones de parametros desarrollado por LightTone. Convierte texto en audio en coreano, ingles y japones, con seis voces predefinidas (una femenina y una masculina por idioma) y salida a 44,1 kHz. Su propuesta principal es la eficiencia: el modelo se distribuye en formato ONNX y TensorRT, se ejecuta en CPU con Python 3.11 —al menos en el caso del ingles— y genera a una velocidad muy superior a la de tiempo real.

La relevancia actual del modelo radica en su relacion tamano/velocidad para despliegues en produccion: con un repositorio de 0,6 GB y una inferencia de cuatro pasos en TensorRT, esta disenado para aplicaciones con requisitos de latencia estrictos. El entrenamiento se realizo en unas 10,2 horas sobre dos GPU NVIDIA GeForce RTX 5090, un presupuesto de computo muy reducido.

Su licencia (BigScience OpenRAIL-M para los pesos, MIT para el codigo de inferencia) permite uso comercial con condiciones, aunque exige divulgar que el audio es generado por IA al compartirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS en formato ONNX y TensorRT; no se especifica el tipo de red) |
| Parametros totales | 97,7 M |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (modelo de texto a voz, sin ventana de contexto textual documentada) |
| Tipos de cuantizacion | No disponible (se distribuyen artefactos ONNX y TensorRT; no se detallan niveles de cuantizacion) |
| Idiomas soportados | Coreano (ko), ingles (en), japones (ja) |
| Licencia | BigScience OpenRAIL-M (pesos); MIT (codigo de inferencia) |
| Formato de pesos | ONNX, TensorRT; voces en formato propietario .ltv |

## Arquitectura y entrenamiento

La model card no documenta detalles de la arquitectura de red mas alla de que la inferencia se realiza mediante artefactos ONNX y TensorRT, y que el modelo peso es de 97,7 millones de parametros. Se menciona que la generacion en TensorRT emplea cuatro pasos de inferencia, lo que sugiere un modelo de sintesis de tipo pocos pasos (probablemente difusion o flow matching, aunque esto no se confirma explicitamente en la informacion disponible).

El entrenamiento se llevo a cabo durante aproximadamente 10,2 horas sobre dos GPU NVIDIA GeForce RTX 5090. No se indica el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de optimizacion por preferencias (RLHF/DPO) o aprendizaje por refuerzo. El frontend incluye un modulo de G2P ("polyg2p", para la conversion grafema a fonema del coreano), lo que indica que la conversion de texto a fonetica se gestiona de forma explicita en preprocesado.

## Capacidades

- Sintesis de voz (texto a audio) en coreano, ingles y japones.
- Seis voces predefinidas: femenina y masculina por cada idioma.
- Salida de audio a 44,1 kHz.
- Inferencia de cuatro pasos en TensorRT para minimizar la latencia.
- Ejecucion en CPU con ONNXRuntime (ejemplo de Python 3.11 para ingles).
- No se documentan capacidades de clonacion de voz, control de emociones, prosodia configurable ni ajuste de estilo.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Narracion de contenidos multilingues: el modelo puede renderizar textos en coreano, ingles o japones con la misma arquitectura, util para medios o cursos que publiquen en los tres idiomas.
- Asistentes de voz embebidos en dispositivos o simuladores: el tamano (97,7 M de parametros, repositorio de 0,6 GB) y la ejecucion en CPU permiten desplegar TTS local sin GPU.
- Interfaces de voz con requisitos de baja latencia: con una velocidad de 10,81 ms por cada 100 caracteres en ingles y un factor de tiempo real de 0,002053, el modelo es adecuado para respuestas casi instantaneas en bots.
- Prototipado rapido en entornos de investigacion: al poder usar ONNXRuntime en CPU, se puede integrar en pipelines de experimentacion sin necesidad de infraestructura GPU.
- Generacion de audio para aplicaciones de accesibilidad: lectura de textos para usuarios con discapacidad visual, con salida a 44,1 kHz y calidad estimada de UTMOS 4,140.
- Evaluacion de calidad de voz en pruebas A/B: disponer de seis presets comparables facility la seleccion de voz para un producto.
- Pruebas en entornos de CI/CD para sintetizar prompts o mensajes de prueba en ingles, coreano o japones sin dependencias de servicios externos.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| UTMOS (naturalidad estimada) | 4,140 | Media de los dos presets en ingles; 12 frases en ingles por preset |
| Tasa de error de palabras (WER) | 0,68 % | Mismo conjunto de prueba |
| Tiempo por 100 caracteres (ingles) | 10,81 ms | Ejecucion independiente en RTX 5090 dedicada |
| Factor de tiempo real (RTF) | 0,002053 | Misma ejecucion en RTX 5090 |

La model card indica que los resultados proceden de una comparativa sobre siete modelos TTS, pero no incluye los valores de los modelos comparados en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible. El ejemplo oficial de Python se ejecuta en CPU con ONNXRuntime, por lo que no se requiere GPU para ingles.
- GPU recomendadas: los benchmarks de velocidad se midieron en una NVIDIA GeForce RTX 5090; no se detallan otras GPU.
- Cabe en GPU de consumo: si, segun los datos publicados, el modelo se ejecuta en CPU y el rendimiento se midio en RTX 5090; el peso de 0,6 GB sugiere que cabe en cualquier GPU de consumo actual con al menos unos pocos GB de VRAM.
- Opciones de despliegue: ONNXRuntime (CPU), TensorRT; la libreria del repositorio es "tensorrt". No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables o sin soporte documentado).
- Latencia y throughput: en ingles, 10,81 ms por 100 caracteres y RTF 0,002053 en RTX 5090. No se publican datos por idioma ni en CPU para latencia.

## Comparativa con modelos similares

No se dispone de datos comparativos completos dentro de la informacion proporcionada. La model card indica que se midieron siete modelos TTS, pero solo se reportan los valores de LightTone. Como referencias de la misma categoria (TTS ligeros multilingues):

| Modelo | Parametros | Idiomas | Formato | Licencia | Rendimiento conocido |
|---|---|---|---|---|---|
| LightTone-TTS-v1-Nano | 97,7 M | ko, en, ja | ONNX, TensorRT | OpenRAIL-M | UTMOS 4,140; RTF 0,002053 |
| Modelos comparados del estudio | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo hay seis voces predefinidas; no se documenta clonacion de voz ni control de estilo o emocion.
- El modelo solo cubre coreano, ingles y japones; no se ha entrenado para castellano, por lo que no es adecuado para aplicaciones en espanol.
- El entrenamiento de 10,2 horas es corto; el rendimiento (UTMOS 4,140, WER 0,68 %) se reporta solo en ingles y no hay resultados publicados para coreano o japones.
- Los datos de calidad se basan en 12 frases en ingles por preset; el conjunto de evaluacion es pequeno.
- Riesgo de sesgos en las voces y en la pronunciacion: no se documenta analisis de sesgo ni de robustez ante texto mal formado o idiomas mezclados.
- La licencia OpenRAIL-M contiene restricciones de uso y exige el uso responsable de IA; se deben consultar el parrafo 5 y el anexo A antes de un uso comercial.
- Se exige divulgar que el audio es generado por IA cuando se comparte.
- El formato de voz .ltv es propietario y no hay documentacion en la informacion disponible sobre su portabilidad a herramientas externas.
- El repositorio indica una descarga de 0 y 0 likes en el momento de la consulta; el soporte de la comunidad y la documentacion son minimos.

## Enlaces

- Hugging Face: https://huggingface.co/LightTone/LightTone-TTS-v1-Nano
- Demo en video (27 s): https://huggingface.co/LightTone/LightTone-TTS-v1-Nano/resolve/main/media/intro.mp4
- Benchmarks: https://huggingface.co/LightTone/LightTone-TTS-v1-Nano/blob/main/BENCHMARKS.md
- Voces: https://huggingface.co/LightTone/LightTone-TTS-v1-Nano/tree/main/voices
- Licencia de pesos (OpenRAIL-M): https://huggingface.co/LightTone/LightTone-TTS-v1-Nano/blob/main/LICENSE
- Licencia de codigo (MIT): https://huggingface.co/LightTone/LightTone-TTS-v1-Nano/blob/main/LICENSE-CODE
- Avisos de terceros: https://huggingface.co/LightTone/LightTone-TTS-v1-Nano/blob/main/THIRD_PARTY_NOTICES.md
