# IteraCompute/Qwen3-30B-A3B-MXFP4

## Resumen

IteraCompute/Qwen3-30B-A3B-MXFP4 es una cuantizacion de Qwen3-30B-A3B, un modelo Mixture-of-Experts (MoE) de Qwen con 30B parametros totales y 3,3B activos por token, distribuido en 48 capas con 128 expertos. El modelo base esta bajo licencia Apache-2.0 y esta orientado a generacion de texto, razonamiento y conversacion multilingue (ingles, chino y otros idiomas).

La aportacion de IteraCompute es un empaquetado en formato OCP MXFP4 (E8M0, group_size=32) que reduce el checkpoint de 56,87 GiB en BF16 a 17,22 GiB (-69,7%), manteniendo en BF16 nativo las capas de atencion, los routers MoE, las QK-Norms y los embeddings. El resultado cabe en una sola GPU de 24 GB, lo que amplia de forma notable el acceso al modelo en hardware de consumo y en aceleradores AMD ROCm.

Es relevante ahora porque combina un modelo MoE con razonamiento de Qwen3 con una cuantizacion de 4 bits por bloque de 32 pesos que funciona en vLLM via Marlin W4A16 (Ampere, Hopper y Blackwell) y en ROCm, con verificacion estructural y checksums SHA256 publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), 48 capas, 128 expertos enrutados |
| Parametros totales | 30B (modelo base Qwen3-30B-A3B) |
| Parametros activos | 3,3B por token |
| Longitud de contexto | 40.960 tokens configurados en el ejemplo de despliegue con vLLM |
| Tipos de cuantizacion | OCP MXFP4 (E8M0, group_size=32) en matrices de expertos; BF16 nativo en atencion, routers, QK-Norms, embeddings y lm_head; W4A16 con kernels Marlin |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, 37.299 tensores), compatible con compressed-tensors y vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen con 48 capas y 128 expertos enrutados, con 3,3B parametros activos de un total de 30B. La cuantizacion de IteraCompute convierte exclusivamente las 18.432 matrices de expertos enrutados a MXFP4 (14,34 GiB), dejando 2,87 GiB en BF16 para atencion, routers, embeddings y normalizacion.

El proceso de cuantizacion emplea una busqueda MSE por bloque de 32 pesos sobre tres candidatos de exponente E8M0 (`E_base - 1`, `E_base`, `E_base + 1`), alcanzando un SQNR medio de 18,945 dB (minimo 17,61 dB, RMSE aproximado del 11,29%). El checkpoint se construyo desde el commit fijado `ad44e777bcd18fa416d9da3bd8f70d33ebb85d39` con verificacion estructural previa (`scripts/validate_artifact.py`), `SHA256SUMS` bit-exacto y registro `quantization-run.json`.

## Capacidades

- Generacion de texto y razonamiento, heredados del modelo base Qwen3-30B-A3B.
- Modo de razonamiento con etiquetas think, segun la model card del modelo base.
- Capacidades conversacionales multi-turno.
- Soporte multilingue con enfasis en ingles y chino.
- Al ser una cuantizacion del modelo base, no anade capacidades nuevas; conserva las del original en la medida en que la cuantizacion las preserva.
- No se documenta soporte de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue en una sola GPU de 24 GB: el checkpoint de 17,22 GiB permite servir Qwen3-30B-A3B en tarjetas como RTX 3090/4090 o RTX 5090 con vLLM y `--gpu-memory-utilization` ajustado, sin necesidad de configuraciones multi-GPU.
- Inferencia local con razonamiento: el modelo conserva el modo de razonamiento de Qwen3 y puede ejecutarse en estaciones de trabajo con una unica GPU consumer, util para prototipos de agentes y analisis de texto.
- Servicio de generacion de texto en vLLM: con `--enable-prefix-caching` y `--max-model-len 40960`, es adecuado para cargas con prompts repetidos o contextos largos en entornos de desarrollo y pruebas.
- Evaluacion comparativa de cuantizaciones: al publicar SQNR, layout exacto y checksums, sirve como referencia para medir la perdida de fidelidad frente a BF16 o frente a la variante NVFP4 del mismo autor.
- Despliegue en aceleradores AMD: la compatibilidad ROCm (MI350X/MI355X) permite usar el modelo en infraestructura AMD sin recompilar a otro formato.
- Investigacion sobre cuantizacion MXFP4: el artefacto documenta la busqueda MSE por bloque E8M0 y el reparto BF16/FP4, lo que lo hace util como caso de estudio reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio (lineal) | 18,945 dB |
| SQNR minimo | 17,61 dB |
| RMSE aproximado | 11,29% |
| Tamano del checkpoint | 17,22 GiB (18,49 GB) |
| Reduccion frente a BF16 | -69,7% (56,87 GiB) |
| Matrices de expertos cuantizadas | 18.432 |
| Tensores totales | 37.299 en 4 shards |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 17,22 GiB; con overhead de vLLM y cache KV para 40.960 tokens, el autor indica que cabe en una GPU de 24 GB.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090), Hopper/Ampere con kernels Marlin W4A16 (A100, H100, RTX 30/40), y AMD ROCm (MI350X/MI355X).
- Cabe en GPU consumer: si, en tarjetas de 24 GB o superiores (RTX 3090, RTX 4090, RTX 5090).
- Opciones de despliegue: vLLM con `compressed-tensors` y Marlin W4A16; no se documentan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano checkpoint | SQNR | Licencia | Despliegue |
|---|---|---|---|---|---|---|
| IteraCompute/Qwen3-30B-A3B-MXFP4 | 30B totales, 3,3B activos | 40.960 (config vLLM) | 17,22 GiB | 18,945 dB | Apache-2.0 | 1x 24 GB, NVIDIA + AMD ROCm |
| IteraCompute/Qwen3-30B-A3B-NVFP4 | 30B totales, 3,3B activos | no disponible | 18,07 GiB | 20,455 dB | Apache-2.0 | 1x 24-32 GB RTX 5090 |
| Qwen/Qwen3-30B-A3B (BF16) | 30B totales, 3,3B activos | no disponible | 56,87 GiB | referencia | Apache-2.0 | 1x 80 GB o 2x 40-48 GB |

La variante MXFP4 prioriza compatibilidad amplia (NVIDIA y AMD) y menor huella; la NVFP4 ofrece mayor fidelidad (group_size=16 con escalas FP8-E4M3) pero requiere Blackwell.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: SQNR medio de 18,945 dB y RMSE aproximado del 11,29% en las matrices de expertos; no hay evaluaciones de calidad downstream publicadas.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion puede amplificarlo en tareas sensibles.
- El contexto maximo practico depende de la VRAM disponible; el ejemplo de vLLM usa 40.960 tokens, pero en 24 GB habra que reducir `--max-model-len` o la utilizacion de memoria.
- Idiomas documentados limitados a ingles, chino y multilingue generico; el rendimiento en castellano no esta verificado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-30B-A3B debe cumplir sus propios terminos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validacion comunitaria.
- El soporte depende de kernels Marlin W4A16 en vLLM; otras herramientas de inferencia no estan documentadas.
- El recuento de parametros figura como no verificado en los metadatos de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Qwen3-30B-A3B-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Variante NVFP4: https://huggingface.co/IteraCompute/Qwen3-30B-A3B-NVFP4
- Coleccion de modelos FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
