# IteraCompute/Qwen3-Next-80B-A3B-Instruct-NVFP4

## Resumen

IteraCompute/Qwen3-Next-80B-A3B-Instruct-NVFP4 es una cuantizacion NVFP4 (W4A16) del modelo Qwen/Qwen3-Next-80B-A3B-Instruct, un MoE hibrido de 80.000 millones de parametros totales con 3.000 millones activos, desarrollado originalmente por Qwen (Alibaba) y redistribuido por IteraCompute bajo licencia Apache 2.0. La arquitectura combina capas Gated DeltaNet (atencion lineal) con capas de atencion con compuerta y 512 expertos enrutados mas un experto compartido, con una longitud de contexto nativa de 256K tokens.

El objetivo de esta variante es reducir el peso del checkpoint de 151,49 GiB en BF16 a 48,01 GiB (un 68,3 % menos), permitiendo su despliegue en una sola GPU de 80 GB (H100/A100), en una RTX PRO 6000 Blackwell de 96 GB o en dos GPU de 32 GB. La cuantizacion afecta unicamente a las proyecciones de los expertos enrutados (NVFP4 E2M1 con group_size=16 y escalas FP8-E4M3), mientras que las capas de atencion hibrida, el experto compartido, los routers, las capas de decodificacion especulativa (MTP), los embeddings y la cabeza de salida se conservan en BF16 nativo.

Es relevante ahora porque permite servir un modelo frontera de categoria 80B-A3B con contexto de 256K en hardware de un solo nodo, algo impracticable con el checkpoint BF16 original, y porque se distribuye con verificacion de integridad (SHA256SUMS) y telemetria de fidelidad de cuantizacion (SQNR medio de 20,449 dB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 48 capas con Gated DeltaNet (linear_attn) y atencion con compuerta (self_attn), 512 expertos enrutados + 1 experto compartido, MTP para decodificacion especulativa |
| Parametros totales | 80B (etiqueta del modelo base; no verificado en esta ficha) |
| Parametros activos | 3B (etiqueta A3B del modelo base) |
| Longitud de contexto | 256K tokens (nativa, segun la model card) |
| Tipos de cuantizacion | NVFP4 (W4A16, E2M1, group_size=16, escalas FP8-E4M3) en proyecciones de expertos enrutados; BF16 nativo en atencion, experto compartido, routers, MTP, embeddings y lm_head |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 11 shards, 223.400 tensores, 48,01 GiB |

## Arquitectura y entrenamiento

El modelo base Qwen3-Next-80B-A3B-Instruct emplea una arquitectura hibrida que alterna capas de Gated DeltaNet (atencion lineal recurrente, con tensores `in_proj_qkvz`, `in_proj_ba`, `conv1d`, `A_log` y `dt_bias`) y capas de atencion con compuerta, junto con un bloque MoE de 512 expertos enrutados mas un experto compartido. Incluye tensores MTP (multi-token prediction) para decodificacion especulativa, lo que acelera la generacion autoregresiva. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

Esta variante NVFP4, producida por IteraCompute a partir del commit `9c7f2fbe84465e40164a94cc16cd30b6999b0cc7`, cuantiza exclusivamente las 73.728 proyecciones 2D de los expertos enrutados (48 capas x 512 expertos x gate_proj, up_proj y down_proj), que ocupan 40,50 GiB. El resto del checkpoint (7,48 GiB) se mantiene en BF16: todas las capas DeltaNet y de atencion, los 196 tensores del experto compartido y sus compuertas, los 48 routers MoE, los 1.553 tensores MTP, `embed_tokens` y `lm_head`. La fidelidad de la cuantizacion se reporta con un SQNR medio de 20,449 dB (minimo 20,40 dB, RMSE aproximado del 9,50 %). El artefacto se valida con un script de preflight estructural (`scripts/validate_artifact.py`) y sumas SHA256.

## Capacidades

- Generacion de texto conversacional y de proposito general en ingles, chino y otros idiomas.
- Razonamiento (etiquetas think) y resolucion de problemas de varios pasos.
- Generacion y comprension de codigo.
- Matematicas y calculo simbolico y numerico.
- Soporte de tool calling y function calling (heredado del modelo base Instruct).
- Flujos de agente y razonamiento multi-paso.
- Contexto largo de hasta 256K tokens gracias a la combinacion de atencion lineal y atencion con compuerta.
- Decodificacion especulativa mediante tensores MTP conservados en BF16.
- Capacidades multilingues (ingles, chino y multilingue).
- No se mencionan capacidades de vision ni de audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con historial extenso gracias a su ventana de 256K tokens, y el checkpoint NVFP4 permite servirlo en una sola GPU de 80 GB, reduciendo coste por instancia.
- Generacion de codigo en produccion: con soporte de tool calling y contexto largo, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de parches y explicacion de errores sobre repositorios completos.
- Agentes autonomos con muchas llamadas a herramientas: la decodificacion especulativa MTP y los 3B parametros activos reducen la latencia por token, lo que resulta adecuado para bucles de agente con muchas iteraciones.
- Analisis de documentos extensos: resumen, extraccion de entidades y preguntas y respuestas sobre contratos, informes o expedientes de hasta 256K tokens sin fragmentacion agresiva.
- Asistentes de investigacion en ingles y chino: traduccion, sintesis de literatura y comparacion de fuentes en entornos bilingues.
- Razonamiento matematico y analisis de datos: resolucion de problemas con cadenas de pensamiento (etiquetas think) para tareas de estadistica, algebra y verificacion de calculos.
- Despliegue on-premise con requisitos de privacidad: al caber en una H100 de 80 GB o una RTX PRO 6000 de 96 GB, es viable en infraestructura local sin exponer datos a APIs externas.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir el impacto de NVFP4 frente a BF16 o MXFP4 en tareas de codigo y razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica de calidad reportada es la fidelidad de cuantizacion: SQNR medio de 20,449 dB (minimo 20,40 dB) y RMSE aproximado del 9,50 % sobre las proyecciones cuantizadas. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de otras evaluaciones estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 48,01 GiB (51,55 GB). Con cache KV y overhead de runtime, se recomienda al menos 60-70 GB de VRAM para contexto largo; para contexto moderado, 1x 80 GB es suficiente.
- GPU recomendadas: 1x H100 80 GB, 1x A100 80 GB, 1x RTX PRO 6000 Blackwell 96 GB. Tambien se indica compatibilidad con 2x RTX 5090 de 32 GB o 2x GPU de 48 GB.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB ni en GPU consumer de 32 GB individuales; requiere al menos dos GPU de 32 GB.
- Opciones de despliegue: vLLM (libreria declarada en el repo, formato compressed-tensors NVFP4). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La decodificacion especulativa MTP y los 3B parametros activos deberian reducir la latencia por token frente a un modelo denso equivalente, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3-Next-80B-A3B-Instruct (BF16) | 80B totales, 3B activos | 256K | safetensors BF16, 151,49 GiB | Apache 2.0 | Hugging Face |
| IteraCompute/Qwen3-Next-80B-A3B-Instruct-NVFP4 | 80B totales, 3B activos | 256K | safetensors NVFP4, 48,01 GiB | Apache 2.0 | Hugging Face |
| IteraCompute/Qwen3-Next-80B-A3B-Instruct-MXFP4 | 80B totales, 3B activos | 256K | safetensors MXFP4, ~46,5 GiB | Apache 2.0 | Hugging Face |

La diferencia principal entre las tres variantes es el formato de cuantizacion y el hardware objetivo: BF16 requiere 2-4 GPU de 80 GB; NVFP4 reduce el peso un 68,3 % y habilita una sola GPU de 80-96 GB; MXFP4 ofrece un tamano ligeramente menor y compatibilidad con Blackwell, Marlin y AMD ROCm. No se dispone de datos de rendimiento comparativo en benchmarks entre las tres variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo entrenado principalmente en ingles y chino, el rendimiento en otros idiomas puede ser inferior.
- Riesgo de alucinacion: no se cuantifica; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en tareas factuales.
- Limitaciones de contexto o idioma: la ventana de 256K es nativa, pero el rendimiento efectivo en contextos muy largos no esta verificado en esta ficha. Los idiomas soportados declarados son ingles, chino y multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, con obligacion de mantener avisos de licencia y atribucion.
- Caveat de cuantizacion: la cuantizacion NVFP4 introduce perdida de precision (RMSE aproximado del 9,50 % en las proyecciones de expertos); no se han publicado evaluaciones que cuantifiquen la degradacion en tareas concretas frente al BF16.
- Compatibilidad de hardware: NVFP4 requiere kernels especificos (vLLM con compressed-tensors y soporte NVFP4); no funciona en GPU sin soporte de FP4 nativo o emulado.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; es una cuantizacion de terceros, no oficial de Qwen, por lo que la responsabilidad de validacion recae en el usuario.
- El recuento de parametros no esta verificado en esta ficha y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Qwen3-Next-80B-A3B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct
- Variante MXFP4: https://huggingface.co/IteraCompute/Qwen3-Next-80B-A3B-Instruct-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Sitio de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
