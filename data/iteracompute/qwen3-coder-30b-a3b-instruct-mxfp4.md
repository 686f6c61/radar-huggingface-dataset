# IteraCompute/Qwen3-Coder-30B-A3B-Instruct-MXFP4

## Resumen

IteraCompute/Qwen3-Coder-30B-A3B-Instruct-MXFP4 es una cuantizacion en formato OCP MXFP4 del modelo Qwen/Qwen3-Coder-30B-A3B-Instruct, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) orientado a generacion de codigo y flujos agente. Lo desarrolla IteraCompute como build de cuantizacion mixed-precision, no como modelo base original. El modelo base es de Qwen y tiene 30B parametros totales con 3,3B parametros activos, 48 capas y 128 expertos enrutados.

El problema que resuelve es el despliegue en GPUs de 24 GB: el checkpoint BF16 original ocupa 56,87 GiB, mientras que esta version MXFP4 ocupa 17,22 GiB (una reduccion del 69,7%). Para lograrlo, cuantiza las proyecciones de los expertos MoE a MXFP4 con group_size=32 y busqueda E8M0 por bloques, manteniendo en BF16 nativo las 48 capas de atencion, los routers, los QK-Norms, embed_tokens, lm_head y las RMSNorms. El resultado es un checkpoint que puede ejecutarse en una sola GPU de 24 GB (Blackwell, Marlin en Hopper/Ampere o AMD ROCm).

Es relevante ahora porque permite servir un modelo de codigo agente de 30B en hardware consumer y en un unico acelerador, con compatibilidad con vLLM, Marlin W4A16 y ROCm, y con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 MoE (transformer con 48 capas y 128 expertos enrutados) |
| Parametros totales | 30B (segun nombre del modelo y model card) |
| Parametros activos | 3,3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (group_size=32, escalas E8M0 con busqueda MSE de 3 candidatos); W4A16; atencion, routers, embeddings y normas en BF16 nativo |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 4 shards, 37.299 tensores |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 48 capas, 128 expertos enrutados y 3,3B parametros activos sobre 30B totales. Esta version de IteraCompute no reentrena el modelo: aplica cuantizacion MXFP4 a las 18.432 matrices 2D de proyecciones de expertos (14,34 GiB cuantizados) y conserva en BF16 las 48 capas de atencion self_attn.{q,k,v,o}_proj, los 48 routers mlp.gate, los 96 QK-Norms, embed_tokens, lm_head y todas las RMSNorms (2,87 GiB en BF16). La cuantizacion usa group_size=32 con busqueda por bloques de tres candidatos de escala E8M0 {E_base-1, E_base, E_base+1} para minimizar el error cuadratico medio, obteniendo un SQNR medio de 18,974 dB (minimo 17,81 dB, RMSE aproximado del 11,25%). No se dispone de datos sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y codigo, con orientacion especifica a tareas de programacion (etiquetas coding y agentic en la model card).
- Soporte de flujos agente y razonamiento multi-paso, segun la etiqueta agentic del modelo.
- Capacidad multilingue limitada a ingles, chino y otros idiomas (etiqueta multilingual), sin detalle de cobertura.
- Compatibilidad con vLLM, Marlin W4A16, NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200) y AMD ROCm (MI350X/MI355X).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni thinking mode especificas de esta cuantizacion.

## Casos de uso

- Asistente de codigo en estacion de trabajo con GPU de 24 GB: el checkpoint de 17,22 GiB cabe en una RTX 5090 o similar, permitiendo autocompletado, generacion de funciones y refactorizacion local sin depender de la nube.
- Agente de programacion multi-paso: la etiqueta agentic y la arquitectura MoE con 3,3B parametros activos permiten ejecutar bucles de razonamiento y edicion de codigo con latencia reducida en un unico acelerador.
- Servicio de generacion de codigo en produccion con vLLM: el formato compressed-tensors y la integracion con vLLM permiten desplegar el modelo como endpoint de text-generation en un nodo con una GPU de 24 GB.
- Evaluacion comparativa de cuantizaciones: al ser una build MXFP4 del mismo modelo base que la variante NVFP4 de IteraCompute, sirve para medir el impacto de MXFP4 frente a NVFP4 en calidad (SQNR 18,974 dB frente a 20,453 dB) y en huella de VRAM.
- Despliegue en hardware AMD ROCm: la compatibilidad declarada con MI350X/MI355X permite usar el modelo en entornos sin GPUs NVIDIA.
- Integracion en pipelines de CI/CD para revision de codigo: un modelo de 30B con licencia Apache-2.0 y ejecutable en 24 GB puede incorporarse a validaciones automatizadas de parches y generacion de tests.
- Prototipado de asistentes multilingues en ingles y chino: el soporte declarado de en y zh cubre escenarios de documentacion y soporte tecnico en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad reportada es la fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio (lineal) | 18,974 dB |
| SQNR minimo | 17,81 dB |
| RMSE aproximado | 11,25% |
| Tamano safetensors | 17,22 GiB (18,49 GB) |
| Reduccion frente a BF16 | -69,7% (BF16: 56,87 GiB) |

## Requisitos de hardware

- VRAM estimada para inferencia: pesos de 17,22 GiB; con overhead de KV cache y activaciones, el modelo esta pensado para una GPU de 24 GB.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200) de forma nativa; AMD ROCm (MI350X/MI355X); Hopper (H100) y Ampere (A100, RTX 4090) mediante vLLM Marlin W4A16.
- Cabe en GPU consumer: si, en RTX 5090 (24 GB) de forma nativa y en RTX 4090 mediante Marlin W4A16.
- Opciones de despliegue: vLLM (libreria declarada), con soporte de compressed-tensors y Marlin W4A16. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | SQNR / rendimiento | Licencia |
|---|---|---|---|---|---|
| IteraCompute/Qwen3-Coder-30B-A3B-Instruct-MXFP4 | 30B totales, 3,3B activos | no disponible | 17,22 GiB | SQNR 18,974 dB | Apache-2.0 |
| IteraCompute/Qwen3-Coder-30B-A3B-Instruct-NVFP4 | 30B totales, 3,3B activos | no disponible | 18,07 GiB | SQNR 20,453 dB | Apache-2.0 |
| Qwen/Qwen3-Coder-30B-A3B-Instruct (BF16) | 30B totales, 3,3B activos | no disponible | 56,87 GiB | referencia | Apache-2.0 |

La variante NVFP4 ofrece mayor fidelidad (+1,5 dB de SQNR) pero requiere NVIDIA Blackwell; la MXFP4 prioriza compatibilidad cruzada (Blackwell, Marlin en Hopper/Ampere y ROCm) y menor huella.

## Limitaciones y advertencias

- La cuantizacion introduce un RMSE aproximado del 11,25% en las proyecciones de expertos; el SQNR minimo por bloque es de 17,81 dB, por lo que puede haber degradacion en tareas sensibles a precision.
- No se han publicado benchmarks de rendimiento downstream (codigo, matematicas, agentes) para esta build cuantizada; la evaluacion de calidad se limita a metricas de reconstruccion.
- La longitud de contexto no esta documentada en la informacion disponible.
- El soporte multilingue se limita a en, zh y la etiqueta generica multilingual; no hay detalle de cobertura en otros idiomas.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen/Qwen3-Coder-30B-A3B-Instruct.
- El despliegue en GPUs Ampere y Hopper depende de Marlin W4A16; el rendimiento nativo MXFP4 requiere Blackwell o ROCm.
- Riesgo de alucinacion y sesgos del modelo base: no se documentan en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Qwen3-Coder-30B-A3B-Instruct-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Variante NVFP4: https://huggingface.co/IteraCompute/Qwen3-Coder-30B-A3B-Instruct-NVFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
