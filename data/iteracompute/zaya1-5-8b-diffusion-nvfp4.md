# IteraCompute/ZAYA1.5-8B-Diffusion-NVFP4

## Resumen

ZAYA1.5-8B-Diffusion-NVFP4 es una cuantizacion de precision mixta del modelo Zyphra/ZAYA1.5-8B-Diffusion, publicada por IteraCompute. El modelo base es un MoE autoespeculativo de difusion con 8.800 millones de parametros totales (1.300 millones activos) y 670 millones adicionales en cabezas de borrador de difusion, desarrollado por Zyphra bajo licencia Apache 2.0. Esta version reduce el peso del checkpoint de 17,72 GiB en BF16 a 6,94 GiB, un 60,9% menos, lo que permite ejecutarlo en una unica GPU Blackwell de 12-16 GB.

La relevancia de esta build radica en que mantiene en BF16 nativo los componentes sensibles de la arquitectura (cabezas de difusion, capas de atencion convolucional comprimida, routers MoE y embeddings del vocabulario de 262.272 tokens), mientras cuantiza a NVFP4 unicamente los 640 expertos enrutados de las 40 capas MoE. El resultado es un checkpoint listo para vLLM con decodificacion especulativa de difusion y soporte de tool calling, orientado a despliegues de un solo nodo en hardware consumer de gama alta.

La cuantizacion usa el formato NVFP4 (E2M1 con group_size=16), escalas FP8-E4M3 por bloque y escalas globales FP32 independientes por experto para gate y up. El checkpoint se construyo a partir del commit fijado 78515d407392a24f39c3791254ec3e149de85153 del modelo original, con validacion estructural y sumas SHA256 publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion convolucional comprimida (CCA) y cabezas de difusion autoespeculativas |
| Parametros totales | 8.800 millones (8,8B) mas 670 millones en cabezas de borrador de difusion |
| Parametros activos | 1.300 millones (1,3B) en el MoE |
| Longitud de contexto | 131.000 tokens (131K) |
| Tipos de cuantizacion | NVFP4 (E2M1, group_size=16) con escalas FP8-E4M3 y escalas globales FP32; W4A16; componentes sensibles en BF16/F32 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), listo para vLLM |

## Arquitectura y entrenamiento

El modelo base combina un transformer MoE con atencion convolucional comprimida (CCA) y un mecanismo de decodificacion especulativa basado en difusion. El MoE consta de 40 capas con 640 expertos enrutados en total (top-1 por capa) y 1.300 millones de parametros activos sobre 8.800 millones totales. Las cabezas de borrador de difusion (diffusion_output_layer y diffusion_markov_head) generan borradores de 7 tokens en un solo forward pass, que luego se aceptan mediante un criterio Markov. El vocabulario esta atado (tied) y tiene 262.272 entradas.

Esta build de IteraCompute no reentrena el modelo: cuantiza los 80 stacks FusedMoE 3D (1.280 slices de experto, 640 gate_up_proj y 640 down_proj) a NVFP4 y preserva byte a byte en BF16 nativo las 40 capas CCA, los 40 routers top-1, las cabezas de difusion (1,25 GiB) y los embeddings (1,00 GiB). La fidelidad de la cuantizacion se reporta con un SQNR medio de 20,465 dB (minimo 20,42 dB) sobre los expertos. No se dispone de informacion sobre el dataset de entrenamiento del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento y resolucion de tareas de ingenieria de software: el modelo base reporta 61,1% en SWE-bench Verified.
- Tool calling y function calling, segun los tags del repositorio.
- Razonamiento multi-paso orientado a agentes.
- Decodificacion especulativa de difusion integrada (borradores de 7 tokens por forward), que acelera la generacion sin modelo borrador externo.
- Contexto largo de 131K tokens para documentos extensos y conversaciones prolongadas.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Asistente de codigo en local: el modelo puede generar y revisar codigo en un unico GPU de 16 GB, con tool calling para invocar linters o ejecutar tests en un pipeline de CI/CD.
- Agente autonomo de resolucion de issues: con 61,1% en SWE-bench Verified, es adecuado para flujos de reparacion de bugs sobre repositorios, usando el contexto de 131K para cargar archivos y trazas relevantes.
- Atencion al cliente automatizada en ingles: la ventana de 131K permite mantener conversaciones multi-turno con historial extenso y documentacion de producto inyectada.
- Procesamiento de documentos largos: resumen y extraccion de informacion sobre contratos o informes de decenas de miles de tokens en una sola pasada.
- Despliegue en estaciones de trabajo con RTX 5090 o RTX 5080: al ocupar 6,94 GiB de pesos, deja margen amplio de KV cache (40 KiB por token en BF16) para servir varias peticiones concurrentes con vLLM.
- Prototipado de pipelines agente con tool calling: integracion en vLLM para exponer una API compatible con OpenAI y conectar herramientas externas en entornos de desarrollo.
- Evaluacion de tecnicas de decodificacion especulativa: la build conserva las cabezas de difusion en BF16, por lo que sirve para medir el impacto de la cuantizacion NVFP4 en la tasa de aceptacion de borradores.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| SWE-bench Verified (modelo base) | 61,1% |
| SQNR medio de expertos (esta build) | 20,465 dB |
| SQNR minimo de expertos (esta build) | 20,42 dB |
| Reduccion de peso vs BF16 | -60,9% (17,72 GiB a 6,94 GiB) |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otras pruebas estandar para esta cuantizacion concreta. El dato de SWE-bench Verified corresponde al modelo base BF16 segun la model card.

## Requisitos de hardware

- VRAM de pesos: 6,94 GiB (7,45 GB) para el checkpoint NVFP4 completo.
- VRAM adicional para KV cache: 40 KiB por token en BF16; con 131K tokens de contexto completo se necesitan aproximadamente 5,1 GiB solo de cache.
- GPU objetivo: NVIDIA Blackwell de 12-16 GB, en concreto RTX 5070, RTX 5070 Ti, RTX 5080 y RTX 5090; tambien B200 en entornos de datacenter.
- En tarjetas de 24-32 GB (RTX 4090, A100) el modelo cabe con holgura, aunque el formato NVFP4 esta optimizado para la generacion Blackwell.
- El modelo base en BF16 requiere 17,72 GiB solo de pesos y queda muy ajustado en tarjetas de 16 GB al asignar el KV cache de 131K.
- Despliegue: vLLM es la libreria soportada de forma nativa (library_name: vllm, formato compressed-tensors). No se indica soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| IteraCompute/ZAYA1.5-8B-Diffusion-NVFP4 | 8,8B totales / 1,3B activos | 131K | NVFP4 W4A16 | Apache 2.0 | 1x 12-16 GB Blackwell |
| Zyphra/ZAYA1.5-8B-Diffusion (BF16) | 8,8B totales / 1,3B activos | 131K | BF16 | Apache 2.0 | 24-32 GB |
| IteraCompute/ZAYA1.5-8B-Diffusion-MXFP4 | 8,8B totales / 1,3B activos | 131K | MXFP4 | Apache 2.0 | GPU con soporte MXFP4 |

La alternativa directa dentro del mismo ecosistema es la variante MXFP4 publicada por el mismo autor, pensada para hardware con soporte de ese formato. Frente al modelo base en BF16, esta build sacrifica precision en los expertos (SQNR medio de 20,465 dB) a cambio de un 60,9% menos de peso y la posibilidad de ejecutarse en una sola GPU consumer Blackwell. No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran otros idiomas.
- Riesgo de alucinacion inherente a los modelos generativos, sin datos especificos de mitigacion en la model card.
- La cuantizacion NVFP4 introduce error en los 640 expertos enrutados (SQNR medio de 20,465 dB); las cabezas de difusion, la atencion y los routers se conservan en BF16, pero el impacto exacto en calidad frente al BF16 no esta cuantificado con benchmarks en la informacion disponible.
- El formato NVFP4 esta orientado a GPU Blackwell; en generaciones anteriores el rendimiento puede degradarse o no estar soportado por el kernel de vLLM.
- El contexto de 131K exige reservar unos 5,1 GiB de KV cache en BF16, lo que reduce el margen en tarjetas de 12 GB.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones del modelo base y de las dependencias de vLLM y compressed-tensors en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad y con fecha de creacion de diciembre de 2026.
- El recuento de parametros figura como no verificado en los metadatos de Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/ZAYA1.5-8B-Diffusion-NVFP4
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Variante MXFP4: https://huggingface.co/IteraCompute/ZAYA1.5-8B-Diffusion-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- Repositorio de herramientas de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- IteraBot Desktop: https://iteracompute.com/harness/
