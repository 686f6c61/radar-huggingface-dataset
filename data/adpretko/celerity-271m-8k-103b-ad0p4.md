# adpretko/celerity-271m-8k-103b-ad0p4

## Resumen
Celerity 271M 8K es un modelo de lenguaje de 271 millones de parametros desarrollado por el usuario adpretko, publicado en Hugging Face el 30 de diciembre de 2026. Se trata de un experimento de entrenamiento identificado como `cp_271_msl8k_103b/ad_0.4_cbcore2.6.0`, entrenado sobre un dataset de 103B de tokens (corregido, segun la model card) con una longitud maxima de secuencia de 8K, segun sugiere el sufijo `msl8k` de la nomenclatura.

El modelo se distribuye en formato bfloat16 como checkpoint final (`checkpoint_13773.mdl`, revision del conversor `0e3d5d375695293479df9d2a3717f05f71a345b4`), con codigo personalizado (`trust_remote_code=True`) y arquitectura propia etiquetada como `celerity`. No se trata de un transformer estandar con pesos exportables a GGUF: el repo pesa 0,5 GB, coherente con un checkpoint de 271M en bfloat16 mas ficheros de codigo y metadatos.

La relevancia es limitada a dia de hoy: el modelo tiene cero descargas y cero likes, no declara licencia, ni idiomas, ni pipeline, y su model card es minima (una decena de lineas con notas de entrenamiento). Es un artefacto experimental de investigacion sobre el que no hay publicados ni benchmarks ni detalles de composicion del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | celerity (arquitectura propia, custom_code); tipo inner no disponible (no se indica si transformer, MoE, SSM o hibrida) |
| Parametros totales | 271M |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | 8K tokens (inferido del sufijo `msl8k`; no confirmado explicitamente en la model card) |
| Tipos de cuantizacion | no disponible (distribucion en bfloat16; no se publican variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | bfloat16 con codigo personalizado (`custom_code`); checkpoint `.mdl` convertido, requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento
La arquitectura se identifica como `celerity`, una implementacion propia del autor que requiere codigo personalizado en el repo para cargar (tags `custom_code` y `celerity`). La informacion proporcionada no especifica si se trata de un transformer, un modelo de estado (SSM) o una arquitectura hibrida, ni detalla el numero de capas, dimension de atencion, cabezas ni tipo de atencion. Los unicos datos concretos son el tamano (271M de parametros) y el contexto de 8K inferido del identificador del experimento (`msl8k`).

En cuanto al entrenamiento, la model card indica que se uso "AD 0.4" (el identificador del experimento es `ad_0.4_cbcore2.6.0`) y que los valores de ILD denotan probabilidades maximas de dropout. El checkpoint final es `checkpoint_13773.mdl`, convertido en la revision `0e3d5d375695293479df9d2a3717f05f71a345b4`. El dataset de entrenamiento se describe solo como "corrected 103B dataset" (103 mil millones de tokens), sin indicar su composicion, idiomas, si hubo fases de RLHF, DPO o SFT, ni detalles de la mezcla de datos. Para el detalle completo, el autor remite a `training_provenance.json` en el repo.

## Capacidades
- Generacion de texto autoregresiva basica (uso previsto del modelo; no se documenta ninguna capacidad especial).
- Contexto de hasta 8K tokens (según el sufijo `msl8k`), sin datos de rendimiento en secuencias largas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documentan capacidades multilingues (idiomas no disponibles).
- No se documenta modo thinking, ni capacidades de vision, audio o multimodalidad.
- No se documenta capacidad de generacion de codigo ni matematicas.

## Casos de uso
- Experimentacion en investigacion sobre pretraining: sirve como referencia para reproducir el pipeline `cp_271_msl8k_103b` y validar la arquitectura `celerity` con 103B de tokens corregidos en un modelo pequeno y economico de 271M.
- Prototipado de inferencia local en CPU o GPU de gama baja: con 271M en bfloat16 (~0,5 GB de checkpoint) el modelo se puede cargar y ejecutar en entornos de desarrollo con memoria modesta, aunque depende de `trust_remote_code`.
- Revision de implementacion de codigo personalizado: el repo permite estudiar como se integra un checkpoint `.mdl` convertido en Hugging Face con `custom_code`, util como plantilla de evaluacion de converters.
- Test de pipelines de evaluacion de modelos pequenos: al no declarar licencia ni benchmarks, es candidato a servir de sujeto de pruebas en harnesses propios de evaluacion de perplejidad y coherencia.
- Pruebas de generacion de texto de corta longitud en demos internas: para validar cargas, tolerancia a contexto de 8K y comportamiento de `model.eval()` antes de usar checkpoints mayores del mismo autor.
- Analisis de sobreajuste o divergencia en pretraining: al tener documentado el estado del experimento (AD 0.4, dropout ILD, 103B tokens), permite comparar curvas de perdida con checkpoints posteriores del mismo proyecto.
- Docencia o laboratorio sobre preentrenamiento: ejemplo completo de un modelo de 271M con 8K de contexto para ilustrar el coste y los artefactos de un experimento de pretraining a escala pequena.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: aproximadamente 0,5 GB de pesos mas memoria de activaciones y cache KV, que depende del numero de capas y cabezas (no disponibles); con 8K de contexto, la cache KV puede anadir algunos cientos de MB, no cuantificado.
- GPU recomendadas: cualquiera con al menos ~2 GB de VRAM libre para bfloat16 con contexto corto; una RTX 3060, RTX 4060 o superior sobran para pesos, y una RTX 4090/ A100/ H100 no aporta ventaja sustancial por tamano de modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con soporte de bfloat16 (Ampere en adelante) o incluso fp16 en Tarjetas Turing/Volta; no se confirma compatibilidad con cuantizacion a 8/4 bits por falta de formatos publicados.
- Opciones de despliegue: el repo depende de `trust_remote_code=True` y de un formato `.mdl` convertido, por lo que no hay confirmacion de soporte en vLLM, TGI, llama.cpp u Ollama; el uso directo seria con `transformers` y el codigo del repo. No se documentan backend alternativos.
- Latencia y throughput estimados: no disponibles (sin datos de hardware ni de configuracion de batcheo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/despliegue | Benchmarks publicados |
|---|---|---|---|---|---|
| Celerity 271M 8K | 271M | 8K (inferido) | no disponible | bfloat16, custom_code (`trust_remote_code`) | no disponibles |
| Pythia 160M (EleutherAI) | 160M | 2K | Apache 2.0 | safetensors, transformers | si (perplejidad/zero-shot) |
| GPT-2 124M | 124M | 1K | MIT | safetensors, transformers | si (perplejidad) |
| SmolLM 135M | 135M | 2K | Apache 2.0 | safetensors, GGUF, transformers | si (benchmarks publicados) |

Nota: las comparaciones de licencia y disponibilidad con los modelos citados son de conocimiento general; la informacion proporcionada para Celerity no permite confirmar ningun dato de rendimiento ni soporte de despliegue respecto a ellos.

## Limitaciones y advertencias
- Licencia no declarada: no se conoce si permite uso comercial, por lo que no se recomienda su uso en produccion sin aclaracion del autor.
- Sin benchmarks publicados: no hay evidencia de calidad en generacion, codigo, matematicas ni multilingue.
- Idiomas no declarados: se desconoce si el modelo esta entrenado solo en ingles o en multiples idiomas.
- Riesgo de alucinacion: inherente a un modelo de 271M con 103B de tokens, sin datos de evaluacion de fidelidad; no apto para tareas que exijan factualidad.
- Dependencia de codigo personalizado: `trust_remote_code=True` implica ejecutar codigo del repo; el formato `.mdl` convertido y la revision del conversor concretos (`0e3d5d375695293479df9d2a3717f05f71a345b4`) pueden dificultar la portabilidad a otros backends.
- Ventana de contexto de 8K: inferida del nombre del experimento, no confirmada en la model card; el rendimiento en secuencias largas no esta documentado.
- Modelo de investigacion con 0 descargas y 0 likes: sin comunidad de pruebas ni issues que validen su comportamiento.
- Detalles de entrenamiento incompletos: composicion del dataset de 103B, fases de RLHF/DPO y estabilidad del entrenamiento no se detallan en la model card, solo se remite a `training_provenance.json`.
- No se declara `pipeline` ni tarea: la carga por defecto en la web de Hugging Face no esta configurada.

## Enlaces
- Hugging Face: https://huggingface.co/adpretko/celerity-271m-8k-103b-ad0p4
- Repo de entrenamiento/artefactos citados en la model card: `checkpoint_13773.mdl`, `training_provenance.json` (dentro del repo de Hugging Face), revision del conversor `0e3d5d375695293479df9d2a3717f05f71a345b4`.
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos para este modelo.
