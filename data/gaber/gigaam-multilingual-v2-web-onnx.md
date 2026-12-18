# gaber/gigaam-multilingual-v2-web-onnx

## Resumen

`gaber/gigaam-multilingual-v2-web-onnx` es un paquete de modelos de reconocimiento automático del habla (ASR) en formato ONNX, cuantizados y preparados para ejecutarse en navegador mediante WebGPU (con respaldo WASM en el caso del modelo principal). Lo publica el usuario `gaber` como parte del proyecto Cadence Smart Teleprompter, y su modelo base es `ai-sage/GigaAM-Multilingual-v2`, un sistema ASR multilingüe de la familia GigaAM.

El repositorio no contiene un modelo único, sino dos opciones empaquetadas: un Whisper Tiny cuantizado a 4 bits en el encoder (42 MB, recomendado) y un GigaAM-Multilingual-v2 con encoder a 4 bits e decoder RNN-T en INT8 (427 MB, opción de respaldo para equipos de sobremesa). El paquete incluye un `manifest.json` que lista los ficheros y tamaños que la aplicación descarga.

Su relevancia radica en que demuestra un flujo de despliegue ASR completamente local en el navegador, sin servidor, con cuantización agresiva y soporte WebGPU, lo que permite transcripción en tiempo real en aplicaciones web de teleprompter o dictado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Tiny (transformer encoder-decoder) y GigaAM-Multilingual-v2 (RNN-T, encoder + decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (encoder Whisper Tiny y encoder GigaAM), INT8 (decoder Whisper Tiny y decoder RNN-T GigaAM) |
| Idiomas soportados | Whisper Tiny: multilingüe; GigaAM-Multilingual-v2: multilingüe (lista concreta no disponible) |
| Licencia | MIT |
| Formato de pesos | ONNX (`rnnt_dynamic_encoder.q4.onnx`, `rnnt_dynamic_advance.int8.onnx`, y ficheros de Whisper Tiny en `whisper-tiny/`) |

## Arquitectura y entrenamiento

El paquete agrupa dos sistemas ASR distintos. El modelo recomendado es Whisper Tiny, un transformer encoder-decoder con encoder cuantizado a 4 bits para WebGPU (con respaldo WASM) y decoder en INT8 con caché de clave-valor, lo que reduce el coste de decodificación autoregresiva en inferencia incremental. La opción de respaldo es GigaAM-Multilingual-v2, un modelo RNN-T (transducer) con encoder dinámico cuantizado a 4 bits y decoder de avance en INT8, pensado para ejecutarse íntegramente en WebGPU en portátiles y sobremesas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que existió una versión anterior del encoder GigaAM con cuantización mixta 2-bit/4-bit (364 MB) que fue retirada por pérdida notable de precisión, lo que sugiere que la cuantización a 4 bits se eligió como compromiso entre tamaño y calidad.

## Capacidades

- Reconocimiento automático del habla (ASR) en tiempo real en navegador.
- Ejecución local sin servidor, con descarga bajo demanda mediante `manifest.json`.
- Aceleración por WebGPU; el modelo Whisper Tiny incluye respaldo WASM para entornos sin WebGPU.
- Decodificación con caché de clave-valor en el decoder de Whisper Tiny para reducir latencia en streaming.
- Soporte multilingüe en ambos modelos (idiomas concretos no disponibles).
- Integración orientada a teleprompter (etiqueta `teleprompter`), es decir, seguimiento de voz para desplazamiento de texto.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Teleprompter web con seguimiento de voz: el modelo Whisper Tiny de 42 MB se descarga en el navegador y transcribe la locución en tiempo real para desplazar el guion; su tamaño reducido y el respaldo WASM permiten funcionar en equipos modestos.
- Dictado en aplicaciones web sin backend: integración mediante WebGPU para convertir voz en texto en formularios, editores o notas, evitando enviar audio a servidores externos.
- Subtitulado en directo de baja latencia: el decoder INT8 con caché de clave-valor de Whisper Tiny reduce el coste por token generado, adecuado para subtítulos incrementales.
- Transcripción en portátiles y sobremesas con GigaAM: la opción de 427 MB con encoder 4-bit y decoder RNN-T INT8 aprovecha WebGPU para transcripciones de mayor calidad cuando el hardware lo permite.
- Aplicaciones de accesibilidad: entrada por voz en interfaces web para usuarios con movilidad reducida, ejecutándose localmente sin dependencia de red.
- Prototipado de pipelines ASR en el navegador: el paquete sirve como referencia para evaluar cuantización 4-bit/INT8 en ONNX con WebGPU antes de llevarlo a producción.
- Privacidad por diseño: escenarios donde el audio no puede salir del dispositivo (sanidad, legal, entornos corporativos) y se requiere transcripción local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Whisper Tiny (42 MB): cabe en cualquier navegador moderno; WebGPU recomendado, con respaldo WASM para CPU.
- GigaAM-Multilingual-v2 (427 MB): requiere WebGPU; orientado a portátiles y sobremesas con GPU integrada o dedicada.
- VRAM estimada: no disponible de forma explícita; por tamaño de pesos, Whisper Tiny ronda decenas de MB y GigaAM alrededor de 0,4 GB en memoria de modelo, más overhead de runtime.
- GPU recomendadas: no disponible; cualquier GPU con WebGPU (integrada moderna o dedicada) debería ser suficiente para Whisper Tiny, y GigaAM requiere una GPU con WebGPU funcional.
- Opciones de despliegue: navegador con WebGPU (runtime ONNX Web) y WASM; no se documentan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| gaber/gigaam-multilingual-v2-web-onnx (Whisper Tiny 4-bit) | no disponible | no disponible | MIT | Navegador (WebGPU/WASM) | 42 MB, multilingüe |
| gaber/gigaam-multilingual-v2-web-onnx (GigaAM RNN-T) | no disponible | no disponible | MIT | Navegador (WebGPU) | 427 MB, requiere WebGPU |
| ai-sage/GigaAM-Multilingual-v2 (base) | no disponible | no disponible | no disponible | Servidor/local | Modelo base sin cuantizar |
| Whisper Tiny original (OpenAI) | ~39 M | 30 s de audio | MIT | Servidor/local | Referencia no cuantizada |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits e INT8 puede degradar la precisión respecto a los modelos base; el autor retiró una variante 2-bit/4-bit por menor exactitud.
- GigaAM-Multilingual-v2 depende de WebGPU; sin WebGPU no hay respaldo WASM documentado para esa opción.
- La lista concreta de idiomas soportados no está disponible; "multilingüe" no garantiza cobertura de todos los idiomas.
- No hay benchmarks publicados que permitan estimar WER ni latencia en producción.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un paquete reciente y poco validado por la comunidad.
- El modelo está orientado a teleprompter y ASR en navegador; no es un modelo de lenguaje y no soporta generación de texto, código ni razonamiento.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base `ai-sage/GigaAM-Multilingual-v2`, cuya licencia no se indica en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/gaber/gigaam-multilingual-v2-web-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Los resultados de búsqueda web no contienen enlaces relevantes al modelo (solo referencias a la marca de mobiliario Gaber y al cantante Giorgio Gaber).
