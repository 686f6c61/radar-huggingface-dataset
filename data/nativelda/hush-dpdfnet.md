# nativelda/hush-dpdfnet

## Resumen

`hush-dpdfnet` es una cuantizacion en enteros de 8 bits (int8/q8) del modelo DPDFNet de Ceva-IP, orientada a supresion de ruido y mejora de voz. Lo publica el usuario nativelda dentro del repositorio de Hugging Face `nativelda/hush-dpdfnet`, con licencia Apache 2.0 y un tamano de repositorio de 0,1 GB. El modelo resuelve un problema clasico en procesado de voz: eliminar ruido de fondo de una senal de audio manteniendo la inteligibilidad de la voz con un coste computacional bajo.

La relevancia practica del artefacto esta en su formato: los pesos se han convertido al formato propietario `HUSH` v1, con tensor names semanticos, BatchNorm fusionada en las capas y alineacion de 64 bytes, pensados para inferencia SIMD en streaming sobre CPU sin dependencias externas. Se acompaña de variantes fp32 y q8 para tasas de muestreo de 8 kHz, 16 kHz y 48 kHz, con tamanos de 3,07 MB a 14,52 MB, lo que permite incrustarlos en dispositivos con memoria limitada.

No se dispone de informacion sobre arquitectura interna, numero de parametros ni datos de entrenamiento del modelo base en la informacion proporcionada mas alla de la propia naturaleza DPDFNet y de los conteos de tensores del archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DPDFNet (detalles de capas no disponibles) |
| Parametros totales | no disponible (405 tensores en `dpdfnet8`; 242 en `dpdfnet4`) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de mejora de voz en streaming) |
| Tipos de cuantizacion | fp32 y q8 (int8); 156 tensores q8 en `dpdfnet8`, 91 en `dpdfnet4` |
| Idiomas soportados | no disponible (procesa voz independientemente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | `HUSH` v1 (ficheros `.hush`, alineacion 64 bytes, BatchNorm fusionada) |
| Modelo base | Ceva-IP/DPDFNet |
| Repositorio | 0,1 GB |
| Tasas de muestreo | 8 kHz, 16 kHz y 48 kHz (segun variante) |

Variantes disponibles:

| Variante | Precision | Fichero | Tamano | Tensores | Tensores q8 |
|---|---|---|---:|---:|---:|
| `8k-dpdfnet8` | fp32 | `dpdfnet8_8k_fp32.hush` | 14,25 MB | 405 | 0 |
| `8k-dpdfnet8` | q8 | `dpdfnet8_8k_q8.hush` | 3,85 MB | 405 | 156 |
| `16k-dpdfnet4` | fp32 | `dpdfnet4_16k_fp32.hush` | 11,45 MB | 242 | 0 |
| `16k-dpdfnet4` | q8 | `dpdfnet4_16k_q8.hush` | 3,07 MB | 242 | 91 |
| `48k-dpdfnet8` | fp32 | `dpdfnet8_48k_fp32.hush` | 14,52 MB | 406 | 0 |
| `48k-dpdfnet8` | q8 | `dpdfnet8_48k_q8.hush` | 3,99 MB | 406 | 156 |

## Arquitectura y entrenamiento

La ficha no describe la arquitectura interna de DPDFNet mas alla de su nombre y de sus caracteristicas de despliegue. Los pesos han sido cuantizados a int8 en un subconjunto de tensores (156 de 405 en `dpdfnet8`, 91 de 242 en `dpdfnet4`) y se les ha fusionado las capas BatchNorm y renombrado los tensores con nombres semanticos, con el objetivo de eliminar dependencias en la carga del modelo y facilitar rutas SIMD de streaming. No se ha publicado informacion sobre el dataset de entrenamiento, el numero de tokens de audio, ni sobre el uso de tecnicas de cuantizacion con calibracion.

No se dispone de datos sobre innovaciones tecnicas adicionales, mecanismos de atencion, ni sobre si el reducido tamano se debe a arquitectura ligera o a reduccion del modelo base. La ordenacion de los tensores y la alineacion de 64 bytes indican un diseno orientado a acceso a memoria cache-friendly en CPU.

## Capacidades

- Supresion de ruido de fondo y mejora de voz en senales de audio.
- Procesado en streaming con inferencia auto-contenida sin dependencias externas.
- Soporte de tres tasas de muestreo: 8 kHz (voz telefonica), 16 kHz (voz comun) y 48 kHz (audio de mayor calidad).
- Ejecucion en CPU con rutas SIMD y pesos alineados a 64 bytes.
- Variantes cuantizadas a int8 para entornos con memoria reducida.
- No aplica: generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente.

## Casos de uso

- Telefonia VoIP y centros de contacto: la variante `8k-dpdfnet8` opera a 8 kHz y reduce ruido antes de enviar el audio a sistemas ASR, mejorando la precision del reconocimiento en llamadas con ruido ambiente.
- Asistentes de voz en dispositivos empotrados: el tamano q8 de 3,07 MB de `16k-dpdfnet4` permite incrustar la supresion en hardware con poca memoria, ejecutando streaming local sin la nube.
- Preprocesado para pipelines de ASR y diarizacion: al aplicar supresion sobre audio de 16 kHz antes de Whisper o modelos de transcripcion, se reduce la tasa de errores en entornos ruidosos.
- Grabacion y transcripcion de reuniones: la variante de 48 kHz reduce ruido de fondo en material grabado en salas con ventilacion o trafico, preservando la voz.
- Audio para videollamadas y comunicaciones en tiempo real: uso de la variante q8 en el cliente para reducir bandas de ruido con una latencia dependiente del frame (27,7 ms de media en `16k-dpdfnet4`).
- Telemetria acustica industrial: limpieza de senales de microfono en entornos de maquinaria, donde el modelo `48k-dpdfnet8` ofrece 25,76 dB de caida de ruido segun los benchmarks del autor.

## Benchmarks y rendimiento

Resultados de CPU publicados en la model card (RTF, tiempo de frame medio y p95, SNR tras cuantizacion y caida de ruido):

| Modelo | RTF | Frame medio | Frame p95 | SNR q8 | Caida de ruido |
|---|---:|---:|---:|---:|---:|
| `8k-dpdfnet8` | 4,485 | 44,848 ms | 46,126 ms | 36,78 dB | 19,18 dB |
| `16k-dpdfnet4` | 2,769 | 27,689 ms | 28,796 ms | 33,24 dB | 25,25 dB |
| `48k-dpdfnet8` | 6,834 | 68,339 ms | 70,151 ms | 42,18 dB | 25,76 dB |

No se han publicado resultados de benchmarks frente a otros modelos de supresion de ruido en la informacion disponible. El valor de RTF superior a 1 indica que el procesado tarda mas que el tiempo real del audio en el entorno del autor, por lo que conviene validar si la arquitectura DPDFNet esta pensada para procesado por bloques o para otro modo de ejecucion.

## Requisitos de hardware

- VRAM: el modelo opera sobre CPU; fp32 de 11,45 a 14,52 MB y q8 de 3,07 a 3,99 MB, lo que permite ejecucion en memoria muy limitada incluso en GPU de cualquier generacion.
- GPU recomendadas: no disponible; no se requiere GPU para el formato de despliegue previsto.
- Cabe en GPU de consumo y en sistemas empotrados sin GPU; el pico de memoria del proceso sera del orden de pocos MB a decenas de MB segun buffers de audio.
- Opciones de despliegue: runtime propio de formato `HUSH` con rutas SIMD (la model card menciona inferencia streaming SIMD sin dependencias); no se indican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: segun los datos del autor, frame medio de 27,7 ms en `16k-dpdfnet4` y de 68,3 ms en `48k-dpdfnet8`, con RTF de 2,77 a 6,83. El p95 queda en torno al 2-3 % por encima de la media (28,796 ms frente a 27,689 ms en 16 kHz).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Otras alternativas del ecosistema de mejora de voz (por ejemplo, modelos de supresion de ruido en formato ONNX o de modelos como DeepFilterNet) no tienen datos verificables en esta ficha, por lo que no se incluye comparativa numerica.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nativelda/hush-dpdfnet` | no disponible (242-406 tensores) | no aplica | SNR q8 33,24-42,18 dB; caida de ruido 19,18-25,76 dB | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion independiente.
- No se documentan la arquitectura interna, el dataset de entrenamiento ni los parametros totales mas alla del conteo de tensores.
- El benchmark de CPU muestra RTF > 1 en las tres variantes, lo que puede implicar que el modelo no cumple tiempo real en el hardware del autor sin procesado por bloques o sin optimizacion adicional.
- El formato `HUSH` v1 es propietario del ecosistema del autor: no hay integraciones estandarizadas conocidas con frameworks de inferencia, lo que incrementa el coste de mantenimiento y de cambio de proveedor.
- La cuantizacion int8 puede degradar la calidad en senales con relacion senal-ruido muy baja; no se proporcionan metricas objetivas de calidad de voz (PESQ, STOI) para confirmar el impacto.
- No se indican sesgos conocidos ni limitaciones por idioma; el modelo no procesa texto y no tiene restricciones de idioma declaradas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `Ceva-IP/DPDFNet` antes de redistribuir el modelo derivado.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/nativelda/hush-dpdfnet)
- [Modelo base Ceva-IP/DPDFNet](https://huggingface.co/Ceva-IP/DPDFNet)
