# IteraCompute/Qwen3-14B-MXFP4

## Resumen

IteraCompute/Qwen3-14B-MXFP4 es una cuantizacion en formato OCP MXFP4 (E8M0, busqueda MSE por bloque de 32 pesos) del modelo Qwen/Qwen3-14B de Alibaba, publicada por IteraCompute. El objetivo es reducir la huella de memoria del checkpoint original en BF16 (27,51 GiB) hasta 9,44 GiB (-65,7%), de modo que un modelo de 14.000 millones de parametros pueda servirse en una unica GPU de 12-16 GB, manteniendo en BF16 nativo las capas mas sensibles (embed_tokens, lm_head, QK-Norms y RMSNorms).

La relevancia practica esta en la portabilidad: el formato MXFP4 es un estandar abierto de OCP y, segun la model card, funciona tanto en NVIDIA Blackwell como en Hopper/Ampere mediante Marlin W4A16 y en AMD ROCm, lo que evita quedar atado a un unico fabricante. El repositorio se distribuye en safetensors con la libreria vLLM y licencia Apache-2.0, heredada del modelo base.

La ficha se apoya en la informacion publicada en la model card del autor; los datos de arquitectura interna del Qwen3-14B no detallados en dicha fuente se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3 (40 capas), cuantizado en MXFP4 sobre proyecciones lineales |
| Parametros totales | No disponible de forma verificada (modelo base Qwen3-14B; el recuento de parametros del repo figura sin verificar) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No especificada en la model card; el ejemplo de servicio con vLLM usa --max-model-len 40960 |
| Tipos de cuantizacion | OCP MXFP4 (E8M0 MSE, group_size=32) en 280 proyecciones lineales; BF16 nativo en embed_tokens, lm_head, 80 QK-Norms y 81 RMSNorms |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compatible con compressed-tensors y vLLM; 3 shards, 723 tensores) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo denso Qwen3-14B, que consta de 40 capas y proyecciones lineales densas (mlp.{gate,up,down}_proj y self_attn.{q,k,v,o}_proj). IteraCompute aplica cuantizacion MXFP4 solo a esas 280 proyecciones lineales (6,54 GiB en total), dejando en BF16 nativo 2,90 GiB correspondientes a embed_tokens y lm_head sin atar (152K), las 80 QK-Norms y las 81 RMSNorms. El resultado son 9,44 GiB (10,13 GB) en 3 shards con 723 tensores.

La innovacion tecnica declarada es una busqueda MSE de tres candidatos de exponente E8M0 por bloque de 32 pesos (E_base-1, E_base, E_base+1), con una SQNR media de 18,910 dB (minimo 18,29 dB, RMSE aproximado del 11,34%). El checkpoint se construyo desde el commit fijado 40c069824f4251a91eefaf281ebe4c544efd3e18 del modelo base, con verificacion estructural (scripts/validate_artifact.py), SHA256SUMS y quantization-run.json. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional y multilingue (ingles, chino y otros idiomas).
- Razonamiento y modo de pensamiento (etiquetas think), segun los tags del modelo base Qwen3.
- Generacion de codigo y tareas de programacion (tag coding).
- Capacidad de function calling / tool calling heredada del modelo base Qwen3.
- Uso en pipelines de agentes y razonamiento multi-paso, segun las capacidades del modelo base.
- Inferencia acelerada con vLLM, incluido prefix caching y KV cache en FP8 segun el ejemplo de la model card.
- Compatibilidad con kernels Marlin W4A16 (Ampere/Hopper), Blackwell y AMD ROCm.

## Casos de uso

- Despliegue en una unica GPU de consumo: con 9,44 GiB de pesos, el modelo cabe en tarjetas de 12-16 GB (por ejemplo RTX 5070/5080 o equivalentes), lo que permite servir un modelo de 14B en hardware domestico o de estacion de trabajo.
- Asistente de codigo local: el modelo base Qwen3-14B esta orientado a programacion y razonamiento; la cuantizacion permite ejecutarlo en un portatil o workstation con una GPU de 16 GB para autocompletado, explicacion de codigo y generacion de tests sin depender de la nube.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo (el ejemplo de vLLM configura 40960 tokens de longitud maxima) y soporte multilingue ingles/chino.
- Agentes con tool calling: integracion en pipelines que requieren llamadas a funciones y razonamiento multi-paso, con el modo think del modelo base para tareas complejas.
- Inferencia en servidores AMD: al ser un formato OCP MXFP4 compatible con ROCm, permite desplegar el modelo en aceleradores AMD MI350X/MI355X sin recompilar a otro formato propietario.
- Prototipado e investigacion: el checkpoint incluye SHA256SUMS y quantization-run.json, lo que facilita reproducir y auditar experimentos de cuantizacion en entornos academicos.
- Servicio con vLLM en produccion: el repositorio esta pensado para vllm serve con tensor-parallel-size 1, prefix caching y KV cache FP8, adecuado para APIs internas de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Tamano del checkpoint (safetensors) | 9,44 GiB (10,13 GB) |
| Reduccion frente a BF16 (27,51 GiB) | -65,7% |
| SQNR medio (MSE) | 18,910 dB |
| SQNR minimo | 18,29 dB |
| RMSE aproximado | 11,34% |
| Capas cuantizadas | 280 proyecciones lineales (6,54 GiB) |
| Tensores preservados en BF16 | 2,90 GiB (embed_tokens, lm_head, QK-Norms, RMSNorms) |

## Requisitos de hardware

- VRAM estimada para inferencia: 9,44 GiB de pesos mas KV cache; el ejemplo de la model card usa --gpu-memory-utilization 0.90 y KV cache en FP8, lo que encaja en una GPU de 12-16 GB.
- GPU recomendadas: NVIDIA Blackwell (RTX 50), Hopper/Ampere mediante Marlin W4A16 (A100, H100, RTX 30/40) y AMD ROCm (MI350X/MI355X).
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB (la model card menciona RTX 5090 y la hermana NVFP4 apunta a RTX 5070/5080).
- Opciones de despliegue: vLLM (libreria declarada del repo), con compressed-tensors; no se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano del checkpoint | SQNR | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IteraCompute/Qwen3-14B-MXFP4 | 14B (base Qwen3-14B) | No especificado (ejemplo vLLM: 40960) | 9,44 GiB | 18,910 dB | Apache-2.0 | Hugging Face, vLLM, Marlin, ROCm |
| IteraCompute/Qwen3-14B-NVFP4 | 14B (base Qwen3-14B) | No especificado | 9,82 GiB | 20,469 dB | Apache-2.0 | Hugging Face, orientado a NVIDIA Blackwell |
| Qwen/Qwen3-14B (BF16) | 14B | No especificado en esta ficha | 27,51 GiB | Referencia | Apache-2.0 | Hugging Face |

La diferencia clave entre MXFP4 y NVFP4 es la compatibilidad: MXFP4 usa group_size=32 con escalas E8M0 y funciona en NVIDIA y AMD, mientras que NVFP4 usa group_size=16 con escalas FP8-E4M3 y obtiene unos 1,5 dB mas de SQNR pero solo en Blackwell.

## Limitaciones y advertencias

- La cuantizacion introduce error numerico (SQNR medio 18,910 dB, RMSE aproximado del 11,34%), por lo que tareas sensibles a precision pueden degradarse respecto al BF16.
- No hay benchmarks publicados que cuantifiquen la perdida de calidad en tareas reales (MMLU, HumanEval, GSM8K); la evaluacion de fidelidad se limita a metricas de pesos.
- El recuento de parametros del repositorio figura sin verificar; no debe usarse para inferir VRAM.
- El contexto maximo real del modelo base no se detalla en la model card; el valor 40960 aparece solo como ejemplo de configuracion de vLLM.
- La licencia Apache-2.0 permite uso comercial, pero se heredan los sesgos y riesgos de alucinacion del modelo base Qwen3-14B, no evaluados en esta ficha.
- El soporte de idiomas declarado se centra en ingles y chino; el rendimiento en castellano no esta documentado.
- El despliegue depende de vLLM y compressed-tensors; no se documentan formatos alternativos como GGUF para llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Qwen3-14B-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Hermano NVFP4: https://huggingface.co/IteraCompute/Qwen3-14B-NVFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
