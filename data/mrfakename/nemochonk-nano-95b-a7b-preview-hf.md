# mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-HF es una conversion a `transformers` del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Mistral AI y empaquetado para el ecosistema Hugging Face por el usuario mrfakename. El modelo combina 95.200 millones de parametros totales con 6.700 millones de parametros activos por token, lo que permite una inferencia mucho mas eficiente que un modelo denso de tamano equivalente.

La arquitectura es hibrida: incorpora atencion lineal Gated DeltaProduct (GDP), atencion dispersa NoPE Sparse MQA con un indice DSA, conexiones residuales de tres flujos y un MoE con 512 expertos enrutados (top-10 mas un experto compartido). Ademas, incluye un codificador de vision Pixtral, lo que le permite procesar entradas de texto e imagen. Su ventana de contexto alcanza 1 millon de tokens, y los pesos estan cuantizados en MXFP4 para los expertos enrutados, lo que reduce el peso total a 61,25 GB y permite cargarlo en una sola GPU H100 (80 GB) o H200 (141 GB).

La relevancia de esta ficha radica en que ofrece una implementacion pura en PyTorch sin dependencias de kernels CUDA personalizados, con soporte de `trust_remote_code=True`, lo que facilita su inspeccion, modificacion y despliegue en entornos de investigacion y produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con atencion lineal Gated DeltaProduct (GDP), atencion dispersa NoPE Sparse MQA con DSA Lightning Indexer, 3-stream Wide Residual connections y vision encoder Pixtral |
| Parametros totales | 95.200 millones (95,2B) segun model card; 54.583.470.303 parametros en metadatos del Hub |
| Parametros activos | 6.700 millones (6,7B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (OCP E2M1 + UE8M0, bloque de 32) para expertos enrutados; BF16 nativo para tronco y vision |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (14 shards, 1.444 tensores, 61,25 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida que combina mecanismos de atencion lineal y dispersa. La atencion lineal Gated DeltaProduct (GDP) utiliza `num_householder=3`, convolucion causal 1D y RMSNorm con compuerta estilo Mamba2 por cabeza, con inferencia recurrente en cache. La atencion dispersa NoPE Sparse MQA incorpora un indice DSA Lightning Indexer con `topk=2048`. Las conexiones residuales de tres flujos con logits de lectura, escritura y retencion aprendidos anaden capacidad de representacion sin aumentar el coste computacional de forma proporcional.

En cuanto al MoE, dispone de 512 expertos enrutados con activacion top-10 mas un experto compartido, funcion de activacion Clamped ReLU² y descompresion MXFP4 de los expertos activos en tiempo de ejecucion. El codificador de vision es Pixtral con un `PatchMerger` en formato channel-major y un `VisionLanguageAdapter`. El tokenizador es un BPE rapido de HF convertido desde Mistral Tekken v15 (vocabulario de 262.144 tokens), con paridad verificada al 100% en IDs de token y plantilla Jinja de chat, incluyendo el parametro `reasoning_effort` con valores `"low"`, `"high"` y `"max"`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. Se omiten los pesos de cabeza de decodificacion especulativa `mtp_*` y los sidecars FP32 `.qscale_weight` no utilizados.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional con niveles de esfuerzo configurables (`reasoning_effort`: low, high, max).
- Procesamiento multimodal de texto e imagen mediante el codificador de vision Pixtral.
- Razonamiento matemático y resolucion de problemas complejos (el ejemplo de la model card plantea contar numeros primos menores que 100).
- Generacion de codigo y soporte de conversaciones multi-turno.
- Capacidades multilingues en 10 idiomas: ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso y chino.
- Contexto largo de hasta 1M de tokens, adecuado para documentos extensos y conversaciones con historial amplio.
- Atencion lineal con cache recurrente, que reduce el coste de memoria en secuencias largas.
- No se menciona explicitamente soporte de tool calling o function calling en la informacion disponible.
- No se menciona soporte de audio en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: gracias a su ventana de 1M de tokens, el modelo puede ingerir contratos, expedientes o bases de conocimiento completas y responder preguntas sobre ellas sin fragmentacion ni perdida de contexto.
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con historial largo, mantiene coherencia en el dialogo y soporta 10 idiomas, lo que lo hace adecuado para soporte internacional.
- Generacion asistida de codigo: con 6,7B parametros activos y arquitectura MoE, ofrece un equilibrio entre calidad y coste de inferencia para autocompletado, revision y explicacion de codigo en pipelines de desarrollo.
- Analisis de imagenes con texto (image-text-to-text): el codificador Pixtral permite extraer informacion de capturas, diagramas o documentos escaneados combinados con instrucciones textuales.
- Investigacion en arquitecturas hibridas: al ser una implementacion pura en PyTorch sin kernels CUDA personalizados, es util para experimentar con atencion lineal, MoE y conexiones residuales de tres flujos.
- Razonamiento con esfuerzo configurable: el parametro `reasoning_effort` permite ajustar el coste computacional segun la tarea, usando niveles bajos para consultas simples y altos para problemas complejos.
- Despliegue en una sola GPU de gama alta: al caber en una H100 o H200 con 61,25 GB de VRAM, es viable para entornos de produccion con un solo nodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 61,25 GB con los pesos MXFP4 y BF16 del tronco; verificado en una H200 con 61,25 GB asignados y tiempo de carga de aproximadamente 12,6 segundos.
- GPU recomendadas: H100 (80 GB) o H200 (141 GB) para cargar el modelo completo en una sola tarjeta.
- No cabe en GPU de consumo (RTX 4090 con 24 GB, RTX 3090 con 24 GB) en su configuracion actual; se requiere cuantizacion adicional o descarga en CPU/offload.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `device_map="auto"`; existen cuantizaciones GGUF en mrfakename/NemoChonk-Nano-95B-A7B-Preview-GGUF y un fork de `llama.cpp` en la rama `nemochonk` de fakerybakery/llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-HF | 95,2B / 6,7B | 1M | mistral-5-ecosystem-open-weight-license | Hugging Face (transformers) |
| NemoChonk-Flash-422B-A24B-Preview-HF | 422B / 24B | no disponible | no disponible | Hugging Face (mrfakename) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B | 1M | mistral-5-ecosystem-open-weight-license | Hugging Face (original) |

No se dispone de datos de rendimiento comparativo con otros modelos publicados en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al ser un modelo entrenado con datos web, es previsible que herede sesgos de esos datos.
- Riesgo de alucinacion: no se cuantifica en la informacion disponible; como todo LLM, puede generar contenido plausible pero incorrecto, especialmente en tareas factuales.
- Limitaciones de contexto o idioma: aunque soporta 10 idiomas, no se detalla el nivel de calidad por idioma; el contexto de 1M de tokens puede degradar la calidad en los extremos mas largos.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license puede imponer condiciones para uso comercial; es necesario revisar el archivo LICENSE.md antes de desplegar en produccion.
- Caveat importante: requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python personalizado del repositorio; debe auditarse antes de usar en entornos sensibles.
- Los pesos MXFP4 de los expertos enrutados requieren descompresion en tiempo de ejecucion, lo que puede afectar el throughput frente a una implementacion en BF16 puro.
- Se omiten los pesos de cabeza de decodificacion especulativa `mtp_*`, por lo que no se dispone de esa aceleracion en esta conversion.
- El modelo esta marcado como "Preview", lo que sugiere que la version final puede cambiar.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF
- Modelo original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantizaciones GGUF: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Fork de llama.cpp (rama nemochonk): https://github.com/fakerybakery/llama.cpp/tree/nemochonk
- Hermano Flash 422B: https://huggingface.co/mrfakename/NemoChonk-Flash-422B-A24B-Preview-HF
- Licencia: LICENSE.md en el repositorio de Hugging Face
