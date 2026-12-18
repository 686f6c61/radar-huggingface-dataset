# IteraCompute/flint-MXFP4

## Resumen

IteraCompute/flint-MXFP4 es una cuantizacion en formato OCP MXFP4 del modelo RecursiveSI/flint, un MoE disperso de 40.000 millones de parametros totales con 2.500 millones de parametros activos y 49 capas (2 densas y 47 MoE dispersas), publicado por IteraCompute bajo licencia Apache-2.0. El checkpoint reduce el peso en BF16 de 74,11 GiB a 22,24 GiB, un ahorro del 70,0 %, manteniendo en BF16 nativo los modulos sensibles: todas las proyecciones de auto-atencion, los expertos compartidos, los routers MoE, los embeddings, el `lm_head` y las RMSNorm.

La cuantizacion emplea `compressed-tensors` con bloques de 32 pesos y escalas E8M0 seleccionadas mediante una busqueda MSE de tres candidatos por bloque, con una SQNR media de 19,027 dB en las proyecciones lineales. El resultado cabe en una unica GPU de 32 GB (RTX 5090 Blackwell) y es compatible con Marlin W4A16 en Ampere/Hopper y con AMD ROCm, lo que lo hace relevante para despliegues de un solo acelerador de modelos de razonamiento y codigo de gran tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (FlintForCausalLM, 49 capas: 2 densas y 47 MoE) |
| Parametros totales | 40B (40.000 millones) |
| Parametros activos | 2,5B (2.500 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (W4A16, group_size=32, escalas E8M0), BF16 nativo en modulos sensibles |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (5 shards, 72.836 tensores, 22,24 GiB) |

## Arquitectura y entrenamiento

El modelo base RecursiveSI/flint es un MoE disperso con 49 capas, de las cuales 2 son densas y 47 son capas MoE, con 36.243 matrices de expertos desplegadas. Incluye innovaciones como `self_attn.softmax_offset`, QK-Norms y expertos compartidos. La cuantizacion de IteraCompute conserva en BF16 nativo todas las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`), `softmax_offset`, `q_norm`, `k_norm`, los expertos compartidos (`mlp.shared_expert.*`), los routers (`mlp.gate`), los embeddings de 150K, el `lm_head` y todas las RMSNorm.

El proceso de cuantizacion se aplica sobre 36.102 proyecciones lineales 2D, cada una dividida en micro-bloques de 32 pesos, y para cada bloque se busca entre tres escalas E8M0 candidatas (`E_base - 1`, `E_base`, `E_base + 1`) la que minimiza el error cuadratico medio. La SQNR media resultante es de 19,027 dB, con un minimo de 17,20 dB y un RMSE aproximado del 11,19 %. El artefacto se construyo desde el commit fijado `2a247be0c0aec895ccb0ac7ca92229ec6df37288` mediante cuantizacion en streaming, con preflight estructural (`scripts/validate_artifact.py`), `SHA256SUMS` y `quantization-run.json`. No se dispone de informacion sobre los datos de entrenamiento ni sobre el proceso de alineacion del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, chino y otros idiomas.
- Razonamiento y resolucion de problemas, etiquetado por el autor como modelo de razonamiento.
- Generacion de codigo.
- Enrutamiento disperso MoE con expertos compartidos y routers preservados en BF16.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Modo de pensamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en local: con 2,5B de parametros activos y 22,24 GiB de pesos, el modelo puede servir autocompletado y generacion de codigo en una unica RTX 5090, evitando el coste de API y manteniendo el codigo dentro de la infraestructura propia.
- Razonamiento y analisis tecnico de documentos: el caracter de modelo de razonamiento del base permite tareas de analisis multi-paso; la ventana de contexto no esta publicada, por lo que conviene validarla antes de usarlo con documentos extensos.
- Atencion al cliente multilingue: soporta ingles y chino, lo que encaja en entornos de soporte bilingue; su despliegue en una sola GPU reduce el coste por instancia.
- Despliegue en hardware AMD: la compatibilidad con ROCm permite ejecutar el modelo en GPUs AMD con 32 GB o mas, una opcion poco habitual en modelos de este tamano.
- Servicio de inferencia con vLLM: el checkpoint esta empaquetado para vLLM con `compressed-tensors`, lo que facilita su integracion en servidores de inferencia existentes con tensor parallelism y batching continuo.
- Prototipado e investigacion en cuantizacion: el repositorio incluye scripts de validacion, `SHA256SUMS` y el registro de cuantizacion, util para reproducir y comparar tecnicas MXFP4 frente a NVFP4.
- Evaluacion de modelos MoE dispersos en estaciones de trabajo: al reducir el requisito de memoria de 74,11 GiB a 22,24 GiB, permite estudiar el comportamiento de un MoE de 40B en un solo equipo consumer de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento de la cuantizacion son la SQNR media de 19,027 dB (minimo 17,20 dB) y un RMSE aproximado del 11,19 % en las proyecciones lineales.

## Requisitos de hardware

- VRAM estimada para inferencia: 22,24 GiB de pesos en MXFP4; con overhead de KV cache y activaciones, se recomienda una GPU de 32 GB o superior.
- GPU recomendadas: 1x RTX 5090 de 32 GB (Blackwell), GPU AMD con ROCm y 32 GB o mas; en Ampere/Hopper se usa el kernel Marlin W4A16.
- Cabe en GPU consumer: si, en RTX 5090 de 32 GB; no cabe en GPUs de 24 GB sin reducir contexto o usar offloading.
- Opciones de despliegue: vLLM con `compressed-tensors` (soporte nativo del checkpoint), kernels Marlin W4A16 en NVIDIA y ROCm en AMD. No se mencionan llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | SQNR | Licencia | Hardware objetivo |
|---|---|---|---|---|---|---|
| RecursiveSI/flint (BF16) | 40B totales / 2,5B activos | no disponible | 74,11 GiB | referencia | Apache-2.0 | 1-2x A100/H100 de 80 GB |
| IteraCompute/flint-MXFP4 | 40B totales / 2,5B activos | no disponible | 22,24 GiB | 19,027 dB | Apache-2.0 | 1x RTX 5090 de 32 GB, ROCm |
| IteraCompute/flint-NVFP4 | 40B totales / 2,5B activos | no disponible | 23,35 GiB | 20,435 dB | Apache-2.0 | 1x RTX 5090 de 32 GB o L40S de 48 GB |

La version MXFP4 prioriza la portabilidad entre NVIDIA (Blackwell, Hopper y Ampere via Marlin) y AMD ROCm, mientras que la NVFP4 ofrece mayor fidelidad en Blackwell a costa de un formato menos universal.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision: SQNR media de 19,027 dB y minima de 17,20 dB, con un RMSE aproximado del 11,19 % en las proyecciones lineales; puede degradar tareas sensibles a precision numerica.
- No se han publicado resultados de benchmarks del modelo cuantizado, por lo que no hay evidencia publica de la degradacion frente al BF16 en tareas concretas.
- La longitud de contexto no esta documentada en la informacion disponible.
- Los idiomas declarados son ingles, chino y multilingue; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion: no se dispone de evaluaciones especificas del autor; es un riesgo inherente a los modelos de lenguaje.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base RecursiveSI/flint.
- El checkpoint depende de vLLM y de kernels especificos (Marlin, ROCm) para un rendimiento correcto; en otros runtimes la compatibilidad no esta garantizada.
- El modelo tiene 0 descargas y 0 likes en el momento de la informacion, por lo que carece de validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/flint-MXFP4
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Version NVFP4: https://huggingface.co/IteraCompute/flint-NVFP4
- Coleccion de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
