# IteraCompute/Qwen3-30B-A3B-Instruct-2507-MXFP4

## Resumen

IteraCompute/Qwen3-30B-A3B-Instruct-2507-MXFP4 es una cuantizacion en formato OCP MXFP4 del modelo Qwen/Qwen3-30B-A3B-Instruct-2507, un transformer MoE de 30.000 millones de parametros totales y 3.300 millones activos, con ventana de contexto nativa de 256K. Lo publica IteraCompute y reduce el checkpoint original en BF16 de 56,87 GiB a 17,22 GiB (un 69,7 % menos), lo que permite desplegar el modelo en una unica GPU de 24 GB.

La cuantizacion aplica bloques de 32 pesos con escalas E8M0 seleccionadas mediante busqueda MSE de tres candidatos, alcanzando un SQNR medio de 18,947 dB (minimo de 17,56 dB) en las 18.432 proyecciones lineales. Las capas sensibles —las 48 capas de self-attention, los 96 QK-Norms, los 48 routers MoE, los embeddings, el lm_head y los RMSNorms— se mantienen en BF16 nativo para preservar el rendimiento en contexto largo.

Es relevante porque demuestra que un MoE de 30B con contexto de 256K puede ejecutarse en GPUs de consumo y en aceleradores AMD ROCm sin reentrenamiento, manteniendo la licencia Apache 2.0 del modelo base y ofreciendo compatibilidad con vLLM, Marlin W4A16 y Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3MoeForCausalLM), 48 capas, 128 expertos enrutados, GQA con QK-Norm |
| Parametros totales | 30B (30.000 millones) |
| Parametros activos | 3,3B |
| Longitud de contexto | 256K tokens (nativo) |
| Tipos de cuantizacion | MXFP4 (OCP MXFP4, group_size=32, escalas E8M0), W4A16, BF16 nativo en modulos sensibles |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 37.299 tensores, 18,5 GB en repo) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 48 capas y 128 expertos enrutados por capa, de los cuales se activan 3,3B parametros por token. Emplea atencion de tipo GQA con QK-Norm y soporta de forma nativa una ventana de contexto de 256K tokens. El checkpoint cuantizado conserva en BF16 nativo todas las proyecciones de self-attention (q, k, v, o), los 96 QK-Norms, los 48 routers MoE, los embeddings no atados, el lm_head y todos los RMSNorms.

La cuantizacion se realizo mediante streaming desde el commit fijado `0d7cf23991f47feeb3a57ecb4c9cee8ea4a17bfe` del modelo base. Cada microbloque de 32 pesos en las 18.432 proyecciones lineales 2D busca entre tres escalas E8M0 candidatas (E_base - 1, E_base, E_base + 1) minimizando el error cuadratico medio, con un RMSE aproximado del 11,29 %. El artefacto incluye `SHA256SUMS` y `quantization-run.json` para verificacion estructural. No se dispone de informacion sobre los datos de entrenamiento del modelo base en la documentacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles, chino y otros idiomas.
- Razonamiento y resolucion de problemas de varios pasos.
- Generacion y comprension de codigo (etiqueta `coding` en el modelo).
- Contexto largo de hasta 256K tokens, con atencion preservada en BF16 para mantener la recall.
- Modo instructivo optimizado para instrucciones y conversacion.
- Soporte de tool calling y function calling heredado del modelo base Qwen3 (no detallado en la model card de la cuantizacion).
- Capacidades de agente y razonamiento multi-paso (heredadas del modelo base).
- Capacidades multilingues.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales extensos gracias a su ventana de 256K tokens, y su tamano de 17,22 GiB permite desplegarlo en una sola GPU de 24 GB en produccion.
- Generacion de codigo en produccion: el modelo base esta etiquetado como `coding` y soporta tool calling, por lo que puede integrarse en pipelines de CI/CD para revision, generacion y correccion de codigo.
- Analisis de documentos extensos: con 256K tokens de contexto, puede procesar contratos, informes tecnicos o bases de codigo completas en una sola pasada sin fragmentacion.
- Asistentes de investigacion con razonamiento multi-paso: el modelo puede encadenar consultas, analizar resultados intermedios y sintetizar conclusiones en tareas de investigacion.
- Despliegue en infraestructura AMD ROCm: la cuantizacion MXFP4 es compatible con ROCm, lo que permite ejecutar el modelo en GPUs AMD sin depender exclusivamente de NVIDIA.
- Servicio de inferencia de bajo coste en GPU de consumo: al caber en una RTX 4090 o RTX 5090 (24-32 GB), es adecuado para prototipado, demos y entornos de desarrollo con presupuesto limitado.
- Traduccion y procesamiento multilingue: soporta ingles, chino y otros idiomas, util para aplicaciones de traduccion o atencion multilingue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo reporta metricas de fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio (lineal) | 18,947 dB |
| SQNR minimo | 17,56 dB |
| RMSE aproximado | 11,29 % |
| Tamano del checkpoint | 17,22 GiB (18,49 GB) |
| Reduccion frente a BF16 | -69,7 % (desde 56,87 GiB) |
| Proyecciones cuantizadas | 18.432 |
| Modulos preservados en BF16 | 2,87 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,22 GiB de pesos mas overhead de KV cache y activaciones; cabe en una GPU de 24 GB.
- GPU recomendadas: NVIDIA Blackwell, Ampere/Hopper con Marlin W4A16, y AMD ROCm. El modelo base en BF16 requeria 1x 80 GB A100/H100 o 2x 32-48 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y RTX 5090 (24-32 GB), segun la model card.
- Opciones de despliegue: vLLM (libreria declarada), Marlin W4A16, ROCm. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano checkpoint | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen/Qwen3-30B-A3B-Instruct-2507 (BF16) | 30B totales, 3,3B activos | 256K | 56,87 GiB | Apache 2.0 | Modelo base sin cuantizar; requiere 1x 80 GB o 2x 32-48 GB |
| IteraCompute/Qwen3-30B-A3B-Instruct-2507-MXFP4 | 30B totales, 3,3B activos | 256K | 17,22 GiB | Apache 2.0 | Esta ficha; SQNR 18,947 dB; compatible con Blackwell, Marlin y ROCm |
| IteraCompute/Qwen3-30B-A3B-Instruct-2507-NVFP4 | 30B totales, 3,3B activos | 256K | 18,07 GiB | Apache 2.0 | Variante NVFP4 con mayor fidelidad (SQNR 20,455 dB) pero orientada a Blackwell |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision (SQNR medio de 18,947 dB, RMSE del 11,29 %); no es equivalente al modelo en BF16.
- El modelo base puede presentar sesgos y alucinaciones propios de los modelos de lenguaje; la cuantizacion puede amplificar ligeramente estos efectos.
- Aunque la ventana es de 256K tokens, el rendimiento en contextos muy largos no esta verificado con benchmarks en la informacion disponible.
- La compatibilidad de despliegue esta orientada a vLLM, Marlin W4A16 y ROCm; otras herramientas (llama.cpp, Ollama, TGI) no estan confirmadas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen3-30B-A3B-Instruct-2507.
- El recuento de parametros no esta verificado por la plataforma; no se deben inferir tamanos de pesos o VRAM a partir de el.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Qwen3-30B-A3B-Instruct-2507-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Variante NVFP4: https://huggingface.co/IteraCompute/Qwen3-30B-A3B-Instruct-2507-NVFP4
- Coleccion IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
