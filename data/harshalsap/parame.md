# harshalsap/parame

## Resumen

ParaMe Unified Dyadic Browser Avatar Brain es un modelo causal de audio a expresiones faciales ARKit-52, pose de cabeza, mirada y parpadeo, publicado por el usuario harshalsap en Hugging Face. No es un modelo de lenguaje: su funcion es convertir una senal de audio en streaming en parametros de animacion facial en tiempo real, pensado para ejecutarse en navegador mediante `onnxruntime-web` con backend WebGPU o WASM.

El modelo se distribuye en formato ONNX en tres precisiones (fp32, fp16 e int8), con tamanos de 19,3 MB, 9,7 MB y 4,9 MB respectivamente, lo que lo hace adecuado para despliegue en cliente sin servidor. La model card indica que fue entrenado con destilacion "Acoustic-Shield" de etiquetas limpias y sin uso de `Audio2Emotion`.

Su relevancia actual radica en que cubre una tarea muy especifica (avatares parlantes en navegador) con latencias declaradas inferiores a 3 ms por frame en CPU de un solo hilo, lo que permite animacion facial en tiempo real en dispositivos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red causal en streaming con capas Conv, GRU, LayerNormalization, Gemm y MatMul (no es un transformer ni MoE) |
| Parametros totales | No disponible (la model card no indica el numero de parametros; el repo ocupa 1,4 GB, aunque los pesos ONNX exportados son de 19,3 MB en fp32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo causal en streaming; no se especifica ventana de historial) |
| Tipos de cuantizacion | fp32, fp16, int8 |
| Idiomas soportados | No disponible (es un modelo de audio a animacion, no de texto; no se especifica idioma del habla) |
| Licencia | other |
| Formato de pesos | ONNX (fp32, fp16, int8) |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal causal orientada a streaming, compuesta por operadores estandar de ONNX: `Conv`, `GRU`, `LayerNormalization`, `Gemm`, `MatMul`, `Sigmoid`, `Tanh`, `Slice`, `Gather`, `Concat` y operaciones de forma. El grafo comprobado incluye 19 operadores en fp32 y fp16 (mas `Cast` en fp16) y 20 en int8 (con `DequantizeLinear`). No hay operadores personalizados ni dominios custom, lo que facilita la portabilidad a `onnxruntime-web`.

El modelo produce cinco salidas por frame: `blendshapes` (52 coeficientes ARKit), `neck_pose_rad` (pose de cuello en radianes), `gaze_offset_deg` (desplazamiento de mirada en grados), `blink_micro` y un estado `hidden`. Segun la model card, se entreno con destilacion "Acoustic-Shield" de etiquetas limpias y sin usar `Audio2Emotion`. No se aportan datos sobre volumen de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO (en un modelo de esta naturaleza no seria el enfoque habitual).

Se reportan comprobaciones de paridad entre ejecucion en streaming y en batch (diferencias maximas del orden de 1e-6), pruebas de estres con silencio, clipping, impulso y ruido blanco, y verificacion de ausencia de NaN.

## Capacidades

- Conversion de audio en streaming a 52 blendshapes ARKit faciales.
- Prediccion de pose de cuello en radianes (`neck_pose_rad`).
- Prediccion de desplazamiento de mirada en grados (`gaze_offset_deg`).
- Control de parpadeo mediante salida `blink_micro`.
- Ejecucion causal en streaming compatible con inferencia frame a frame.
- Compatibilidad con `onnxruntime-web` en WebGPU y WASM.
- Robustez declarada frente a silencio, clipping, impulsos y ruido blanco.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues de texto, al no ser un modelo de lenguaje.

## Casos de uso

- Avatares parlantes en navegador: el modelo recibe audio del microfono o de un TTS en streaming y emite blendshapes ARKit-52 que se aplican a un rig facial 3D, con latencia inferior a 3 ms por frame en CPU de un solo hilo.
- Videollamadas y asistencia remota con avatar: al ejecutarse en cliente via WebGPU/WASM, permite animar un avatar en tiempo real sin enviar el audio a un servidor de inferencia externo.
- Generacion de video con voz sintetica: integrado con un motor TTS, se puede sincronizar un personaje virtual en produccion de contenido donde el coste de GPU de servidor debe minimizarse.
- Accesibilidad: animacion facial de un avatar para personas con dificultades de comunicacion o para representar la voz en interfaces visuales en tiempo real.
- Prototipado de juegos y experiencias web interactivas: gracias a los 4,9 MB en int8, se puede cargar en una pagina web sin penalizacion significativa de peso.
- Evaluacion comparativa de tecnicas de compresion: el repo publica resultados de paridad numerica entre fp32, fp16 e int8, util como referencia para pipelines de cuantizacion ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card publica metricas de verificacion tecnica propias:

| Metrica | fp32 | fp16 | int8 |
|---|---|---|---|
| Tamano (MB) | 19,293 | 9,688 | 4,887 |
| ms por frame (CPU 1 hilo) | 0,846 | 0,845 | 1,656 |
| Latencia < 3 ms | si | si | si |
| Dif. maxima streaming vs batch | 3,34e-06 | 2,86e-06 | 4,29e-06 |
| Dif. maxima todas las batch sizes (ORT) | 1,79e-07 | 1,79e-07 | 4,26e-04 |
| Sin NaN | si | si | si |
| Pruebas de estres (silencio, clipping, impulso, ruido) | ok | ok | ok |

## Requisitos de hardware

- Consumo de memoria de los pesos: 19,3 MB (fp32), 9,7 MB (fp16) y 4,9 MB (int8); el consumo total de VRAM o RAM dependera del runtime y del estado recurrente del GRU, no cuantificado en la model card.
- Ejecucion en CPU: 0,846 ms por frame en un hilo (fp32/fp16) y 1,656 ms por frame (int8).
- Caben en cualquier GPU de consumo, incluida una iGPU, y tambien en CPU; no requiere A100, H100 ni RTX 4090.
- Backends previstos: `onnxruntime-web` con WebGPU o WASM; tambien son utilizables con ONNXRuntime nativo, dado que los operadores son estandar (Conv, GRU, LayerNormalization, Gemm, MatMul).
- No se reportan datos de throughput en GPU ni latencias en hardware mobil especifico.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas frente a otros modelos de audio a blendshapes ARKit (como soluciones basadas en audio2face de NVIDIA u otros pipelines de visemas), ni datos de esos modelos.

## Limitaciones y advertencias

- La licencia es "other" y no se detallan los terminos exactos: es imprescindible revisar el archivo de licencia del repo antes de uso comercial.
- No se especifican idiomas ni dominio del habla para el que fue entrenado.
- El tamano del repo (1,4 GB) frente a los pesos exportados (4,9-19,3 MB) sugiere que hay artefactos adicionales no documentados en la model card.
- El rendimiento real en produccion depende de la calidad del audio de entrada; las pruebas de estres solo cubren casos sinteticos.
- No se aporta informacion sobre sesgos, riesgo de alucinacion (no aplica en sentido textual, pero si posibles artefactos de animacion) ni limites de contexto en streaming.
- No hay datos sobre cuantas horas de audio o sujetos se usaron en entrenamiento, lo que limita evaluar su generalizacion.
- No existe documentacion sobre el formato esperado de la entrada de audio (frecuencia de muestreo, numero de canales o longitud de ventana) en la informacion disponible.
- Etiquetas think: la model card no las menciona.

## Enlaces

- Hugging Face: https://huggingface.co/harshalsap/parame
- No se han encontrado otros enlaces (paper, blog, demo o repositorio) en la busqueda web proporcionada.
