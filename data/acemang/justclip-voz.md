# Acemang/justclip-voz

## Resumen

JustClip-voz es una exportación a ONNX del modelo de aislamiento de voz `inworld/voice-isolator-v1.5` de Inworld AI, publicada por el usuario Acemang como artefacto de descarga de la aplicación de escritorio JustClip (perfil "Voice only" con GPU). No entraña entrenamiento propio: el autor ha convertido los pesos originales (Apache-2.0) a ONNX, ha reducido la ventana de proceso de 12 s a 3,5 s para recortar a un tercio la memoria, ha reescrito el espectro (STFT y su inversa) como productos matriciales y ha agrupado por bandas la atención temporal.

El modelo resuelve un problema de audio-to-audio: dado un fragmento de audio mono a 48 kHz, devuelve únicamente la voz con la política `vocals`. El repo ocupa 0,2 GB (el archivo ONNX pesa 235 MB) y no es portable a un runtime ONNX Runtime estándar, porque el *selective scan* de las capas Mamba no tiene operador ONNX nativo y se expone como operador personalizado `justclip:SelectiveScan` que solo ejecuta la app. Es relevante ahora como ejemplo de cuantización/exportación de un modelo de separación de voz basado en SSM para consumo en escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida con capas Mamba (selective scan) y atencion a lo largo del tiempo agrupada por bandas de frecuencia; STFT e inversa integradas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 3,5 s mono a 48 kHz (el original usa 12 s) |
| Tipos de cuantizacion | no disponible (exportacion ONNX; el tag `base_model:quantized` apunta a la version cuantizada del modelo base) |
| Idiomas soportados | no disponible (tarea de habla independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (archivo `voice-isolator-1.5.onnx`, 235 MB) |

## Arquitectura y entrenamiento

La arquitectura del modelo base `inworld/voice-isolator-v1.5` combina capas de espacio de estados (Mamba) cuyo *selective scan* no puede expresarse con operadores ONNX convencionales, junto con atencion sobre el eje temporal. En esta exportacion, el autor ha integrado el dominio espectral (STFT y su transformada inversa) dentro del grafo, ha expresado esas operaciones como productos matriciales y ha reorganizado la atencion temporal en grupos de bandas. La entrada es una ventana mono de 3,5 s a 48 kHz y la salida es la misma ventana filtrada con la politica `vocals`.

No hubo entrenamiento ni ajuste por parte de Acemang: los pesos provienen de la revision `14391577db79d697cd9128bf04d0cb8ce511c2b9` del repositorio de Inworld AI. El archivo `NOTICE` del repo conserva los conjuntos de datos con los que Inworld entrenó los pesos originales, aunque esos datos no se detallan en la informacion disponible. Tampoco se documenta en esta ficha si el modelo base uso RLHF, DPO u otra fase de ajuste.

## Capacidades

- Aislamiento de voz a partir de audio mixto: audio-to-audio con politica `vocals`.
- Mejora del habla (*speech enhancement*) eliminando musica, ruido y otras fuentes no vocales.
- Procesamiento a 48 kHz, frecuencia de muestreo típica de audio de alta fidelidad y video.
- Procesamiento por ventanas de 3,5 s, adecuado para streaming o troceado de clips cortos.
- Inferencia en ONNX Runtime con un operador personalizado (`justclip:SelectiveScan`), orientada a ejecucion local en escritorio con GPU.
- No constan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni multilingüismo generativo: es un modelo puramente de audio.

## Casos de uso

- Limpieza de voz en el flujo de edicion de video de la app JustClip: el modelo se carga como archivo ONNX y procesa la pista de audio ventana a ventana a 48 kHz para dejar solo la voz antes de exportar.
- Creacion de karaokes o pistas instrumentales a partir de canciones: el aislamiento en politicas de voz permite separar la parte vocal y descartar el resto.
- Podcats grabados en entornos ruidosos: reduce ruido de fondo y musica de fondo antes de publicar, con una ventana de 3,5 s que encaja con la reproduccion continua.
- Video llamadas y grabaciones de conferencias: mejora de la voz del orador en grabaciones o transcripciones previas a un ASR.
- Preprocesado para sistemas de reconocimiento automatico del habla: entregar audio limpio a modelos ASR para reducir el error de transcripcion.
- Archivado y restauracion de grabaciones antiguas o de baja calidad: aislamiento de la voz para conservar el contenido hablado.
- Integracion en escritorio con GPU de consumo: al pesar 235 MB y estar en ONNX, puede distribuirse dentro de una aplicacion nativa y ejecutarse sin Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en cifras; el archivo de pesos ocupa 235 MB y el author indica que la ventana de 3,5 s consume "un tercio de la memoria" del modelo original de 12 s.
- GPU recomendadas: no disponible; la ficha describe el perfil "Voice only" como orientado a una maquina con tarjeta grafica.
- GPU de consumo: por tamano de pesos cabe previsiblemente en tarjetas de consumo, pero no se documenta lista de GPU compatibles ni requisitos minimos.
- Despliegue: ONNX Runtime con el operador personalizado `justclip:SelectiveScan` que ejecuta la app; **no** es compatible con un ONNX Runtime estandar. Para uso fuera de JustClip, el autor remite al modelo original y su paquete Python.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (ventana) | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Acemang/justclip-voz | no disponible | 3,5 s @ 48 kHz | sin benchmarks | Apache-2.0 | ONNX en HF, con operador propio |
| inworld/voice-isolator-v1.5 | no disponible | 12 s | sin benchmarks en esta ficha | Apache-2.0 | Repo original y paquete Python |
| Otras soluciones de aislamiento de voz | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No arranca en un ONNX Runtime convencional: requiere el operador personalizado `justclip:SelectiveScan`; fuera de la app JustClip hay que usar el modelo original con su paquete Python.
- La ventana se ha reducido de 12 s a 3,5 s, lo que puede afectar a la continuidad en clips largos si no se solapan las ventanas.
- Es un modelo de audio; no tiene capacidades de texto, codigo, etc. No se puede usar como LLM.
- Repositorio no afiliado a Inworld AI: el soporte y las actualizaciones dependen de Acemang.
- Licencia Apache-2.0: permite uso comercial, pero deben conservarse los avisos (`LICENSE` y `NOTICE`) del repo.
- No se documentan sesgos, evaluaciones de calidad ni idiomas; el aislamiento de voz puede degradarse en hablantes no dominantes o mezclas complejas.
- Riesgo de artefactos o alucinacion espectral al filtrar: no hay benchmarks que cuantifiquen la fidelidad de la reconstruccion.
- Creado y actualizado en 2026-12-28 con 0 descargas y 0 likes: sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Acemang/justclip-voz
- Modelo base: https://huggingface.co/inworld/voice-isolator-v1.5
- Revision citada del modelo base: `14391577db79d697cd9128bf04d0cb8ce511c2b9`
