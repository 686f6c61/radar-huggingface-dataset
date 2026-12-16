# IteraCompute/Qwen3-14B-NVFP4

## Resumen

IteraCompute/Qwen3-14B-NVFP4 es una cuantizacion en NVFP4 (formato de 4 bits de punto flotante con microscaling) del modelo base Qwen/Qwen3-14B de Alibaba Qwen, publicada por IteraCompute. El objetivo es reducir el peso del checkpoint de 27,51 GiB en BF16 a 9,82 GiB (-64,3 %), de modo que un modelo de 14.000 millones de parametros pueda servirse en una unica GPU de 12-16 GB (RTX 5070, RTX 5080, RTX 4080, L4), algo inviable con el checkpoint original, que requiere 40-48 GB.

La cuantizacion emplea el formato NVFP4 E2M1 con `group_size=16` y escalas FP8-E4M3 por bloque, aplicado a las 280 proyecciones lineales densas de las 40 capas del transformer. Las capas sensibles (embed_tokens y lm_head sin atar, las 80 QK-Norms y las 81 RMSNorms) se mantienen en BF16 nativo para preservar el cambio entre modo thinking y no-thinking y la estabilidad del tool calling. El modelo se distribuye bajo licencia Apache-2.0 y esta pensado para despliegue con vLLM sobre hardware NVIDIA Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM), 40 capas, hidden_size=5120, intermediate_size=17408 |
| Parametros totales | 14B (modelo base Qwen3-14B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (W4A16), E2M1 con group_size=16 y escalas FP8-E4M3 por bloque; capas sensibles en BF16 nativo |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato compressed-tensors), 3 shards, 1.003 tensores |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint Qwen/Qwen3-14B (commit fijado `40c069824f4251a91eefaf281ebe4c544efd3e18`), no un modelo entrenado desde cero. La arquitectura subyacente es un transformer decoder-only denso de 40 capas con hidden_size de 5120 e intermediate_size de 17408, con atencion con QK-Norm en las 80 proyecciones q_norm/k_norm.

La cuantizacion convierte las 280 proyecciones lineales densas (6,92 GiB) a NVFP4 con escalas FP8-E4M3 por bloque de 16 elementos, con `weight_global_scale` co-fusionada e identica bit a bit para los pares gate_proj/up_proj y q_proj/k_proj/v_proj. Los 2,90 GiB restantes corresponden a embed_tokens, lm_head, QK-Norms y RMSNorms mantenidos en BF16. La fidelidad medida es de 20,469 dB de SQNR medio (minimo 20,41 dB, RMSE aproximado del 9,47 %). El pipeline de cuantizacion es abierto y verificable, con `SHA256SUMS`, `quantization-run.json` y un script de preflight estructural (`scripts/validate_artifact.py`).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation).
- Razonamiento con modo thinking y no-thinking, segun las etiquetas think del modelo base.
- Generacion de codigo.
- Soporte de tool calling y function calling, preservado al mantener las capas sensibles en BF16.
- Capacidades multilingues, con enfasis en ingles y chino.
- Integracion nativa con vLLM mediante el formato compressed-tensors.

## Casos de uso

- Despliegue en estacion de trabajo con GPU de consumo: el checkpoint de 9,82 GiB cabe en una RTX 4080, RTX 5070 o RTX 5080 de 12-16 GB con margen para cache KV, permitiendo servir un modelo de 14B en local sin infraestructura de datacenter.
- Asistente de codigo en IDE o CLI: el modelo base Qwen3-14B destaca en generacion de codigo y el formato NVFP4 reduce el coste de memoria, lo que facilita ejecutarlo junto a otras herramientas en una sola GPU.
- Agentes con tool calling: la preservacion en BF16 de QK-Norms y RMSNorms busca mantener estable el function calling en flujos de varios pasos, adecuado para agentes que consultan APIs.
- Razonamiento con modo thinking en servidores de inferencia: vLLM sirve el checkpoint con tensor-parallel-size 1, util para equipos que quieren un endpoint interno de razonamiento sin GPUs A100/H100.
- Evaluacion comparativa de cuantizacion: al publicar SQNR, SHA256SUMS y el pipeline, sirve como referencia para medir la perdida de calidad de NVFP4 frente a BF16 en tareas de codigo y razonamiento.
- Prototipado de productos multilingues en ingles y chino: el soporte de ambos idiomas permite construir asistentes o generadores de contenido para mercados anglofono y sinofono con un unico checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad reportada es la fidelidad de cuantizacion: SQNR medio de 20,469 dB (minimo 20,41 dB) y RMSE aproximado del 9,47 % en las proyecciones lineales.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,82 GiB de pesos (10,54 GB) mas cache KV; el autor indica que cabe en una GPU de 12-16 GB.
- GPU recomendadas: NVIDIA Blackwell (RTX 5070, RTX 5080, RTX 5090, B200) para aprovechar NVFP4 nativo; el autor menciona tambien RTX 4080 y L4 como tier de 12-16 GB.
- Cabe en GPU de consumo: si, en RTX 4080, RTX 5070 y RTX 5080; no se indica compatibilidad con GPUs AMD para esta variante NVFP4 (la hermana MXFP4 si menciona ROCm).
- Opciones de despliegue: vLLM (libreria declarada, con `--tensor-parallel-size 1`); no se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen/Qwen3-14B (BF16) | 14B | BF16, 27,51 GiB | No disponible | Apache-2.0 | Referencia de calidad; requiere 40-48 GB o 2x24 GB |
| IteraCompute/Qwen3-14B-NVFP4 | 14B | NVFP4 W4A16, 9,82 GiB | No disponible | Apache-2.0 | SQNR 20,469 dB; orientado a Blackwell |
| IteraCompute/Qwen3-14B-MXFP4 | 14B | MXFP4, 9,44 GiB | No disponible | Apache-2.0 | SQNR 18,910 dB; compatible con Hopper/Ampere Marlin y AMD ROCm |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision (RMSE aproximado del 9,47 % en proyecciones lineales); no se han publicado evaluaciones de tareas que cuantifiquen el impacto real en razonamiento o codigo.
- El formato NVFP4 esta orientado a hardware NVIDIA Blackwell; en GPUs anteriores la aceleracion puede no aprovecharse y la variante MXFP4 es la alternativa indicada por el autor.
- Riesgo de alucinacion heredado del modelo base Qwen3-14B; la cuantizacion no lo mitiga.
- La longitud de contexto no se especifica en la ficha; debe consultarse la model card de Qwen/Qwen3-14B antes de disenar aplicaciones con ventanas largas.
- El soporte multilingue se declara para ingles y chino; el rendimiento en castellano no esta documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- El recuento de parametros no esta verificado por la plataforma; el tamano de 14B procede del modelo base declarado.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-14B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Qwen3-14B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante MXFP4: https://huggingface.co/IteraCompute/Qwen3-14B-MXFP4
- Coleccion de modelos FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Pipeline de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
