# apbernalTT/Qwen3.8-Flash-Next-QB2-ttq

## Resumen

Qwen3.8-Flash-Next-QB2-ttq es una distribucion de pesos pre-cuantizados del modelo Qwen3.8-Flash-Next de Alibaba Qwen, publicada por el usuario apbernalTT para su ejecucion en hardware Tenstorrent Blackhole QuietBox 2 (dos tarjetas p300c, cuatro chips en total). No se trata de un modelo nuevo ni de un fine-tune con datos propios: el autor ha convertido directamente los tensores del modelo base, en una revision fijada, a formatos nativos del acelerador (block floating point BFP4/BFP8) sin conjunto de calibracion ni quantisation-aware training.

El modelo es multimodal (image-text-to-text) y esta pensado para servir texto, imagen, tool calling, decodificacion restringida por JSON Schema y decodificacion especulativa MTP-3/4 con hasta 256K tokens de contexto. La relevancia de esta publicacion es de infraestructura: demuestra una ruta de despliegue del modelo base fuera de GPU, sobre silicio Tenstorrent, con pesos listos para el runtime `tt-model`.

El repositorio pesa 104,7 GB y se compone de un fichero `.ttq` de 70,2 GiB con los pesos principales, una tabla de embeddings por capa (PLE) de 26,8 GiB en RAM de host y una torre de vision de 459 MiB en BFP8. La licencia es la Qwen Community License 1.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.8-Flash-Next; incluye expertos enrutados (MoE), atencion QSA, capas GDN y cabezas MTP para decodificacion especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K tokens (segun la model card) |
| Tipos de cuantizacion | BFP4 en expertos enrutados y tabla PLE; BFP8 en densas, compartidas, QSA, GDN, LM-head y MTP; BF16 en router y embeddings; RTN mixto sin calibracion |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (campo `license: other`, `license_name: qwen-community-1.0`) |
| Formato de pesos | `.ttq` (Tenstorrent), `ple-table.bin` (mmap en RAM de host), `tokenizer.json` (BPE HuggingFace), `config.json` |

## Arquitectura y entrenamiento

La model card describe un transformer con mezcla de expertos (MoE) en el que los expertos enrutados se almacenan en BFP4 y el resto de componentes densos en BFP8, mientras que el router y los embeddings se mantienen en BF16. Aparecen ademas componentes especificos: atencion QSA, capas GDN y cabezas MTP-3/4 para decodificacion especulativa. La tabla de embeddings por capa (PLE) se sirve desde RAM de host mediante `mmap` y se cuantiza a BFP4, lo que reduce la huella en el acelerador a costa de ancho de banda de host.

El proceso de conversion es puramente post-entrenamiento: cuantizacion round-to-nearest (RTN) con bloques de punto flotante, sin dataset de calibracion y sin QAT, partiendo del repositorio `Qwen/Qwen3.8-Flash-Next` en la revision `de4b8e4d43b917e7706784d8bb445c9af86a3540`. No se documentan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, etapas de RLHF o DPO), por lo que esos detalles deben consultarse en la model card de Qwen.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Comprension de imagenes (pipeline image-text-to-text) mediante torre de vision BFP8 con merger espacial.
- Tool calling y function calling.
- Decodificacion restringida por JSON Schema para salidas estructuradas.
- Decodificacion especulativa MTP-3/4 para reducir latencia por token.
- Contexto largo de hasta 256K tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no confirmado en la informacion disponible.

## Casos de uso

- Asistente documental con imagenes: el modelo puede procesar capturas, diagramas o escaneos junto a texto y responder preguntas sobre ellos, aprovechando la torre de vision y el contexto de 256K para documentos extensos.
- Extraccion estructurada de datos: la decodificacion restringida por JSON Schema permite generar salidas validas contra un esquema fijo en pipelines de ingestion, sin post-procesado correctivo.
- Agentes con herramientas: el soporte de tool calling y la decodificacion especulativa lo hacen adecuado para bucles de agente con varias llamadas por turno donde la latencia importa.
- Analisis de codigo y texto tecnico de gran volumen: el contexto largo permite cargar repositorios o especificaciones completas en una sola ventana.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo y capacidad de invocar APIs internas mediante function calling.
- Despliegue en entornos sin GPU: al estar empaquetado para Tenstorrent Blackhole QuietBox 2, es una opcion para inferencia en hardware no-NVIDIA, por ejemplo en laboratorios con infraestructura Tenstorrent.
- Prototipado de evaluacion multimodal: util para comparar el comportamiento del modelo base sobre silicio alternativo antes de comprometer un despliegue en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole QuietBox 2 con 4 chips (2x p300c). No es un modelo pensado para GPU convencional.
- Huella en acelerador: 70,2 GiB de pesos `.ttq` en BFP4/BFP8, mas 459 MiB de torre de vision.
- RAM de host: 26,8 GiB adicionales para la tabla PLE servida por `mmap`, ademas del margen para el runtime.
- GPU consumer: no aplicable; no se distribuyen pesos en GGUF ni safetensors para CUDA.
- Despliegue: runtime `tt-model` del repositorio `apbernalTT/qwen3.8-flash-next-qb2-regen`, invocado con `tt-model serve`.
- vLLM, llama.cpp, Ollama o TGI: no soportados con este formato de pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-QB2-ttq | no disponible | 256K | `.ttq` para Tenstorrent Blackhole | Qwen Community 1.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | 256K | safetensors, GPU | Qwen Community 1.0 | Hugging Face |
| Otras distribuciones cuantizadas del mismo base | no disponible | 256K | GGUF / AWQ / GPTQ (segun autor) | Qwen Community 1.0 | segun publicacion |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion es RTN sin calibracion ni QAT: la degradacion de calidad respecto al modelo base no esta cuantificada en la model card.
- El formato `.ttq` solo es utilizable con el runtime `tt-model` y hardware Tenstorrent; no hay pesos portables a GPU en este repositorio.
- La tabla PLE depende de `mmap` sobre RAM de host: el rendimiento puede quedar limitado por el ancho de banda de host en lugar del acelerador.
- La licencia Qwen Community License 1.0 impone condiciones especificas para uso comercial; deben revisarse antes de desplegar en produccion.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en esta publicacion.
- Idiomas soportados no declarados; no se puede asumir cobertura multilingue sin verificar contra el modelo base.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni reportes independientes de funcionamiento.
- El autor es un particular (apbernalTT), no el equipo de Qwen ni Tenstorrent; la trazabilidad depende de los hashes SHA-256 publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/apbernalTT/Qwen3.8-Flash-Next-QB2-ttq
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Runtime de servicio: https://huggingface.co/apbernalTT/qwen3.8-flash-next-qb2-regen
- Gestor de modelos Tenstorrent: https://github.com/tenstorrent/tt-model-manager
