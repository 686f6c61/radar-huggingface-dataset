# IteraCompute/Qwen3-30B-A3B-MXFP4

## Resumen

IteraCompute/Qwen3-30B-A3B-MXFP4 es una cuantizacion en formato OCP MXFP4 del modelo Qwen/Qwen3-30B-A3B, un transformer MoE (mixture of experts) de Qwen con 30.000 millones de parametros totales y aproximadamente 3.300 millones activos por token, distribuidos en 48 capas y 128 expertos. El trabajo lo publica IteraCompute, un proyecto que genera cuantizaciones FP4 de modelos abiertos, y se distribuye bajo licencia Apache 2.0.

El objetivo de esta build es reducir el checkpoint BF16 original de 56,87 GiB a 17,22 GiB (un 69,7 % menos), de modo que el modelo quepa en una unica GPU de 24 GB. Para ello cuantiza a MXFP4 (grupo de 32 pesos, escalas E8M0 con busqueda MSE de tres candidatos) las 18.432 matrices de expertos enrutados, mientras mantiene en BF16 nativo la atencion (48 capas, 96 QK-Norms), los routers MoE, los embeddings y el lm_head.

Es relevante porque permite servir un modelo MoE de razonamiento de Qwen3 en hardware consumer y en aceleradores AMD ROCm, con compatibilidad con vLLM mediante Marlin W4A16 en Ampere/Hopper y kernels nativos en Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), 48 capas, 128 expertos |
| Parametros totales | ~30.000 millones (modelo base Qwen3-30B-A3B) |
| Parametros activos | ~3.300 millones |
| Longitud de contexto | 40.960 tokens (valor de `--max-model-len` sugerido en la model card); contexto nativo del base no disponible |
| Tipos de cuantizacion | MXFP4 (OCP MXFP4, group_size=32, escalas E8M0), W4A16 con Marlin; atencion, routers, embeddings y lm_head en BF16 |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato compressed-tensors), 4 shards, 37.299 tensores |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen3-30B-A3B, fijado al commit `ad44e777bcd18fa416d9da3bd8f70d33ebb85d39`. La arquitectura subyacente es un transformer MoE con 48 capas, 128 expertos por capa y unos 3.300 millones de parametros activos por token. La cuantizacion afecta exclusivamente a las 18.432 matrices de expertos enrutados (14,34 GiB), que pasan a MXFP4 con bloques de 32 pesos y escalas E8M0 seleccionadas mediante una busqueda MSE de tres candidatos (`{E_base - 1, E_base, E_base + 1}`). Los 2,87 GiB restantes (atencion, QK-Norms, routers `mlp.gate`, `embed_tokens` y `lm_head`) se conservan en BF16 nativo.

No se dispone de informacion sobre el entrenamiento del modelo base en la informacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF/DPO). La model card de esta cuantizacion solo documenta el proceso de cuantizacion, con verificacion estructural previa (`scripts/validate_artifact.py`), sumas SHA256 y un fichero `quantization-run.json`. El SQNR medio de las capas lineales cuantizadas es de 18,945 dB (minimo 17,61 dB, RMSE aproximado del 11,29 %).

## Capacidades

- Generacion de texto conversacional y razonamiento (el modelo base Qwen3 incluye modo de razonamiento con etiquetas think).
- Generacion de codigo y matematicas, heredadas del modelo base Qwen3-30B-A3B.
- Soporte multilingue, con enfasis en ingles y chino.
- Compatibilidad con vLLM para despliegue en produccion con prefix caching.
- Ejecucion en NVIDIA Blackwell, Hopper/Ampere (via Marlin W4A16) y AMD ROCm (MI350X/MI355X).
- No se documentan en la informacion disponible capacidades de vision, audio ni tool calling especificas de esta cuantizacion.

## Casos de uso

- Inferencia local en GPU consumer: el checkpoint de 17,22 GiB cabe en una unica GPU de 24 GB (RTX 3090/4090, RTX 5090), lo que permite ejecutar un MoE de 30B en estaciones de trabajo sin GPU de datacenter.
- Servicio de chat multi-turno con vLLM: con `--enable-prefix-caching` y `--max-model-len 40960`, el modelo puede gestionar conversaciones largas reutilizando prefijos compartidos en la cache KV.
- Razonamiento y generacion de codigo en entornos con presupuesto de VRAM limitado: al mantener la atencion y los routers en BF16, se preserva la fidelidad en las capas mas sensibles mientras los expertos ocupan menos memoria.
- Despliegue en aceleradores AMD: la compatibilidad con ROCm (MI350X/MI355X) permite servir el modelo en infraestructura AMD sin depender de kernels exclusivos de NVIDIA.
- Evaluacion comparativa de cuantizaciones: util para medir el impacto de MXFP4 frente a NVFP4 o BF16 en tareas de razonamiento, dado que IteraCompute publica tambien la variante NVFP4 con SQNR superior (20,455 dB).
- Pipelines de investigacion reproducibles: el repositorio incluye SHA256SUMS y quantization-run.json, lo que facilita verificar la integridad del checkpoint en entornos academicos o de auditoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad reportada es el SQNR de cuantizacion: 18,945 dB de media (minimo 17,61 dB, RMSE aproximado del 11,29 %) en las capas lineales cuantizadas.

## Requisitos de hardware

- VRAM estimada: 17,22 GiB de pesos en safetensors; con cache KV y overhead de vLLM, el despliegue practico se situa en una GPU de 24 GB.
- GPU recomendadas: RTX 5090 (Blackwell, kernels nativos MXFP4), RTX 3090/4090 y A100/H100 (via Marlin W4A16 en vLLM), AMD MI350X/MI355X (ROCm).
- Cabe en GPU consumer: si, en tarjetas de 24 GB o superiores.
- Opciones de despliegue: vLLM (libreria declarada en la model card); no se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCompute/Qwen3-30B-A3B-MXFP4 | 30B totales, 3,3B activos | 40.960 (config vLLM sugerida) | MXFP4 + BF16 atencion, 17,22 GiB | Apache 2.0 | Compatible NVIDIA y AMD ROCm, SQNR 18,945 dB |
| IteraCompute/Qwen3-30B-A3B-NVFP4 | 30B totales, 3,3B activos | no disponible | NVFP4, 18,07 GiB | Apache 2.0 | Solo NVIDIA Blackwell, SQNR 20,455 dB |
| Qwen/Qwen3-30B-A3B (BF16) | 30B totales, 3,3B activos | no disponible | BF16, 56,87 GiB | Apache 2.0 | Requiere 1x 80 GB o 2x 40-48 GB |

## Limitaciones y advertencias

- La cuantizacion MXFP4 introduce perdida de fidelidad en los expertos enrutados (SQNR medio de 18,945 dB, RMSE aproximado del 11,29 %); no se han publicado evaluaciones de tareas que cuantifiquen el impacto en calidad.
- El modelo base Qwen3-30B-A3B puede alucinar y presenta los sesgos habituales de los modelos entrenados principalmente en ingles y chino.
- La cobertura multilingue se limita a los idiomas del modelo base; no hay datos especificos para castellano.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse en su repositorio.
- El despliegue con vLLM requiere versiones con soporte de compressed-tensors y MXFP4; en Ampere/Hopper se depende de Marlin W4A16, con posible penalizacion de rendimiento frente a kernels nativos.
- El contexto maximo practico depende de la VRAM disponible para la cache KV; el valor de 40.960 tokens es una configuracion sugerida, no necesariamente el limite nativo del modelo.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de pesos o la VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Qwen3-30B-A3B-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Variante NVFP4: https://huggingface.co/IteraCompute/Qwen3-30B-A3B-NVFP4
- Coleccion de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
