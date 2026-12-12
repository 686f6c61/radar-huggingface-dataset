# Korogwe10/gemma-4-E4B-it-assistant

## Resumen

Gemma 4 E4B es un modelo multimodal de Google DeepMind perteneciente a la familia Gemma 4, disenado para ejecucion en dispositivos de borde (telefonos de gama alta, portatiles). El checkpoint aqui documentado, `Korogwe10/gemma-4-E4B-it-assistant`, es una publicacion de terceros que empaqueta pesos con la libreria `transformers` bajo una etiqueta `gemma4_assistant` y pipeline `any-to-any`. Segun los metadatos de safetensors, el repositorio contiene 78.779.908 parametros reales, lo que contrasta con los 4,5B efectivos (8B con embeddings) que la model card original atribuye al modelo E4B completo; esto sugiere que el repositorio no incluye el modelo integro, sino un subconjunto de pesos o un drafter asociado a decodificacion especulativa.

La familia Gemma 4 introduce razonamiento con modos de pensamiento configurables, soporte nativo del rol `system`, ventana de contexto de 128K tokens en los modelos pequenos, y arquitecturas densas y MoE. El E4B procesa texto, imagen y audio como entrada y genera texto. El modelo card del autor reproduce la documentacion de los drafters MTP (Multi-Token Prediction) de Gemma 4, que aceleran la decodificacion hasta 3x en pipelines de decodificacion especulativa sin perdida de calidad.

Es relevante ahora por su licencia Apache 2.0, su orientacion a inferencia local y su combinacion de multimodalidad con contexto largo, lo que lo posiciona como candidato para asistentes en dispositivo. No obstante, la discrepancia entre el recuento de parametros del repositorio y las especificaciones oficiales del E4B debe tenerse en cuenta antes de cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion hibrida (sliding window local + atencion global), Per-Layer Embeddings (PLE) en modelos E; encoder de vision (~150M) y audio (~300M) |
| Parametros totales | 78.779.908 en el repositorio (safetensors); la model card oficial del E4B declara 4,5B efectivos y 8B con embeddings |
| Parametros activos | No aplica (variante densa; el MoE de la familia es 26B A4B con 3,8B activos) |
| Longitud de contexto | 128K tokens (E4B, segun model card) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Mas de 140 idiomas (familia Gemma 4); el repositorio no especifica lista propia |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El E4B emplea un transformer decoder-only con atencion hibrida que intercala ventanas deslizantes locales de 512 tokens con capas de atencion global, garantizando que la ultima capa sea siempre global. Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para reducir el coste de memoria en contextos largos. Incorpora Per-Layer Embeddings (PLE): cada capa decoder dispone de su propia tabla de embeddings de token, grande pero de solo consulta, lo que explica la diferencia entre parametros efectivos (4,5B) y totales con embeddings (8B). Dispone de encoder de vision de ~150M y encoder de audio de ~300M, con 42 capas y vocabulario de 262K tokens.

El checkpoint del repositorio se etiqueta como `gemma4_assistant` y la model card citada corresponde a los drafters MTP (Multi-Token Prediction) de Gemma 4, que se usan en decodificacion especulativa: el drafter predice varios tokens por delante y el modelo objetivo los verifica en paralelo, logrando hasta 3x de aceleracion sin alterar la calidad de generacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en este repositorio concreto; la model card de la familia menciona variantes preentrenadas e instruction-tuned, pero no detalla el proceso de alineamiento.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (thinking mode).
- Entrada multimodal: texto, imagen con soporte de relacion de aspecto y resolucion variable, video y audio (audio nativo en E2B, E4B y 12B).
- Generacion de codigo y capacidades agenticas mejoradas respecto a generaciones anteriores.
- Soporte nativo de function calling y tool calling.
- Soporte del rol `system` para conversaciones estructuradas.
- Capacidades multilingues en mas de 140 idiomas.
- Adecuado para decodificacion especulativa como drafter MTP (segun la model card citada).
- Salida exclusivamente de texto (pipeline `any-to-any` en metadatos, pero la generacion es textual).

## Casos de uso

- Asistente local en dispositivo: el E4B esta disenado para ejecucion en telefonos de gama alta y portatiles, con 4,5B parametros efectivos y contexto de 128K, lo que permite asistentes conversacionales sin conexion.
- Decodificacion especulativa de baja latencia: usar este checkpoint como drafter MTP junto al modelo objetivo Gemma 4 para acelerar hasta 3x la generacion en servidores o dispositivos con recursos limitados.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo (128K tokens) y soporte del rol `system` para definir tono y politicas de respuesta.
- Procesamiento de documentos con imagenes: al aceptar imagen de entrada, puede extraer y razonar sobre capturas, formularios o diagramas en flujos de digitalizacion.
- Transcripcion y analisis de audio: el encoder de audio nativo permite resumir reuniones o clasificar llamadas en pipelines locales.
- Agentes con tool calling: integracion en flujos multi-paso que invocan APIs o funciones externas, aprovechando el soporte nativo de function calling.
- Generacion de codigo asistida en IDE: con contexto de 128K puede mantener el estado de un repositorio mediano y sugerir parches, aunque el recuento real de parametros del repositorio limita su autonomia.
- Clasificacion y enrutamiento multilingue: con mas de 140 idiomas, util para moderacion o enrutamiento de tickets en entornos internacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para este repositorio concreto; con 78,8M parametros en safetensors, la huella de pesos en fp16 seria de aproximadamente 0,16 GB, aunque el modelo E4B completo (4,5B efectivos, 8B con embeddings) requiere del orden de 8-16 GB en fp16 y 4-8 GB en cuantizacion de 4 bits.
- GPU recomendadas: para el E4B completo, GPU consumer como RTX 4090 (24 GB) o RTX 4080 (16 GB) en cuantizacion; para servidor, A100 o H100 si se busca throughput alto con contexto de 128K.
- Cabe en GPU consumer: si, el E4B esta disenado para portatiles y moviles; el repositorio de 78,8M parametros cabe en cualquier GPU integrada.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles; para el modelo completo, vLLM, llama.cpp u Ollama segun disponibilidad de soporte para Gemma 4.
- Latencia y throughput: la model card cita hasta 3x de aceleracion en decodificacion especulativa con drafters MTP; no se aportan numeros absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia |
|---|---|---|---|---|
| Gemma 4 E4B (este repositorio) | 78,8M en repo; 4,5B efectivos / 8B con embeddings | 128K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 E2B | 2,3B efectivos / 5,1B con embeddings | 128K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 12B Unified | 11,95B | 256K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 26B A4B MoE | 25,2B totales / 3,8B activos | 256K | Texto, imagen, audio | Apache 2.0 |

No se dispone de datos de benchmarks para comparar rendimiento con estas alternativas.

## Limitaciones y advertencias

- Discrepancia critica: el repositorio declara 78.779.908 parametros en safetensors frente a los 4,5B efectivos del E4B oficial; probablemente no contiene el modelo completo, sino un subconjunto o drafter. Verificar antes de usar en produccion.
- Repositorio de terceros (autor `Korogwe10`), sin descargas ni likes, creado y actualizado el mismo dia; no hay evidencia de validacion por la comunidad.
- La model card citada corresponde a los drafters MTP, no necesariamente al contenido exacto del repositorio.
- Riesgo de alucinacion inherente a modelos de lenguaje, agravado si los pesos estan incompletos.
- No se especifican sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el `license_link` apunta a la licencia especifica de Gemma 4 de Google, que puede imponer terminos adicionales; revisar ambos documentos.
- No se detalla la lista de idiomas del checkpoint concreto ni la cobertura real multilingue.
- Sin datos de benchmarks ni de latencia absoluta, la idoneidad para produccion no esta cuantificada.

## Enlaces

- Hugging Face: https://huggingface.co/Korogwe10/gemma-4-E4B-it-assistant
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Documentacion MTP: https://ai.google.dev/gemma/docs/mtp/mtp
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
