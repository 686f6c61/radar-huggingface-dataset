# IteraCompute/Qwen3-32B-MXFP4

## Resumen

IteraCompute/Qwen3-32B-MXFP4 es una cuantizacion de precision mixta en formato OCP MXFP4 del modelo Qwen/Qwen3-32B de Alibaba, publicada por IteraCompute. El checkpoint reduce el peso en BF16 de 61,02 GiB a 18,34 GiB (-70,0%), lo que permite ejecutar un modelo de 32B parametros en una unica GPU de 24 GB, algo inviable con los pesos originales.

La cuantizacion emplea `compressed-tensors` con formato OCP MXFP4 (escala E8M0, `group_size=32`) sobre las 448 proyecciones densas del transformer de 64 capas, mientras que `embed_tokens`, `lm_head`, los 128 QK-Norms y los 129 RMSNorms se mantienen en BF16 nativo. El resultado declarado es una SQNR media de 18,922 dB (minimo 18,10 dB, RMSE aproximado del 11,32%).

Su relevancia practica es la compatibilidad cruzada: al ser MXFP4 un formato abierto de OCP, funciona en NVIDIA Blackwell, en Ampere/Hopper mediante Marlin W4A16 en vLLM y en AMD ROCm (MI350X/MI355X), a diferencia de NVFP4, que queda restringido a Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3 de 64 capas (modelo base Qwen/Qwen3-32B) |
| Parametros totales | 32B (modelo base); recuento del checkpoint sin verificar |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `--max-model-len 32768`) |
| Tipos de cuantizacion | OCP MXFP4 (E8M0, `group_size=32`) en proyecciones lineales; BF16 nativo en embeddings, lm_head y normas; W4A16 |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 1.155 tensores), libreria vllm |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del Qwen3-32B original, no un modelo entrenado desde cero. La arquitectura subyacente es un transformer denso de 64 capas con atencion con QK-Norm (`q_norm`, `k_norm`) y RMSNorm. Las 448 matrices lineales (`mlp.{gate,up,down}_proj` y `self_attn.{q,k,v,o}_proj`) se cuantizan a MXFP4 con un esquema de busqueda de tres candidatos de exponente E8M0 por bloque de 32 pesos (`{E_base - 1, E_base, E_base + 1}`), seleccionando el que minimiza el error cuadratico medio. Los 15,44 GiB de pesos cuantizados se complementan con 2,90 GiB en BF16 para embeddings no atados, cabeza de salida y normas.

La build se genero desde el commit fijado `9216db5781bf21249d130ec9da846c4624c16137` del modelo base, con verificacion estructural previa (`scripts/validate_artifact.py`), sumas SHA256 exactas y un fichero `quantization-run.json`. No se proporcionan datos sobre el entrenamiento original de Qwen3-32B en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles, chino y otros idiomas.
- Razonamiento y modo de pensamiento, segun las etiquetas `reasoning` y `qwen3` del repositorio (etiquetas think del modelo base).
- Generacion de codigo, segun la etiqueta `coding`.
- Capacidades multilingues declaradas en los metadatos.
- Inferencia optimizada con vLLM, incluido `--enable-prefix-caching` y KV cache en FP8.
- Compatibilidad con kernels Marlin W4A16 en Ampere/Hopper, MXFP4 nativo en Blackwell y ROCm en AMD.
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes en la informacion proporcionada.

## Casos de uso

- Despliegue en una unica GPU de 24 GB: permite servir un modelo de 32B en hardware consumer o de gama profesional (RTX 3090/4090, RTX 5090, A5000) gracias a los 18,34 GiB de pesos, con margen para KV cache.
- Asistente de programacion local: la etiqueta `coding` y el soporte de vLLM permiten integrarlo en entornos de desarrollo con autocompletado y generacion de codigo sin salida a la nube.
- Razonamiento multi-paso en servidor unico: el modo de pensamiento del Qwen3 base y la ventana configurable (hasta 32.768 tokens en el ejemplo de despliegue) lo hacen apto para tareas de analisis encadenado.
- Atencion al cliente multilingue: el soporte declarado de ingles, chino y otros idiomas permite conversaciones multi-turno en mercados internacionales.
- Procesamiento de documentos largos con prefix caching: la opcion `--enable-prefix-caching` acelera consultas repetidas sobre el mismo contexto, util en sistemas de preguntas y respuestas sobre corpus fijos.
- Evaluacion de cuantizacion en investigacion: el checkpoint incluye SQNR medido por bloque y scripts de validacion, lo que facilita estudios comparativos entre MXFP4, NVFP4 y BF16.
- Despliegue en infraestructura AMD: al ser un formato OCP abierto, es una de las pocas rutas para ejecutar Qwen3-32B cuantizado a 4 bits en aceleradores ROCm (MI350X/MI355X).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos cuantitativos son de fidelidad de cuantizacion:

| Metrica | Qwen3-32B-MXFP4 | Qwen3-32B-NVFP4 | Qwen3-32B BF16 |
|---|---|---|---|
| Tamano del checkpoint | 18,34 GiB (19,69 GB) | 19,25 GiB (20,67 GB) | 61,02 GiB (65,52 GB) |
| Reduccion frente a BF16 | -70,0% | -68,5% | Referencia |
| SQNR media lineal | 18,922 dB | 20,466 dB | Referencia |
| SQNR minima | 18,10 dB | No disponible | No disponible |
| RMSE aproximado | 11,32% | No disponible | No disponible |

## Requisitos de hardware

- VRAM para pesos: 18,34 GiB (19,69 GB) en MXFP4; el ejemplo de vLLM usa `--gpu-memory-utilization 0.90` sobre una GPU de 24 GB.
- GPU recomendadas: una unica GPU de 24 GB en Blackwell (RTX 5090), Ampere/Hopper con Marlin W4A16 y AMD ROCm (MI350X/MI355X). El modelo BF16 de referencia requiere 80 GB (A100/H100) o 2x48 GB.
- Cabe en GPU consumer: si, en tarjetas de 24 GB o superiores (RTX 3090, RTX 4090, RTX 5090).
- Opciones de despliegue: vLLM con `--tensor-parallel-size 1`, `--enable-prefix-caching`, `--max-model-len 32768` y `--kv-cache-dtype fp8`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | SQNR / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IteraCompute/Qwen3-32B-MXFP4 | 32B denso | No disponible (ejemplo: 32.768) | 18,34 GiB | 18,922 dB SQNR; sin benchmarks de tareas | Apache 2.0 | Hugging Face, 54 descargas |
| IteraCompute/Qwen3-32B-NVFP4 | 32B denso | No disponible | 19,25 GiB | 20,466 dB SQNR; sin benchmarks de tareas | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-32B (BF16) | 32B denso | No disponible | 61,02 GiB | Referencia BF16 | Apache 2.0 | Hugging Face, 4,2M+ descargas mensuales |

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de fidelidad: SQNR media de 18,922 dB y RMSE aproximado del 11,32% en las proyecciones lineales. No hay evaluaciones de tareas que cuantifiquen el impacto real en calidad.
- No se han publicado benchmarks de razonamiento, codigo o matematicas para este checkpoint concreto.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamanos de pesos o VRAM a partir de el.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen3-32B y las condiciones de uso de IteraCompute.
- El repositorio tiene solo 54 descargas y 0 likes, por lo que la validacion comunitaria es muy limitada.
- La ejecucion depende de vLLM y de kernels especificos (Marlin, ROCm); otros runtimes no estan soportados segun la model card.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos para este checkpoint; hereda los del modelo base.
- La ventana de contexto efectiva no se detalla; el ejemplo de despliegue limita a 32.768 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Qwen3-32B-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Build hermana NVFP4: https://huggingface.co/IteraCompute/Qwen3-32B-NVFP4
- Coleccion de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
