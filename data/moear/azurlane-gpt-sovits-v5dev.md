# Moear/AzurLane-GPT-SoVITS-V5dev

## Resumen

AzurLane-GPT-SoVITS-V5dev es un conjunto de pesos experimentales de GPT-SoVITS (version V5dev) entrenados por el usuario Moear sobre voces del juego Azur Lane. El modelo no es un LLM generativo de texto, sino un sistema de sintesis de voz con clonacion por referencia: un unico GPT y un unico SoVITS compartidos para todos los personajes, de modo que el timbre se controla mediante un audio de referencia del personaje. Se distribuye como fine-tune del modelo base lj1995/GPT-SoVITS y esta orientado a la generacion de voz en japones y chino.

El repo ocupa 2,5 GB e incluye los checkpoints GPT de las rondas 1 a 15 y LoRA de SoVITS de rango 32 de las rondas 1 y 2, junto con metadatos de hasta 933 identificadores de voz. El entrenamiento se realizo sobre el dataset Moear/AzurLane-Voice-20261118 (50.759 clips, unas 138,3 horas, 902 IDs de barco mas 114 clips de TB). Es relevante para desarrolladores que quieran sintetizar voces de personajes concretos con un solo modelo y cambiar de personaje cambiando la referencia, sin entrenar un modelo por voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-SoVITS V5dev (GPT autoregresivo + SoVITS, sintesis de voz con clonacion por referencia) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints `.ckpt` y LoRA `.pth` en precision de entrenamiento) |
| Idiomas soportados | japones (ja), chino (zh) |
| Licencia | no disponible |
| Formato de pesos | `.ckpt` (GPT), `.pth` (SoVITS LoRA), `.pth` (vocoder) |
| Tamano del repositorio | 2,5 GB |
| Modelo base | lj1995/GPT-SoVITS |
| Dataset de entrenamiento | Moear/AzurLane-Voice-20261118 |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Se trata de un fine-tune de GPT-SoVITS en su variante V5dev, un pipeline de TTS de dos etapas: un modelo GPT que predice unidades semanticas a partir del texto y de la referencia, y un modelo SoVITS (con vocoder) que convierte esas unidades en audio. El autor mantiene un unico GPT y un unico SoVITS para todos los personajes, y la identidad vocal se selecciona mediante un audio de referencia con su transcripcion y etiqueta de idioma. El repositorio conserva los checkpoints GPT de las rondas 1 a 15 y LoRA de SoVITS de rango 32 de las rondas 1 y 2, con sumas SHA256 para verificacion.

El entrenamiento uso el snapshot `39d126bfbaf30311b0518ca8549cc820fc98d92c` del dataset Moear/AzurLane-Voice-20261118: 50.759 clips y aproximadamente 138,3 horas, con 49.727 clips en japones y 1.032 en chino, 902 IDs de barco y 114 clips de TB, totalizando 933 IDs de voz con variantes de idioma y de locucion etiquetadas por separado. No se indica en la informacion disponible si hubo RLHF, DPO ni detalles de la funcion de perdida. La evaluacion se realizo con 32 pasos de inferencia y CFG 1,30.

## Capacidades

- Sintesis de voz (text-to-speech) en japones y chino con clonacion de timbre por audio de referencia.
- Reutilizacion de un unico modelo para multiples personajes: el cambio de voz se hace cambiando la referencia, no el checkpoint.
- Clonacion entre idiomas: el autor reporta 14 de las 16 frases de evaluacion en chino generadas con referencia en japones.
- Control de prosodia y estilo mediante la referencia de audio y su transcripcion.
- Uso mediante servidor HTTP local de GPT-SoVITS (puerto 9880) con modo de hablante y nombre de modelo.
- Integracion con el cliente Neiroha mediante proveedor GPT-SoVITS.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni modo de pensamiento: es exclusivamente un modelo de voz.

## Casos de uso

- Doblaje de personajes de Azur Lane: el modelo sintetiza frases nuevas con el timbre de cualquiera de los 933 IDs de voz disponibles, usando como referencia el clip del personaje en el ZIP de referencias y su transcripcion.
- Prototipado de mods y contenido derivado: permite generar lineas de voz para personajes concretos (por ejemplo, `al-ship-20212-ja-v5dev` para Belfast) sin entrenar un modelo por personaje.
- Asistentes con voz de personaje en escritorio: integrado en Neiroha como proveedor GPT-SoVITS en `http://127.0.0.1:9880`, el modelo atiende peticiones de sintesis con el nombre de voz del personaje.
- Evaluacion de tecnicas de clonacion: el repo incluye pesos de varias rondas y LoRA, lo que permite comparar configuraciones (GPT 15 con SoVITS oficial frente a GPT 15 con LoRA de SoVITS) sobre el mismo conjunto de referencias.
- Generacion de audio para videos y fan films: sintesis de lineas en japones y chino con coherencia de timbre dentro de una misma escena, cambiando de voz entre personajes.
- Investigacion en TTS multilingue con referencias cruzadas: el modelo sirve para estudiar la transferencia de timbre de japones a chino en un dominio acotado de voces de personaje.

## Benchmarks y rendimiento

El autor publica una evaluacion sobre 16 voces y 40 lineas reservadas (24 en japones, 16 en chino), con las mismas referencias para todas las configuraciones. Las columnas de voz son similitud ERes2NetV2 / WavLM (mas alto mejor); las de error son tasas de error de transcripcion automatica (mas bajo mejor).

| Configuracion | Voz japones (ERes2NetV2 / WavLM) | Error kana japones | Voz chino (ERes2NetV2 / WavLM) | Error caracter chino |
|---|---:|---:|---:|---:|
| V2ProPlus (ja 12+8, zh 14+8) | 0,7935 / 0,9197 | 5,87 % | 0,7131 / 0,9251 | 4,13 % |
| V5turbo oficial zero-shot | 0,8079 / 0,9278 | 4,01 % | 0,7201 / 0,9332 | 2,87 % |
| V5dev oficial zero-shot | 0,8116 / 0,9216 | 4,15 % | 0,7638 / 0,9228 | 3,05 % |
| GPT 15 + SoVITS oficial | 0,8218 / 0,9197 | 7,58 % | 0,7552 / 0,9317 | 3,23 % |
| GPT oficial + LoRA SoVITS 2 | 0,8047 / 0,9224 | 4,15 % | 0,7282 / 0,9257 | 3,05 % |
| GPT 12 + LoRA SoVITS 2 | 0,8000 / 0,9169 | 7,73 % | 0,7129 / 0,9351 | 2,33 % |
| GPT 15 + LoRA SoVITS 1 | 0,8055 / 0,9229 | 6,58 % | 0,7226 / 0,9353 | 3,23 % |
| GPT 15 + LoRA SoVITS 2 | 0,8082 / 0,9214 | 6,58 % | 0,7297 / 0,9372 | 3,59 % |

Segun el autor, GPT 15 con LoRA de SoVITS ronda 2 obtiene la mejor puntuacion WavLM en chino, mientras que V5dev zero-shot supera a esa configuracion en ERes2NetV2 y en tasa de error de caracteres en chino. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K), ya que no aplican a un modelo de voz.

## Requisitos de hardware

- No se especifica VRAM en la informacion disponible; el repo ocupa 2,5 GB en disco y los checkpoints GPT y SoVITS son de tamano reducido para TTS, por lo que la inferencia es viable en GPU de consumo.
- El autor documenta un flujo portable para Windows con Neiroha-GPT-SoVITS V1.1.0 (paquete dividido en cuatro volumenes `.7z`), lo que sugiere ejecucion en equipos de escritorio sin GPU de datacenter.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Opciones de despliegue: WebUI oficial de GPT-SoVITS (`python webui.py`), servidor local en `http://127.0.0.1:9880`, Neiroha-GPT-SoVITS V1.1.0 y cliente Neiroha. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponible. La evaluacion se realizo con 32 pasos y CFG 1,30, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| AzurLane-GPT-SoVITS-V5dev | Fine-tune de GPT-SoVITS V5dev | ja, zh | no disponible | 933 IDs de voz del juego, checkpoints de rondas 1-15 y LoRA de SoVITS |
| GPT-SoVITS V5dev oficial (lj1995/GPT-SoVITS) | Base de TTS con clonacion | no disponible | no disponible | Zero-shot; el autor reporta mejor ERes2NetV2 en chino que sus propios fine-tunes |
| GPT-SoVITS V5turbo oficial | Base de TTS con clonacion | no disponible | no disponible | Mejor tasa de error de kana en japones (4,01 %) y de caracter en chino (2,87 %) en la evaluacion del autor |
| AzurLane-GPT-SoVITS-v2ProPlus | Fine-tune previo del mismo autor | ja, zh | no disponible | Compatible con el mismo ZIP de referencias; peor similitud de voz que V5dev en la evaluacion |

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible, por lo que el uso comercial queda sin cobertura legal clara.
- Las voces, lineas y personajes pertenecen a los titulares de derechos del juego; el propio autor advierte de ello, lo que restringe la redistribucion y el uso comercial del audio generado.
- El modelo solo cubre japones y chino; no hay soporte documentado de otros idiomas.
- Las tasas de error de transcripcion en japones de los fine-tunes (6,58 % a 7,73 %) son peores que las del V5dev oficial zero-shot (4,15 %), por lo que el fine-tune no mejora la inteligibilidad en japones.
- La evaluacion se basa en transcripcion automatica y metricas de similitud de altavoz, no en juicio humano; no se reportan pruebas de naturalidad subjetiva.
- Es un modelo de voz: no admite generacion de texto, razonamiento, tool calling ni contexto conversacional.
- El flujo de instalacion depende de un commit concreto de GPT-SoVITS (`6d51ffceafbf`) y de pesos preentrenados externos; versiones distintas pueden romper la compatibilidad, especialmente con el LoRA de SoVITS.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Moear/AzurLane-GPT-SoVITS-V5dev
- Modelo base: https://huggingface.co/lj1995/GPT-SoVITS
- Pesos preentrenados de GPT-SoVITS: https://huggingface.co/lj1995/GPT-SoVITS/tree/main
- Dataset de entrenamiento: https://huggingface.co/datasets/Moear/AzurLane-Voice-20261118
- Repositorio GPT-SoVITS: https://github.com/RVC-Boss/GPT-SoVITS
- Commit usado en entrenamiento y evaluacion: https://github.com/RVC-Boss/GPT-SoVITS/commit/6d51ffceafbf240145619af4c92408a6e54b7924
- Notas de version V5: https://github.com/RVC-Boss/GPT-SoVITS#v5-release-notes
- Paquete portable Neiroha-GPT-SoVITS V1.1.0: https://github.com/Neiroha/Neiroha-GPT-SoVITS/releases/tag/V1.1.0
- Cliente Neiroha: https://github.com/Neiroha/Neiroha/releases
- Configuracion del proveedor GPT-SoVITS en Neiroha: https://neiroha.github.io/workflow/providers/gpt-sovits
- ZIP de referencias de todos los personajes: https://huggingface.co/Moear/AzurLane-GPT-SoVITS-v2ProPlus/resolve/40750a1e7c185d7b1f1a0ffb1d74bd7491a15de7/neiroha-all-characters.zip
- Modelo previo del mismo autor: https://huggingface.co/Moear/AzurLane-GPT-SoVITS-v2ProPlus
