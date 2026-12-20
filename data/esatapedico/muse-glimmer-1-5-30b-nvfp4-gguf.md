# esatapedico/Muse-Glimmer-1.5-30B-NVFP4-GGUF

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-GGUF es una recopilacion de siete cuantizaciones GGUF del modelo Muse-Glimmer-1.5-30B, un modelo denso de 30.000 millones de parametros de tipo vision-lenguaje desarrollado por Meta. El checkpoint original esta en formato NVFP4, optimizado para GPU Blackwell (arquitectura sm_120), y esta conversion lo adapta a llama.cpp manteniendo el backbone en NVFP4 nativo y variando unicamente las dos matrices de cabeza (`lm_head` y `token_embd`) entre niveles de precision.

El repositorio, publicado por el usuario esatapedico, incluye ademas un proyector de vision (`mmproj-...-INT4.gguf`) y un borrador DFlash2 (`...-DFlash2.gguf`) para decodificacion especulativa. La arquitectura del modelo base consta de 52 capas con un patron de atencion [Local, Local, Local, Global], atencion con compuerta, un codificador de percepcion ViT-G/14 y una longitud de contexto configurada de 1.048.576 tokens (`max_position_embeddings`).

Su relevancia radica en que permite ejecutar un modelo multimodal de 30B en tarjetas de 16 GB (probado en RTX 5070 Ti y RTX 5060 Ti) gracias a la densidad NVFP4, con licencia Apache 2.0 y soporte de vision integrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion [Local, Local, Local, Global] y atencion con compuerta; codificador de vision ViT-G/14 |
| Parametros totales | 30B (el repo declara 2.772.159.780 parametros en metadatos del Hub, discrepancia no aclarada) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.048.576 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | Backbone NVFP4; cabezas en Q2_K, Q3_K, Q4_K, Q5_0, Q6_K, Q8_0 y BF16 segun nivel; proyector de vision INT4 |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el checkpoint base NVFP4 de Meta) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B con 52 capas y un patron de atencion repetido [Local, Local, Local, Global], atencion con compuerta y un codificador de percepcion ViT-G/14 para entrada de imagen. El checkpoint original de Meta esta en NVFP4 para Blackwell (sm_120). Esta conversion conserva el backbone en NVFP4 (416 tensores: 260 de atencion y 156 de MLP) y reemplaza las dos matrices de cabeza por tensores BF16 extraidos del checkpoint BF16 de Meta, generando siete niveles que difieren solo en la precision de `lm_head` y `token_embd`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable de esta conversion es la decodificacion especulativa mediante un borrador DFlash2 incluido en el repositorio, que acelera la generacion manteniendo el backbone en NVFP4.

## Capacidades

- Generacion de texto y razonamiento en ingles y multilingue.
- Comprension de imagenes (image-text-to-text) mediante el proyector de vision INT4 incluido en el repo.
- Decodificacion especulativa con el borrador DFlash2 para reducir latencia.
- Conversacion multi-turno con plantilla de chat embebida en cada archivo GGUF.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, codigo o matematicas en la informacion disponible.

## Casos de uso

- **Asistente multimodal en local**: ejecutar un modelo de 30B con vision en dos GPU consumer de 16 GB usando el proyector INT4 y el tier MID-HIGH, adecuado para prototipos de analisis de imagenes sin depender de la nube.
- **Procesamiento de documentos con imagenes**: el contexto de 1.048.576 tokens permite alimentar documentos extensos con figuras y tablas escaneadas en una sola pasada.
- **Generacion de texto multilingue**: el soporte multilingue y la licencia Apache 2.0 lo hacen apto para aplicaciones de traduccion o redaccion en produccion sin restricciones comerciales.
- **Investigacion con decodificacion especulativa**: el borrador DFlash2 permite medir el impacto de la decodificacion especulativa sobre un backbone NVFP4 en Blackwell.
- **Despliegue en llama.cpp**: la familia de siete tiers permite ajustar el equilibrio entre tamano en disco (15,19 GB a 19,55 GB) y calidad (perplejidad entre 1,5947 y 1,6078) segun las restricciones del entorno.
- **Evaluacion comparativa de cuantizaciones**: al compartir un backbone byte-identico, los siete archivos sirven para estudiar el efecto de la precision de las cabezas sobre la calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card reporta unicamente perplejidad por tier:

| Tier | Perplejidad | Tamano en disco | lm_head | token_embd |
|---|---|---|---|---|
| VERY-LOW | no disponible individual | 15,19 GB | Q3_K | Q2_K |
| LOW | no disponible individual | 15,85 GB | Q5_0 | Q4_K |
| MEDIUM | no disponible individual | 16,71 GB | Q8_0 | Q6_K |
| MID-HIGH | no disponible individual | 17,03 GB | Q8_0 | Q8_0 |
| HIGH | no disponible individual | 17,97 GB | BF16 | Q6_K |
| VERY-HIGH | no disponible individual | 18,29 GB | BF16 | Q8_0 |
| HIGHEST | no disponible individual | 19,55 GB | BF16 | BF16 |

Rango de perplejidad global reportado: 1,5947 a 1,6078. La velocidad de decodificacion disminuye cuando `lm_head` pasa a BF16 (tiers HIGH y superiores).

## Requisitos de hardware

- **VRAM estimada**: los archivos ocupan entre 15,19 GB y 19,55 GB en disco; el proyector de vision anade 1,66 GB y el borrador DFlash2 1,88 GB. Con overhead de contexto, se requiere aproximadamente 17-22 GB de VRAM segun tier.
- **GPU recomendadas**: Blackwell sm_120 (RTX 5070 Ti, RTX 5060 Ti) por el soporte nativo de NVFP4. Las mediciones se hicieron en dos tarjetas de 16 GB con reparto automatico.
- **Consumer GPU**: si, en configuracion de dos GPU de 16 GB; no se probo una configuracion de una sola tarjeta.
- **Despliegue**: llama.cpp (build `055a5ff6d` probado), con `--mmproj` para vision y el drafter DFlash2 para decodificacion especulativa.
- **Latencia y throughput**: no se proporcionan cifras concretas; solo se indica que la velocidad de decodificacion baja en tiers con `lm_head` BF16.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones con modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4-GGUF | 30B | 1.048.576 | Apache 2.0 | GGUF (NVFP4) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Dependencia de Blackwell**: el backbone NVFP4 esta optimizado para sm_120; en GPU no Blackwell el rendimiento y la compatibilidad pueden verse comprometidos.
- **Configuracion de hardware no validada**: no se probo en una sola GPU; el uso en tarjetas unicas no esta verificado.
- **Discrepancia en parametros**: los metadatos del Hub declaran 2.772.159.780 parametros frente a los 30B del nombre y la model card; la causa no se aclara.
- **Riesgo de alucinacion**: no se documentan evaluaciones de fiabilidad ni tasas de alucinacion.
- **Idiomas**: el soporte multilingue se declara pero no se detalla que idiomas estan cubiertos ni su calidad.
- **Capacidades no verificadas**: no hay evidencia publicada de tool calling, agentes o razonamiento multi-paso.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base es de Meta y conviene revisar los terminos del checkpoint original.
- **Fecha de creacion**: el repositorio indica 2026-12-19, fecha que puede ser erronea o indicar un entorno de pruebas.

## Enlaces

- Hugging Face: https://huggingface.co/esatapedico/Muse-Glimmer-1.5-30B-NVFP4-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Sitio del autor: https://www.esatapedico.com
