# Hob-forge/Mistral-5-Nano-95B-A7B-Preview-GGUF

## Resumen
Mistral-5-Nano-95B-A7B-Preview es un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) desarrollado por Mistral AI y publicado en diciembre de 2026 como vista previa de acceso abierto. Cuenta con 95.192.439.439 parámetros totales, de los que 6.7B permanecen activos por token, y ofrece una ventana de contexto nativa de 1.048.576 tokens (1M). Su arquitectura combina atención dispersa DSA (DSA sparse attention) con capas de estado recurrente Gated Delta-Product, lo que permite procesar textos muy largos con un coste computacional reducido.

Esta ficha corresponde a la conversión GGUF distribuida por Hob-forge, que preserva los pesos MXFP4 originales de los expertos enrutados, junto con las matrices compartidas en Q8_0 y las normas y parámetros recurrentes en F32. La conversión incluye además el proyector de visión Pixtral (`mmproj`) y una cabeza de predicción multi-token (MTP) para decodificación especulativa, lo que permite ejecutar visión, contexto largo y generación acelerada en `llama.cpp` sin parches personalizados.

Su relevancia actual radica en que demuestra la viabilidad de ejecutar un MoE multimodal de 95B con 1M de contexto en hardware de consumo: con 12 GB de VRAM y 64 GB de RAM del sistema se puede servir a 256K o 512K de contexto manteniendo en CPU los expertos enrutados y el codificador de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido: capas Gated Delta-Product (recurrentes) + DSA sparse attention, multimodal con proyector Pixtral |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 6.7B |
| Longitud de contexto | 1.048.576 (1M nativo) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), Q8_0 (matrices compartidas), F32 (normas y parámetros recurrentes); proyector de visión F16; MTP con MXFP4/Q8_0/F32; KV cache FP8 (f8_e4m3) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (safetensors en el modelo original) |

Detalles de los ficheros de la conversión:

| Fichero | Tamano | Contenido |
|---|---:|---|
| `Mistral-5-Nano-95B-A7B-Preview-MXFP4_MOE-00001-of-00002.gguf` | 31.85 GiB (34.20 GB) | Modelo principal, shard 1/2 |
| `Mistral-5-Nano-95B-A7B-Preview-MXFP4_MOE-00002-of-00002.gguf` | 17.79 GiB (19.10 GB) | Modelo principal, shard 2/2 |
| `mmproj-Mistral-5-Nano-95B-A7B-Preview-F16.gguf` | 3.11 GiB (3.34 GB) | Proyector de visión Pixtral (277 tensores: 214 F16, 63 F32) |
| `mtp-Mistral-5-Nano-95B-A7B-Preview-MXFP4_MOE.gguf` | 3.27 GiB (3.51 GB) | Cabeza de borrador especulativa MTP (29 tensores) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura MoE híbrida que alterna capas recurrentes Gated Delta-Product con capas de atención dispersa DSA (DSA sparse attention). Esta combinación está diseñada para el contexto largo: la atención dispersa reduce el coste cuadrático de la atención y la ventana nativa alcanza 1.048.576 tokens. Solo 6.7B de los 95.2B de parámetros están activos por token, lo que abarata la inferencia frente a un modelo denso de tamaño equivalente.

Los pesos de los expertos enrutados se almacenan en formato MXFP4 original de Mistral, mientras que las matrices compartidas usan Q8_0 y las normas y parámetros recurrentes se mantienen en F32 para preservar precisión. La conversión a GGUF se realizó con el soporte anidado en `ggml-org/llama.cpp` (PR #35028, commit `c6a808e`), incluyendo los tensores `indexer_*` y la clave `nemochonk.context_length = 1048576` necesarios para la atención dispersa. El proyector de visión Pixtral y la cabeza MTP se exportaron con el commit `3c13a6e` de `master`. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto y respuesta conversacional multi-turno con contexto muy largo (hasta 1M de tokens nativos).
- Comprensión de imagen y texto (`image-text-to-text`) mediante el proyector de visión Pixtral.
- Decodificación especulativa mediante cabeza MTP (`--spec-type draft-mtp`), con hasta 3 tokens de borrador configurables (`--spec-draft-n-max 3`).
- Atención dispersa DSA para mantener el rendimiento en ventanas de 256K, 512K y superiores.
- Compatibilidad con el servidor OpenAI-compatible de `llama.cpp` (`llama-server`, `--jinja`, `--metrics`).
- Soporte de caché KV en FP8 (`f8_e4m3`) para reducir el consumo de memoria del contexto.
- Capacidades de tool calling y agentes: no disponibles en la información proporcionada.
- Idiomas soportados y capacidad multilingüe: no disponibles.

## Casos de uso
- Análisis de documentos extensos: con 1M de tokens nativos y atención dispersa, se pueden cargar contratos, expedientes o bases de conocimiento completas en una sola petición sin troceado ni RAG, lo que simplifica el pipeline y evita pérdida de contexto entre fragmentos.
- Revisión de código en repositorios grandes: procesar varios ficheros relevantes de un repositorio en una única ventana de contexto para detectar errores de integración, dependencias cruzadas o cambios incompatibles entre módulos.
- Procesamiento de imágenes técnicas en soporte: el proyector Pixtral permite analizar capturas de pantalla, diagramas o fotografías de documentos junto con el texto asociado, útil en tickets de incidencia o consultas de usuario con evidencia visual.
- Atención al cliente con histórico largo: mantener sesiones de decenas de miles de tokens con el historial completo del cliente y del producto, usando kv-cache en FP8 y offload a host para acotar la VRAM.
- Despliegue en estaciones de trabajo de gama media: con 12 GB de VRAM y 64 GB de RAM se puede servir el modelo a 256K–512K de contexto, lo que permite entornos de desarrollo o demostración sin GPU de centro de datos.
- Generación acelerada en servidores con 64+ GB de GPU: el offload completo del modelo y la decodificación especulativa MTP reducen la latencia por token en cargas de producción de alto rendimiento.
- Auditoría y recuperación de información en corpus regulatorios: preguntas de precisión sobre cientos de miles de tokens con verificación de recuperación de agujas en contexto (la conversión reporta 310.6K de recuperación en contexto vivo de 512K).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos operativos reportados por el conversor son de tipo cualitativo: la conversión GGUF ha sido verificada en `llama.cpp` de `ggml-org` hasta 512K de contexto, con una prueba de recuperación de 3 agujas en contexto vivo de 310.6K tokens.

## Requisitos de hardware
- VRAM para el fichero principal: el GGUF ocupa 49.64 GiB (53.30 GB) en disco; con offload completo de expertos en CPU, la configuración verificada usa entre 10.1 y 11.0 GiB de VRAM en una GPU de 12 GB y entre 52 y 54 GiB de RAM del sistema.
- Con `--kv-offload-dir` para 512K de contexto, el consumo sube ligeramente hasta 10.9–11.2 GiB de VRAM en una RTX 5070 de 12 GB, manteniendo el KV en memoria del sistema.
- Cabida en GPU de consumo: sí, con 12 GB de VRAM siempre que los expertos enrutados (`--cpu-moe`), los expertos del borrador MTP (`--spec-draft-cpu-moe`) y el codificador de visión (`--no-mmproj-offload`) se mantengan en RAM. Se recomienda un mínimo de 64 GB de RAM del sistema para 256K y más para 512K.
- Offload completo: requiere 64+ GB de VRAM en GPU dedicada o 96+ GB de memoria unificada en Apple Silicon.
- Opciones de despliegue: `llama-server` de `ggml-org/llama.cpp` en `master` (verificado en el commit `3c13a6e`) con soporte CUDA, Metal, ROCm y Vulkan. Las banderas recomendadas son `-ngl 99`, `-fa on`, `-ctk f8_e4m3`, `-ctv f8_e4m3`, `--cpu-moe`, `--mmproj`, `-md` y `--spec-type draft-mtp`.
- Latencia y throughput: no disponibles; no hay cifras de tokens por segundo publicadas.

## Comparativa con modelos similares
No se dispone de datos de comparación con modelos de la misma categoría en la información proporcionada: no hay resultados de benchmarks ni cifras de otros modelos. Como referencia estructural, la propia model card sitúa el modelo como un MoE de 95.2B totales y 6.7B activos con 1M de contexto, pero no ofrece métricas comparativas frente a alternativas concretas.

| Modelo | Parametros totales | Activos | Contexto | Licencia | Datos comparativos |
|---|---:|---:|---:|---|---|
| Mistral-5-Nano-95B-A7B-Preview (GGUF) | 95.2B | 6.7B | 1M | mistral-5-ecosystem-open-weight-license | esta ficha |
| Alternativas de 95B–100B MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia: `mistral-5-ecosystem-open-weight-license`, considerada "other" por el Hub. Antes de uso comercial hay que revisar `LICENSE.md` en el repositorio; no se detallan aquí sus restricciones.
- Modelo en estado Preview y GGUF de terceros: la conversión la mantiene Hob-forge, no Mistral AI, por lo que la calidad del empaquetado y la licencia dependen de ese repositorio.
- Idiomas: la información no especifica el conjunto de idiomas admitidos; no se puede garantizar un comportamiento correcto en castellano u otros idiomas sin pruebas propias.
- Riesgo de alucinación: no hay datos ni evaluaciones publicadas sobre el comportamiento en tareas factuales o con contexto largo real.
- Contexto: los 1M de tokens son nativos, pero las pruebas verificadas en GGUF llegan a 512K con `--kv-offload-dir` y la recuperación efectiva reportada es de 310.6K; a partir de ahí el rendimiento puede degradarse.
- Ejecución mixta: usar `--cpu-moe` y `--no-mmproj-offload` implica tráfico entre GPU y memoria del sistema; la latencia puede ser notable comparada con un offload totalmente en GPU.
- Dependencia de `llama.cpp`: requiere una versión de `master` que incluya el soporte de DSA, el PR #35028 y el manejo de `indexer_*` y `nemochonk.context_length`; versiones antiguas no cargarán el modelo correctamente.
- No hay información sobre sesgos, seguridad, filtros de contenido ni comportamiento bajo tool calling.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Hob-forge/Mistral-5-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
- PR de soporte NemoChonk: https://github.com/ggml-org/llama.cpp/pull/35028
- Licencia (fichero del repo): https://huggingface.co/Hob-forge/Mistral-5-Nano-95B-A7B-Preview-GGUF/blob/main/LICENSE.md
