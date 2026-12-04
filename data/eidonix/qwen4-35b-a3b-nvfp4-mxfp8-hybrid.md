# eidonix/Qwen4-35B-A3B-NVFP4-MXFP8-Hybrid

## Resumen

Qwen4-35B-A3B-NVFP4-MXFP8-Hybrid es una cuantizacion hibrida de precision mixta del modelo base Qwen/Qwen4-35B-A3B, desarrollada por el usuario eidonix y publicada bajo licencia Apache 2.0. El modelo aplica una estrategia de sensibilidad guiada que combina MXFP8 (E4M3 con escala E8M0, grupo de 32) en las capas mas sensibles y NVFP4 (E2M1 con escala de grupo E4M3 de 16 y escala global FP32) en el resto, con el objetivo de maximizar la velocidad de inferencia y el margen de KV-cache en un unico NVIDIA DGX Spark (arquitectura Blackwell, SM121).

El modelo base es un MoE (mixture of experts) de la familia Qwen4, con 56.823.261.843 parametros totales segun los pesos safetensors publicados y una designacion nominal de 35B con 3B activos (A3B). La cuantizacion reduce el peso en disco a 38,39 GiB y los pesos en GPU a 26,11 GiB, manteniendo una fidelidad muy alta respecto al profesor BF16 (KLD medio de 0,04831 y perplejidad de 3,296 frente a 3,2752 del profesor).

Es relevante ahora porque demuestra que es posible servir un MoE de esta escala en hardware de consumo profesional (GB10) con perdida de calidad minima y throughput de decodificacion cercano a 60 tok/s sin compilar, lo que abre la puerta a despliegues locales de modelos de razonamiento y codigo de gran tamano. La publicacion es muy reciente (diciembre de 2026) y el repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion QSA y tabla de embeddings N-Gram por capa (PLE) |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | aproximadamente 3B (designacion A3B del modelo base) |
| Longitud de contexto | 131.008 posiciones (ventana de 64 bloques de 2.048 usada en la validacion) |
| Tipos de cuantizacion | Hibrida: MXFP8 (E4M3 + E8M0, grupo 32), NVFP4 (E2M1 + E4M3 grupo 16 + escala global FP32), BF16 en capas 0-3 y proyecciones QSA index_qk_proj, NVFP4 en tabla PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelopt MIXED_PRECISION) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture of experts con 56.823 millones de parametros totales y aproximadamente 3.000 millones activos por token. Incorpora atencion QSA (con proyecciones index_qk_proj) y una tabla de embeddings N-Gram por capa (PLE, per-layer embedding) en la capa 1, un mecanismo que anade capacidad de memorizacion local sin incrementar el coste de atencion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

La innovacion principal de esta publicacion es la cuantizacion hibrida guiada por sensibilidad. Las 12 capas MoE enrutadas mas sensibles (1, 4, 5, 6, 8, 10, 11, 12, 13, 14, 15 y 16) se cuantizan en MXFP8 directamente desde BF16, mientras que las 28 restantes usan NVFP4 calibrado a partir de local-inference-lab/Qwen4-35B-A3B-NVFP4. Las capas densas de atencion y los expertos compartidos (capas 4-39) se mantienen en MXFP8, y las capas 0-3 junto con las proyecciones QSA se conservan en BF16. La tabla PLE se cuantiza en NVFP4 (9,54 GiB frente a 19,07 GiB en FP8), y se calibran las escalas FP8 de KV-cache (k_proj.k_scale y v_proj.v_scale). El resultado se distribuye en formato modelopt MIXED_PRECISION y se ejecuta con el motor Flare de NVIDIA.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con calidad preservada respecto al profesor BF16 (KLD de 0,0483 y perplejidad de 3,296).
- Generacion de codigo: la validacion reporta un KLD especifico de 0,0386 en el eje de codigo, lo que indica baja degradacion en este dominio.
- Razonamiento logico y legal: KLD de 0,0241 en razonamiento y 0,0849 en legal dentro del panel de validacion de cuatro ejes.
- Soporte de contexto largo: ventana validada de 131.008 posiciones, adecuada para documentos extensos y conversaciones multi-turno.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible de forma explicita en la model card; depende de las capacidades del modelo base Qwen4-35B-A3B.
- Modo thinking y otras capacidades especiales: no disponible en la informacion proporcionada.
- Inferencia optimizada para Blackwell (SM120/SM121) mediante el motor Flare, con soporte de decodificacion A16 forzada en las capas MoE.

## Casos de uso

- Servicio local de razonamiento en estacion de trabajo: el modelo cabe en 26,11 GiB de VRAM y ofrece 56,5 tok/s de decodificacion sin compilar en un DGX Spark, lo que permite ejecutar tareas de razonamiento complejo en hardware de escritorio profesional sin depender de la nube.
- Generacion de codigo en produccion: el bajo KLD en el eje de codigo (0,0386) y el throughput de prefill de 9.779 tok/s permiten integrarlo en pipelines de revision de codigo, generacion de tests y autocompletado en repositorios grandes.
- Analisis de documentos legales extensos: con 131.008 posiciones de contexto y un KLD de 0,0849 en el eje legal, es adecuado para resumir contratos, extraer clausulas y comparar versiones de documentos largos en una sola pasada.
- Asistente de investigacion con contexto largo: la ventana de 131.008 posiciones permite cargar articulos completos, historiales de conversacion y notas de laboratorio para tareas de sintesis y extraccion de hipotesis.
- Despliegue en clúster de DGX Spark: al estar optimizado para SM121 y el motor Flare, permite escalar horizontalmente en nodos GB10 con un coste de memoria por instancia de 26,11 GiB, dejando margen para KV-cache y batching.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para estudiar el impacto de estrategias hibridas MXFP8/NVFP4 frente a NVFP4 puro, con metricas de KLD, top-1 y perplejidad ya publicadas.
- Prototipado de agentes multi-paso: el modelo base soporta razonamiento multi-paso y el formato cuantizado mantiene la fidelidad necesaria para cadenas de tool calling, aunque la compatibilidad con function calling debe verificarse contra el modelo base.

## Benchmarks y rendimiento

Panel de confirmacion de 64 ventanas (131.008 posiciones) con KLD frente al profesor BF16 (perplejidad del profesor = 3,2752), medido en DGX Spark SM121 con Flare scored_prefill2048:

| Modo | Disco GiB | Pesos GPU | KLD medio | Top-1% | PPL | Legal | Codigo | Razonamiento | decode1 (tok/s) | prefill2048 (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Default | 38,39 | 26,11 | 0,04831 | 92,17% | 3,296 | 0,0849 | 0,0386 | 0,0241 | 56,5 | 9.779 |
| --force-moe-decode-a16 | 38,39 | 26,11 | 0,04824 | 92,26% | 3,296 | 0,0852 | 0,0382 | 0,0233 | 59,9 | 9.826 |
| LIL/Qwen4-35B-A3B-NVFP4 (default) | 42,9 | 21,88 | 0,05122 | 92,04% | 3,300 | 0,0906 | 0,0395 | 0,0260 | 54,2 | 10.031 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 26,11 GiB de pesos en GPU en el modo por defecto; el repositorio ocupa 38,39 GiB en disco.
- GPU recomendadas: NVIDIA DGX Spark (GB10, SM121) es el objetivo declarado y validado; tambien se mencionan SM120 y SM121, por lo que se espera compatibilidad con GPUs Blackwell de escritorio y centro de datos de esa generacion.
- GPU de consumo: cabe en una unica GPU Blackwell con al menos 32 GiB de memoria, dejando margen para KV-cache; en GPUs de generaciones anteriores (Ampere, Ada) el soporte de NVFP4 y MXFP8 no esta garantizado por el motor Flare.
- Opciones de despliegue: motor Flare (NVIDIA hyperflare-inference) con soporte de --force-moe-decode-a16; el formato modelopt MIXED_PRECISION no es directamente compatible con vLLM, llama.cpp u Ollama sin conversion previa.
- Latencia y throughput: 56,5 tok/s de decodificacion y 9.779 tok/s de prefill sin compilar en modo por defecto; 59,9 tok/s y 9.826 tok/s con --force-moe-decode-a16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD medio | Disco GiB | Pesos GPU | Licencia |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-MXFP8-Hybrid (este) | 56,8B totales / ~3B activos | 131.008 | 0,04831 | 38,39 | 26,11 | Apache 2.0 |
| local-inference-lab/Qwen4-35B-A3B-NVFP4 | 56,8B totales / ~3B activos | no disponible | 0,05122 | 42,9 | 21,88 | no disponible |
| Qwen/Qwen4-35B-A3B (BF16 base) | 56,8B totales / ~3B activos | 131.008 | referencia (PPL 3,2752) | no disponible | no disponible | Apache 2.0 |

Este modelo mejora ligeramente al NVFP4 puro de local-inference-lab en KLD (0,04831 frente a 0,05122) y en top-1 (92,17% frente a 92,04%), a costa de mayor uso de VRAM (26,11 frente a 21,88 GiB) y menor throughput de prefill (9.779 frente a 10.031 tok/s). Frente al modelo base BF16, la perdida de calidad es marginal (PPL 3,296 frente a 3,2752), pero el ahorro de memoria y el soporte de hardware Blackwell son las ventajas principales.

## Limitaciones y advertencias

- El modelo esta optimizado exclusivamente para arquitecturas Blackwell (SM120/SM121) y el motor Flare; no es portable a GPUs Ampere o Ada sin conversion y posible perdida de rendimiento.
- Los formatos NVFP4 y MXFP8 no son compatibles de forma nativa con vLLM, llama.cpp, Ollama o TGI, lo que limita las opciones de despliegue fuera del ecosistema NVIDIA hyperflare.
- El repositorio no registra descargas ni likes y fue publicado en diciembre de 2026, por lo que la validacion comunitaria es practicamente inexistente.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base.
- La cuantizacion introduce una degradacion medible aunque pequena (KLD de 0,04831); en tareas de alta sensibilidad conviene validar contra el modelo BF16.
- El uso comercial esta permitido por la licencia Apache 2.0, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B y del checkpoint NVFP4 de origen.
- La tabla PLE en NVFP4 y las escalas de KV-cache calibradas dependen del dataset de calibracion; dominios muy alejados de esa distribucion pueden degradarse mas de lo que indican los ejes legal, codigo y razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eidonix/Qwen4-35B-A3B-NVFP4-MXFP8-Hybrid
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 de origen: https://huggingface.co/local-inference-lab/Qwen4-35B-A3B-NVFP4
- Motor de inferencia Flare (NVIDIA hyperflare-inference): https://github.com/NVIDIA/hyperflare-inference
