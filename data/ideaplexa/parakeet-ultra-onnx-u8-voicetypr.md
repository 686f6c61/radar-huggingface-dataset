# ideaplexa/parakeet-ultra-onnx-u8-voicetypr

## Resumen

Parakeet Ultra ONNX u8 Voicetypr es una conversión a ONNX con cuantización selectiva INT8 de los pesos de reconocimiento automático del habla (ASR) de Moondream Parakeet Ultra, un modelo derivado de NVIDIA Parakeet TDT 0.6B V3. Lo publica ideaplexa (Voicetypr / IdeaPlexa) como parte de su colección de modelos ASR optimizados, orientados a inferencia en CPU mediante el cargador TDT de parakeet-rs sin modificaciones. No se realizó entrenamiento ni ajuste adicional: el trabajo se limita a la conversión de formato y a la cuantización de un subconjunto de matrices de pesos.

El modelo resuelve la necesidad de ejecutar un sistema ASR de arquitectura TDT (Token-and-Duration Transducer) en entornos sin GPU, manteniendo marcas de tiempo a nivel de palabra. El paquete ocupa 948.100.405 bytes repartidos en tres ficheros y mantiene el vocabulario de 8.192 identificadores no vacíos del V3 original. Su relevancia actual radica en que ofrece una alternativa verificada y con atribución explícita frente a otras exportaciones INT8 públicas del mismo modelo base, con resultados de WER medidos sobre un conjunto público de 100 clips de FLEURS.

La ficha se basa exclusivamente en la información de la model card de Hugging Face y de los metadatos del repositorio; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), arquitectura NeMo V3 de NVIDIA Parakeet |
| Parametros totales | No disponible (el modelo base se denomina Parakeet TDT 0.6B V3; no se detalla el recuento exacto tras la conversión) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo ASR; se conserva el frontend y el chunking de la arquitectura V3) |
| Tipos de cuantizacion | Cuantización dinámica INT8 selectiva de un conjunto de matrices de pesos; el resto se mantiene en F32 |
| Idiomas soportados | No disponibles en los metadatos; la evaluación publicada cubre inglés, alemán, español y polaco |
| Licencia | CC-BY-4.0 (Creative Commons Attribution 4.0 International) |
| Formato de pesos | ONNX (tres ficheros, 948.100.405 bytes en total; incluye SHA256SUMS) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura TDT (Token-and-Duration Transducer) heredada de NVIDIA Parakeet TDT 0.6B V3, con el frontend y el esquema de chunking de la versión V3 intactos. La conversión mapeó 723 tensores ASR a la arquitectura NeMo V3 con comprobaciones de forma, expandiendo los tensores originales en F16/F32 a F32 para la exportación. Los 8.192 identificadores no vacíos del tokenizador coinciden con los de V3 y se omitieron seis tensores independientes de la cabeza VAD. Dos buffers del frontend V3 se conservan del checkpoint de NVIDIA en la revisión `541d1f99c6b0c3cd0b11a95167540bb8edefd82b`.

La exportación se realizó mediante NeMo a ONNX y después se aplicó cuantización dinámica INT8 a un conjunto seleccionado de matrices de pesos, sin entrenamiento adicional ni audio de calibración. El tokenizador y el vocabulario no se modificaron. La model card indica explícitamente que no se reclama equivalencia numérica con Photon ni equivalencia en formato largo con Photon/VAD. El modelo base es Moondream Parakeet Ultra (revisión `73175eb7aeb0d82f1e2a6b53b3aabc10a90bcd0b`), con checkpoint fuente `model.safetensors` de SHA-256 `c9608f36d0ab956c14bfcc525479b0746b3b42a56f6949ec85c14eb7466717dc`.

## Capacidades

- Reconocimiento automático del habla (ASR) sobre audio en inglés, alemán, español y polaco, según los datos de evaluación publicados.
- Generación de marcas de tiempo a nivel de palabra, habilitables en el cargador TDT.
- Ejecución en CPU mediante el proveedor de ejecución de Microsoft ONNX Runtime, sin requerir GPU.
- Compatibilidad con el cargador TDT de parakeet-rs sin modificaciones (verificado con parakeet-rs 0.3.8 y ort 2.0.0-rc.13).
- Funcionamiento en modo de un solo hilo inter-op (verificado con salida idéntica a la conversión original de dos hilos en 100/100 clips).
- No se documentan capacidades de vision, audio más allá de ASR, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el paquete ONNX de 948 MB se ejecuta en CPU con ONNX Runtime, de modo que se puede integrar en portátiles sin GPU para transcribir audio con marcas de tiempo a nivel de palabra.
- Subtitulado y etiquetado temporal: la salida con word timestamps permite alinear texto y audio, útil para generar subtítulos o segmentar grabaciones por palabra en herramientas propias.
- Pipelines de accesibilidad en servicios web: al ejecutarse con un solo hilo inter-op y sin dependencia de GPU, puede desplegarse junto a servidores de aplicación para transcribir contenido enviado por usuarios en inglés, alemán, español o polaco.
- Procesamiento por lotes en servidores CPU: los datos de WER medidos en un entorno AMD EPYC en la nube con 2 hilos intra-op sirven de referencia para dimensionar un servicio de transcripción por lotes sin aceleradores.
- Integración en aplicaciones de escritorio con parakeet-rs: al cargarse a través del cargador TDT sin modificaciones, encaja en clientes nativos que ya usan esa biblioteca y necesitan un paquete cuantizado con sumas SHA-256 verificables.
- Evaluación comparativa de cuantizaciones ASR: el conjunto de métricas WER crudo y normalizado por números sobre 100 clips públicos de FLEURS facilita reproducir comparativas frente a otras exportaciones INT8 del mismo modelo.

## Benchmarks y rendimiento

Se publican resultados sobre 100 clips de prueba públicos de Google FLEURS (25 por idioma: inglés, alemán, español y polaco), sin grabaciones sintéticas ni privadas. El control es una exportación INT8 pública ampliamente utilizada del mismo modelo.

| Ejecución | WER crudo candidato | WER crudo control | WER normalizado por números candidato | WER normalizado por números control | Tiempo de procesamiento |
|---|---:|---:|---:|---:|---|
| Linux AMD EPYC en la nube, 2 hilos intra-op | 5,29 % | 8,94 % | 5,32 % | 8,61 % | Relación procesamiento/audio 0,08332 frente a 0,08025 del control anterior (1,038; no es una medición emparejada nueva) |
| Windows Ryzen 7 5825U, 8 hilos intra-op | 5,24 % | 8,77 % | 5,37 % | 8,48 % | Relación procesamiento/audio emparejada 0,0759 frente a 0,0844; ratio 0,899 |

Metodología del WER crudo: NFKC, minúsculas y eliminación de puntuación y símbolos mediante distancia de edición a nivel de palabra (2.270 palabras de referencia). El WER normalizado por números expande los dígitos enteros a palabras cardinales del idioma correspondiente en ambos lados (2.310 palabras); no es una normalización inversa contextual completa. Las cifras describen solo este pequeño conjunto de cuatro idiomas y no constituyen una garantía universal de precisión o velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en GPU; el paquete está pensado para el proveedor de ejecución de CPU de ONNX Runtime. Huella en disco: 948.100.405 bytes en tres ficheros.
- GPU recomendadas: no aplica; no se documenta ejecución en GPU. El modelo está orientado a CPU.
- Cabe en hardware consumer: sí, sin GPU. Se ha verificado en un portátil con AMD Ryzen 7 5825U (8 hilos intra-op) y en un entorno en la nube con AMD EPYC (2 hilos intra-op).
- Opciones de despliegue: parakeet-rs 0.3.8 con ort 2.0.0-rc.13 y Microsoft ONNX Runtime 1.28.0 (API 28), proveedor de ejecución de CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: relación procesamiento/audio de 0,0759 en Ryzen 7 5825U (emparejada con el control, ratio 0,899) y 0,08332 en AMD EPYC con 2 hilos. Son tiempos de procesamiento, no tiempos de reloj de extremo a extremo de una aplicación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parakeet Ultra ONNX u8 Voicetypr | 0,6B (base Parakeet TDT 0.6B V3) | No disponible | WER crudo 5,29 % / 5,24 % en 100 clips de FLEURS | CC-BY-4.0 | ONNX en Hugging Face (ideaplexa) |
| Exportación INT8 pública del mismo modelo (control) | 0,6B (base Parakeet TDT 0.6B V3) | No disponible | WER crudo 8,94 % / 8,77 % en el mismo conjunto | No disponible en la información proporcionada | Pública, según la model card |
| Moondream Parakeet Ultra (base original) | 0,6B (base Parakeet TDT 0.6B V3) | No disponible | No disponible | No disponible en la información proporcionada | Hugging Face, revisión `73175eb7aeb0d82f1e2a6b53b3aabc10a90bcd0b` |

No se dispone en la información proporcionada de comparativas con otros modelos ASR de otros autores.

## Limitaciones y advertencias

- No se reclama equivalencia numérica con Photon ni equivalencia en formato largo con Photon/VAD; la model card lo advierte expresamente.
- La cuantización INT8 selectiva se aplicó sin audio de calibración, y los resultados publicados provienen de solo 100 clips de cuatro idiomas; no hay garantía universal de precisión ni de velocidad.
- Los metadatos no declaran la lista de idiomas soportados; la evaluación se limita a inglés, alemán, español y polaco.
- El WER normalizado por números no es una normalización inversa contextual completa, por lo que las cifras no son directamente comparables con evaluaciones que usen otra normalización.
- Los tiempos de la ejecución en la nube no forman parte de una medición emparejada nueva (ratio 1,038 podría reflejar variabilidad de entorno).
- Licencia CC-BY-4.0: obliga a conservar la atribución a Moondream / M87 Labs y a NVIDIA, el enlace a la licencia y el aviso de modificaciones al redistribuir; no implica respaldo de los autores originales.
- No se han documentado sesgos específicos ni riesgos de alucinación en la información disponible; al tratarse de un modelo ASR, los riesgos se centran en errores de transcripción y en la cobertura de idiomas y acentos.
- El cargador TDT de parakeet-rs no debe modificarse para cargar el paquete; la verificación se realizó únicamente con esa combinación de versiones (parakeet-rs 0.3.8, ort 2.0.0-rc.13, ONNX Runtime 1.28.0).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ideaplexa/parakeet-ultra-onnx-u8-voicetypr
- Modelo base: https://huggingface.co/moondream/parakeet-ultra/tree/73175eb7aeb0d82f1e2a6b53b3aabc10a90bcd0b
- Colección Voicetypr Optimized ASR Models: https://huggingface.co/collections/ideaplexa/voicetypr-optimized-asr-models-6b36e867852378cf860418fd
- Sitio de Voicetypr: https://voicetypr.com
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
