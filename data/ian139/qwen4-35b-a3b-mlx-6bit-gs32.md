# ian139/Qwen4-35B-A3B-MLX-6bit-gs32

## Resumen

Qwen4-35B-A3B-MLX-6bit-gs32 es una cuantizacion MLX de 6 bits del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario ian139 y orientada especificamente a Apple Silicon. No se trata de un modelo entrenado desde cero, sino de una receta de cuantizacion "consciente de la arquitectura" que preserva en BF16 sin perdidas 1.227 capas sensibles del modelo original y cuantiza a 6 bits afines (group_size=32) los grupos de pesos mas voluminosos: los 256 expertos MoE enrutados y las tablas de embeddings N-gram PLE.

El modelo base es un transformer MoE multimodal (image-text-to-text) con arquitectura Qwen4 que combina Gated DeltaNet, Qwen Sparse Attention (QSA), expertos compartidos y enrutados, hiper-conexiones y tablas PLE. Segun los pesos safetensors del repo cuantizado, el total de parametros asciende a 55.964.637.075, aunque la model card del autor del modelo base lo etiqueta comercialmente como "35B-A3B" (35 mil millones totales, 3 mil millones activos). Esta discrepancia entre la nomenclatura comercial y el recuento real de tensores debe tenerse en cuenta al planificar el despliegue.

La relevancia actual de esta ficha radica en que reduce el modelo BF16 original (113,65 GB en disco, 94,01 GB de pesos) a 52,65 GB en disco con 53,89 GB de pico de RAM, haciendolo viable en Macs de 64 GB y superiores. La model card reporta una perplejidad WikiText-2 de 8,6399 frente a 8,7042 del profesor BF16, es decir, una calidad practicamente identica en ese eje, con 71,3 tok/s de decodificacion en un Apple M5 Ultra de 96 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con Gated DeltaNet, Qwen Sparse Attention (QSA), expertos compartidos y enrutados, hiper-conexiones y tablas PLE N-gram; vision encoder incluido |
| Parametros totales | 55.964.637.075 (segun safetensors del repo cuantizado); nomenclatura comercial del base: 35B-A3B |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 64K tokens verificados en pruebas needle-in-a-haystack (8K, 32K y 64K) |
| Tipos de cuantizacion | 6-bit affine con group_size=32 en expertos MoE y tablas PLE; capas sensibles en BF16 sin perdidas |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx-vlm >= 0.8.2 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que combina mecanismos de atencion eficiente (Gated DeltaNet y Qwen Sparse Attention) con un patron MoE de 256 expertos enrutados mas expertos compartidos. Incluye ademas tablas de embeddings PLE N-gram de gran tamano (41,00 GB en BF16, el 36,1% del modelo) y un vision encoder para entrada image-text-to-text. Segun la model card del cuantizador, la distribucion de pesos del BF16 original (113,65 GB, 1.466 tensores) se reparte asi: expertos MoE enrutados 66,04 GB (58,1%), tablas PLE 41,00 GB (36,1%) y capas sensibles 6,60 GB (5,8%).

La innovacion de esta publicacion no esta en el entrenamiento (no se documenta proceso de preentrenamiento, RLHF ni DPO en la informacion disponible) sino en la estrategia de cuantizacion. Se cuantizan a 6 bits afines con group_size=32 los dos bloques de pesos dominantes y se mantienen intactos en BF16 los embeddings, lm_head, Gated DeltaNet, vision encoder, normas, routers, hiper-conexiones, atencion QSA de contexto completo y expertos compartidos. Esta preservacion del vision tower en BF16, incluido el tensor conv3d 5D de patch_embed.proj, evita el fallo de transposicion 5D a 2D que sufren las cuantizaciones uniformes al cargar en mlx-vlm 0.8.2.

## Capacidades

- Generacion de texto y razonamiento de proposito general, con modo de razonamiento (etiquetas think) segun los tags del modelo.
- Generacion de codigo: HumanEval y HumanEval+ evaluados con evalplus en modo greedy pass@1.
- Matematicas: evaluado en GSM8K con lm_eval en configuracion 5-shot estricta.
- Vision y multimodal: pipeline image-text-to-text, con vision encoder en BF16; evaluado en ChartQA sobre imagenes reales de graficos.
- Function calling / tool calling: etiquetado explicitamente en los tags del modelo.
- Capacidades agenticas y razonamiento multi-paso: etiquetado agentic en los tags.
- Contexto largo: recuperacion exacta de passkey verificada hasta 64K tokens.
- Multilingue limitado a ingles y chino.

## Casos de uso

- Asistente local en Mac: el modelo cabe en 53,89 GB de pico de RAM, por lo que puede ejecutarse integramente en un Mac de 64 GB o 96 GB sin conexion, usando mlx-vlm 0.8.2, lo que lo hace adecuado para entornos con requisitos de privacidad estrictos.
- Analisis de documentos largos: con recuperacion exacta verificada a 64K tokens y un crecimiento de KV-cache de solo +3,5 GB, puede procesar contratos, informes o bases de codigo extensas en una sola pasada sin truncar.
- Generacion de codigo en local: con 75,6% en HumanEval y 72,0% en HumanEval+, es apto para autocompletado, refactorizacion y generacion de tests en flujos de desarrollo sobre Apple Silicon, integrable en editores o scripts CLI.
- Automatizacion agentica con tool calling: los tags agentic y function-calling permiten construir agentes que orquesten APIs, ejecuten busquedas o manipulen ficheros en un pipeline multi-paso local.
- Analisis de graficos e imagenes: con 48,0% en ChartQA sobre 50 imagenes reales (72,7% de retencion frente a BF16), es utilizable para extraccion de datos de graficos en informes, aunque con perdida de precision notable frente al modelo completo.
- Razonamiento matematico asistido: con 85,37% en GSM8K (98,8% de retencion frente a BF16), sirve para resolver problemas aritmeticos de varios pasos en herramientas educativas o de validacion.
- Prototipado e investigacion en MLX: al ser una receta reproducible con benchmarks publicos de PPL, KL y retencion por tarea, es util como referencia para estudiar el impacto de la cuantizacion selectiva en modelos MoE multimodales.

## Benchmarks y rendimiento

Resultados reportados en la model card del cuantizador, comparados con el profesor BF16 y con la variante 8-bit del mismo autor (Apple M5 Ultra 96 GB, mlx-vlm 0.8.2):

| Benchmark | Muestras | BF16 | 6bit-gs32 (este repo) | 8bit-gs32 | Mejor retencion |
|---|---:|---:|---:|---:|---:|
| ARC-Challenge (4 opciones) | 1.144 | 94,32% | 93,88% (99,5%) | 94,14% (99,8%) | 99,8% |
| GSM8K (lm_eval, 5-shot estricto) | 1.319 | 86,43% | 85,37% (98,8%) | 86,20% (99,7%) | 99,7% |
| HumanEval (evalplus, greedy pass@1) | 164 | 72,6% | 75,6% (104,1%) | 74,4% (102,5%) | 104,1% |
| HumanEval+ (evalplus, greedy pass@1) | 164 | 68,9% | 72,0% (104,5%) | 70,7% (102,6%) | 104,5% |
| IFEval (inst-level loose) | 541 | 63,79% | 65,47% (102,6%) | 62,71% (98,3%) | 102,6% |
| IFEval (prompt-level strict) | 541 | 42,51% | 43,44% (102,2%) | 43,62% (102,6%) | 102,6% |

Contexto largo (needle-in-a-haystack):

| Modelo | Contexto | Recuperacion | Prefill (tok/s) | Decode (tok/s) | Pico RAM |
|---|---:|---:|---:|---:|---:|
| 6bit-gs32 (este repo) | 8K (8.143) | PASS | 2.688,1 | 65,4 | 55,05 GB |
| 6bit-gs32 (este repo) | 32K (32.719) | PASS | 3.718,9 | 57,5 | 56,04 GB |
| 6bit-gs32 (este repo) | 64K (65.488) | PASS | 3.465,4 | 52,0 | 57,42 GB |
| 8bit-gs32 | 64K (65.488) | PASS | 1.845,2 | 50,1 | 47,55 GB |

Vision (ChartQA, 50 imagenes reales):

| Modelo | ChartQA | Retencion vs BF16 |
|---|---:|---:|
| Qwen/Qwen4-35B-A3B BF16 | 66,0% (33/50) | 100,0% |
| 8bit-gs32 | 60,0% (30/50) | 90,9% |
| 6bit-gs32 (este repo) | 48,0% (24/50) | 72,7% |

Perplejidad, KL, memoria y velocidad (WikiText-2, 24 x 512 = 12.288 tokens):

| Modelo / receta | Disco | Pico RAM | WikiText-2 PPL | KL vs BF16 | Decode (tok/s) | RAM Mac |
|---|---:|---:|---:|---:|---:|---|
| BF16 + PLE externo | 94,01 GB | 72,21 GB | 8,7042 | 0,0000 | - | 96 GB+ |
| 6bit-gs32 (este repo) | 52,65 GB | 53,89 GB | 8,6399 | 0,2469 | 71,3 | 64 GB / 96 GB+ |
| 8bit-gs32 (PLE externo) | 65,82 GB | 44,02 GB | 8,6809 | 0,2579 | 60,8 | 64 GB |
| 6+8bit-gs32 | 56,41 GB | 57,65 GB | 8,6706 | 0,2539 | 70,2 | 96 GB+ |
| 6bit-gs64 | 49,36 GB | 50,60 GB | 8,6903 | 0,2634 | 71,4 | 64 GB+ |

## Requisitos de hardware

- VRAM/RAM unificada estimada: 53,89 GB de pico en inferencia segun la model card; 52,65 GB en disco.
- GPU recomendadas: Apple Silicon de gama alta; el benchmark principal usa un Apple M5 Ultra con 96 GB de memoria unificada.
- Compatibilidad con consumer: si, en Macs con 64 GB o mas de memoria unificada; no aplica a GPUs NVIDIA o AMD por el formato MLX.
- Opciones de despliegue: mlx-vlm >= 0.8.2 (requerido); xgrammar para decodificacion restringida; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 71,3 tok/s de decodificacion en M5 Ultra; prefill de 2.688,1 tok/s a 8K, 3.718,9 tok/s a 32K y 3.465,4 tok/s a 64K; decodificacion de 65,4 tok/s a 8K y 52,0 tok/s a 64K.
- Crecimiento de KV-cache: +3,5 GB al pasar a 64K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (BF16) | 35B-A3B (nomenclatura) | 64K+ | Referencia (PPL 8,7042) | Apache 2.0 | Hugging Face, requiere ~94 GB de pesos |
| ian139/Qwen4-35B-A3B-MLX-8bit-gs32 | 35B-A3B | 64K | PPL 8,6809; ChartQA 60,0%; ARC 94,14% | Apache 2.0 | Hugging Face, 65,82 GB en disco, 44,02 GB RAM |
| ian139/Qwen4-35B-A3B-MLX-6bit-gs32 (este repo) | 35B-A3B | 64K | PPL 8,6399; ChartQA 48,0%; ARC 93,88% | Apache 2.0 | Hugging Face, 52,65 GB en disco, 53,89 GB RAM |
| 6bit-gs64 (BF16 sensible) | 35B-A3B | 64K (no verificado) | PPL 8,6903 | Apache 2.0 | Hugging Face, 49,36 GB en disco, 50,60 GB RAM |

No se dispone de comparaciones con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al ser una cuantizacion, hereda los del original Qwen4-35B-A3B, no evaluados en esta publicacion.
- Riesgo de alucinacion: no se reportan evaluaciones de factualidad ni de calibracion; el modelo puede generar contenido incorrecto con apariencia de veracidad.
- Perdida multimodal significativa: la retencion en ChartQA cae al 72,7% frente al BF16, por lo que tareas de vision de precision pueden degradarse notablemente en esta cuantizacion de 6 bits.
- La discrepancia entre el nombre comercial "35B-A3B" y los 55.964.637.075 parametros reales en safetensors debe considerarse al estimar costes de memoria y computo.
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base Qwen4-35B-A3B por si impone terminos adicionales.
- Dependencia estricta de mlx-vlm >= 0.8.2 y del model_type qwen4_exp; versiones anteriores pueden no cargar el modelo.
- Solo ejecutable en Apple Silicon; no es desplegable en infraestructura NVIDIA, AMD ni en la nube convencional sin conversion previa de formato.
- El rendimiento medido (71,3 tok/s) corresponde a un M5 Ultra de 96 GB; en equipos de 64 GB o generaciones anteriores las cifras seran inferiores.
- No se documentan resultados de benchmarks de terceros independientes; todas las cifras proceden de la model card del autor de la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ian139/Qwen4-35B-A3B-MLX-6bit-gs32
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 8-bit del mismo autor: https://huggingface.co/ian139/Qwen4-35B-A3B-MLX-8bit-gs32
- Libreria mlx-vlm: no disponible en la informacion proporcionada
- Paper o blog tecnico del modelo base: no disponible en la informacion proporcionada
