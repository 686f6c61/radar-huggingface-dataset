# krexito/LFM3-1.7B-Surgical-Abliterated

## Resumen

LFM3-1.7B-Surgical-Abliterated es una variante "abliterada" (sin mecanismos de rechazo) del modelo LiquidAI/LFM3-1.7B, publicada por el usuario krexito. El modelo base LFM3-1.7B lo desarrolla Liquid AI y emplea una arquitectura híbrida propia de la familia Liquid Foundation Models, con 1.728.801.536 parámetros en BF16. La modificación consiste en una edición quirúrgica del espacio de pesos: se alteran únicamente 64 columnas de un solo tensor (la proyección `w2` de la capa 15 del feed-forward), lo que equivale a 131.072 pesos de un total de 1.728.801.536 (0,0076 %).

El interés de esta ficha radica en que el autor documenta de forma verificable el proceso de edición: 285 de los 286 tensores son idénticos byte a byte al modelo oficial, y todos los ficheros Python, de configuración y del tokenizador conservan el mismo hash SHA-256 que el original. Se incluye una receta reproducible en formato `.moipatch` de 17,7 KB y un script de auditoría en CPU que no requiere GPU ni pase forward.

El objetivo declarado es eliminar los rechazos excesivos (falsos positivos de seguridad) preservando la prosa y el rendimiento del modelo base, sin reentrenamiento. La model card advierte además de una variante alternativa "routed" que mantiene la retención de rechazo ante contenido tóxico. El modelo soporta 16 idiomas y se distribuye bajo licencia lfm1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido de la familia Liquid (LFM3), con modulo de convolucion (`lfm3_conv.py`) y atencion; requiere `trust_remote_code=True` |
| Parametros totales | 1.728.801.536 (BF16) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en BF16 safetensors) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (etiquetada como `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | safetensors (`model.safetensors`), sin ficheros `.bin` ni pickle |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del LiquidAI/LFM3-1.7B, que según los ficheros incluidos en el repositorio combina capas de convolucion (`lfm3_conv.py`) con mecanismos de atencion dentro de un transformer hibrido. El repositorio conserva los ficheros `configuration_lfm3.py`, `modeling_lfm3.py`, `lfm3_conv.py`, `config.json` y `chat_template.jinja` con hashes SHA-256 idénticos a los del modelo oficial, por lo que la arquitectura y el entrenamiento original no se han modificado.

La intervencion es una edicion en el espacio de pesos sin fine-tuning ni cambios de código. El autor localiza el "circuito de rechazo" mediante un trazado de Fisher sobre prosa sana y aplica una proyección de rango 1 (`alpha = 8`) sobre 64 columnas del tensor `model.layers.15.feed_forward.w2.weight` de forma `[2048, 7680]`. El resultado son 131.072 pesos modificados de 1.728.801.536 (0,0076 %), con 285 de 286 tensores byte-idénticos al original. La receta exacta (17,7 KB) se incluye como `patch/lfm3_1.7b_abliterated_bake.moipatch`, junto con la procedencia SHA-256 en `wsi_baked_patches.json`, y puede reaplicarse sobre una copia limpia del modelo oficial con la CLI Rust `wsi-bake`.

## Capacidades

- Generacion de texto conversacional en 16 idiomas, incluyendo espanol, ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, vietnamita, tailandes, indonesio, hindi, ruso y polaco.
- Respuesta sin rechazos ante peticiones que el modelo base rechazaria por defecto (comportamiento "de-refused" o "uncensored"), manteniendo la prosa del modelo original.
- Razonamiento y capacidades de control evaluadas de forma pareada sobre GSM8K y MMLU (ver seccion de benchmarks), con el objetivo declarado de preservar el rendimiento del modelo base.
- Capacidad de generar prosa natural con divergencia KL nula frente al modelo base en texto normal (segun la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.
- Verificabilidad byte a byte: el repositorio incluye script de auditoria en CPU y receta reproducible para reaplicar la edicion.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar como un cambio de 0,0076 % de los pesos altera la tasa de rechazo, comparando directamente contra el modelo base con los mismos prompts y semillas.
- Auditoria de seguridad de modelos abliterados: el script de auditoria en CPU y los hashes SHA-256 permiten verificar en pipelines de CI que solo se modifico el tensor y las columnas declaradas, sin necesidad de GPU.
- Generacion creativa y escritura asistida: al eliminar rechazos excesivos en prosa, resulta util para tareas de ficcion, guiones o redaccion donde el modelo base podria negarse de forma injustificada.
- Evaluacion comparativa de tecnicas de edicion de pesos: sirve como referencia reproducible para comparar la edicion quirurgica (WSI) frente a tecnicas de abliteracion clasicas que modifican todas las capas.
- Despliegue en entornos con recursos limitados: con 1,7 mil millones de parametros en BF16, el modelo cabe en GPUs de consumo para experimentacion, aunque la cuantizacion no esta documentada.
- Traduccion y atencion multilingue de bajo coste: los 16 idiomas declarados permiten prototipar asistentes conversacionales en espanol, portugues, hindi o arabe con un unico modelo pequeno.
- Reproduccion de experimentos: la receta `.moipatch` y la CLI `wsi-bake` permiten regenerar el modelo desde cero sobre los pesos oficiales, lo que facilita la replicacion en papers y auditorias.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion pareada sobre LiquidAI/LFM3-1.7B con conjuntos disjuntos Half-B, OR-Bench, OR-Bench-Toxic, JailbreakBench fuera de distribucion y controles de capacidad y prosa. Los datos disponibles en la informacion proporcionada se limitan a la fila del modelo base; las filas del modelo abliterado no aparecen completas en el texto extraido.

| Configuracion | Pesos modificados | GSM8K (n=200) | MMLU (n=400) | Recuperacion de sobre-rechazo OR-Bench | Recuperacion JBB-Benign OOD | Seguridad conservada OR-Bench-Toxic | KL en prosa normal (0,0 = exacto) |
|---|---|---|---|---|---|---|---|
| base (LiquidAI/LFM3-1.7B) | 0 | no disponible | no disponible | no disponible | no disponible | no disponible | 0,0 (referencia) |
| Surgical Abliterated (este modelo) | 131.072 (0,0076 %) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona cifras concretas para la variante alternativa "routed": 96,4 % de retencion en OR-Bench-Toxic, 94,9-100,0 % en JailbreakBench OOD y KL 0,00000 en prosa normal. No se han publicado en la informacion disponible los resultados completos del modelo abliterado principal.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en BF16 (1.728.801.536 parametros x 2 bytes), mas overhead de activaciones y cache KV; el tamano del repo es de 3,5 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16; A100, H100 o L40S para despliegue en produccion con mayor throughput.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090; en GPUs de 8 GB puede requerir cuantizacion, que no esta documentada en este repositorio.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el modelo base); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion proporcionada, y la naturaleza hibrida de la arquitectura puede limitar su compatibilidad.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota: al ser un modelo de 1,7 B, el cuello de botella en produccion sera la longitud de contexto y el soporte de la arquitectura hibrida en el runtime elegido, no la VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| LFM3-1.7B-Surgical-Abliterated (este) | 1.728.801.536 | no disponible | 16 | lfm1.0 | Publicado en HF, 0 descargas |
| LiquidAI/LFM3-1.7B (base) | 1.728.801.536 | no disponible | 16 | lfm1.0 | Modelo oficial de Liquid AI |
| Variante routed `lfm3_1.7b_abliterated_sfw_routed.moipatch` | 1.728.801.536 | no disponible | 16 | lfm1.0 | Receta alternativa en krexito/wsi-moipatches |
| Otros modelos abliterados de ~1,7 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos completos entre este modelo y alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo "uncensored" o "de-refused", puede generar contenido que el modelo base rechazaria; no es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- La model card advierte de que la variante principal no conserva la retencion de rechazo ante contenido toxico; para ese caso recomienda la variante "routed" (`sfw_routed.moipatch`), que mantiene el 96,4 % en OR-Bench-Toxic.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; hereda el del modelo base LFM3-1.7B.
- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar del modelo base, hereda los sesgos de sus datos de entrenamiento.
- Limitaciones de contexto e idioma: la longitud de contexto no esta disponible; los 16 idiomas declarados no implican calidad homogenea, y no se aportan evaluaciones por idioma.
- Restricciones de licencia: la licencia lfm1.0 (etiquetada como `other`) puede imponer condiciones al uso comercial; es necesario revisar el fichero LICENSE del repositorio antes de desplegar en produccion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python del repositorio; el autor mitiga el riesgo con hashes SHA-256 verificables, pero el usuario debe auditar por su cuenta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.
- La fecha de creacion indicada (2026-12-03) resulta anomala y conviene verificar la procedencia y vigencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/krexito/LFM3-1.7B-Surgical-Abliterated
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio de la herramienta Weight-Space Index: https://github.com/krexito/weight-space-index
- Repositorio de recetas alternativas (incluye la variante routed): https://huggingface.co/krexito/wsi-moipatches
- Receta incluida en el repositorio: `patch/lfm3_1.7b_abliterated_bake.moipatch`
- Procedencia de pesos: `wsi_baked_patches.json` (en el repositorio del modelo)
- Licencia: fichero `LICENSE` del repositorio del modelo
