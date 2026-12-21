# Beer-Gut-Boomer/Gemma-4-E4B-it-Pascal-sm61-GGUF

## Resumen

`Gemma-4-E4B-it-Pascal-sm61-GGUF` es una release GGUF auditada del modelo `google/gemma-4-E4B-it`, publicada por el usuario Beer-Gut-Boomer. No se trata de un modelo entrenado desde cero, sino de una conversión y ajuste fino ligero (LoRA SFT) orientada a hardware NVIDIA Pascal (`sm_61`, familias GP108 a GP102) y a hosts antiguos con AVX1, donde las GGUFs comunitarias habituales (pensadas para Tensor Cores Ampere/Hopper y CPUs AVX2/AVX-512) rinden mal o pierden precisión.

El pipeline aplicado combina tres pasos: un LoRA SFT de 120 pasos sobre 3.783 ejemplos verificados de código y tool calling (proyecciones de atención, `r=16`, `lora_alpha=32`, `lr=2e-5`, coseno), una calibración `llama-imatrix` con un corpus de unos 630K tokens (40% Python/C++17/CUDA `sm_61`, 25% tool calls/JSON, 20% matemáticas y razonamiento, 15% prosa) y una cuantización estricta a K-quants lineales (`Q4_K`, `Q6_K`, `Q8_0`) con normas y routers en F32, auditada mediante `pascal_gguf_audit.py`.

Su relevancia es práctica: permite ejecutar un modelo de la familia Gemma 4 en GPUs Pascal de 4-6 GB (GTX 1050 Ti, Quadro P2000/P2200) y en estaciones con AVX1, con tres niveles de cuantización (4,85 GiB, 5,80 GiB y 7,48 GiB) y verificación de integridad mediante `SHA256SUMS`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-E4B-it`; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de arranque con `-c 32768`; no se especifica si es el maximo nativo) |
| Tipos de cuantizacion | K-quants lineales: `Q4_K`, `Q6_K`, `Q8_0` (pesos) + `F32` en normas y routers; prohibidos `BF16`, `F16`, `IQ*`, `Q3_K`, `Q5_K` y `MXFP4` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, sFNX y PolyStrata) |

Ficheros incluidos en el repositorio (tamano total del repo: 19,5 GB):

| Fichero | Disposicion de tensores | Tamano | Encaje recomendado en Pascal |
|---|---|---|---|
| `gemma4_e4b-pascal_q4k.gguf` | Q4_K en pesos + Q6_K en embd/out + F32 en normas/routers | 4,85 GiB | GTX 1050 Ti 4 GB, Quadro P2000/P2200 5 GB |
| `gemma4_e4b-pascal_q6k.gguf` | Q6_K en pesos/embd + Q8_0 en out + F32 en normas/routers | 5,80 GiB | GPUs Pascal de 8-24 GB |
| `gemma4_e4b-pascal_q8_0.gguf` | Q8_0 en pesos/embd/out + F32 en normas/routers | 7,48 GiB | Maxima velocidad nativa `__dp4a` y precision |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base `google/gemma-4-E4B-it` (no se indica si es transformer denso, MoE o hibrido, ni el numero de capas, cabezas o dimensiones). Lo que si se documenta es el proceso de adaptacion aplicado sobre ese base:

1. **LoRA SFT de codigo y tool calling (120 pasos):** se ajustan las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) con `r=16`, `lora_alpha=32`, `lr=2e-5` y schedule coseno, sobre 3.783 ejemplos de codigo y etiquetas de tool call verificados por ejecucion (`train_sft.jsonl`), con solapamiento cero frente a los holdouts de `coding_eval_v1`. El adaptador se fusiona despues en BF16.
2. **Calibracion `llama-imatrix`:** se calculan pesos de importancia tipo Fisher/activacion sobre un corpus de aproximadamente 630K tokens (`40%` Python/C++17/CUDA `sm_61`, `25%` tool calls/JSON, `20%` matematicas y razonamiento, `15%` prosa), para proteger los pesos sensibles a sintaxis, esquemas de herramientas y salidas estructuradas frente a la perdida de cuantizacion en 4 bits.
3. **Cuantizacion K-quant lineal estricta y auditoria:** solo se permiten pesos `Q4_K`, `Q6_K` y `Q8_0` con normas y routers en `F32`; la auditoria `pascal_gguf_audit.py` confirma cero tensores prohibidos (`0` BF16, `0` F16, `0` IQ*, `0` Q3_K, `0` Q5_K, `0` MXFP4) y se publican sumas SHA256.

La justificacion tecnica del perfil de cuantizacion es concreta: Pascal `sm_61` carece de Tensor Cores y tiene una tasa nativa de FP16 de 1:64, pero soporta INT8 `__dp4a` con buen rendimiento. El bloque `block_q4_K` (144 B, `qs[128]`) se alinea con lineas de cache GPU de 128 B y desempaqueta los nibbles de 4 bits en 2 operaciones ALU antes de `__dp4a`, evitando las tablas de busqueda de 9 operaciones de `IQ4_XS` y el trafico extra de mascaras de `Q5_K`.

La model card tambien menciona, para el modelo insignia `Q4R 35B` de la misma factoria (no para esta release), tecnicas de Fake-`Q4_K` STE QAT-LoRA, GRPO con recompensa de ejecucion y destilacion de draft `DFlash2`; no se indica que se hayan aplicado a esta variante E4B.

## Capacidades

- Generacion de texto conversacional en un solo turno y multi-turno (pipeline `text-generation`, tag `conversational`).
- Generacion de codigo reforzada por el LoRA SFT y la calibracion imatrix orientada a Python, C++17 y CUDA `sm_61`.
- Tool calling / function calling con formato JSON estricto, reforzado durante el SFT sobre etiquetas de tool call.
- Razonamiento y matematicas: el corpus de calibracion incluye un 20% de matematicas y razonamiento; la model card menciona etiquetas think en el contexto del RL del modelo insignia, no se confirma su uso en esta variante.
- Capacidades multilingues: no disponible (no se declaran idiomas soportados).
- Vision, audio u otras modalidades: no disponible.
- Ejecucion en hardware Pascal `sm_61` y CPUs AVX1 sin AVX2/FMA/BMI2, con soporte de FlashAttention y reutilizacion de KV en llama.cpp/sFNX/PolyStrata.

## Casos de uso

- **Asistente de codigo en estaciones de trabajo antiguas:** un equipo con Quadro P2000 o GTX 1050 Ti puede ejecutar la variante `q4k` (4,85 GiB) con llama-server y `-ngl 999 -fa on`, ofreciendo autocompletado y generacion de funciones Python/C++17 sin necesidad de GPU moderna.
- **Pipelines de tool calling en produccion ligera:** el SFT sobre etiquetas de tool call y el 25% de JSON en el corpus imatrix hacen que el modelo sea adecuado para agentes que emiten llamadas a funciones estructuradas en entornos con recursos limitados.
- **Generacion de codigo CUDA para `sm_61`:** el corpus de calibracion incluye un 40% de Python/C++17/CUDA `sm_61`, por lo que el modelo esta sesgado hacia codigo compatible con Pascal, util para mantener proyectos heredados.
- **Atencion al cliente automatizada:** con una ventana de 32.768 tokens configurable en el arranque, el modelo puede gestionar conversaciones multi-turno con historial extenso en un servidor modesto.
- **Prototipado y evaluacion offline en portatiles:** la variante `q4k` cabe en 4 GB de VRAM, permitiendo pruebas de concepto de agentes y asistentes sin infraestructura cloud.
- **Servidor local con precision casi BF16:** la variante `q6k` (5,80 GiB) o `q8_0` (7,48 GiB) en GPUs Pascal de 8-24 GB (GTX 1070/1080, Tesla P40, Quadro P5000/P6000) ofrece un equilibrio entre fidelidad y velocidad para tareas de generacion de codigo y JSON.
- **Despliegue con verificacion de integridad:** el repositorio incluye `SHA256SUMS`, lo que permite validar cada shard antes de desplegarlo en entornos con requisitos de trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las evaluaciones de prefill/decode en tok/s y las pruebas sobre `coding_eval_v1` en hardware HP Z420 (`GP102`/`GP106`/`GP107`/`GP108`) se realizan tras completar el lote en la nube y se registran en el repositorio de la factoria, pero no se incluyen cifras en esta ficha.

## Requisitos de hardware

- **VRAM estimada para inferencia:** 4,85 GiB (`q4k`), 5,80 GiB (`q6k`) y 7,48 GiB (`q8_0`), segun los tamanos de fichero publicados. No se indica overhead adicional de contexto KV.
- **GPU recomendadas:** GTX 1050 Ti 4 GB y Quadro P2000/P2200 5 GB para `q4k`; GPUs Pascal de 8-24 GB (GTX 1070/1080, Quadro P5000/P6000, Tesla P40) para `q6k` y `q8_0`. La model card cita como objetivo Tier 1/Tier 2 (4-6 GB Pascal: GTX 1050 Ti, P2000/P2200) y menciona tambien GT 1030, Quadro P2200 y GTX 1080 Ti.
- **Cabe en GPU consumer:** si, en GTX 1050 Ti (4 GB) con `q4k` y en GPUs de 8 GB o mas con `q6k`/`q8_0`.
- **Opciones de despliegue:** llama.cpp (comando de ejemplo con `llama-server`), sFNX y PolyStrata, con FlashAttention (`-fa on`) y reutilizacion de KV. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI, aunque no se detalla en la model card.
- **Latencia y throughput estimados:** no disponible (no se publican tok/s en la informacion proporcionada).

## Comparativa con modelos similares

No se dispone de datos de rendimiento de esta release ni de sus alternativas en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas verificables.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `Beer-Gut-Boomer/Gemma-4-E4B-it-Pascal-sm61-GGUF` | no disponible (base `gemma-4-E4B-it`) | 32.768 (configurado en el ejemplo) | Apache 2.0 | GGUF (`Q4_K`/`Q6_K`/`Q8_0`) | Optimizado para Pascal `sm_61` y AVX1; LoRA de codigo/tool calling; auditoria de tensores |
| `google/gemma-4-E4B-it` | no disponible | no disponible | Apache 2.0 | safetensors (formato habitual del base) | Modelo base oficial; sin calibracion ni cuantizacion especifica para Pascal |
| GGUFs comunitarios de `gemma-4-E4B-it` | no disponible | no disponible | Apache 2.0 | GGUF | La model card indica que suelen estar ajustados a Ampere/Hopper y AVX2/AVX-512, con peor rendimiento en Pascal y hosts AVX1 |

No se han identificado en la informacion proporcionada otros modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- **Sesgos conocidos:** no disponibles; la model card no documenta evaluaciones de sesgo.
- **Riesgo de alucinacion:** no se han publicado evaluaciones de fidelidad; como cualquier modelo generativo de su escala, puede producir contenido incorrecto, especialmente en dominios fuera del corpus de calibracion.
- **Idiomas:** no se declaran idiomas soportados; el corpus de calibracion es mayoritariamente tecnico en ingles (codigo, JSON, matematicas), lo que puede degradar el rendimiento en castellano u otros idiomas.
- **Contexto:** el valor de 32.768 tokens proviene del ejemplo de arranque; no se confirma si es el maximo nativo del modelo base ni como se comporta la calidad con ventanas largas.
- **Licencia:** Apache 2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-E4B-it` y de los datos de entrenamiento del LoRA.
- **Alcance de la auditoria:** la propia model card aclara que la verificacion automatica cubre la inspeccion binaria de tensores y las sumas SHA256; las metricas de rendimiento en hardware y las evaluaciones `coding_eval_v1` se publican fuera de este repositorio, por lo que no estan disponibles aqui.
- **Parametros no verificados:** el recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM; los tamanos de fichero son la referencia fiable.
- **Hardware objetivo limitado:** el perfil de cuantizacion esta disenado para Pascal `sm_61` y AVX1; en GPUs Ampere/Hopper o CPUs AVX2/AVX-512 puede no aprovechar las optimizaciones nativas de esas plataformas.
- **Produccion:** no hay datos publicados de latencia, throughput ni estabilidad en cargas concurrentes; se recomienda validar en el hardware objetivo antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Gemma-4-E4B-it-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Factoría de entrenamiento y scripts: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory
- Script de auditoria GGUF: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/scripts/pascal_gguf_audit.py
- Checkpoints y metadatos de calibracion: https://huggingface.co/Beer-Gut-Boomer/pascal-training-checkpoints
