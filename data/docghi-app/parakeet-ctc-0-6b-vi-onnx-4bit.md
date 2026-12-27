# docghi-app/parakeet-ctc-0.6b-vi-onnx-4bit

## Resumen

Parakeet CTC 0.6B Vietnamese ONNX 4-bit es una conversión cuantizada del modelo de reconocimiento automático del habla (ASR) nvidia/parakeet-ctc-0.6b-Vietnamese, publicada por el usuario docghi-app en Hugging Face. Se trata de un modelo CTC de aproximadamente 0,6 mil millones de parámetros, convertido a formato ONNX y cuantizado a 4 bits para su uso offline en teléfonos y portátiles mediante ONNX Runtime. El repositorio ocupa unos 0,5 GB y contiene un único fichero de pesos (`nghe.onnx`, 497.903.650 bytes).

El modelo está especializado exclusivamente en transcripción de voz en vietnamita (`vi`) y resuelve el problema de ejecutar reconocimiento de voz local en dispositivos con recursos limitados, sin necesidad de conexión a Internet ni de hardware dedicado. La reducción a 4 bits y el formato ONNX lo sitúan como una alternativa ligera frente al modelo original de NVIDIA para despliegues en el borde.

Es relevante porque demuestra un flujo de cuantización práctica de un modelo ASR de NVIDIA para inferencia en CPU y dispositivos móviles, aunque conviene señalar que no es una publicación oficial de NVIDIA ni cuenta con su respaldo, tal y como indica la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC (modelo ASR basado en el modelo original de NVIDIA; arquitectura interna detallada no disponible) |
| Parametros totales | ~0,6 mil millones (0.6B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizacion a 4 bits sobre formato ONNX |
| Idiomas soportados | Vietnamita (`vi`) |
| Licencia | NVIDIA Open Model License (etiqueta `license: other`) |
| Formato de pesos | ONNX (`nghe.onnx`, 4 bits) |

## Arquitectura y entrenamiento

El modelo deriva de nvidia/parakeet-ctc-0.6b-Vietnamese, un modelo de reconocimiento automático del habla con cabeza de decodificación CTC (Connectionist Temporal Classification) y en torno a 0,6B de parámetros. La model card del repositorio no detalla la arquitectura interna (tipo de transformer, capas, mecanismos de atención ni número de tokens de entrenamiento), por lo que esos datos deben considerarse no disponibles en esta ficha.

La intervención realizada por docghi-app consiste exclusivamente en la conversión a ONNX y la cuantización a 4 bits, sin reentrenamiento. No se mencionan procesos de RLHF, DPO ni datasets adicionales. Los pesos se empaquetan en un único fichero `nghe.onnx` de unos 498 MB, coherente con una compresión a 4 bits de un modelo de 0,6B de parámetros.

## Capacidades

- Transcripción de voz a texto en vietnamita (`automatic-speech-recognition`).
- Decodificación CTC, adecuada para transcripción offline sin componente de lenguaje externo.
- Ejecución local en dispositivos móviles y portátiles mediante ONNX Runtime.
- Inferencia sin conexión a red (offline speech recognition).
- No se documentan capacidades de tool calling, agentes, visión, audio bidireccional ni razonamiento multi-paso.
- Soporte multilingüe limitado al vietnamita.

## Casos de uso

- Dictado offline en aplicaciones móviles: integración del fichero ONNX mediante ONNX Runtime para transcribir voz del usuario sin enviar audio a la nube, aprovechando el tamaño reducido de 4 bits.
- Subtitulado local en portátiles: transcripción de grabaciones en vietnamita procesadas íntegramente en CPU, útil en entornos sin conectividad o con requisitos de privacidad.
- Transcripción de notas de voz en aplicaciones de productividad: conversión de mensajes de audio a texto con un modelo de 0,6B que cabe en memoria de dispositivos modestos.
- Prototipado de pipelines ASR en investigación: banco de pruebas ligero para experimentar con cuantización 4-bit y ONNX Runtime antes de desplegar el modelo original.
- Automatización de transcripción en dispositivos empotrados: ejecución en edge computing donde no es viable cargar modelos de varios gigabytes.
- Evaluación comparativa de cuantización: medición de la degradación de WER (11,9 % en limpio y 16,9 % con ruido en 30 clips de FLEURS) frente al modelo sin cuantizar para decidir el punto de equilibrio precisión/tamaño.

## Benchmarks y rendimiento

La model card reporta únicamente mediciones propias de WER sobre 30 clips del conjunto FLEURS en vietnamita:

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| WER (limpio) | 11,9 % | FLEURS vietnamita (30 clips) | Muestra pequeña; valor orientativo |
| WER (con ruido añadido) | 16,9 % | FLEURS vietnamita (30 clips) | Muestra pequeña; valor orientativo |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero ONNX ocupa aproximadamente 498 MB; se recomienda al menos ~0,6–1 GB de RAM disponible para cargar pesos y buffers de inferencia.
- GPU recomendadas: no hay recomendaciones específicas en la información disponible; al tratarse de ONNX de 4 bits, está pensado para CPU y GPUs de bajo consumo.
- Cabe en GPU de consumo: sí, por su tamaño reducido (0,5 GB), sería ejecutable en cualquier GPU consumer con suficiente memoria, aunque el diseño apunta a ejecución en CPU y móvil.
- Opciones de despliegue: ONNX Runtime (principal, según la model card); no se documentan integraciones específicas con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; no se proporcionan mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| docghi-app/parakeet-ctc-0.6b-vi-onnx-4bit | ~0,6B | No disponible | WER 11,9 % limpio / 16,9 % con ruido (FLEURS, 30 clips) | NVIDIA Open Model License | Hugging Face (repo de terceros) |
| nvidia/parakeet-ctc-0.6b-Vietnamese | ~0,6B | No disponible | No disponible en esta ficha | NVIDIA Open Model License | Hugging Face (modelo original de NVIDIA) |
| Otras alternativas ASR en vietnamita | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos suficientes para comparar con otros modelos ASR de vietnamita distintos del modelo base.

## Limitaciones y advertencias

- No es una publicación oficial de NVIDIA: la model card declara explícitamente que NVIDIA no respalda esta versión.
- Los valores de WER (11,9 % y 16,9 %) se obtuvieron sobre solo 30 clips de FLEURS, por lo que son orientativos y no representan una evaluación robusta.
- Riesgo de errores de transcripción: la propia model card recomienda revisar las transcripciones antes de confiar en ellas.
- La cuantización a 4 bits puede degradar la precisión respecto al modelo base sin cuantizar; no se reporta comparación directa de WER entre ambos.
- Idioma único (vietnamita): no apto para transcripción multilingüe.
- Restricciones de licencia: NVIDIA Open Model License, con condiciones específicas que deben revisarse para uso comercial (ficheros `LICENSE` y `NOTICE` incluidos en el repo).
- Contexto y longitud máxima de audio soportada no documentados.
- Repositorio sin descargas ni valoraciones hasta la fecha, lo que reduce la evidencia empírica de su uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/docghi-app/parakeet-ctc-0.6b-vi-onnx-4bit
- Modelo base: https://huggingface.co/nvidia/parakeet-ctc-0.6b-Vietnamese
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
