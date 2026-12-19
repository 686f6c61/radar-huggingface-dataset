# mohamedperfect26/intent-platform

## Resumen

`mohamedperfect26/intent-platform` no es un modelo de lenguaje en sentido estricto, sino una capa de orquestacion multi-tenant publicada en Hugging Face que convierte mensajes de texto libre (arabe egipcio, arabe del Golfo, arabe estandar moderno o ingles) en una intencion validada y un conjunto de slots estructurados, para despues ejecutar la llamada al backend del tenant con los nombres de campo reales de ese tenant. El repositorio incluye el codigo fuente completo, scripts de arranque, pruebas y un runner de evaluacion.

El pipeline se organiza en cuatro etapas: coincidencia exacta de controles (saludos, despedidas, agradecimientos), coincidencia semantica por embeddings con poda Top-K de esquemas, generacion con un LLM local servido por `llama.cpp` bajo un JSON Schema restringido, y una etapa final de validacion, comprobacion de groundedness, mapeo de nombres a `db_field`, despacho con proteccion SSRF y registro de metricas. El proveedor por defecto es `mock`, un simulador determinista basado en reglas que no es un modelo entrenado y no comprende el lenguaje.

Su relevancia actual reside en el enfoque de ingenieria: la latencia se resuelve de forma estructural (poda de esquemas de unos 1.500 tokens a 200-350 tokens, salida temprana para mensajes de control y una unica ranura serializada en `llama.cpp` para evitar la saturacion de la cache KV) en lugar de depender de GPU. El modelo recomendado en la documentacion es Qwen3-1.7B en GGUF cuantizado Q4_K_M, con posibilidad de sustituirlo por Qwen3-4B, Hammer 2.1 o Gemma 3-4B mediante configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo propio: capa de orquestacion (Node.js + MongoDB) sobre un LLM local servido por `llama.cpp`; modelo recomendado Qwen3-1.7B (transformer) |
| Parametros totales | No disponible (depende del LLM configurado; el ejemplo usa Qwen3-1.7B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del LLM configurado y de la poda Top-K de esquemas) |
| Tipos de cuantizacion | GGUF Q4_K_M en el ejemplo de la documentacion |
| Idiomas soportados | Arabe (egipcio, del Golfo y estandar moderno) e ingles |
| Licencia | No disponible |
| Formato de pesos | No aplica al repositorio (contiene codigo); el LLM se carga como GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Su arquitectura es un pipeline de orquestacion con separacion estricta entre motor y tenant: nada en `src/` conoce dominios concretos (contabilidad, clinicas, facturas) ni nombres de campo como `Dis` o `ite`; toda la configuracion del tenant vive en MongoDB y se carga en tiempo de ejecucion. Las etapas son: sesion (confirmacion, campo faltante, eleccion ambigua), Stage 1 de coincidencia exacta de controles con diccionario (aproximadamente 0 ms, sin IA, solo mensaje completo), Stage 2 de coincidencia semantica por embeddings con poda Top-K de esquemas, Stage 3 de prompt `compact_v1` con JSON Schema restringido sobre LLM local, y Stage 4 de validacion, groundedness, complejidad, fallback seguro frente a PII, mapeo de nombre a `db_field`, despacho con proteccion SSRF y registro.

La documentacion insiste en metricas honestas: validez previa y posterior al filtro, claves alucinadas, groundedness, motivos de fallback y latencia por etapa se registran por separado, y ningun JSON reparado se cuenta como valido. Existe un fallback opcional a API gratuita (por ejemplo Gemini 2.0 Flash) que solo se activa ante fallos duros (error o timeout del LLM, JSON o esquema invalido, valor no fundamentado, negacion o correccion) y senales suaves mientras la cuota lo permita; el mensaje se redacta para eliminar PII antes de enviarse, solo se envian las intenciones Top-K y un 429 dispara un cortacircuitos. El servicio de embeddings es un proceso Python aparte (uvicorn en el puerto 8081); sin el, la plataforma degrada a coincidencia lexica. El modo `EMBEDDING_OFFLINE_HASH=true` usa un embedder hash determinista solo para demostracion y nunca debe activarse en produccion.

## Capacidades

- Extraccion de intenciones y slots a partir de texto libre en arabe (egipcio, del Golfo, MSA) e ingles.
- Generacion de JSON estructurado restringido por JSON Schema con validacion posterior.
- Gestion de sesiones multi-turno: confirmacion, solicitud de campos faltantes y resolucion de elecciones ambiguas.
- Coincidencia exacta de controles conversacionales (saludos, agradecimientos, despedidas, traspaso a humano) sin coste de inferencia.
- Poda semantica Top-K de esquemas de tenant mediante embeddings, con degradacion a coincidencia lexica si el servicio no esta disponible.
- Mapeo de nombres de campo logicos a nombres reales de base de datos (`db_field`) por tenant.
- Despacho HTTP al backend del tenant con proteccion SSRF e idempotencia mediante `Idempotency-Key`.
- Fallback a API externa gratuita con redaccion de PII, limite de cuota y cortacircuitos.
- Evaluacion integrada mediante `evalRunner.js`: Recall@K, precision de controles, tasa de falso bloqueo en saludos mixtos, precision fuera de alcance, tasa de falsa accion, precision de intercambio de esquemas, validez previa y posterior al filtro, claves alucinadas, exact match y F1 de slots, groundedness, motivos de fallback y latencia p50/p95 por etapa.
- No incluye vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Atencion al cliente por WhatsApp en arabe dialectal: el ejemplo de la documentacion procesa "اعمل فاتورة لمحمد علي على شاشة بخصم 150" y devuelve `awaiting_confirm` antes de ejecutar la llamada al backend, lo que evita acciones irreversibles sin confirmacion del usuario.
- Automatizacion de facturacion y contabilidad: el tenant define intenciones, ejemplos y campos en MongoDB; el modelo extrae los slots y el mapeo los traduce a los nombres reales (`name`, `ite`, `Dis`) antes de despachar al sistema contable.
- Plataformas SaaS multi-tenant: un mismo despliegue atiende varios clientes con catalogos de intenciones independientes, claves HMAC por tenant y aislamiento de configuracion en base de datos.
- Recepcion de citas en clinicas: la etapa de sesion solicita los campos faltantes (fecha, especialidad, paciente) antes de confirmar, reduciendo llamadas erroneas al backend.
- Despliegue en hardware sin GPU: con Qwen3-1.7B en GGUF Q4_K_M sobre `llama.cpp` y una unica ranura serializada, el sistema funciona en una maquina CPU con cola `p-queue` que rechaza el desbordamiento en lugar de acumular peticiones.
- Integracion de agentes conversacionales con backend propio: el despacho con proteccion SSRF y la cabecera de idempotencia permiten conectar la extraccion de intenciones a APIs internas sin exponerlas a peticiones arbitrarias.
- Evaluacion continua de calidad en produccion: el runner de evaluacion en modo simulacion (`/admin/tenants/:id/simulate`) permite medir Recall@K, groundedness y latencia por etapa antes de activar un tenant real.
- Intercambio de modelos sin reescritura: cambiar `LLAMA_MODEL_NAME` a Qwen3-4B, Hammer 2.1 o Gemma 3-4B y seleccionar el formato de prompt (`compact_v1`, `json_schema_v1`, `hammer_v1`) permite adaptar el sistema a distintos presupuestos de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La documentacion describe el runner de evaluacion (`scripts/evalRunner.js`) y las metricas que produce, pero no incluye cifras de resultados.

## Requisitos de hardware

- El repositorio funciona sin GPU y sin fichero GGUF usando el proveedor `mock` determinista basado en reglas.
- Para inferencia real, el ejemplo de la documentacion usa Qwen3-1.7B en GGUF Q4_K_M servido por `llama.cpp` con `THREADS=4`, lo que indica un despliegue orientado a CPU.
- VRAM estimada: no disponible en la documentacion; al tratarse de un modelo de 1.7B en Q4_K_M, el peso en memoria es del orden de un giga y puede ejecutarse en CPU o en GPU consumer, aunque no se publican cifras.
- GPU recomendadas: no disponibles; la documentacion afirma explicitamente que la latencia se resuelve de forma estructural y no comprando GPU.
- Opciones de despliegue: `llama.cpp` (modo `chat_completions` o `native_completion` con `cache_prompt` y `slot_id`), script `infra/llama/start_llama.sh`, unidad systemd `infra/systemd/llama-server.service`, servicio de embeddings en Python con uvicorn en el puerto 8081, MongoDB en 127.0.0.1:27017 y la plataforma Node.js en 127.0.0.1:3000.
- Concurrencia y latencia: una unica ranura serializada de `p-queue` sobre `llama.cpp`; el desbordamiento de cola se rechaza de inmediato. La etapa 1 responde en aproximadamente 0 ms sin IA. No se publican cifras de throughput ni latencias p50/p95.
- Modo de desarrollo: `EMBEDDING_OFFLINE_HASH=true` permite demostrar la ruta vectorial en un portatil, pero la documentacion advierte de que nunca debe activarse en produccion.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje comparable en parametros o benchmarks, sino una capa de orquestacion que puede usar distintos LLM subyacentes (Qwen3-1.7B, Qwen3-4B, Hammer 2.1, Gemma 3-4B o una API externa como Gemini 2.0 Flash). La informacion proporcionada no incluye datos de rendimiento de esos modelos ni de plataformas equivalentes.

## Limitaciones y advertencias

- El proveedor por defecto (`mock`) no es un modelo entrenado y no comprende el lenguaje; solo sirve para arrancar, pasar pruebas y demostrar el flujo de extremo a extremo.
- La licencia no esta declarada en la informacion disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- La informacion no especifica si el modelo subyacente recomendado (Qwen3-1.7B) tiene restricciones de licencia adicionales para uso comercial.
- El modo `EMBEDDING_OFFLINE_HASH=true` usa un embedder hash determinista y la documentacion prohibe expresamente su uso en produccion.
- Sin el servicio de embeddings en marcha, la etapa 2 degrada a coincidencia lexica, lo que reduce la calidad de la poda Top-K.
- El fallback a API externa envia mensajes a un tercero; aunque se redacta la PII y solo se envian las intenciones Top-K, implica salida de datos del entorno del tenant.
- El fallback por cuota permite consumir del 85% al 100% solo en fallos duros y despues se detiene; un 429 activa un cortacircuitos, con lo que puede haber rechazos bajo presion de cuota.
- La cobertura linguistica se limita a arabe (egipcio, del Golfo, MSA) e ingles; no se documentan otros idiomas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas o licencia en los metadatos de Hugging Face, lo que limita la evidencia externa de uso en produccion.
- Riesgo de alucinacion en claves de slots: la propia documentacion lo reconoce al registrar por separado las claves alucinadas y no contar como validos los JSON reparados.
- La documentacion no publica resultados de evaluacion ni cifras de latencia reales, por lo que el rendimiento en produccion no puede verificarse a partir de la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mohamedperfect26/intent-platform
