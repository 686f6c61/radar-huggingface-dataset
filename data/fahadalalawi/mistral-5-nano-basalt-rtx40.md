# FahadAlAlawi/Mistral-5-Nano-Basalt-RTX40

## Resumen

Mistral-5-Nano-Basalt-RTX40 es un empaquetado cuantizado del modelo Mistral 5 Nano Preview (95B parámetros totales, aproximadamente 7B activos por token) realizado por FahadAlAlawi para ejecutarse con el runtime Basalt-RTX40 sobre GPUs NVIDIA RTX 40-Series (arquitectura Ada, `sm_89`). Se distribuye como un único archivo `.basalt` autocontenido de 59,2 GB que incluye pesos, tokenizador, formato de chat, codificador de visión y el bloque MTP (Multi-Token Prediction) del lanzamiento original de Mistral.

El modelo base es una arquitectura híbrida poco convencional: de sus 72 bloques, 32 son mezcladores DeltaProduct, 8 son atención dispersa (sparse attention), 28 son capas MoE y 4 son MLP densas, más el bloque MTP. Soporta entrada de texto e imágenes, llamadas a herramientas y un modo de razonamiento con esfuerzo configurable (`low`, `high`, `max`). La ventana de contexto alcanza hasta 1.048.576 tokens según el runtime.

Su relevancia radica en que demuestra que un modelo MoE de 95B puede ejecutarse en una GPU de consumo (RTX 4080 de 16 GB) apoyándose en RAM del sistema para los expertos que no caben en VRAM, con velocidades de decodificación superiores a 100 tok/s medidas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 32 DeltaProduct mixers, 8 sparse attention, 28 MoE, 4 dense MLP, más bloque MTP |
| Parametros totales | 95B (aproximadamente) |
| Parametros activos | Aproximadamente 7B por token |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`); 32.768 por defecto |
| Tipos de cuantizacion | MXFP4 (expertos enrutados y bloque MTP), MXFP8 (proyecciones, expertos compartidos, MLP densas, cabeza de salida), BF16 (embeddings, routers, torre de visión), F32 (norms, convoluciones cortas) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (MIT modificada) |
| Formato de pesos | `.basalt` (archivo único autocontenido, 59,2 GB / 55,15 GiB) |

## Arquitectura y entrenamiento

El modelo base, `mistralai/NemoChonk-Nano-95B-A7B-Preview` (revisión `9cd610c3f4de49ebdaed5ca745acee74757713d6`), emplea una arquitectura híbrida con 72 bloques que combina mezcladores DeltaProduct (una variante de atención lineal/SSM), atención dispersa, capas MoE y MLP densas. Las capas MoE tienen 512 expertos por capa, top-10 de enrutado, dimensión oculta de 3.072, anchura de experto de 4.096 y latente de 768. El bloque MTP permite decodificación especulativa: el drafter propone tokens y el modelo principal los verifica, garantizando que la salida sea la del modelo principal.

La cuantización de este empaquetado conserva los bits MXFP4 originales de los expertos enrutados sin modificar y redondea el resto (proyecciones de atención dispersa, expertos compartidos, MLP densas, mezcladores DeltaProduct, cabeza de salida) a MXFP8 con escalas de bloque 32. Los embeddings, routers, proyecciones latentes y pesos de la torre de visión se mantienen en BF16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto con modo de razonamiento obligatorio (etiquetas think): el modelo siempre piensa primero, con esfuerzo configurable `low`, `high` (por defecto) o `max`.
- Comprensión de imágenes: la torre de visión se activa con `--vision dynamic`; sin esa opción, las peticiones con imágenes se rechazan.
- Llamadas a herramientas (tool calling / function calling): las llamadas se devuelven como `tool_calls`, tanto completas como en streaming.
- Decodificación especulativa mediante bloque MTP (`--spec 4` por defecto, `--spec 0` para desactivarla).
- Contexto extenso de hasta 1.048.576 tokens, con caché KV opcional en INT8 (`--kv int8`).
- Capacidades multilingües: no disponible (los idiomas no están documentados en la información proporcionada).
- Capacidades de agente y razonamiento multi-paso: no disponible explícitamente, aunque el soporte de tool calling y el modo de razonamiento apuntan a ese uso.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1.048.576 tokens) y devolver `tool_calls` para integrarse con sistemas de ticketing o CRM.
- Asistentes de código en estaciones de trabajo con GPU RTX 40: con 95B totales y 7B activos, puede ejecutarse localmente en una RTX 4080 de 16 GB apoyándose en RAM del sistema, con velocidades superiores a 100 tok/s.
- Análisis de documentos extensos con imágenes: la combinación de contexto de 256K o más y visión permite procesar informes con figuras, capturas o diagramas (el autor midió 106,5 tok/s con una imagen de 360x200 PNG a 256K de contexto).
- Pipelines de agentes con uso de herramientas: el soporte de tool calling completo y en streaming facilita integrar el modelo en frameworks de agentes que requieren invocar APIs externas.
- Razonamiento con presupuesto de cómputo variable: el esfuerzo de razonamiento (`low`, `high`, `max`) permite ajustar latencia frente a calidad según la tarea, útil en entornos de producción con SLA estrictos.
- Prototipado e investigación en arquitecturas híbridas: al ser un empaquetado de un MoE con DeltaProduct y atención dispersa, sirve para estudiar el comportamiento de estas arquitecturas en hardware de consumo.
- Despliegue en entornos con VRAM limitada: la gestión de expertos en RAM del sistema permite ejecutar modelos de 95B en GPUs consumer donde no cabrían en VRAM.

## Benchmarks y rendimiento

Rendimiento medido por el autor en una RTX 4080 de 16 GB de VRAM con 64 GB de RAM del sistema, Windows 11, KV en FP8, unos 53 GiB de RAM libres, endpoint `/v1/chat/completions`, temperatura 0 y `reasoning_effort=low`:

| Metrica | Resultado |
|---|---|
| Velocidad de decodificación máxima a 8K de contexto (`--spec 4`) | 120,2 tok/s (en caliente; primera petición 100,9) |
| Velocidad de decodificación a 256K de contexto con visión | 109,6 tok/s (en caliente; primera petición 96,5) |
| Petición con imagen a 256K de contexto (360x200 PNG, 112 tokens de imagen) | 106,5 tok/s, `media_ms=353,9` |
| Velocidad máxima de prefill (`--max-context 262144 --vision dynamic`) | 1.852 tok/s con 30.751 tokens de prompt (16,6 s) |
| Progreso del primer chunk de 16K en el prompt de 30,7K | 1.827 tok/s (al final de la lectura: 1.914 tok/s) |
| Decodificación con `--spec 0` a 8K y 53 GiB libres | 91,0-96,0 tok/s |
| Decodificación con `--spec 0` a 256K sin visión | 88,2-93,9 tok/s |

Calidad reportada en la evaluación de precisión original (card de `jesdga/Mistral-5-Nano-Basalt`, no re-ejecutada localmente en la build Ada):

| Metrica | Valor |
|---|---|
| KLD | 0,00601 |
| Acuerdo top-1 | 97,32% |
| Ratio de PPL | 1,00529 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 59,2 GB; los expertos enrutados que no caben en VRAM se cargan desde RAM del sistema. En la RTX 4080 de 16 GB del autor, con 53 GiB de RAM libre, todos los expertos residen en RAM (sin capa SSD).
- GPU recomendadas: NVIDIA RTX 40-Series (Ada, `sm_89`) según el runtime Basalt-RTX40; el autor probó con RTX 4080 de 16 GB. No se mencionan A100, H100 ni otras gamas.
- Cabe en GPU consumer: sí, en RTX 40-Series con suficiente RAM del sistema (64 GB en la prueba del autor).
- Opciones de despliegue: runtime Basalt-RTX40 (requiere build con soporte Mistral 5, sincronización v0.9.0 con PR #56 o posterior; v0.3.13 es anterior). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 120,2 tok/s de decodificación a 8K y 109,6 tok/s a 256K con visión; prefill de hasta 1.852 tok/s en un prompt de 30,7K tokens (mediciones del autor en RTX 4080).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-5-Nano-Basalt-RTX40 | 95B totales / ~7B activos | Hasta 1.048.576 tokens | Mistral 5 Ecosystem Open-Weight License (MIT modificada) | Hugging Face, runtime Basalt-RTX40 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 95B totales / ~7B activos | No disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| jesdga/Mistral-5-Nano-Basalt | 95B totales / ~7B activos | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible.
- Limitaciones de contexto o idioma: los idiomas soportados no están documentados; el contexto máximo de 1.048.576 tokens depende del ajuste `--max-context` (por defecto 32.768).
- Restricciones de licencia: la licencia exige una licencia comercial de Mistral para negocios de Model-as-a-Service y para organizaciones con ingresos superiores a 1.000 millones de dólares. El aviso de licencia debe conservarse.
- El modelo es intensivo en memoria y depende de RAM del sistema para los expertos que no caben en VRAM.
- Requiere el runtime Basalt-RTX40 con soporte Mistral 5 (build con sincronización v0.9.0 o posterior); la versión v0.3.13 no lo soporta.
- La entrada de imágenes requiere `--vision dynamic`; sin esa opción las peticiones con imágenes se rechazan.
- Las mediciones de velocidad son del sistema de prueba del autor (RTX 4080, Windows 11) y varían con el calentamiento y la carga del prompt; la primera petición tras la carga es más lenta.
- La evaluación de calidad (KLD, acuerdo top-1, ratio de PPL) proviene de la card original y no se re-ejecutó en la build Ada.
- El modelo siempre piensa primero: no se puede desactivar el modo de razonamiento, solo ajustar su esfuerzo.

## Enlaces

- Hugging Face: https://huggingface.co/FahadAlAlawi/Mistral-5-Nano-Basalt-RTX40
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Repositorio Basalt-RTX40: https://github.com/FahadAlAlawi/Basalt-RTX40
- PR de sincronización v0.9.0: https://github.com/FahadAlAlawi/Basalt-RTX40/pull/56
- Empaquetado de referencia: https://huggingface.co/jesdga/Mistral-5-Nano-Basalt
