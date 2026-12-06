# anionex/Qwen4-35B-A3B-Hybrid-Q4-MLX

## Resumen

Qwen4-35B-A3B Hybrid Q4 MLX es un checkpoint preensamblado del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado originalmente por Alibaba Qwen y redistribuido aquí por el usuario anionex. El modelo combina pesos procedentes de dos repositorios (Unsloth y mlx-community) en un único paquete optimizado para Apple Silicon mediante el framework MLX, con cuantización de precisión mixta y un total de 56.823.261.843 parámetros almacenados en 11 shards de safetensors.

La relevancia de esta ficha radica en que el checkpoint se publica como artefacto de referencia para un benchmark de contexto de 1 millón de tokens ejecutado en hardware Mac (concretamente un M5 Pro de 48 GB), donde procesó 1.048.320 tokens de entrada y generó 256 tokens a 72,9 tok/s. No es un modelo nuevo entrenado desde cero, sino un ensamblaje reproducible que integra el modelo de lenguaje, una torre de visión, una tabla denominada Engram y una cabeza MTP (multi-token prediction) nativa, todo con cuantización heterogénea por tipo de tensor.

El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada. La licencia es Apache 2.0 y los pesos se distribuyen exclusivamente en formato MLX safetensors, sin versiones GGUF ni otros formatos publicados en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision, modulo Engram y cabeza MTP nativa |
| Parametros totales | 56.823.261.843 (34,17 GiB en pesos) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | 1.048.576 tokens (ventana completada en el benchmark de 1M) |
| Tipos de cuantizacion | Mixta: 4-bit afín (gate/up de expertos enrutados, tabla Engram con group size 32), 5-bit (down de expertos), 8-bit (proyecciones de atencion y LM head) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 11 shards, 3.260 tensores |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con enrutamiento por token, tal como indica el tag `qwen4_moe` y la nomenclatura A3B del nombre. Sobre el tronco del modelo de lenguaje se añaden tres componentes: una torre de visión que habilita el pipeline image-text-to-text, un módulo llamado Engram (implementado como tabla de embeddings con cuantización 4-bit y group size 32) y una cabeza de predicción multi-token (MTP) nativa. La cuantización es heterogénea: las proyecciones gate y up de los expertos enrutados usan 4-bit afín, las proyecciones down usan 5-bit, y las proyecciones de atención junto con el LM head mantienen 8-bit, una estrategia de precisión mixta que preserva calidad en las capas más sensibles.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en la información proporcionada. Lo que sí documenta la model card es la procedencia de los pesos: el modelo de lenguaje proviene de Unsloth en el commit 5bd475d, mientras que Engram, visión y MTP provienen de mlx-community en el commit 1818a05; ambos derivan del Qwen/Qwen4-35B-A3B original. El proceso de ensamblaje preserva los tensores seleccionados, reempaqueta y alinea los shards, y combina los índices y ajustes de cuantización. La innovación técnica destacable es la integración de decodificación especulativa mediante un draft separado (RadixArk DFlash2), caché KV en NVFP4 seleccionada en tiempo de ejecución, expertos residentes en memoria y una caché de 2 GiB para las filas de Engram.

## Capacidades

- Generación de texto y conversación multi-turno con ventanas de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), gracias a la torre de visión integrada.
- Predicción multi-token (MTP) nativa, que acelera la decodificación al proponer varios tokens por paso.
- Decodificación especulativa compatible con un draft externo (RadixArk DFlash2), pensada para maximizar throughput en Apple Silicon.
- Razonamiento de largo contexto: el benchmark de 1M tokens demuestra que el modelo puede ingerir ventanas completas de un millón de tokens sin truncamiento.
- Soporte de cuantización mixta por tensor, lo que permite equilibrar huella de memoria y calidad.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modos de razonamiento extendido (etiquetas think).

## Casos de uso

- Análisis de documentación extensa en local: con una ventana de 1.048.576 tokens, el modelo puede ingerir manuales técnicos, expedientes o bases de código completas en una sola pasada sobre un Mac con 48 GB de memoria unificada, sin fragmentar el contexto.
- Asistentes de desarrollo en Apple Silicon: al ejecutarse vía MLX con decodificación especulativa y MTP, encaja en flujos de autocompletado y revisión de código dentro de entornos macOS, aprovechando la caché KV en NVFP4 para reducir memoria.
- Procesamiento de imágenes con texto asociado: el pipeline image-text-to-text permite tareas de descripción, extracción de información de capturas o documentos escaneados combinados con instrucciones textuales largas.
- Investigación sobre contexto largo: el checkpoint sirve como referencia reproducible para experimentos de evaluación de modelos en ventanas de un millón de tokens, con sumas de verificación SHA256 publicadas para validar la integridad de los shards.
- Despliegue de inferencia privada en estación de trabajo: al ser un paquete MLX autocontenido con licencia Apache 2.0, puede ejecutarse íntegramente en local sin enviar datos a servicios externos, útil en entornos con requisitos de confidencialidad.
- Reproducción de benchmarks y comparativas: el repositorio qwen4-mac-recipes documenta el procedimiento de compilación y lanzamiento (Splash), lo que permite replicar las cifras de 72,9 tok/s en hardware equivalente y comparar configuraciones de cuantización.
- Base para variantes editadas: la model card describe un conversor opcional que genera una copia OpenUncensored editando 78 proyecciones y recuantizando al mismo ancho de bits, útil para estudiar el efecto de intervenciones sobre los pesos sin alterar el original.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Tokens de entrada procesados | 1.048.320 | Una sola petición de texto, ventana de 1.048.576 tokens |
| Tokens generados | 256 | Misma petición |
| Throughput de generación | 72,9 tok/s | Mac M5 Pro de 48 GB, draft DFlash2, caché KV NVFP4, expertos residentes, caché Engram de 2 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las únicas cifras documentadas corresponden al benchmark de contexto largo descrito arriba.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 36,7 GB y los pesos suman 34,17 GiB, por lo que se necesita un equipo con al menos 48 GB de memoria unificada para cargar el modelo con caché Engram de 2 GiB y margen para la caché KV.
- Hardware de referencia medido: Apple M5 Pro con 48 GB de memoria unificada, con expertos residentes y caché KV en NVFP4.
- GPU NVIDIA: no se documenta soporte en la información disponible; el paquete es específico de MLX y Apple Silicon.
- GPU de consumo: no aplica en el ecosistema Apple; en NVIDIA no hay datos de compatibilidad publicados para este checkpoint.
- Opciones de despliegue: framework MLX, con el stack Splash descrito en el repositorio qwen4-mac-recipes. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 72,9 tok/s de generación en el hardware de referencia con decodificación especulativa activada; no se publican cifras de latencia de prefill ni de throughput en otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Hybrid Q4 MLX (este) | 56,8B (34,17 GiB) | 1.048.576 | Apache 2.0 | safetensors MLX | Hugging Face, 0 descargas |
| unsloth/Qwen4-35B-A3B-MLX-4bit | no disponible | no disponible | no disponible | MLX 4-bit | Hugging Face (fuente del LM) |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | no disponible | no disponible | no disponible | MLX 4-bit con MTP | Hugging Face (fuente de Engram, visión y MTP) |
| Qwen/Qwen4-35B-A3B (original) | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base upstream) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la comparativa se limita a procedencia, formato y licencia.

## Limitaciones y advertencias

- Modelo derivado: no es un entrenamiento original, sino un ensamblaje de pesos de dos repositorios; los sesgos y limitaciones del Qwen4-35B-A3B upstream se heredan sin modificaciones.
- Sesgos conocidos: no documentados en la información disponible; deben evaluarse empíricamente antes de uso en producción.
- Riesgo de alucinación: no cuantificado; al operar con ventanas de un millón de tokens, la probabilidad de mezclar información entre secciones distantes del contexto es un riesgo a validar.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe sin pruebas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los repositorios fuente (Unsloth y mlx-community) y del modelo upstream Qwen.
- Dependencia de hardware: exclusivo de Apple Silicon con MLX; no hay versiones GGUF ni soporte documentado para CUDA.
- Configuración frágil: las cifras de 72,9 tok/s dependen de un draft externo (RadixArk DFlash2), caché KV NVFP4, expertos residentes y caché Engram de 2 GiB; sin esa configuración el rendimiento será inferior.
- Cero descargas y un solo like en el momento de la ficha: ecosistema de validación muy reducido, sin reportes independientes de calidad.
- La variante OpenUncensored es una edición separada que modifica 78 proyecciones; no debe confundirse con el checkpoint estándar y no está incluida en este repositorio.
- Verificar la integridad de los shards con `shasum -a 256 -c SHA256SUMS` antes de desplegar, ya que el paquete combina ficheros de dos fuentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anionex/Qwen4-35B-A3B-Hybrid-Q4-MLX
- Modelo base upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente del modelo de lenguaje (Unsloth, commit 5bd475d): https://huggingface.co/unsloth/Qwen4-35B-A3B-MLX-4bit/tree/5bd475d476564d08547250ef48373f5faf387e62
- Fuente de Engram, visión y MTP (mlx-community, commit 1818a05): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp/tree/1818a053e7a73515b84be7661dd628c4db7e375f
- Draft de decodificación especulativa (RadixArk DFlash2): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7
- Repositorio de recetas y benchmark Mac: https://github.com/Anionex/qwen4-mac-recipes
- Benchmark de contexto de 1M tokens: https://github.com/Anionex/qwen4-mac-recipes/blob/main/evaluations/1m-context.md
