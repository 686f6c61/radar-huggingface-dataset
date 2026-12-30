# mrryoutchengdev/khmer-voice-tts-small

## Resumen

Khmer Voice TTS Small es un modelo de sintesis de voz (text-to-speech) en jemer (khmer) empaquetado en formato ONNX para inferencia offline en dispositivo. Lo publica el usuario mrryoutchengdev como artefacto de soporte para su aplicacion Android `khmer-voice`, y deriva de los modelos `sengtha/khmer-tts-female-v2` (voz femenina) y `sengtha/khmer-tts-male-v2` (voz masculina), entrenados con Coqui TTS sobre la arquitectura VITS.

El paquete incluye dos voces: `model.onnx` (femenina, 22.050 Hz mono) y `male.onnx` (masculina, 16.000 Hz mono), junto con sus ficheros de metadatos (`tts_meta.json`, `male_meta.json`) que describen el vocabulario de grafemas y la frecuencia de muestreo. El objetivo es disponer de TTS en jemer ejecutable en CPU sin conexion, con un tamaño de repositorio de 0,2 GB que lo hace viable en moviles.

Su relevancia es acotada pero concreta: el jemer es un idioma con pocos recursos en TTS open source, y esta es una de las escasas opciones empaquetadas en ONNX con licencia CC-BY-SA-4.0 para la voz femenina. No obstante, el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y no publica benchmarks ni datos de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech extremo a extremo con generador adversarial, Coqui TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS por grafemas; no se especifica limite de caracteres) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; el tag indica `base_model:quantized`, pero no se detalla el esquema) |
| Idiomas soportados | jemer (km) |
| Licencia | CC-BY-SA-4.0 (voz femenina); licencia del modelo masculino original no especificada |
| Formato de pesos | ONNX (`model.onnx`, `male.onnx`) con metadatos JSON |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS (Kim et al., 2021), un sistema TTS extremo a extremo que combina un codificador de texto, un prior variacional, un decoder generativo y un discriminador adversarial para sintetizar forma de onda directamente a partir de grafemas. El modelo femenino se entreno con Coqui TTS sobre el corpus de voz DDD-Cambodia, segun la model card. Los hiperparametros de inferencia documentados para la voz femenina son `length_scale=1.15`, `noise_scale=0.5` y `noise_scale_w=0.6`, con salida a 22.050 Hz mono.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset, el tamano del corpus, ni si se aplicaron tecnicas de RLHF o DPO (en TTS no son habituales). La voz masculina se exporto a ONNX desde `sengtha/khmer-tts-male-v2`, con salida a 16.000 Hz. Los cambios realizados por el autor consisten en el reempaquetado y exportacion para su integracion en Android, ademas de la actualizacion de la model card. El texto se convierte a identificadores mediante un vocabulario de grafemas con insercion de simbolo en blanco (`@`) entre caracteres, segun se muestra en el ejemplo de uso con ONNX Runtime.

## Capacidades

- Sintesis de voz en jemer a partir de texto (grafemas), con dos voces: femenina y masculina.
- Conversion de texto a identificadores mediante un vocabulario de grafemas con simbolo en blanco intercalado.
- Inferencia offline en CPU con ONNX Runtime, sin dependencias de red.
- Salida de audio en forma de onda mono (22.050 Hz para femenina, 16.000 Hz para masculina).
- Integracion directa en Android mediante URLs de descarga de los ficheros ONNX y JSON para la clase `OfflineKhmerTts.kt`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio de entrada: es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de pantalla para accesibilidad en Android: la aplicacion `khmer-voice` descarga `model.onnx` y `tts_meta.json` y sintetiza texto de UI en jemer sin conexion, adecuado por ser un modelo ONNX de 0,2 GB que cabe en el almacenamiento del dispositivo.
- Navegacion por voz offline en zonas sin cobertura: la inferencia en CPU con ONNX Runtime permite generar avisos de turno en jemer localmente, sin depender de servicios en la nube.
- Aplicaciones educativas de idioma jemer: la voz femenina a 22.050 Hz sirve para leer vocabulario y lecciones con pronunciacion consistente, y la voz masculina a 16.000 Hz permite alternar voces en ejercicios de dictado.
- Asistentes personales locales: al no requerir conexion ni clave de API, se integra en apps de recordatorios o alarmas que anuncian eventos en jemer.
- Kioscos y terminales de atencion publica: la exportacion ONNX facilita el despliegue en dispositivos de bajo consumo (set-top boxes, Raspberry Pi, tablets) para anuncios pregrabados generados dinamicamente.
- Generacion de audio para contenido divulgativo: convierte guiones en jemer a locucion con dos voces, util para podcast o videos sin contratar locutores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no reporta MOS, METR, F0 RMSE ni ninguna otra metrica de calidad de sintesis, ni comparaciones frente a otros modelos TTS en jemer.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,2 GB y el modelo es de tipo VITS en ONNX, apto para CPU sin GPU.
- GPU recomendadas: no aplica como requisito; al ser un modelo pequeno de TTS, la inferencia en CPU es la modalidad documentada (ONNX Runtime). No se recomienda una GPU concreta.
- Cabe en GPU de consumo: si, en cualquier GPU moderna (por ejemplo RTX 3060 o superiores) si se desea acelerar, aunque no es necesario.
- Opciones de despliegue: ONNX Runtime (documentado), integracion Android con `OfflineKhmerTts.kt`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no son aplicables a TTS).
- Latencia y throughput estimados: no disponibles; no se publican mediciones de tiempo de sintesis por caracter o por segundo de audio.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Salida | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Khmer Voice TTS Small (este) | VITS TTS | jemer (km) | 22.050 Hz (F) / 16.000 Hz (M) | ONNX | CC-BY-SA-4.0 (voz F); no especificada (voz M) | Hugging Face y GitHub |
| sengtha/khmer-tts-female-v2 | VITS TTS (Coqui) | jemer (km) | no disponible | no disponible | CC-BY-SA-4.0 | Hugging Face (modelo base) |
| sengtha/khmer-tts-male-v2 | VITS TTS (Transformers) | jemer (km) | 16.000 Hz | no disponible | no especificada | Hugging Face (modelo base) |

La diferencia principal frente a sus modelos base es el empaquetado en ONNX con metadatos de vocabulario y URLs directas para Android, pensado para inferencia offline. No se conocen otros modelos TTS en jemer con empaquetado ONNX comparable en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el modelo se entreno sobre el corpus DDD-Cambodia, cuya composicion demografica y de hablantes no se detalla, lo que puede sesgar la prosodia y el acento hacia las condiciones de ese corpus.
- Riesgo de alucinacion: en TTS no aplica al contenido semantico, pero si puede producir artefactos o pronunciaciones erroneas ante grafemas fuera del vocabulario, ya que el codificador ignora caracteres no presentes en `id_of`.
- Limitaciones de contexto o idioma: solo jemer; no hay soporte multilingue ni deteccion de idioma. No se documenta el tratamiento de digitos, abreviaturas o simbolos especiales.
- Restricciones de licencia: la voz femenina esta bajo CC-BY-SA-4.0, lo que exige atribucion y compartir igual; la voz masculina proviene de un modelo cuya licencia upstream no se especifica, lo que supone un riesgo legal para uso comercial.
- Es un reempaquetado, no un entrenamiento nuevo: no se documentan mejoras tecnicas frente a los modelos base ni validacion de calidad del export a ONNX.
- Las frecuencias de muestreo difieren entre voces (22.050 Hz y 16.000 Hz), lo que puede requerir remuestreo en la aplicacion.
- El modelo no publica datos de evaluacion, latencia ni rendimiento, y tiene 0 descargas, por lo que no existe evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mrryoutchengdev/khmer-voice-tts-small
- Repositorio GitHub de la aplicacion: https://github.com/mrryoutchengdev/khmer-voice
- Modelo base femenino: https://huggingface.co/sengtha/khmer-tts-female-v2
- Modelo base masculino: https://huggingface.co/sengtha/khmer-tts-male-v2
- Ficheros directos:
  - https://huggingface.co/mrryoutchengdev/khmer-voice-tts-small/resolve/main/model.onnx
  - https://huggingface.co/mrryoutchengdev/khmer-voice-tts-small/resolve/main/tts_meta.json
  - https://huggingface.co/mrryoutchengdev/khmer-voice-tts-small/resolve/main/male.onnx
  - https://huggingface.co/mrryoutchengdev/khmer-voice-tts-small/resolve/main/male_meta.json
