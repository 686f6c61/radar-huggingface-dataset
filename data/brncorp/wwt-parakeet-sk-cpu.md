# BrnCorp/wwt-parakeet-sk-cpu

## Resumen

`wwt-parakeet-sk-cpu` es un paquete de reconocimiento automatico del habla (ASR) en eslovaco, empaquetado por BrnCorp.ie para la aplicacion Android "What was that?", que realiza transcripcion de llamadas y reuniones de forma totalmente offline. No es un modelo entrenado desde cero: los pesos provienen de `kinit/parakeet-tdt-0.6b-v3-sk`, un fine-tuning de la familia Parakeet TDT de NVIDIA con aproximadamente 0,6 mil millones de parametros, convertido para inferencia en dispositivo mediante LiteRT y sherpa-onnx.

El paquete se distribuye como un zip de 0,68 GB que la aplicacion descarga y verifica con sha256. Su relevancia radica en que demuestra un flujo completo de ASR de calidad razonable (6,3 % WER medido en FLEURS sk sobre 40 clips) ejecutandose exclusivamente en CPU de telefonos Android recientes, sin salida de datos a la nube, lo que lo hace interesante para aplicaciones de privacidad, transcripcion local y despliegue en entornos sin conectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer, familia NeMo de NVIDIA); empaquetado con LiteRT / sherpa-onnx |
| Parametros totales | ~0,6 mil millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 o int8 en almacenamiento de pesos, segun la model card |
| Idiomas soportados | eslovaco (sk) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | LiteRT (paquete zip `wwt-parakeet-sk-cpu.zip`, 0,68 GB) |

## Arquitectura y entrenamiento

El modelo base `kinit/parakeet-tdt-0.6b-v3-sk` pertenece a la familia Parakeet TDT de NVIDIA, una arquitectura de tipo transducer (RNN-T con prediccion de duracion, Token-and-Duration Transducer) disenada especificamente para reconocimiento automatico del habla. Los transducers TDT predicen simultaneamente el token y su duracion, lo que reduce el numero de pasos de decodificacion frente a un RNN-T clasico y mejora la eficiencia en inferencia.

BrnCorp.ie no ha realizado entrenamiento adicional: la model card indica explicitamente que los pesos son los del modelo base (almacenados en fp16 o int8) y que el trabajo consistio en la conversion para inferencia en dispositivo con LiteRT y sherpa-onnx, mas pruebas de calidad. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF, DPO u otras tecnicas de ajuste.

## Capacidades

- Reconocimiento automatico del habla en eslovaco, orientado a transcripcion de llamadas y reuniones.
- Ejecucion completamente offline en CPU de dispositivos Android recientes mediante LiteRT.
- Integracion con sherpa-onnx como runtime de inferencia.
- Verificacion de integridad del paquete mediante sha256 (`0ef0d86145b841e65a176c1a1eeb4bcf6892795058294e82b12528164129ea34`).
- Salida de texto posiblemente en minusculas y sin puntuacion, segun advierte la model card, cuando el modelo base fue entrenado con texto normalizado.
- No se documentan capacidades de traduccion, diarizacion de hablantes, vision, audio clasificacion ni tool calling.

## Casos de uso

- Transcripcion offline de llamadas en Android: la aplicacion "What was that?" descarga el zip, verifica el sha256 y ejecuta el modelo en CPU local, de modo que ninguna grabacion sale del telefono. Es adecuado por su tamano (0,68 GB) y porque no requiere GPU ni conexion.
- Actas de reuniones en eslovaco: el modelo convierte audio de reuniones en texto para generar resumenes posteriores, aprovechando que la inferencia es local y no expone conversaciones confidenciales a terceros.
- Notas de voz en aplicaciones de productividad: integracion en apps de notas que necesitan dictado en eslovaco sin depender de APIs en la nube, con latencia aceptable en CPU de movil.
- Accesibilidad para personas con dificultades auditivas: subtitulado aproximado de audio grabado en eslovaco en dispositivos sin conectividad.
- Procesamiento por lotes de archivos de audio en PC: la model card menciona que la medicion de WER se hizo con el pipeline del paquete en un PC, por lo que puede usarse para transcribir archivos en lote con sherpa-onnx.
- Evaluacion de calidad ASR en eslovaco: util como referencia reproducible (FLEURS sk, 40 clips, 6,3 % WER) para comparar pipelines on-device frente a servicios en la nube.
- Prototipado de asistentes de voz locales: base para experimentos de comandos de voz o busqueda por voz en eslovaco dentro de entornos air-gapped.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| FLEURS sk (WER) | 6,3 % | 40 clips, pipeline del paquete ejecutado en PC |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. No hay datos de latencia ni throughput en dispositivo.

## Requisitos de hardware

- VRAM: no aplica; el paquete esta disenado para inferencia en CPU. En PC con GPU no se documenta uso de VRAM.
- GPU recomendadas: no disponible; el modelo no requiere GPU.
- Compatibilidad consumer: disenado para CPU de telefonos Android recientes (LiteRT). En PC puede ejecutarse con sherpa-onnx en CPU.
- Opciones de despliegue: LiteRT (Android), sherpa-onnx (PC y otros entornos). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wwt-parakeet-sk-cpu | ~0,6 B | no disponible | 6,3 % WER en FLEURS sk (40 clips) | CC-BY-4.0 | Hugging Face (paquete LiteRT) |
| kinit/parakeet-tdt-0.6b-v3-sk | ~0,6 B | no disponible | no disponible en la informacion | no disponible | Hugging Face (modelo base) |
| Whisper small (referencia generica) | 244 M | 30 s de audio | no disponible en la informacion | MIT | Amplia disponibilidad |

La comparativa con Whisper u otros ASR se limita a datos genericos de la categoria, ya que no se proporcionaron resultados de benchmarks de esos modelos en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta eslovaco; no hay capacidades multilingues documentadas.
- La salida puede aparecer en minusculas y sin puntuacion cuando el modelo base fue entrenado con texto normalizado.
- El WER de 6,3 % se midio sobre solo 40 clips de FLEURS sk en PC; no hay evaluacion en dispositivo ni sobre dominios ruidosos (llamadas reales, reuniones).
- No se documentan sesgos conocidos, pero al ser un fine-tuning de un modelo base de NVIDIA, hereda los posibles sesgos de sus datos de entrenamiento, no detallados.
- La licencia CC-BY-4.0 exige atribucion a los autores del modelo base (`kinit/parakeet-tdt-0.6b-v3-sk`) y a BrnCorp.ie por la conversion; es compatible con uso comercial con atribucion.
- Al no haber entrenamiento adicional, cualquier limitacion del modelo base en acentos, ruido o vocabulario especifico se mantiene.
- El paquete esta orientado a un caso de uso concreto (app Android offline); su integracion en otros pipelines requiere adaptar el runtime (LiteRT o sherpa-onnx).

## Enlaces

- Hugging Face: https://huggingface.co/BrnCorp/wwt-parakeet-sk-cpu
- Modelo base: https://huggingface.co/kinit/parakeet-tdt-0.6b-v3-sk
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Aplicacion "What was that?" (BrnCorp.ie): no disponible en la informacion proporcionada.
