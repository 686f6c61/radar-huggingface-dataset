# khalisfoundation/sttm-zipformer-v1-stream

## Resumen

STTM Zipformer v1 Stream es un modelo de reconocimiento automático del habla (ASR) en modo streaming, desarrollado por khalisfoundation y publicado bajo licencia Apache-2.0. Se trata de la exportación a ONNX en int8 del mismo checkpoint que el modelo STTM Zipformer v1 CTC (alojado en Gurbani-AI-sevadaar/sttm-asr-zipformer-v1), con el mismo tokenizador, orientado a equipos con recursos limitados que no pueden ejecutar la variante no optimizada.

El modelo está especializado en punyabí (código de idioma `pa`) y trabaja únicamente con audio de entrada: su salida son probabilidades CTC que la aplicación consumidora traduce a identificadores de versículo y muestra textos (pangtis) procedentes de una base de datos, nunca el texto reconocido directamente. Es relevante porque demuestra una arquitectura Zipformer con cabeza CTC optimizada para streaming real (ventanas de 0,64 s más 13 tramas de look-ahead) y empaquetada en un repositorio de apenas 0,1 GB.

El modelo se integra en el proyecto sttm-desktop mediante los ficheros `engine/speech-model.js` y `engine/stream.js`, que leen la definición `model.json` incluida en el repositorio. No se dispone de información pública sobre número de parámetros, corpus de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer v1 con cabeza CTC (exportada a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica: ventana de audio de 64 tramas log-mel (0,64 s) más 13 tramas de look-ahead; entrada `x` de forma `[1, 77, 80]` |
| Tipos de cuantizacion | int8 (exportación ONNX cuantizada) |
| Idiomas soportados | punyabí (`pa`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX + `model.json` (repositorio de 0,1 GB) |

## Arquitectura y entrenamiento

Arquitectura Zipformer v1 con cabeza de clasificación CTC, exportada a ONNX en int8 para inferencia en streaming. La entrada es un tensor `x` de forma `[1, 77, 80]` (64 tramas log-mel de 0,64 s más 13 tramas de look-ahead) junto con los tensores de estado del encoder. La salida consta de `ctc_log_probs`, con 16 filas de 40 ms y 66 clases (índice 0 reservado para el token blank), y los tensores `new_<state>` que actualizan el estado del modelo entre ventanas consecutivas. Este esquema de estado explícito permite procesar audio continuo sin reprocesar el histórico.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, técnicas de ajuste (RLHF, DPO) ni detalles del tokenizador, más allá de que se comparte con el checkpoint original `Gurbani-AI-sevadaar/sttm-asr-zipformer-v1`. La innovación destacable de esta variante es la exportación cuantizada a int8 y la gestión de estado para flujo continuo, que reduce la huella de memoria y el coste computacional frente a la versión CTC completa.

## Capacidades

- Reconocimiento automático del habla en punyabí en modo streaming, con ventanas de 0,64 s y solapamiento de look-ahead de 13 tramas.
- Actualización incremental de estado (`new_<state>`) apta para transcripción continua sin reinicializar el modelo.
- Salida de log-probabilidades CTC (16 filas de 40 ms, 66 clases, blank en el índice 0) apta para decodificación personalizada o búsqueda por identificador de versículo.
- Integración mediante `model.json` con los módulos `engine/speech-model.js` y `engine/stream.js` de sttm-desktop.
- El modelo solo realiza ASR: no genera texto libre ni se usa su salida directa como texto Gurbani.
- No se documenta soporte de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción en directo en equipos de baja potencia: el modelo procesa bloques de 0,64 s con estado persistente, lo que permite ejecutarlo en CPUs modestas sin la carga de la versión CTC completa.
- Asistencia para recitación de Gurbani: la aplicación usa las probabilidades CTC para localizar el versículo en una base de datos y muestra la pangti correspondiente por identificador, evitando errores de transcripción visibles al usuario.
- Aplicaciones escritorio (sttm-desktop): el formato ONNX y el `model.json` encajan con el cargador del proyecto, de modo que basta con sustituir el modelo y mantener el mismo tokenizador.
- Sistemas empotrados o de bajo consumo: con 0,1 GB de repositorio y cuantización int8, el modelo cabe en dispositivos con memoria reducida y puede ejecutarse en CPU sin GPU.
- Pipelines de subtitulado o seguimiento en tiempo real: el esquema de 16 filas de 40 ms por ventana permite emitir resultados cada 640 ms con una latencia mínima acorde al look-ahead.
- Evaluación e investigación en ASR punyabí: sirve como referencia de arquitectura Zipformer en streaming con exportación int8 y tokenizador compartido con los modelos de la familia STTM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numérica; el repositorio ocupa 0,1 GB en int8 y la ejecución es ONNX, por lo que es probable que quepa en memoria RAM o VRAM muy reducidas, pero no se publica cifra.
- GPU recomendadas: no disponibles; el modelo está pensado para equipos que no pueden con la versión CTC completa.
- CPU: es la opción de despliegue natural, ya que la exportación ONNX int8 y la ventana de 0,64 s apuntan a inferencia en CPU.
- Consumer GPU: compatible previsiblemente con cualquier GPU de gama baja, sin datos específicos publicados.
- Opciones de despliegue: ONNX Runtime con el cargador de sttm-desktop (`engine/speech-model.js` y `engine/stream.js`, leyendo `model.json`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el modelo emite 16 filas de 40 ms por ventana de 0,64 s; no hay cifras de latencia total ni de RTF publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| khalisfoundation/sttm-zipformer-v1-stream | no disponible | Ventana de 0,64 s + 13 tramas look-ahead | no disponible | Apache-2.0 | ONNX int8, 0,1 GB |
| khalisfoundation/sttm-zipformer-v1-ctc | no disponible | no disponible | no disponible | no disponible | Referenciado en la model card como versión completa |
| Gurbani-AI-sevadaar/sttm-asr-zipformer-v1 | no disponible | no disponible | no disponible | Apache-2.0 | Checkpoint original, mismo tokenizador |

Solo se han identificado versiones de la misma familia; no se dispone de datos de modelos ASR punyabí alternativos en la información proporcionada.

## Limitaciones y advertencias

- Idioma único: solo punyabí (`pa`); no se documenta multilingüismo ni detección de idioma.
- Salida restringida: el modelo no produce texto final, sino probabilidades CTC; la aplicación debe mapear los resultados a identificadores de versículo mediante una base de datos y nunca mostrar la transcripción directa como Gurbani.
- Riesgo de alucinación/errores de reconocimiento: no hay métricas de WER publicadas, por lo que el umbral de fiabilidad para descartar predicciones debe decidirlo la aplicación.
- Ventana corta: 0,64 s más 13 tramas de look-ahead limita el uso de contexto acústico amplio en comparación con modelos offline.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; no se documentan restricciones adicionales de uso.
- Repositorio recién creado (24 de diciembre de 2026) con 0 descargas y 0 likes: no hay evidencia pública de validación independiente.
- No se documentan sesgos, datos de entrenamiento ni procedencia del corpus, lo que impide evaluar la representatividad en variedades dialectales del punyabí.

## Enlaces

- Hugging Face: https://huggingface.co/khalisfoundation/sttm-zipformer-v1-stream
- Checkpoint original: https://huggingface.co/Gurbani-AI-sevadaar/sttm-asr-zipformer-v1
