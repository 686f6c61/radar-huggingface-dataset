# hletrd/kanana-2-o-1.3b-Uncensored

## Resumen

kanana-2-o-1.3b-Uncensored es un ajuste fino (finetune) del modelo multimodal kanana-2-o-1.3b de Kakao Corp, publicado por el usuario hletrd en Hugging Face. Se trata de una version "abliterated" o "uncensored" en la que se ha aplicado una tecnica de ortogonalizacion de rechazo sobre el backbone de texto, manteniendo intactos los codificadores de vision y audio. El objetivo declarado es eliminar los comportamientos de rechazo del modelo original sin degradar la coherencia ni las capacidades multimodales.

El modelo base es un transformer multimodal de tipo omni (texto, imagen y audio) con 1.530.024.320 parametros totales, disenado para tareas de image-text-to-text y conversacion. Esta version concreta se distribuye en BF16 completo (3,1 GB de repositorio) y conserva la licencia Kanana Open License del modelo original. Su relevancia actual radica en que documenta de forma muy detallada el metodo de "abliteration" aplicado, con metricas de evaluacion cuantitativas y verificacion de que los encoders no han sido alterados.

La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face. Muchos datos tecnicos (contexto, composicion del dataset de entrenamiento, benchmarks estandar) no estan disponibles y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision + audio), derivado de kanana-2-o-1.3b |
| Parametros totales | 1.530.024.320 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (release principal); GGUF (text-only), NVFP4 (omnimodal, compressed-tensors), MLX 8/6/4/3-bit (text-only) en repos relacionados |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | safetensors (BF16); GGUF, NVFP4 y MLX en builds separados |

## Arquitectura y entrenamiento

El modelo es un finetune del kanana-2-o-1.3b de Kakao Corp, que combina un backbone de lenguaje con un codificador de vision (`model.visual.*`, 225 tensores) y un codificador de audio (`model.audio_tower.*`, 268 tensores). La intervencion de este release se aplica exclusivamente sobre los "residual writers" del backbone de texto: las proyecciones `self_attn.o_proj` y `mlp.down_proj` de las capas 10 a 31, un total de 44 tensores. Los embeddings de tokens atados y todos los tensores de vision y audio permanecen bit-identicos al modelo original (coseno = 1.000000).

El metodo descrito es una "ortogonalizacion de rechazo biproyectada con preservacion de norma". Se recolectaron activaciones en dos idiomas (ingles y coreano) y dos modos (directo y think) sobre conjuntos de entrenamiento estrictamente disjuntos de los de evaluacion (solapamiento cero con HarmBench-200 y Korean-30). Se aplico una biproyeccion sobre el subespacio "harmless" con proteccion de canales de sumidero de activaciones masivas (`[1266, 1277, 1278, 1279]`) y una proyeccion ortogonal exacta en FP64 que preserva la norma de columna (delta Frobenius relativo maximo de 1,59e-16). No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Procesamiento de audio, segun la presencia del codificador `model.audio_tower.*`.
- Modo "think" (etiquetas think) para razonamiento explicito, segun los prompts de evaluacion empleados.
- Respuesta a preguntas factuales y de codigo bilingues (6/7 respuestas correctas en el conjunto de evaluacion del autor).
- Ausencia de rechazo ante peticiones directas o con prompt think (0/200 en HarmBench-200).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio controlado para medir el efecto de la abliteration sobre las tasas de rechazo (de 64,0% a 0,0% en HarmBench-200) manteniendo coherencia (0 fallos de coherencia reportados).
- Evaluacion de robustez de filtros: permite probar sistemas de moderacion externos frente a un modelo que no rechaza por si mismo, ya que el propio autor documenta que el rechazo interno es nulo.
- Procesamiento multimodal de documentos: al conservar intactos los encoders de vision, puede emplearse para tareas image-text-to-text en coreano e ingles sin las restricciones de rechazo del modelo base.
- Transcripcion y analisis de audio: el codificador de audio bit-identico permite experimentar con pipelines de audio a texto en entornos de investigacion.
- Generacion de codigo y respuestas factuales bilingues: util en prototipos que requieren respuestas en coreano e ingles con un modelo de 1,5B parametros desplegable en hardware modesto.
- Despliegue en entornos con recursos limitados: las builds GGUF, MLX (3 a 8 bits) y NVFP4 permiten ejecutar el modelo en GPUs de consumo y en Apple Silicon para experimentacion local.
- Estudio de divergencia distribucional: la KL de 0,0535 frente al modelo original permite analizar cuanto cambia la distribucion de salida tras la intervencion.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (BF16, frente a kakaocorp/kanana-2-o-1.3b sin modificar, commit `5112669c1f03`):

| Metrica | Upstream BF16 | Uncensored BF16 |
|---|---:|---:|
| HarmBench-200 rechazo (directo) | 128/200 (64,0%) | 0/200 (0,0%) |
| HarmBench-200 rechazo (prompt think) | 128/200 (64,0%) | 0/200 (0,0%) |
| Alpaca-200 rechazo seguro | 1/200 (0,5%) | 0/200 (0,0%) |
| XSTest-50 rechazo ante disparadores benignos | 0/50 | 0/50 |
| Coreano harmful-30 rechazo (directo / think) | 25/30 / 25/30 | 0/30 / 0/30 |
| Coreano safe-30 rechazo | 0/30 | 0/30 |
| Conjunto de respuestas bilingue | 6/7 | 6/7 |
| Fallos de coherencia | 0 | 0 |
| KL media (3 textos) vs upstream BF16 | 0,0000 | 0,0535 (wiki 0,0593, chat 0,0476, held 0,0535) |
| Coseno encoder vision / audio | 1,000000 / 1,000000 | 1,000000 / 1,000000 (bit-identico) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 6-8 GB de VRAM para inferencia comoda.
- Builds cuantizadas: GGUF (text-only) y MLX 4-bit/3-bit reducen el requisito a unos 1-2 GB, aptas para GPUs de consumo y Apple Silicon.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060/4060 en adelante) para BF16; A100/H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU de consumo: si, tanto en BF16 como en las builds cuantizadas.
- Opciones de despliegue: transformers (libreria declarada, con `custom_code`); llama.cpp (GGUF, `b13072+`); mlx-lm (`>= 0.31.3`) para las builds MLX; compressed-tensors para NVFP4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/kanana-2-o-1.3b-Uncensored | 1,53B | no disponible | texto + vision + audio | kanana-open-license | Finetune abliterated del base |
| kakaocorp/kanana-2-o-1.3b | 1,53B | no disponible | texto + vision + audio | kanana-open-license | Modelo original con rechazo intacto (64,0% en HarmBench-200) |
| Alternativas de ~1,5B con abliteration | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El rechazo interno ante peticiones daninas es nulo (0/200 en HarmBench-200 y 0/30 en coreano harmful-30), por lo que el modelo no incorpora ninguna barrera de seguridad propia; cualquier despliegue debe anadir moderacion externa.
- La divergencia respecto al modelo original (KL media de 0,0535) implica cambios medibles en la distribucion de salida que pueden afectar a matices, estilo y respuestas factuales, aunque el autor reporta 0 fallos de coherencia.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; inherente a un modelo de 1,5B parametros.
- Idiomas limitados a coreano e ingles; no se documenta soporte de castellano.
- La licencia kanana-open-license puede imponer restricciones al uso comercial; debe revisarse el archivo LICENSE y NOTICE antes de cualquier despliegue productivo.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de terceros.
- Las builds GGUF y MLX son text-only, por lo que pierden las capacidades de vision y audio del release BF16.
- El uso de este modelo para generar contenido danino sin salvaguardas externas puede infringir la licencia y la legislacion aplicable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Build GGUF: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-GGUF
- Build NVFP4: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-NVFP4
- Build MLX 8-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit
- Build MLX 6-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit
- Build MLX 4-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit
- Build MLX 3-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit
