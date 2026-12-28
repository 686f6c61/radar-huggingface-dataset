# hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF es la publicacion de cuantizaciones GGUF calibradas del modelo NemoChonk-Flash-422B-A24B-Preview-Uncensored, una variante "abliterated" (sin vectores de rechazo) del Mistral 5 Flash Preview, desarrollado por Mistral AI en colaboracion con NVIDIA a traves del Nemotron Coalition. El autor de esta ficha es hletrd y el objetivo es ofrecer versiones comprimidas y ejecutables en llama.cpp de un modelo de mezcla de expertos (MoE) de 422,1B parametros totales y 24,1B activos.

El modelo original esta disenado para tareas agente y de codigo de nivel frontera, con ventana de contexto de hasta 1M tokens, entrada multimodal (texto e imagen) y tres niveles de esfuerzo de razonamiento (low, high y max). Esta version GGUF concreta mantiene los expertos enrutados en MXFP4 sin tocar y solo ortogonaliza 106 escritores BF16 del flujo residual (bloques 8 a 49) contra el subespacio de rechazo, lo que elimina el comportamiento de rechazo sin degradar el resto de capacidades.

La relevancia practica de esta ficha estriba en que permite ejecutar un modelo de 422B parametros en hardware de 128 GB a 288 GB (DGX Spark, H200, B200, Mac Studio de 256 GB o B300) eligiendo entre siete niveles de cuantizacion con metricas de KL y Top-1 publicadas, desde `IQ1_S` (91,7 GB) hasta `MXFP4_MOE` (233,34 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer de tipo Mistral 5 Flash Preview |
| Parametros totales | 422.234.747.987 (422,1B) |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens en el modelo base; en estas cuantizaciones se indica 64K, 128K o 256K segun el archivo y la memoria disponible |
| Tipos de cuantizacion | MXFP4_MOE, Q3_K_XL, IQ3_XXS, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S (calibradas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" en el Hub) |
| Formato de pesos | GGUF (multi-parte), con pesos de expertos en MXFP4 y flujo residual en BF16 en la referencia original |
| Tokenizer | n4-v6 (~262k de vocabulario) |
| Modalidades | Texto e imagen de entrada, texto de salida (segun model card del modelo base) |
| Esfuerzo de razonamiento | low / high (por defecto) / max; no existe modo sin razonamiento, "none" equivale a "low" |
| Tamano del repo | 1061,4 GB |
| Herramientas compatibles | llama.cpp b13445 o superior (llama-server), endpoints_compatible |

## Arquitectura y entrenamiento

El modelo base Mistral 5 Flash Preview es una mezcla de expertos con 422,1B parametros totales y 24,1B activos, preentrenada conjuntamente por Mistral AI y NVIDIA dentro del Nemotron Coalition. Utiliza el tokenizador n4-v6 con ~262k entradas de vocabulario y admite entrada multimodal (texto e imagen) con salida de texto. El modelo expone tres niveles de esfuerzo de razonamiento (low, high y max) controlables por peticion mediante el parametro `reasoning_effort`, y la model card indica que no tienen efecto las etiquetas think de pensamiento sin configuracion, de modo que `none` se comporta como `low`.

Esta publicacion GGUF es obra de hletrd y parte de la variante abliterated del modelo. Segun la model card, la modificacion de abliteracion ortogonaliza unicamente 106 escritores BF16 del flujo residual en los bloques 8 a 49 contra el subespacio de rechazo, dejando intactos los expertos enrutados en formato MXFP4. Las cuantizaciones se han calibrado con imatrix y evaluadas frente a la referencia nativa (MXFP4 + BF16) con `llama-perplexity` sobre 160×512 tokens de WikiText-2, Mistral v15 chat y texto retenido. No se detallan en la informacion disponible el numero exacto de tokens de preentrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en multiples pasos, con niveles de esfuerzo configurables (`low`, `high`, `max`).
- Destacada en tareas de codigo y flujos agente con uso de herramientas multi-paso y tareas de largo horizonte.
- Soporte de entrada multimodal (texto e imagen) segun la model card del modelo base.
- Ventana de contexto larga: 1M tokens en el modelo original, con 64K a 256K segun la cuantizacion y la memoria disponible en estas versiones GGUF.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Comportamiento sin rechazo ("abliterated") gracias a la ortogonalizacion de los escritores residuales en los bloques 8 a 49.
- Compatible con `llama-server` y plantilla de chat Jinja; las etiquetas think de razonamiento se controlan via `reasoning_effort` y no existe modo sin pensamiento.

## Casos de uso

- Copiloto de codigo en produccion: el modelo puede integrarse en editores y pipelines de CI/CD para completar codigo, generar pruebas y refactorizar, aprovechando su 24,1B de parametros activos y sus capacidades agente con uso de herramientas.
- Agentes autonomos de largo horizonte: con ventana efectiva de hasta 256K en las cuantizaciones mas grandes y niveles de razonamiento `high`/`max`, es adecuado para tareas secuenciales que requieren mantener estado durante sesiones extensas.
- Atencion al cliente automatizada: con contexto de 64K a 256K segun despliegue, puede gestionar conversaciones multi-turno con historial largo y politicas corporativas extensas en el prompt de sistema.
- Analisis de documentos extensos: la ventana de 1M tokens del modelo base (limitada a 256K en estas cuantizaciones por memoria) permite resumir contratos, informes o bases de codigo completas en una sola pasada.
- Procesamiento multimodal de documentos: combinando la entrada de imagen (segun el modelo base) con texto, puede extraer y estructurar informacion de capturas, diagramas o formularios en pipelines de backoffice.
- Generacion de contenido sin censura editorial: con los vectores de rechazo ortogonalizados, es util en entornos de investigacion sobre seguridad de modelos, red teaming o generacion de contenido no filtrado donde se necesite menor tasa de negativas.
- Despliegue en hardware limitado de alto rendimiento: las versiones `IQ1_M` (104,6 GB) caben en una DGX Spark de 128 GB con 256K de contexto, y `IQ3_XXS` (175,2 GB) en una B200 o un Mac Studio de 256 GB, lo que permite ejecutar un modelo de 422B en estaciones de trabajo o nodos unicos.

## Benchmarks y rendimiento

Metricas de fidelidad de las cuantizaciones frente a la referencia nativa (MXFP4 + BF16), medidas con `llama-perplexity` sobre 160×512 tokens en WikiText-2, Mistral v15 chat y texto retenido. La model card indica que los resultados completos por corpus estan en `BENCHMARKS.md` y `accuracy-by-size.csv`.

| Cuantizacion | Tamano | Pesos en el repositorio | KL medio | Top-1 |
|---|---:|---:|---:|---:|
| `MXFP4_MOE` | 233,34 GB | 231,8 GB | 0,00263 | 98,14% |
| `Q3_K_XL` | 196,70 GB | 195,1 GB | 0,07213 | 91,33% |
| `IQ3_XXS` | 175,21 GB | 173,6 GB | 0,12733 | 87,91% |
| `IQ2_XS` | 138,22 GB | 136,6 GB | 0,48408 | 75,47% |
| `IQ2_XXS` | 120,30 GB | 118,7 GB | 0,69838 | 70,07% |
| `IQ1_M` | 104,62 GB | 103,0 GB | 0,85075 | 67,60% |
| `IQ1_S` | 91,70 GB | 90,5 GB | 1,15191 | 61,78% |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) del modelo base en la informacion disponible; la model card solo menciona de forma cualitativa un rendimiento "de nivel frontera" y "particularmente fuerte en tareas agente y de codigo".

## Requisitos de hardware

- VRAM estimada segun el archivo: de 91,7 GB (`IQ1_S`) a 233,34 GB (`MXFP4_MOE`), incluyendo pesos mas cache KV y 1 GB de buffers.
- Configuraciones recomendadas por el autor:
  - 128 GB (DGX Spark): `IQ1_M` (104,6 GB) con contexto 256K.
  - 141 GB (H200): `IQ2_XS` (138,2 GB) con contexto 64K.
  - 180 GB (B200) o Mac Studio de 256 GB: `IQ3_XXS` (175,2 GB) con contexto 128K.
  - 288 GB (B300 o superior): `MXFP4_MOE` (233,3 GB) con contexto 256K.
- GPU recomendadas por la model card del modelo base para ejecucion en precision nativa: 8×H100, 4×H200, 2×B200 o 2×B300.
- No cabe en GPU de consumo (RTX 4090 de 24 GB ni similares); el minimo documentado son 91,7 GB de pesos.
- Opciones de despliegue: llama.cpp b13445 o superior (instrucciones con `llama-server -ngl 99 -fa on -fit off`), compatible con endpoints. No se documenta vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles; la model card solo indica que el razonamiento `low` responde mas rapido que `high` y `max`.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF (esta ficha) | 422,1B / 24,1B | Hasta 1M en el base; 64K–256K en existentes | Mistral 5 Ecosystem Open-Weight License | GGUF en Hugging Face, 55.364 descargas | Abliterated, 7 cuantizaciones |
| Mistral 5 Flash Preview (mistralai/NemoChonk-Flash-422B-A24B-Preview) | 422,1B / 24,1B | 1M | Mistral 5 Ecosystem Open-Weight License | Pesos originales en Hugging Face | Version oficial con alineamiento completo |
| NemoChonk-Flash-422B-A24B-Preview-Uncensored | 422,1B / 24,1B | No disponible | Mistral 5 Ecosystem Open-Weight License | Pesos base de esta cuantizacion | Misma modificacion abliterated, sin GGUF |
| Otros modelos frontera abiertos | No disponibles en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La abliteracion (ortogonalizacion de 106 escritores residuales en los bloques 8 a 49) elimina las negativas de rechazo por diseno; esto puede aumentar la generacion de contenido sensible o no deseado y reduce las salvaguardas de seguridad en produccion.
- La propia model card advierte de que el modelo base no esta disenado para diagnostico medico, asesoria legal ni decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion no cuantificado en la model card; como cualquier modelo de lenguaje, puede inventar hechos, codigo o citas.
- Las cuantizaciones inferiores a `Q3_K_XL` presentan perdidas notables de fidelidad: `IQ2_XS` cae a 75,47% de Top-1 y `IQ1_S` a 61,78%, con KL medio de 0,484 y 1,152 respectivamente.
- No existe modo sin razonamiento: el parametro `reasoning_effort=none` se comporta como `low`, por lo que siempre hay consumo de tokens de pensamiento (etiquetas think).
- La plantilla de chat solo se anadio el 2026-12-28; el archivo `IQ1_S` sigue necesitando `chat_template.jinja` externo. Los archivos descargados antes de esa fecha deben actualizarse en su primera parte o usar `--jinja --chat-template-file`.
- El contexto maximo practico en estas cuantizaciones (64K–256K segun hardware) es menor que el 1M del modelo base.
- La licencia Mistral 5 Ecosystem Open-Weight License no es una licencia permisiva estandar; es necesario revisar `LICENSE.md` y `NOTICE` antes de uso comercial.
- Los idiomas soportados no estan documentados en la informacion disponible.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF
- Modelo base (uncensored, sin cuantizar): https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
- Archivos auxiliares del repositorio: `LICENSE.md`, `NOTICE`, `MANIFEST`, `BENCHMARKS.md`, `accuracy-by-size.csv`, `accuracy-mean-kl-dark.png`, `accuracy-top1-dark.png`, `chat_template.jinja`
