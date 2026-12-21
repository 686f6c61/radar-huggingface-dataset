# IteraCompute/Qwen3-Next-80B-A3B-Instruct-NVFP4

## Resumen

IteraCompute/Qwen3-Next-80B-A3B-Instruct-NVFP4 es una version cuantizada en NVFP4 (W4A16) del modelo Qwen/Qwen3-Next-80B-A3B-Instruct, un MoE hibrido de 80.000 millones de parametros totales y 3.000 millones activos desarrollado por Qwen (Alibaba). IteraCompute, un tercero independiente, produce esta build de precision mixta con el formato `compressed-tensors` de vLLM, orientada a despliegue en una sola GPU de 80 GB o 96 GB.

El modelo base combina capas Gated DeltaNet (atencion lineal) con capas de atencion completa, 48 capas, 512 expertos enrutados mas un experto compartido y una ventana de contexto nativa de 256K. La cuantizacion reduce el checkpoint de 151,49 GiB en BF16 a 48,01 GiB (-68,3%), manteniendo en BF16 nativo las capas de atencion hibrida, los expertos compartidos, los routers, el modulo MTP (multi-token prediction) y los embeddings.

La relevancia de esta build radica en que permite servir un MoE frontier de 80B con 3B activos en hardware de una sola GPU, algo inviable con el checkpoint BF16 original que requiere 2-4 GPU de 80 GB. La licencia Apache-2.0 y la trazabilidad del proceso de cuantizacion (commit fijado, SHA256SUMS, `quantization-run.json`) facilitan su adopcion en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated DeltaNet (atencion lineal) + atencion completa, con MTP (multi-token prediction) |
| Parametros totales | 80B (80.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 256K tokens (nativa) |
| Tipos de cuantizacion | NVFP4 E2M1 con group_size=16 y escalas FP8-E4M3 por bloque (W4A16); capas de atencion, routers, expertos compartidos y MTP en BF16 |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (11 shards, 223.400 tensores, 48,01 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen3-Next-80B-A3B-Instruct es un transformer hibrido de 48 capas que alterna capas Gated DeltaNet (atencion lineal recurrente) con capas de atencion completa, lo que permite manejar contextos de 256K tokens con coste computacional subcuadratico en las capas lineales. El bloque MoE contiene 512 expertos enrutados mas un experto compartido, con solo 3B parametros activos por token. Incluye un modulo MTP (multi-token prediction) para decodificacion especulativa.

La build NVFP4 de IteraCompute cuantiza los 73.728 tensores 2D de proyecciones de expertos enrutados (48 capas x 512 expertos x {gate_proj, up_proj, down_proj}) a NVFP4 E2M1 con group_size=16 y escalas FP8-E4M3 por bloque, con un `weight_global_scale` co-fusionado bit-identico. El resto de componentes se preserva en BF16 nativo: las 48 capas de DeltaNet y atencion (incluyendo `in_proj_qkvz`, `in_proj_ba`, `conv1d`, `A_log`, `dt_bias`), los 196 tensores de expertos compartidos y gates, los 48 routers MoE, los 1.553 tensores del modulo MTP, `embed_tokens` y `lm_head`. El proceso se ejecuto desde el commit fijado `9c7f2fbe84465e40164a94cc16cd30b6999b0cc7` con validacion estructural y sumas SHA256.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base, ya que la model card proporcionada corresponde unicamente a la cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles, chino y otros idiomas.
- Razonamiento (etiquetas think) y resolucion de problemas multi-paso.
- Generacion y comprension de codigo, segun los tags del modelo.
- Matematicas y tareas de logica.
- Soporte de tool calling y function calling (heredado del modelo base instruct).
- Capacidades de agente y razonamiento multi-paso.
- Contexto largo de 256K tokens para documentos extensos y conversaciones multi-turno.
- Decodificacion especulativa mediante el modulo MTP preservado en BF16.
- Capacidades multilingues (el modelo base de Qwen soporta multiples idiomas, aunque la model card solo declara en, zh y multilingue).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (256K tokens) gracias a su ventana nativa, manteniendo el historial completo de interacciones sin truncamiento.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o asistencia en refactorizacion, con solo 3B parametros activos por token que reducen el coste de inferencia.
- Analisis de documentos extensos: la ventana de 256K permite procesar contratos, informes o bases de codigo completas en una sola pasada, util en entornos legales, financieros o de auditoria.
- Despliegue en una sola GPU: al ocupar 48,01 GiB, cabe en una H100 de 80 GB o una RTX PRO 6000 de 96 GB, lo que permite servir un MoE de 80B en infraestructura de un solo nodo sin necesitar multiples GPU.
- Agentes autonomos: el soporte de tool calling y razonamiento multi-paso lo hace adecuado para agentes que orquestan APIs, ejecutan tareas en varios pasos o interactuan con entornos externos.
- Razonamiento asistido con modo think: para tareas de matematicas, logica o planificacion donde se requiere una cadena de razonamiento explicita antes de la respuesta final.
- Prototipado e investigacion: la licencia Apache-2.0 y la trazabilidad del proceso de cuantizacion permiten usar el modelo en experimentos academicos y comerciales sin restricciones de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de la cuantizacion: SQNR medio de 20,449 dB (minimo 20,40 dB) y RMSE aproximado del 9,50% sobre las proyecciones de expertos cuantizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: 48,01 GiB de pesos (51,55 GB) mas overhead de KV cache y activaciones; el checkpoint BF16 original ocupa 151,49 GiB.
- GPU recomendadas: 1x H100 80 GB, 1x A100 80 GB, 1x RTX PRO 6000 Blackwell 96 GB.
- Configuraciones alternativas: 2x RTX 5090 de 32 GB o 2x GPU de 48 GB.
- No cabe en GPU consumer de 24 GB (RTX 4090) sin cuantizacion adicional o descarga a CPU.
- Opciones de despliegue: vLLM (libreria declarada, formato `compressed-tensors`), con soporte para NVFP4 en Blackwell y H100. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tamanio checkpoint | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3-Next-80B-A3B-Instruct (BF16) | 80B totales / 3B activos | 256K | Apache-2.0 | 151,49 GiB | Hugging Face |
| IteraCompute/Qwen3-Next-80B-A3B-Instruct-NVFP4 (este) | 80B totales / 3B activos | 256K | Apache-2.0 | 48,01 GiB | Hugging Face |
| IteraCompute/Qwen3-Next-80B-A3B-Instruct-MXFP4 | 80B totales / 3B activos | 256K | Apache-2.0 | 45,75 GiB | Hugging Face |

La build NVFP4 ofrece mayor fidelidad de cuantizacion (20,449 dB SQNR frente a 19,030 dB del MXFP4) a cambio de un checkpoint ligeramente mayor. La build MXFP4 es compatible con Blackwell, Marlin y AMD ROCm, mientras que NVFP4 esta orientada a H100 y Blackwell.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de precision (RMSE aproximado del 9,50% en las proyecciones de expertos); puede degradar tareas sensibles a precision numerica.
- No se han publicado evaluaciones de benchmarks del modelo cuantizado, por lo que el impacto real en tareas de razonamiento, codigo o matematicas no esta cuantificado.
- El modelo base puede presentar sesgos y alucinaciones propios de los LLM; la cuantizacion no los elimina.
- La model card solo declara soporte para ingles, chino y multilingue; el rendimiento en otros idiomas no esta verificado.
- El despliegue requiere vLLM con soporte de `compressed-tensors` y NVFP4; no hay confirmacion de compatibilidad con llama.cpp, Ollama u otros motores.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen puede tener condiciones adicionales que conviene revisar antes de produccion.
- El modelo cuantizado tiene solo 62 descargas y 0 likes en el momento de la ficha, lo que indica poca validacion comunitaria.
- El recuento de parametros no esta verificado por la plataforma; no se deben inferir tamanos de pesos o VRAM a partir de el.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/IteraCompute/Qwen3-Next-80B-A3B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct
- Build hermana MXFP4: https://huggingface.co/IteraCompute/Qwen3-Next-80B-A3B-Instruct-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
