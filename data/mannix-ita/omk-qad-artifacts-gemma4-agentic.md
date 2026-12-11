# ManniX-ITA/omk-qad-artifacts-gemma4-agentic

## Resumen

Este repositorio no contiene un modelo ejecutable, sino un conjunto de artefactos intermedios de investigacion generados durante experimentos de cuantizacion sobre los modelos Gemma-4 agentic. Lo publica ManniX-ITA y esta construido con su herramienta `omk-model-optimizer` (modulo `omk_qad`). Su proposito es documentar y hacer reproducibles los procesos de redondeo K-FAC hacia formatos GGUF y de destilacion consciente de cuantizacion (QAD) para sembrar cuantizaciones IQ2_XXS.

El contenido incluye factores de Kronecker K-FAC por capa (matrices de Fisher de entrada y salida para expertos enrutados y MLP denso), una cache de destilacion con los logits top-64 del profesor bf16 sobre 4.217 ventanas de 16.384 tokens, y los resultados intermedios del redondeo GPTQ K-FAC frente a la referencia de `llama-quantize`. Los modelos de origen son variantes Gemma-4 de 26B (A4B, MoE) y un podado de 20B con 98 expertos.

Es relevante para quienes investigan cuantizacion extrema (2 bits) y tecnicas de preservacion de calidad en modelos MoE grandes, ya que aporta datos comparativos concretos de divergencia KL frente al profesor. El repositorio pesa 140 GB (233 GB sin comprimir) y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefactos sobre transformer MoE (Gemma-4); factores K-FAC, cache QAD y redondeos GGUF |
| Parametros totales | No aplica (repositorio de artefactos; modelos de origen: 26B-A4B y 20B podado) |
| Parametros activos | No disponible |
| Longitud de contexto | Ventanas de 16.384 tokens usadas en la cache QAD |
| Tipos de cuantizacion | IQ2_XXS (destino); factores y latentes en fp16/fp32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pt` / `.pt.zst`, `.kfpack.zst`, GGUF (referencias), JSON de manifiesto |

## Arquitectura y entrenamiento

Los factores K-FAC se recolectaron sobre 512 ventanas de 2.048 tokens de la cache QAD del modelo de 26B agentic (identidad `166c5ffbaa47fdda`), con semilla 1, opciones `--down-g diag` y `--dense`, y corte de norma de gradiente `--drop-grow 10`. Cada archivo `layer_NN.pt` contiene una aproximacion `H ≈ G ⊗ A` por capa lineal, con `A = E[x xᵀ]` (entrada) y `G = E[g gᵀ]` (gradiente de salida tipo Fisher verdadero). Para expertos enrutados se guardan `gu_A`, `gu_G`, `dn_A`, `dn_G` y el conteo de tokens por experto; para el MLP denso, las matrices correspondientes de entrada, gate y down. Las matrices son fp16 con escala fp32.

La cache QAD del modelo de 20B (sft12) almacena 4.217 ventanas de 16.384 tokens con los logits top-64 del profesor bf16, junto con el conjunto de evaluacion `eval.pt` y una imatrix de cache. El redondeo K-FAC GPTQ de `gate_up` enrutado a IQ2_XXS se compara con la referencia de `llama-quantize`: la divergencia KL frente al profesor bf16 en el conjunto de evaluacion retenido es de 0,0790 para `llama-quantize` y 0,0669 para K-FAC GPTQ, lo que indica una mejora medible del redondeo K-FAC.

## Capacidades

- Reproduccion de redondeos K-FAC hacia GGUF para modelos MoE Gemma-4.
- Siembra de cuantizaciones IQ2_XXS mediante QAD a partir de un redondeo K-FAC.
- Verificacion de identidad de checkpoint: cada conjunto de factores o cache solo aplica al checkpoint exacto sobre el que se construyo.
- Almacenamiento sin perdida de factores simetricos de Kronecker (solo triangulo superior, factor 2,00x) con verificacion sha256 por tensor.
- Restauracion byte a byte de archivos `.zst` mediante `zstd -d` y de paquetes `.kfpack` mediante `asset_pack`.
- Analisis de memoria CUDA del entrenador (sondas de arranque en frio frente a reanudacion desde `last.pt`).
- No es un modelo para inferencia: no genera texto ni ejecuta tareas de agente por si mismo.

## Casos de uso

- Investigacion en cuantizacion de 2 bits: usar los factores y latentes para reproducir el redondeo K-FAC GPTQ a IQ2_XXS y comparar la divergencia KL frente a `llama-quantize`.
- Desarrollo de tecnicas QAD: la cache con logits top-64 del profesor sirve como base para sembrar destilaciones conscientes de cuantizacion en modelos MoE.
- Auditoria de calidad de cuantizaciones: el conjunto `eval_20b_base.pt` y los JSON de evaluacion por nivel permiten puntuar escaleras de cuantizacion de forma consistente.
- Optimizacion de memoria en entrenamiento: las instantaneas de memoria CUDA de `bm888_probe/` ayudan a diagnosticar diferencias entre arranque en frio y reanudacion.
- Integracion en pipelines de compresion: el formato `kfpack` con manifiesto sha256 facilita el almacenamiento y la verificacion de factores grandes en el Hub.
- Estudio de poda de expertos: los artefactos del modelo de 20B (poda a 98 expertos del base de 26B) permiten analizar el impacto de la poda en el redondeo.

## Benchmarks y rendimiento

| Metrica | llama-quantize IQ2_XXS | K-FAC GPTQ IQ2_XXS |
|---|---:|---:|
| Divergencia KL al profesor bf16 (eval retenido) | 0,0790 | 0,0669 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 140 GB comprimidos; 233 GB descomprimidos. Los factores de 26B ocupan 81,7 GB descomprimidos y los de 20B, 63 GB.
- VRAM para inferencia: no aplica directamente; el repositorio no contiene pesos de modelo ejecutables.
- Para trabajar con los factores y la cache se recomienda RAM suficiente para cargar tensores por capa (varios GB por capa en fp16) y GPU con al menos 24 GB para procesar por bloques.
- GPU recomendadas para el flujo de cuantizacion asociado: A100 o H100 para lotes grandes; RTX 4090 viable procesando capa a capa.
- Despliegue: los GGUFs de referencia se usan con `llama.cpp`/`llama-quantize`; los artefactos `.pt` requieren `omk-model-optimizer` (`omk_qad`) y `zstd` para restaurar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Contenido | Tamano | Licencia | Uso |
|---|---|---|---|---|
| ManniX-ITA/omk-qad-artifacts-gemma4-agentic | Factores K-FAC, cache QAD, redondeos | 140 GB | Apache-2.0 | Artefactos de investigacion |
| ManniX-ITA/gemma-4-26B-A4B-agentic-GGUF | Pesos GGUF del modelo de 26B | No disponible | Apache-2.0 | Inferencia |
| ManniX-ITA/gemma-4-26B-A4B-agentic | Modelo de origen de 26B | No disponible | Apache-2.0 | Base para artefactos |

No se dispone de comparativas con otros repositorios de artefactos de cuantizacion en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: no puede usarse para generacion, agentes ni inferencia directa.
- Cada conjunto de factores o cache solo es valido para el checkpoint exacto con el que se construyo; la identidad se verifica en cada etapa.
- Los archivos estan comprimidos o empaquetados; es obligatorio restaurarlos con `asset_pack` o `zstd` y verificar los sha256 antes de usarlos.
- Los latentes de redondeo IQ2_XXS (`E6_latents/`) no se comprimen y se almacenan en fp16.
- La cache QAD del 26B referenciada en la recoleccion de factores no esta incluida en este repositorio.
- Riesgo de sesgos y alucinacion: no evaluable, al no ser un modelo de lenguaje.
- Uso comercial: permitido por Apache-2.0, pero los artefactos heredan las condiciones de los modelos de origen (Gemma-4), que conviene revisar.
- Los datos de evaluacion se limitan al conjunto retenido descrito en `EVAL_BASIS.md`; no hay garantias de generalizacion a otros dominios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ManniX-ITA/omk-qad-artifacts-gemma4-agentic
- Modelo de origen 26B: https://huggingface.co/ManniX-ITA/gemma-4-26B-A4B-agentic
- GGUF del modelo de origen: https://huggingface.co/ManniX-ITA/gemma-4-26B-A4B-agentic-GGUF
- Herramienta omk-model-optimizer: https://github.com/mann1x/omk-model-optimizer
- Documentacion de redondeo K-FAC: https://github.com/mann1x/omk-model-optimizer/blob/omk-main/omk/docs/kfac-rounding.md
- Documentacion de QAD: https://github.com/mann1x/omk-model-optimizer/blob/omk-main/omk/docs/qad.md
