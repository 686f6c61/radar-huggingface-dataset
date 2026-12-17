# edgeinfinity/MTTSv2-VoiceClone

## Resumen

MTTSv2-VoiceClone es un modelo de sintesis de voz (text-to-speech) con capacidad de clonacion de voz, desarrollado por el usuario edgeinfinity dentro del proyecto MAICA. Se trata de un fine-tuning mediante LoRA del modelo base VoxCPM2 de OpenBMB, con el adaptador de la iteracion 3.000 ya fusionado en el fichero `model.safetensors`. El repositorio se distribuye como checkpoint completo e incluye el AudioVAE, la configuracion y el tokenizador necesarios para la inferencia.

El modelo resuelve el problema de generar voz sintetica personalizada en chino e ingles a partir de audio de referencia, lo que permite crear locuciones con una identidad vocal concreta sin entrenar un modelo desde cero. Con 2.290.004.544 parametros y un repositorio de 5,0 GB en formato safetensors, esta pensado para integrarse en pipelines de TTS mediante la libreria `voxcpm`.

Su relevancia es limitada pero concreta: es un ejemplo de adaptacion ligera de un modelo TTS open source para un caso de uso acotado (el ecosistema MAICA), publicado sin descargas ni valoraciones en el momento de la consulta y sin una licencia explicita propia mas alla de la referencia a la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS derivado de VoxCPM2, con AudioVAE incluido) |
| Parametros totales | 2.290.004.544 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | no disponible en el repositorio; se referencia la licencia Apache 2.0 del modelo original VoxCPM2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que MTTSv2-VoiceClone es un fine-tuning de VoxCPM2 (openbmb/VoxCPM2) mediante un adaptador LoRA entrenado hasta el paso 3.000, que ya ha sido fusionado en los pesos finales. El checkpoint se publica como modelo completo junto con el AudioVAE, la configuracion y el tokenizador, y se carga con la libreria `voxcpm`. No se detalla la arquitectura interna del modelo base (tipo de backbone, mecanismo de atencion ni diseño del decodificador de audio) en la informacion proporcionada.

Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La unica informacion sobre el proceso de entrenamiento es la existencia del adaptador LoRA fusionado en el paso 3.000 y la relacion de fine-tuning respecto al modelo base. La clonacion de voz se apoya en audio de referencia acompanado de su transcripcion: el repositorio incluye `ref.wav` (chino, 4,35 s) y `ref_en.wav` (ingles, 9,85 s), con las transcripciones correspondientes en `ref_text.txt`, donde debe eliminarse la etiqueta de idioma al inicio de cada linea antes de pasarla al modelo.

## Capacidades

- Sintesis de voz (text-to-speech) en chino e ingles.
- Clonacion de voz a partir de audio de referencia con transcripcion asociada.
- Continuacion de audio (audio continuation) emparejando cada grabacion con su linea en `ref_text.txt`.
- Carga como checkpoint completo con AudioVAE, configuracion y tokenizador incluidos.
- Integracion mediante la libreria `voxcpm`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada mas alla de la referencia para clonacion.

## Casos de uso

- Doblaje y locucion en chino e ingles: el modelo permite generar voz con una identidad vocal concreta a partir de un clip de referencia de pocos segundos (4,35 s en chino, 9,85 s en ingles), adecuado para producir versiones localizadas de contenido.
- Personajes virtuales y asistentes con voz consistente: al fijar un audio de referencia, se mantiene el timbre entre sesiones, lo que resulta util en aplicaciones de compania conversacional como el ecosistema MAICA.
- Prototipado de interfaces de voz: para desarrolladores que necesitan evaluar rapidamente una voz personalizada sin entrenar un TTS desde cero, el checkpoint fusionado se carga directamente con `voxcpm`.
- Generacion de audiolibros y narraciones: la clonacion permite mantener una voz estable a lo largo de fragmentos, aunque la longitud de contexto no esta documentada y conviene validar la consistencia en textos largos.
- Pruebas de continuacion de audio: el par referencia-transcripcion incluido en el repositorio sirve para validar el pipeline de audio continuation antes de integrarlo en produccion.
- Investigacion sobre adaptacion LoRA en TTS: el modelo documenta un caso real de fine-tuning con adaptador fusionado en el paso 3.000, util como referencia metodologica para experimentos similares sobre VoxCPM2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa, un checkpoint de 2.290.004.544 parametros en safetensors ocupa del orden de 4,6 GB en precision de 16 bits, a lo que hay que sumar el AudioVAE y el resto de componentes del repositorio (5,0 GB en total).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; por tamano de pesos es plausible en GPUs con 8 GB o mas de VRAM, pero no hay datos oficiales que lo confirmen.
- Opciones de despliegue: la libreria indicada es `voxcpm`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MTTSv2-VoiceClone | 2.290.004.544 | no disponible | zh, en | no disponible (referencia a Apache 2.0 del base) | Hugging Face, 0 descargas |
| openbmb/VoxCPM2 (modelo base) | no disponible | no disponible | no disponible | Apache 2.0 (segun referencia en el repositorio) | Hugging Face |
| Otras alternativas TTS de clonacion | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa solida que permite la informacion disponible es frente a su modelo base, VoxCPM2: MTTSv2-VoiceClone anade un fine-tuning LoRA fusionado y material de referencia especifico (audios y transcripciones) para clonacion de voz en chino e ingles. No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia del repositorio figura como no disponible; solo se enlaza la licencia Apache 2.0 del modelo original VoxCPM2, por lo que el uso comercial debe verificarse con el autor y con los terminos de MAICA.
- El repositorio registra 0 descargas y 0 valoraciones, sin evidencia publica de validacion por terceros.
- Solo se soportan chino e ingles; no hay soporte documentado para castellano ni otros idiomas.
- La longitud de contexto no esta documentada, lo que impide garantizar la consistencia de la voz en textos largos.
- La clonacion de voz plantea riesgos de uso indebido (suplantacion, deepfakes de audio); no se documentan salvaguardas tecnicas en la informacion disponible.
- El proyecto remite a los terminos de servicio de MAICA (https://maica.monika.love/tos), que deben revisarse antes de cualquier despliegue.
- La model card indica que la introduccion fue escrita por IA y remite a la web del proyecto para la vision completa, lo que limita la precision de la documentacion tecnica disponible.
- No hay datos de benchmarks, latencia ni requisitos de hardware, por lo que el rendimiento en produccion no puede estimarse con rigor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/edgeinfinity/MTTSv2-VoiceClone
- Modelo base VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Proyecto MAICA: https://maica.monika.love
- Terminos de servicio de MAICA: https://maica.monika.love/tos
