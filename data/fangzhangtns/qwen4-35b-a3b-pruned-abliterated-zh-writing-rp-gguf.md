# FangZhangTNS/Qwen4-35B-A3B-Pruned-Abliterated-ZH-Writing-RP-GGUF

## Resumen

Qwen4-35B-A3B-Pruned-Abliterated-ZH-Writing-RP-GGUF es una cuantizacion GGUF de un modelo MoE de la familia Qwen4 (35B totales, 3B activos) derivada de `huihui-ai/Huihui-Qwen4-35B-A3B-abliterated`, publicada por el usuario FangZhangTNS. El autor ha aplicado un proceso de poda de expertos ("expert pruning") que reduce los 256 expertos enrutados por capa a 160 (un 37,5 % menos), manteniendo activacion top-8, con el objetivo de que el modelo quepa en equipos domesticos con 8 GB de VRAM y 16-32 GB de RAM sin recurrir a intercambio a disco de expertos.

El modelo esta especializado en escritura creativa en chino y roleplay (orientado a SillyTavern), con capacidades de codigo y multilingues deliberadamente sacrificadas durante la poda. Se distribuye en dos variantes de cuantizacion (`Q4_K_M` y `Q3_K_M`) mas un segundo shard compartido para la tabla PLE (embeddings de vocabulario), con licencia Apache 2.0 y diseno para inferencia local mediante llama.cpp, Strata, LM Studio y koboldcpp.

Su relevancia actual radica en la combinacion de tres tecnicas poco frecuentes en un mismo artefacto: poda de expertos orientada a dominio, "abliteration" (eliminacion de rechazos del modelo) y cuantizacion por shards con lectura directa de la tabla PLE desde NVMe, lo que permite contextos de hasta 512K tokens en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida: 40 capas con atencion lineal GDN (Gated Delta Network) + 10 capas de atencion completa QSA, con PLE (tabla de embeddings de vocabulario) separada |
| Parametros totales | 35B (denominacion del modelo base, Qwen4-35B-A3B); tras poda de expertos el conteo exacto no esta disponible |
| Parametros activos | 3B (top-8 expertos activos por token; no disponible el conteo exacto tras la poda) |
| Longitud de contexto | Hasta 262K tokens en configuraciones de 16-24 GB RAM + 8 GB VRAM; hasta 512K con 32 GB RAM + 8 GB VRAM; 262K-512K con 16 GB VRAM |
| Tipos de cuantizacion | GGUF `Q4_K_M` (nucleo 14,08 GiB) y `Q3_K_M` (nucleo 11,64 GiB); shard PLE en `IQ4_NL` (10,73 GiB); KV cache con esquema `k8v4` |
| Idiomas soportados | Chino (`zh`) principalmente; capacidades multilingues reducidas por la poda |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dividido en shards; shard 2 de PLE compartido entre variantes) |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen4-35B-A3B`, un MoE con 40 capas que combina atencion lineal GDN (Gated Delta Network) en la mayoria de capas con 10 capas de atencion completa QSA, mas una tabla PLE (vocabulary embedding) separada de los pesos del transformer. Sobre esa base, `huihui-ai` aplico "abliteration" para eliminar comportamientos de rechazo, y FangZhangTNS realizo una poda de expertos orientada a dominio: de 256 expertos enrutados por capa se conservan 160, con activacion top-8 sin cambios. La poda elimina preferentemente expertos asociados a programacion y a idiomas distintos del chino.

Las capas no expertas (atencion, hiperconexiones, router, expertos compartidos y tabla PLE) se preservan en alta precision y se cuantizan por separado. La tabla PLE se emite como shard independiente en `IQ4_NL` y puede leerse directamente desde NVMe mediante la opcion `--ple-io direct` de Strata, sin ocupar RAM del sistema. El GGUF incluye una plantilla de chat en chino adaptada y conserva el protocolo nativo `reasoning_effort` para inducir razonamiento interno en chino. Para decodificacion especulativa se usa `DFlash2` (draft en `selq4`, unos 449 MiB de VRAM), que segun el autor ahorra mas de la mitad de VRAM frente al MTP nativo. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en chino con enfasis en escritura literaria y narrativa.
- Roleplay multi-turno orientado a SillyTavern, con plantilla de chat en chino embebida.
- Razonamiento cotidiano y conocimiento del mundo en chino.
- Modo de razonamiento configurable mediante `reasoning_effort` (etiquetas think internas en chino).
- Contexto largo nativo: hasta 262K-512K tokens segun configuracion de hardware.
- Capacidades de programacion y multilingues reducidas de forma deliberada por la poda de expertos.
- Compatibilidad con llama.cpp, Strata, LM Studio y koboldcpp.
- No se documenta soporte de tool calling, function calling ni vision en la informacion disponible.

## Casos de uso

- Roleplay y ficcion interactiva en SillyTavern: el modelo esta ajustado para conversaciones multi-turno en chino con plantillas de chat especificas y contextos de hasta 262K-512K tokens, lo que permite mantener historiales extensos de personaje y escenario sin truncar.
- Escritura creativa y narrativa larga en chino: con 262K tokens de contexto puede procesar novelas completas o sagas como material de referencia para continuaciones coherentes estilisticamente.
- Asistente de escritura en equipos domesticos con 8 GB de VRAM: la variante `Q3_K_M` con 16 GB de RAM mantiene 0 expertos en disco a 262K tokens, con velocidades de 99-105 tok/s en el hardware de referencia del autor.
- Generacion de dialogos para videojuegos o novelas visuales: el modo roleplay y la eliminacion de rechazos permiten generar dialogos de personajes sin filtros de contenido, util en proyectos de ficcion adultos.
- Procesamiento de documentos largos en chino: con 512K de contexto en configuraciones de 32 GB RAM + 8 GB VRAM se pueden resumir o analizar textos extensos en una sola pasada.
- Prototipado de agentes conversacionales en chino: aunque no se documenta tool calling, el modelo puede usarse como nucleo de generacion en pipelines donde el orquestador gestiona herramientas externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta mediciones de rendimiento de inferencia en Windows 11 con Strata `q4_lite`:

| Configuracion | Cuantizacion | Contexto | Prefill 4K (tok/s) | Generacion T=0.7 (tok/s) | Generacion T=0.0 (tok/s) | VRAM neta / working set |
|---|---|---|---|---|---|---|
| Simulado 16 GB RAM + 8 GB VRAM | Q3_K_M | 262K | 3.623,3 | 103,1 | 105,5 | 6,86 GiB / 9,37 GiB |
| Simulado 24 GB RAM + 8 GB VRAM | Q4_K_M | 262K | 4.451,6 | 96,2 | 100,5 | 6,87 GiB / 11,99 GiB |
| Simulado 32 GB RAM + 8 GB VRAM | Q4_K_M | 512K | 3.211,3 | 90,0 | 95,0 | 6,90 GiB / 11,95 GiB |
| 16 GB VRAM (nativo) | Q4_K_M | 262K | 4.793,1 | 121,6 | 124,5 | 13,29 GiB / 5,31 GiB |
| 16 GB VRAM (nativo) | Q3_K_M | 262K | 3.784,7 | 125,8 | 131,7 | 12,59 GiB / 12,21 GiB |

El autor advierte que las cifras simuladas se obtuvieron en RTX 5070 Ti + DDR5 y que GPUs 8 GB de arquitecturas anteriores (RTX 3060 Ti, 3070, 4060) con DDR4 rendiran previsiblemente entre 35 y 65 tok/s.

## Requisitos de hardware

- VRAM: aproximadamente 6,9 GiB netos en GPU de 8 GB para ambas cuantizaciones con KV `k8v4`; unos 12,6-13,3 GiB en GPU de 16 GB para contexto nativo de 262K.
- RAM: 16 GB minimo con `Q3_K_M`; 24 GB recomendado con `Q4_K_M`; 32 GB para contexto de 512K; el shard PLE (10,73 GiB) puede leerse desde NVMe sin ocupar RAM.
- GPU recomendadas: RTX 4060 Ti 16 GB, RTX 5060 Ti 16 GB, RTX 5070 Ti; GPUs de 8 GB como RTX 3060 Ti, 3070 o 4060 funcionan con 0 expertos en disco segun el autor.
- Despliegue: Strata (`q4_lite` 0.1.77+), llama.cpp, LM Studio y koboldcpp; plantilla de chat embebida en el GGUF.
- Decodificacion especulativa: `DFlash2` con draft `selq4` (unos 449 MiB de VRAM) o modo `--spec 2` plano.
- Latencia y throughput: 90-131 tok/s en generacion y 3.200-4.900 tok/s en prefill 4K segun configuracion (datos del autor en RTX 5070 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pruned-Abliterated-ZH-Writing-RP-GGUF | 35B totales / 3B activos (podado a 160 expertos) | 262K-512K | Chino, escritura y roleplay, sin censura | Apache 2.0 | GGUF en HF |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B totales / 3B activos (256 expertos) | No disponible | Base sin censura, uso general | Apache 2.0 (inferida del modelo base) | HF |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | Uso general multilingue | Apache 2.0 | HF |
| Qwen3.8-Flash-Next REAP V2 ZH (mismo autor) | No disponible | No disponible | Chino, escritura y roleplay; requiere 32-64 GB RAM | No disponible | GitHub |

La ventaja principal del modelo podado frente al `Huihui-Qwen4-35B-A3B-abliterated` sin podar es el tamano del nucleo cuantizado (14,08 GiB frente a 22,0 GiB en `UD-Q4_K_M`), que permite ejecutarlo en equipos con 8 GB de VRAM sin intercambio de expertos a disco.

## Limitaciones y advertencias

- La poda de expertos reduce capacidades de programacion y de idiomas distintos del chino; para ingles conviene usar la version EN del mismo autor.
- El modelo esta "abliterated", es decir, se han eliminado los mecanismos de rechazo; puede generar contenido sensible o inapropiado sin filtros, lo que exige moderacion en produccion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que midan fidelidad factual.
- Las mediciones de rendimiento del autor se hicieron en RTX 5070 Ti + DDR5; en hardware 8 GB mas antiguo el rendimiento cae a 35-65 tok/s segun su propia estimacion.
- Forzar 1M de contexto en una GPU de 8 GB provoca intercambio de expertos a disco (unas 42.000 lecturas) y degrada el rendimiento a 46-79 tok/s.
- La licencia Apache 2.0 permite uso comercial, pero el autor mantiene cerrados el proceso de poda y los conjuntos de evaluacion.
- No se documenta soporte de tool calling ni vision, lo que limita su uso en pipelines de agentes con herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/FangZhangTNS/Qwen4-35B-A3B-Pruned-Abliterated-ZH-Writing-RP-GGUF
- Repositorio GitHub: https://github.com/FangZhangTNS/Qwen4-35B-A3B-Pruned-Abliterated-ZH-Writing-RP
- Version en ingles: https://github.com/FangZhangTNS/Qwen4-35B-A3B-Pruned-Abliterated-EN-Writing-RP
- Coleccion de modelos: https://huggingface.co/collections/FangZhangTNS/qwen4-35b-a3b-pruned-writing-and-rp-16g-24g-32g8g-6b1de9b398d9f84219c4c726
- Espejo HF-Mirror: https://hf-mirror.com/FangZhangTNS/Qwen4-35B-A3B-Pruned-Abliterated-ZH-Writing-RP-GGUF
- ModelScope (solo PLE): https://modelscope.cn/models/FangZhangTNS/Qwen4-35B-A3B-ZH-Writing-RP-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
