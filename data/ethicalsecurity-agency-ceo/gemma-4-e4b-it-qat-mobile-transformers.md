# EthicalSecurity-Agency-ceo/gemma-4-E4B-it-qat-mobile-transformers

## Resumen

Gemma 4 E4B-it en formato QAT mobile-transformers es una variante cuantizada mediante Quantization-Aware Training (QAT) del modelo instructivo multimodal Gemma 4 E4B de Google DeepMind, publicada en el Hub por el usuario EthicalSecurity-Agency-ceo. El checkpoint emplea la serializacion "mobile-optimized" (wNa8o8) del pipeline QAT, pensada para ejecucion en dispositivos moviles con capas de decodificacion de 2 bits, caches KV optimizadas y activaciones estaticas, manteniendo una calidad cercana a bfloat16 con una huella de memoria muy reducida (repositorio de 3,6 GB).

El modelo pertenece a la familia Gemma 4, que combina arquitecturas densas y Mixture-of-Experts con una ventana de contexto de 128K tokens en los modelos pequenos, soporte multimodal (texto, imagen y audio en E4B) y mas de 140 idiomas. E4B indica parametros "efectivos": incorpora Per-Layer Embeddings (PLE) para maximizar la eficiencia en despliegues on-device.

Es relevante porque ofrece un checkpoint de 8 bits compatible con `transformers` y entrenado con QAT, lo que permite desplegar un modelo multimodal de 128K de contexto en hardware con restricciones de VRAM, algo poco habitual en la categoria. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la licencia declarada en el Hub (apache-2.0) entra en conflicto con el enlace de licencia de la model card original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion hibrida (sliding window local + atencion global intercalada, con p-RoPE y K/V unificadas en capas globales) y Per-Layer Embeddings (PLE) |
| Parametros totales | 3.374.552.394 (metadatos del Hub); la model card de la familia indica 4,5B efectivos y ~8B incluyendo embeddings para E4B |
| Parametros activos | no disponible (variante densa, no MoE) |
| Longitud de contexto | 128K tokens (sliding window de 512 tokens; 42 capas) |
| Tipos de cuantizacion | QAT mobile-optimized (wNa8o8, 8 bits, con capas de decodificacion de 2 bits, KV cache optimizada y activaciones estaticas) |
| Idiomas soportados | Mas de 140 idiomas segun la model card de la familia (idiomas concretos no disponibles en el Hub) |
| Licencia | apache-2.0 segun el Hub; la model card enlaza a la licencia de Gemma 4 (https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | safetensors (libreria `transformers`, pipeline any-to-any) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E4B-it, un transformer multimodal de 42 capas con vocabulario de 262.000 tokens. Emplea atencion hibrida que intercala atencion local de ventana deslizante de 512 tokens con atencion global completa, garantizando que la ultima capa sea siempre global; las capas globales comparten Keys y Values y aplican Proportional RoPE (p-RoPE) para reducir el coste de memoria en contextos largos. Los Per-Layer Embeddings dotan a cada capa decodificadora de su propia tabla de embeddings por token, tablas que solo se usan para busquedas rapidas y explican la diferencia entre parametros efectivos (~4,5B) y totales con embeddings (~8B). El modelo integra un codificador de vision de ~150M de parametros y un codificador de audio de ~300M.

El checkpoint aqui publicado no es el modelo original, sino una conversion QAT realizada por un tercero: el pipeline de Quantization-Aware Training de Google DeepMind produce checkpoints en cuatro formatos (Q4_0 sin cuantizar, GGUF Q4_0, mobile-optimized wNa8o8 y compressed-tensors w4a16). Esta ficha corresponde a la variante mobile-optimized serializada en safetensors para `transformers`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card menciona modos de razonamiento configurables (etiquetas think) y soporte nativo del rol `system` en la variante instructiva.

## Capacidades

- Generacion de texto, razonamiento con modos de pensamiento configurables (etiquetas think) y resumen.
- Procesamiento multimodal: entrada de texto, imagen con soporte de relacion de aspecto y resolucion variable, video y audio (audio nativo en E4B).
- Generacion de codigo y soporte mejorado de tareas agenticas, segun la model card de la familia.
- Function calling y tool calling nativo, orientado a agentes autonomos y razonamiento multi-paso.
- Soporte multilingue en mas de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Pipeline `any-to-any` en el Hub, con salida de texto.

## Casos de uso

- Asistentes en dispositivos moviles: el formato wNa8o8 con activaciones estaticas y capas de 2 bits reduce la VRAM lo suficiente para ejecutar un modelo de 128K de contexto en telefonos de gama alta, permitiendo asistentes offline sin conexion.
- Atencion al cliente automatizada: la ventana de 128K tokens permite mantener conversaciones multi-turno con historial extenso y documentos de referencia sin truncar el contexto.
- Procesamiento de documentos con imagenes: el codificador de vision permite extraer informacion de capturas, formularios o facturas y razonar sobre ellas en el mismo turno.
- Transcripcion y analisis de audio: el codificador de audio de ~300M permite transcribir y resumir reuniones o notas de voz directamente en el dispositivo.
- Agentes de codigo integrados en IDE local: con function calling nativo y contexto largo, el modelo puede invocar herramientas de edicion y ejecucion en flujos de desarrollo sin enviar codigo a la nube.
- Analisis de video en edge: el soporte de video permite clasificar o describir clips cortos en entornos con presupuesto de memoria reducido.
- Traduccion y localizacion multilingue: con mas de 140 idiomas, es adecuado para pipelines de traduccion en aplicaciones moviles sin dependencia de API externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la familia no incluye tablas de MMLU, HumanEval u otras metricas numericas para E4B, y el repositorio del Hub no aporta evaluaciones propias del checkpoint QAT.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 3,6 GB en disco; en ejecucion con la cuantizacion wNa8o8 se espera un pico de memoria en el rango de 4-6 GB incluyendo KV cache para contextos moderados, aunque no hay datos oficiales publicados para este checkpoint concreto.
- GPU recomendadas: el modelo esta disenado para ejecucion on-device (telefonos y portatiles); en servidor encaja en GPU de gama media como RTX 3060/4060 con 8 GB o superiores. No requiere A100 ni H100.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 6-8 GB de VRAM, dado el tamano del checkpoint.
- Opciones de despliegue: `transformers` (formato del repo), y los formatos hermanos de la familia QAT para vLLM (compressed-tensors w4a16), llama.cpp/Ollama (GGUF Q4_0). El formato mobile-optimized wNa8o8 esta orientado a runtimes moviles especificos, no documentados en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B-it QAT mobile (este) | 3,37B en pesos (4,5B efectivos en el base) | 128K | Texto, imagen, audio, video | apache-2.0 en Hub (enlace a licencia Gemma 4) | Hub, safetensors, 0 descargas |
| Gemma 4 E2B-it QAT mobile | 2,3B efectivos | 128K | Texto, imagen, audio | Gemma 4 | Coleccion QAT de Google |
| Gemma 4 12B Unified QAT (w4a16) | 11,95B | 256K | Texto, imagen, audio | Gemma 4 | Hub, compressed-tensors para vLLM |
| Gemma 4 E4B-it sin cuantizar | 4,5B efectivos (~8B con embeddings) | 128K | Texto, imagen, audio | Gemma 4 | Hub, bfloat16 |

La comparativa se limita a la propia familia Gemma 4 porque no se dispone de datos sobre modelos de terceros equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: como modelo generativo de 4,5B efectivos, puede producir contenido incorrecto; la cuantizacion QAT introduce ademas una degradacion dificil de cuantificar sin evaluaciones publicadas.
- Conflicto de licencia: el Hub declara apache-2.0, pero la model card enlaza a la licencia especifica de Gemma 4 (https://ai.google.dev/gemma/docs/gemma_4_license). Antes de usar en produccion conviene verificar cual aplica y si existen restricciones de uso comercial. Ademas, el publicador no es el autor original (Google DeepMind), sino un tercero.
- Repositorio sin traccion: 0 descargas y 0 likes; no hay evidencia de validacion comunitaria del checkpoint convertido.
- Idiomas concretos no verificados: la afirmacion de 140+ idiomas proviene de la model card de la familia, no de una evaluacion del checkpoint QAT.
- Formato mobile-optimized (wNa8o8) con capas de 2 bits y activaciones estaticas: puede no ser compatible directamente con `transformers` estandar si requiere kernels personalizados, y no se documenta el runtime necesario.
- Parametros reportados inconsistentes: 3,37B en los metadatos del Hub frente a 4,5B efectivos y ~8B totales en la documentacion de la familia.
- Contexto de 128K: el uso a maxima longitud incrementa el consumo de KV cache y la latencia de forma significativa en hardware movil.
- No se han documentado sesgos especificos del checkpoint; la model card de la familia no los detalla en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/gemma-4-E4B-it-qat-mobile-transformers
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Coleccion Gemma 4 QAT mobile: https://huggingface.co/collections/google/gemma-4-qat-mobile
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento QAT: https://blog.google/innovation-and-ai/technology/developers-tools/quantization-aware-training-gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina Gemma de DeepMind: https://deepmind.google/models/gemma/
