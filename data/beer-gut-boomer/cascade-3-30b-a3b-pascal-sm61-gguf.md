# Beer-Gut-Boomer/Cascade-3-30B-A3B-Pascal-sm61-GGUF

## Resumen
Cascade-3-30B-A3B-Pascal-sm61-GGUF es una cuantización GGUF v3 del modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, distribuida por el autor Beer-Gut-Boomer dentro de su proyecto "Pascal Factory". El modelo está específicamente diseñado para GPUs NVIDIA Pascal (`sm_61`), como la GTX 1080 Ti (11 GB), Tesla P40 (24 GB) o Quadro P6000 (24 GB), arquitecturas que no soportan BF16/F16 y que dependen de formatos legacy tipo `Q4_1`, `Q4_K`, `Q6_K` y `Q8_0`. La librería publica GP102 de este modelo alcanza los 30B totales: la clase de este modelo es 30B totales con 32.768 tokens de contexto máximo en la configuración recomendada, aunque upstream soporta 1M contexto y esta versión Pascal lo limita a 32K.

El modelo resuelve un problema muy concreto: dar acceso a un modelo grande Mixture-of-Experts con 30B de parámetros totales en infraestructura hardware obsoleta pero extensamente desplegada (servidores Tesla P40, estaciones 1080 Ti). Esto abre la opción de inferencia local en entornos sin RTX 40/50 o Ampere/Hopper. Es relevante porque la comunidad que mantiene GPU Pascal activa no tenía variantes oficiales `sm_61` de este modelo y este repositorio aporta lanzamientos completos en `Q4_1` y `Q8_0`, además con un pipeline de optimización documentado.

Descargas y ranking: 1.177 descargas y 16 likes desde su creación el 28 de diciembre de 2026 hasta el 29 de diciembre. El repo ocupa 108,8 GB y contiene dos archivos GGUF en dos variantes (base y con DoRA).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + GQA + Mixture-of-Experts (predictor: `nemotron_h_moe`), 52 capas (23 Mamba-2 SSM + 6 GQA + 23 Sparse MoE) |
| Parametros totales | 31.577.940.288 (~31,58B) |
| Parametros activos | ~3,0B (MoE con 128 expertos reenrutados, 6 activos + 1 experto compartido) |
| Longitud de contexto | 32.768 tokens (contexto nativo upstream 1M+; esta build lo restringe) |
| Tipos de cuantizacion | Q4_1 (19,31 GiB), Q8_0 (31,28 GiB), tensores F32 para normas, routers y gates; sin Q3_K, Q5_K, IQ*, BF16, F16 ni F64 en disco |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Other |
| Formato de pesos | GGUF v3; repositorio de 108,8 GB |

## Arquitectura y entrenamiento
Arquitectura híbrida Mamba-2 + GQA + Mixture-of-Experts, con 52 capas distribuidas como 23 capas Mamba-2 SSM, 6 capas de atención GQA y 23 capas Sparse MoE. Cada capa MoE incorpora 128 expertos enrutados con 6 expertos activos, más un experto compartido, y funciones de activación `ReLU²`. Esta combinación permite un contexto nominal nativo de 1M tokens y responde a la tendencia de modelos eficientes: usa atenciones híbridas (SSM + atención) para bajar el coste cuadrático y a la vez mantiene capacidad en un rango de 30B.

El pipeline de cuantización en Pascal Factory se documenta en cuatro tiers progresivos y se materializan aquí dos: un baseline `imatrix`-only (`Tier-2`) con calibración FP64 de la matriz de importancia (105,5 MiB, fuente `imatrix_pascal_coding.txt`), que conserva los pesos upstream sin reentrenar, y un pipeline `QDoRA + FP64 merge + imatrix` (`Tier-3`) que aplica 250 pasos de QDoRA con `r=16`, `alpha=32`, `lr=1.3e-5`, en modo `moe_trunk_only`, con congelación selectiva y fusionando 93/93 pares DoRA y 168/168 gates F32 en precisión FP64. No se publica el detalle del dataset de calibración ni su longitud; sólo se indica la fuente. La auditoría reporta `issues=0`, arquitectura `nemotron_h_moe`, `n=401`, y verifica la ausencia de `BF16`, `F16`, `IQ*`, `Q3_K`, `Q5_K` y `F64` en disco. No hay evidencia de una suite de benchmarks N=200 completa sobre estos pesos; la release es aún de "community testing".

## Capacidades
- Generación de texto en modo conversacional (`pipeline_tag: text-generation`, `conversational`); requiere interpretar las etiquetas `think` si el prompt las emplea.
- Razonamiento de múltiples pasos y modo pensamiento, por herencia del modelo base, con presupuesto oficial de `32,768 think / 32,768 ctx`.
- Capacidades de código y tool calling no documentadas explícitamente en la model card, pero esperables de la familia `nemotron_h_moe`; no verificable con evidencia propia en este repositorio.
- Multiidioma: no disponible en la información proporcionada.
- Ventana efectiva de 32K tokens en la build; el nativo 1M queda fuera de alcance en Pascal (`sm_61`).
- Cuantización funcional en GPUs consumer y pro Pascal antiguas; sin soporte nativo de BF16/FP16.

## Casos de uso
- Inferencia local en Tesla P40 o GTX 1080 Ti para equipos de desarrollo sin GPUs modernas: el formato `Q4_1` (19,31 GiB) cabe en una P40 de 24 GB o en dos 1080 Ti y permite servir un MoE de 30B con contexto de 32K sin recompilar a formatos modernos.
- Bots conversacionales autoalojados con ventana de 32K: suficiente para hilos multi-turno y documentos de entrada medianos en entornos donde no se quiere salida a la nube por compliance.
- Evaluación comparativa (A/B) de cuantización para comunidad Pascal: existen cuatro archivos, `imatrix-only` y `DoRA-FP64` en `Q4_1` y `Q8_0`, lo que permite medir el impacto del paso DoRA frente al baseline sin adivinar.
- Reproducción de benchmarks por parte de la comunidad (`GSM8K`, `ARC-C`, `MMLU-Pro`, `HumanEval`): la release está pensada para que testers externos aporten métricas que no están en la ficha.
- Servidor de generación en pipelines de texto largo con recursos legacy: 32K de contexto efectivo permiten resumir artículos completos o mantener estado de proyecto en un solo prompt.
- Fine-tuning ligero posterior en hardware mixto: el formato GGUF con pesos F32 en normas y routers facilita la conversión de vuelta a safetensors para experimentos futuros con QLoRA/DoRA en servidores Ampere o Hopper.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se ha ejecutado una suite `N=200` sobre estos pesos y que la liberación es en modo de test temprano de comunidad para que externos aporten resultados de `GSM8K`, `ARC-C`, `MMLU-Pro` y `HumanEval`.

## Requisitos de hardware
- VRAM estimada para inferencia: `Q4_1` ~19,31 GiB de pesos, más overhead de KV cache y runtime; `Q8_0` ~31,28 GiB de pesos, que no cabe en una sola GPU de 24 GB sin sharding ni offload.
- GPU recomendadas: Tesla P40 (24 GB), GTX 1080 Ti (11 GB, en split multi-GPU), Quadro P6000 (24 GB). Para `Q8_0`, dos o más P40/P6000 o bien RTX 3090/4090 (24 GB) con offload parcial, aunque el modelo no está optimizado para Ampere/Ada.
- Compatibilidad GPU consumer: el `Q4_1` cabe en una sola GPU de 24 GB; en 1080 Ti individual no cabe y hay que repartir capas (`--n-gpu-layers`) o usar al menos dos tarjetas.
- Opciones de despliegue: llama.cpp (`libggml` con backend CUDA), Ollama (auto-detección de `Q4_K_M` por el tag del archivo), servidor GGUF estándar; vLLM y TGI no son compatibles con formatos GGUF puros.
- Requisitos de stack: drivers 580 LTS (o `nvdriver` P2P), CUDA 12.6 hasta 12.9 (inferior a 13.0), GGUF v3 estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada; no hay cifras de tokens/segundo publicadas para estos archivos.

## Comparativa con modelos similares
| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `Beer-Gut-Boomer/Cascade-3-30B-A3B-Pascal-sm61-GGUF` | 31,58B / ~3,0B | 32K (build) / 1M nativo upstream | Other | GGUF en Hub | Optimizado específicamente para `sm_61` |
| `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` (base upstream) | 31,58B / ~3,0B | 1M nativo | Other (heredada) | Safetensors | Base oficial, no optimizada para Pascal |
| Otras builds GGUF genéricas del mismo base | 31,58B / ~3,0B | variable según build | según builder | GGUF | No verificadas aquí; no disponibles en esta ficha |

No se dispone de datos comparativos de otros modelos de la misma clase (por ejemplo Qwen3-30B-A3B o Mixtral-8x7B) dentro de la información proporcionada, por lo que no se incluyen cifras.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados por el autor; al heredar los pesos upstream sin reentrenar, arrastra los sesgos del modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`.
- Riesgo de alucinación: igual al del modelo base; no hay evaluación específica sobre esta cuantización que cuantifique el impacto del `Q4_1`.
- Limitaciones de contexto e idioma: la build limita el contexto a 32K aunque upstream declare 1M; no está listada la lista de idiomas soportados. El tag `conversational` no garantiza multilingüismo.
- Restricciones de licencia: licencia "other" de Hugging Face, heredada del modelo base. Se debe revisar la licencia upstream antes de uso comercial; la ficha no detalla términos.
- Caveats de producción: la release es pre-`N=200`, no hay benchmarks cerrados, no se describe el dataset de calibración más allá de `imatrix_pascal_coding.txt` (105,5 MiB) y el pipeline DoRA reporta 250 pasos sin curva de convergencia publicada. El `Q8_0` de 31,28 GiB necesita más de una GPU en Pascal o alternativas con offload. La falta de pesos `Q3_K`/`Q5_K`/`IQ*` limita el rango de cuantizaciones intermedias. Requiere drivers 580 LTS y CUDA <13.0.
- Riesgo de deriva en cuantizaciones FP64: el pipeline mergea en FP64 y requantiza a `sm_61`, pero el autor no publica métricas de perplejidad que permitan auditar independientemente el impacto.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Beer-Gut-Boomer/Cascade-3-30B-A3B-Pascal-sm61-GGUF
- Modelo base upstream: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Hub visual de arquitectura `sm_61`: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Colección Tier GP102 (11-48 GB): https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-gp102-flagship-tier-1148-gb-6b28a1b89c724b64abd44f31
- Colección completa `sm_61`: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Página del pipeline FP64: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
- Pago/soporte del autor (recurso referido en la model card): https://buy.stripe.com/6oU28r4U30UCfmmd4G2Nq00
- Suscripción mensual del autor (recurso referido en la model card): https://buy.stripe.com/fZueVd3PZavceii9Su2Nq01
