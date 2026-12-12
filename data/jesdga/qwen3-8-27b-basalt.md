# jesdga/Qwen3.8-27B-Basalt

## Resumen

Qwen3.8-27B-Basalt es un fichero de modelo empaquetado para Basalt, un motor de inferencia local desarrollado por jesdga para GPU NVIDIA Blackwell (sm_120) compatible con las APIs de OpenAI y Anthropic. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue autocontenido de 19,7 GiB que incluye pesos, tokenizador, capa MTP, un drafter de bloques DFlash 2 y la torre de visión, todo en un único fichero `.basalt`.

El modelo subyacente es Qwen3.8-27B, un transformer denso de 27.000 millones de parámetros, del que este paquete hereda la arquitectura y capacidades. La versión aquí distribuida parte del checkpoint cuantizado con entrenamiento consciente de cuantización (QAT) en NVFP4 de QUASAR, lo que permite ejecutar el modelo completo en una sola GPU con 32 GB de VRAM manteniendo el contexto nativo de 262.144 tokens mediante caché KV en int8.

Su relevancia actual radica en que combina un modelo denso de gran contexto con decodificación especulativa integrada (drafter DFlash 2) y soporte de visión, ofreciendo velocidades de decodificación de hasta 776 tok/s en texto estructurado sobre una RTX 5090, con una degradación de calidad medida y documentada frente a la referencia BF16 (PPL 6,839 frente a 6,741).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.8-27B) con capa MTP y drafter de bloques DFlash 2 |
| Parametros totales | 27.000 millones (aproximado, segun nombre del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (configurado con KV int8 en tarjeta de 32 GB) |
| Tipos de cuantizacion | NVFP4 (proyecciones GDN, atención y MLP), FP8 (cabeza de salida), BF16 (proyecciones a/b de GDN, embeddings, torre de visión), Q8_0 (capa MTP y drafter) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (modelo, checkpoint QUASAR y drafter DFlash 2); motor Basalt bajo MIT |
| Formato de pesos | `.basalt` (fichero autocontenido, 19,7 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3.8, con proyecciones GDN (gated delta network), atención y MLP cuantizadas en NVFP4 por QUASAR mediante entrenamiento consciente de cuantización. El paquete Basalt preserva esas proyecciones bit a bit, convierte la cabeza de salida BF16 a filas FP8 con un único redondeo y mantiene en BF16 las proyecciones a/b de GDN, los embeddings de tokens y la torre de visión. La capa MTP (multi-token prediction) y el drafter de bloques se almacenan en Q8_0, pero al ser solo borradores que el modelo verifica, no pueden alterar la salida final.

La innovación técnica principal es la decodificación especulativa integrada: el drafter DFlash 2 propone bloques de tokens que el modelo valida, de modo que la salida greedy con drafting es idéntica a la greedy simple, y en muestreo los tokens siguen exactamente la distribución del modelo mediante muestreo especulativo. Además, la decodificación mantiene activaciones de 16 bits y solo las lecturas de prompt usan activaciones de 4 bits, tal como se entrenó el checkpoint QUASAR. No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto y razonamiento con contexto largo de hasta 262.144 tokens.
- Procesamiento de visión gracias a la torre de visión incluida en el paquete (modo `dynamic`).
- Decodificación especulativa con drafter de bloques para acelerar la generación sin alterar la distribución de salida.
- Soporte de API compatible con OpenAI y Anthropic a través del servidor Basalt.
- Capacidad de predicción multi-token (capa MTP) integrada en el fichero.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local con contexto largo: el modelo puede mantener conversaciones multi-turno sobre documentos extensos gracias a su ventana de 262.144 tokens con caché KV int8, cabiendo en una única GPU de 32 GB.
- Procesamiento de documentos largos con visión: al incluir torre de visión, puede analizar imágenes junto con texto en un mismo flujo, útil para extracción de información de informes escaneados o capturas.
- Generación de texto estructurado de alto rendimiento: con drafting alcanza 776 tok/s en cargas estructuradas, adecuado para rellenar plantillas JSON, formularios o salidas con formato fijo en pipelines de producción.
- Servicio de inferencia compatible con OpenAI/Anthropic: el servidor Basalt expone APIs estándar, lo que permite sustituir proveedores en la nube por despliegue local sin reescribir clientes.
- Despliegue en estación de trabajo con una sola RTX 5090: el paquete está optimizado para Blackwell sm_120 y permite atender varias peticiones en paralelo (408 tok/s con `--parallel 2`, 566 tok/s con `--parallel 4`).
- Prototipado e investigación con control de precisión: la documentación de precisión y las bases KLD permiten reproducir y auditar el impacto de cada redondeo frente a la referencia BF16.
- Generación de prosa y chat con baja latencia: 262 tok/s en chat y 194 tok/s en prosa con drafting sobre una RTX 5090 a 400 W.

## Benchmarks y rendimiento

Calidad medida con `basalt-bench --quality` sobre 100 fragmentos de wikitext-2 de 512 tokens, frente al modelo BF16 de referencia:

| Cache KV | PPL | KLD media | Mismo top-1 |
|---|---:|---:|---:|
| fp16 | 6,839 | 0,0262 | 92,82% |
| int8 | 6,826 | 0,0259 | 92,89% |
| Referencia BF16 | 6,741 | — | — |

Rendimiento en una RTX 5090 a 400 W con `--kv fp16`, primeras ejecuciones en frío:

| Métrica | tok/s |
|---|---:|
| Lectura de prompt, 4k tokens | 12.735 |
| Lectura de prompt, 16k tokens | 10.850 |
| Lectura de prompt, 32k tokens | 8.751 |
| Lectura de prompt, 64k tokens | 6.201 |
| Decodificación simple | 90 |
| Decodificación con drafting, chat | 262 |
| Decodificación con drafting, estructurado | 776 |
| Decodificación con drafting, prosa | 194 |
| Decodificación `--parallel 2` (todos los slots) | 408 |
| Decodificación `--parallel 4` (todos los slots) | 566 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 19,7 GiB; con caché KV int8 cabe el contexto completo de 262.144 tokens en una tarjeta de 32 GB.
- GPU recomendadas: NVIDIA Blackwell sm_120, en particular RTX 5090 (validada en los benchmarks) y GPUs de centro de datos Blackwell.
- Compatibilidad con consumer GPU: sí, en RTX 5090 de 32 GB; no se documenta soporte para arquitecturas anteriores (sm_120 es requisito).
- Opciones de despliegue: exclusivamente el motor Basalt 0.4.0 o posterior (`bin/basalt serve`); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 90 tok/s en decodificación simple y hasta 776 tok/s con drafting en texto estructurado sobre RTX 5090 a 400 W.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / motor |
|---|---|---|---|---|
| Qwen3.8-27B-Basalt | 27B denso | 262.144 | Apache-2.0 | `.basalt` / Basalt |
| Qwen/Qwen3.8-27B (base) | 27B denso | No disponible | Apache-2.0 (según base) | Safetensors / múltiples motores |
| QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4 | 27B denso | No disponible | Apache-2.0 | NVFP4 / motores compatibles NVFP4 |
| z-lab/Qwen3.8-27B-DFlash2 | No disponible (drafter) | No disponible | Apache-2.0 | Drafter de bloques |

La comparativa se limita a las variantes del mismo modelo base documentadas en la información disponible; no se dispone de datos de rendimiento de modelos de otros fabricantes para contrastar.

## Limitaciones y advertencias

- Requiere hardware NVIDIA Blackwell (sm_120); no funciona en GPUs Ampere, Ada u otras arquitecturas.
- Dependencia exclusiva del motor Basalt 0.4.0 o superior; no es portable a otros runners sin reconversión.
- La cuantización NVFP4 introduce una degradación medible: PPL 6,839 frente a 6,741 del BF16 y solo un 92,82% de coincidencia en top-1.
- El contexto completo de 262.144 tokens solo cabe con caché KV int8 en 32 GB; con fp16 puede no caber.
- No se documentan idiomas soportados ni sesgos conocidos del modelo base.
- Riesgo de alucinación inherente a los modelos generativos; no se aportan evaluaciones específicas de fidelidad.
- El drafter y la capa MTP están en Q8_0, pero al ser verificados no alteran la salida; aun así, el muestreo especulativo depende de la implementación del motor.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen y del checkpoint QUASAR por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jesdga/Qwen3.8-27B-Basalt
- Modelo base cuantizado: https://huggingface.co/QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter DFlash 2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentación de precisión: https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen38-27b.md
- Metodología de calidad: https://github.com/jesdga95/basalt/blob/main/docs/precision/quality.md
- Documentación del formato de modelo: https://github.com/jesdga95/basalt/blob/main/docs/model-file.md#qwen38-27b-pack
- Bases KLD de referencia: https://huggingface.co/datasets/jesdga/basalt-kld-bases
- Sitio web: https://basaltllm.com
