# Lucasgitguy-co/LvW-Clone-GGUF

## Resumen

LvW-Clone-GGUF es la distribucion en formato GGUF del modelo LvW-Clone, un modulo de mejora de voz (speech enhancement) orientado a limpiar muestras de audio antes de alimentar un sistema de clonacion de voz. Lo desarrolla el usuario Lucasgitguy-co (Lucas Van De Weerd) y se publica bajo licencia Apache-2.0, con pesos derivados de RE-USE de NVIDIA (licencia OpenMDW-1.1). El modelo base tiene 2.382.659 parametros y esta pensado para ejecutarse en el runtime audio.cpp, incluyendo despliegue en navegador mediante WebAssembly y WebGPU.

La relevancia practica es acotada y conviene ser explicito: el propio autor indica que la puerta de publicacion ("release gate") fallo, porque clonar a partir de la muestra limpia no supero a clonar desde la muestra ruidosa en similitud de hablante. Es decir, el modelo funciona tecnicamente (reconstruye la salida de PyTorch con 63,5-74,5 dB de diferencia segun cuantizacion) pero no demuestra la mejora de calidad que justificaria su uso en produccion. Se distribuye en dos ficheros, f32 (9,1 MiB) y f16 (4,8 MiB), y esta integrado en el proyecto webia como preprocesador del clonado de voz de ZONOS3-Mini.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RE-USE de 4 bloques (modelo de mejora de voz de NVIDIA, familia `reuse` en audio.cpp) |
| Parametros totales | 2.382.659 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto; procesa muestras de 3 a 11 s segun pruebas del autor) |
| Tipos de cuantizacion | f32 y f16 (GGUF) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 (pesos derivados de RE-USE, OpenMDW-1.1) |
| Formato de pesos | GGUF (audio.cpp) |

## Arquitectura y entrenamiento

El modelo es una adaptacion de RE-USE, una arquitectura de mejora de voz de NVIDIA basada en bloques reutilizables; la model card indica que audio.cpp carga modelos RE-USE de 4 bloques mediante el parche `audiocpp-reuse-depth.patch` del repositorio re-use-lite, fijado al commit a6e32214e762aca6126eb7206a5497f11d064303. El pipeline declarado es `audio-to-audio`: recibe audio ruidoso y devuelve audio limpio.

Los datasets citados en los metadatos son VoiceBank-DEMAND-16k (JacobLinCool) y libritts_r (mythicinfinity), ambos en ingles y a 16 kHz. No se especifica en la informacion disponible el numero de tokens o horas de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de ajuste fino adicionales (RLHF/DPO no aplican a un modelo de audio de este tipo). La innovacion tecnica destacable es la cuantizacion a GGUF para ejecucion en CPU y en navegador con WebGPU, con fidelidad respecto a la salida de PyTorch medida en dB (65,9/74,5 dB min/media en f32; 63,5/64,4 dB en f16).

## Capacidades

- Mejora de voz (speech enhancement): elimina ruido de fondo de muestras de audio en ingles.
- Audio-to-audio: transforma una muestra ruidosa en una version limpia del mismo hablante.
- Preprocesamiento para clonacion de voz: se usa delante del clonado de ZONOS3-Mini en la aplicacion webia.
- Ejecucion en navegador: soporte de WebAssembly y WebGPU via audio.cpp; en Chromium con WebGPU sobre Apple M4 proceso muestras de 3 a 11 s en 1,3 a 4,4 s, con 28 a 46 dB de diferencia respecto a PyTorch.
- Ejecucion en CPU mediante `audiocpp_cli` con `--backend cpu`.
- No soporta generacion de texto, codigo, matematicas, vision, tool calling ni razonamiento multi-paso: es un modelo puramente de audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Preprocesamiento en pipelines de clonacion de voz: limpiar la muestra de referencia antes de extraer el embedding de hablante. Es el caso de uso disenado (integracion en webia con ZONOS3-Mini), aunque el autor advierte que la mejora de similitud de hablante no se ha demostrado.
- Aplicaciones web de audio en el navegador: al ser un GGUF de 4,8 MiB (f16) ejecutable con WebGPU, permite ofrecer mejora de voz en cliente sin enviar audio a un servidor, util en herramientas de grabacion o notas de voz.
- Limpieza de grabaciones cortas en ingles: muestras de 3 a 11 s (rango probado por el autor) para podcasts, entrevistas o audios de usuario antes de transcripcion o sintesis.
- Prototipado e investigacion en mejora de voz: como referencia reproducible en audio.cpp para comparar f32 frente a f16 y medir la deriva respecto a PyTorch.
- Evaluacion de la propia puerta de calidad: el modelo sirve como caso de estudio de un release con gate fallido, util para equipos que definen criterios de aceptacion en modelos de audio.
- Integracion en herramientas de escritorio con CPU: el CLI de audio.cpp permite procesar ficheros WAV por lotes sin GPU, adecuado para entornos con recursos limitados.
- Uso educativo sobre cuantizacion GGUF de modelos de audio: comparar f32 (9,1 MiB) y f16 (4,8 MiB) y su fidelidad numerica frente al original en PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (tipo MMLU, HumanEval, GSM8K u otros). Los unicos datos cuantitativos son de fidelidad respecto a PyTorch y de latencia en navegador:

| Metrica | f32 | f16 |
|---|---|---|
| Tamano del fichero | 9,1 MiB | 4,8 MiB |
| Diferencia vs PyTorch (min) | 65,9 dB | 63,5 dB |
| Diferencia vs PyTorch (media) | 74,5 dB | 64,4 dB |

| Metrica (Chromium, WebGPU, Apple M4) | Valor |
|---|---|
| Duracion de muestra procesada | 3 a 11 s |
| Tiempo de proceso | 1,3 a 4,4 s |
| Diferencia vs salida PyTorch | 28 a 46 dB |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquier cuantizacion; el f16 ocupa 4,8 MiB y el f32 9,1 MiB en disco, por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para el modo navegador se ha probado en Apple M4 con WebGPU en Chromium.
- Cabe en GPU consumer: si, en cualquier RTX o equivalente, e incluso en iGPU y CPU.
- Opciones de despliegue: audio.cpp (`audiocpp_cli --task s2s --family reuse --model lvw-clone-cleaner-f16.gguf --backend cpu --audio noisy-sample.wav --out cleaned.wav`), y en navegador via WebAssembly/WebGPU con webia. Requiere aplicar `audiocpp-reuse-depth.patch` (re-use-lite, commit a6e32214e762aca6126eb7206a5497f11d064303) para cargar modelos RE-USE de 4 bloques.
- Latencia y throughput: 1,3 a 4,4 s para muestras de 3 a 11 s en WebGPU sobre Apple M4; no hay datos de throughput en CPU.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Los modelos de mejora de voz de referencia (por ejemplo, la familia RE-USE original de NVIDIA o modelos tipo Demucs/DeepFilterNet) no aparecen con metricas en la informacion disponible, por lo que no se puede establecer una comparativa numerica fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LvW-Clone-GGUF | 2.382.659 | no disponible (audio) | fidelidad 63,5-74,5 dB vs PyTorch; gate de calidad fallido | Apache-2.0 (derivado de OpenMDW-1.1) | GGUF en HF |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Puerta de publicacion fallida: segun el autor, clonar desde la muestra limpia no supero a clonar desde la muestra ruidosa en similitud de hablante; no debe asumirse mejora de calidad en produccion.
- Solo ingles: la model card declara `language: en`; el rendimiento en otros idiomas no esta documentado.
- Muestras cortas: las pruebas del autor cubren 3 a 11 s; el comportamiento con audios mas largos no esta documentado.
- Dependencia de audio.cpp y de un parche concreto: requiere `audiocpp-reuse-depth.patch` y el commit a6e32214e762aca6126eb7206a5497f11d064303 de re-use-lite; versiones distintas pueden no cargar el modelo.
- Licencia: el codigo y los pesos se publican como Apache-2.0, pero derivan de RE-USE de NVIDIA (OpenMDW-1.1); hay que revisar `LICENSE-OpenMDW` y `NOTICE` antes de uso comercial.
- Sin afiliacion: el autor declara no estar afiliado ni respaldado por Zyphra, NVIDIA ni Inworld.
- Riesgo de artefactos de audio: al ser un modelo de mejora de voz pequeno (2,38 M de parametros), pueden aparecer artefactos o perdida de detalle en muestras con ruido no representado en VoiceBank-DEMAND-16k o libritts_r.
- Repositorio con 189 descargas y 1 like: adopcion muy baja, sin validacion comunitaria extensa.
- No es un modelo de texto: no admite prompts, tool calling ni razonamiento; cualquier expectativa en ese sentido es erronea.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Clone-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/LvW-Clone
- audio.cpp: https://github.com/0xShug0/audio.cpp
- webia: https://github.com/Gitguy268/webia
- re-use-lite: https://github.com/Gitguy268/re-use-lite
- Dataset VoiceBank-DEMAND-16k: https://huggingface.co/datasets/JacobLinCool/VoiceBank-DEMAND-16k
- Dataset libritts_r: https://huggingface.co/datasets/mythicinfinity/libritts_r
