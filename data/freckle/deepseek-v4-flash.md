# Freckle/DeepSeek-V4-Flash

## Resumen

DeepSeek-V4-Flash es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por DeepSeek AI, presentado como la variante ligera de la familia DeepSeek-V4. Con 284.000 millones de parametros totales y 13.000 millones activados por token, esta disenado para ofrecer razonamiento de alta calidad con un coste de inferencia reducido en comparacion con su hermano mayor, DeepSeek-V4-Pro (1,6 billones de parametros, 49.000 millones activados). El modelo soporta una longitud de contexto de un millon de tokens, lo que lo situa en la gama alta de modelos de contexto largo.

La arquitectura introduce dos innovaciones principales: un mecanismo de atencion hibrida que combina Compressed Sparse Attention (CSA) y Heavily Compressed Attention (HCA), orientado a reducir drasticamente el coste computacional en contextos largos, y Manifold-Constrained Hyper-Connections (mHC) para mejorar la estabilidad del flujo de senal entre capas. El entrenamiento se realizo sobre mas de 32 billones de tokens con un pipeline de post-entrenamiento en dos fases (expertos de dominio via SFT y RL con GRPO, seguido de consolidacion por destilacion on-policy).

La relevancia de esta ficha radica en que el repositorio publicado por el usuario Freckle bajo el identificador `Freckle/DeepSeek-V4-Flash` es una redistribucion (posiblemente una conversion a 8-bit/fp8) del modelo oficial de DeepSeek. La model card incluida corresponde a la documentacion original del modelo de DeepSeek AI, no a la del repositorio de Freckle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (CSA + HCA) y mHC |
| Parametros totales | 290.944.616.402 (segun safetensors del repo; la model card oficial indica 284B) |
| Parametros activos | 13B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | FP4 + FP8 mixto (expertos MoE en FP4, resto en FP8); el repo de Freckle esta etiquetado como 8-bit/fp8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, arquitectura `deepseek_v4`) |

## Arquitectura y entrenamiento

DeepSeek-V4-Flash es un modelo MoE con 284.000 millones de parametros totales y 13.000 millones activados por token. La innovacion arquitectonica central es la atencion hibrida que combina Compressed Sparse Attention (CSA) y Heavily Compressed Attention (HCA). Segun la model card, en el escenario de 1M tokens de contexto, DeepSeek-V4-Pro requiere solo el 27% de los FLOPs de inferencia por token y el 10% del KV cache en comparacion con DeepSeek-V3.2; aunque no se proporcionan las cifras equivalentes para Flash, la misma familia arquitectonica sugiere mejoras proporcionales. Ademas, incorpora Manifold-Constrained Hyper-Connections (mHC) para reforzar las conexiones residuales y estabilizar la propagacion de senal entre capas.

El pre-entrenamiento se realizo sobre mas de 32 billones de tokens diversos y de alta calidad, utilizando el optimizador Muon para acelerar la convergencia y mejorar la estabilidad. El post-entrenamiento sigue un paradigma en dos etapas: primero se cultivan expertos especificos de dominio mediante SFT y RL con GRPO, y despues se consolidan en un unico modelo mediante destilacion on-policy. Existe un modo de maximo esfuerzo de razonamiento denominado DeepSeek-V4-Flash-Max, que segun la model card alcanza un rendimiento de razonamiento comparable a la version Pro con un presupuesto de pensamiento mayor.

## Capacidades

- Generacion de texto y razonamiento general, con modo de razonamiento extendido (Flash-Max) para tareas complejas.
- Razonamiento matematico y resolucion de problemas de multiples pasos.
- Generacion y comprension de codigo, con resultados de primer nivel en benchmarks de programacion segun la model card.
- Razonamiento agentico y flujos de trabajo multi-paso.
- Capacidad de contexto largo de hasta 1.000.000 de tokens, adecuada para documentos extensos y conversaciones prolongadas.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion proporcionada.
- Capacidades multilingues: no disponibles en detalle, aunque los benchmarks incluyen MMMLU, C-Eval y CMMLU, lo que indica cobertura multilingue (al menos ingles y chino).
- Etiquetas think para modos de razonamiento: mencionadas en la model card como parte del paradigma de razonamiento.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar hasta un millon de tokens en una sola pasada, lo que permite analizar libros completos, expedientes legales o bases de codigo sin fragmentacion. Es adecuado gracias a la atencion hibrida que reduce el coste de KV cache en contextos largos.
- Generacion de codigo en produccion: con 13B de parametros activos y soporte de razonamiento, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y refactorizacion automatizada, manteniendo un coste de inferencia contenido.
- Atencion al cliente automatizada: la ventana de 1M tokens permite gestionar conversaciones multi-turno con historial muy largo y documentacion de producto adjunta sin perder contexto.
- Investigacion academica y sintesis bibliografica: puede resumir y cruzar decenas de articulos cientificos en una sola consulta, aprovechando el contexto de un millon de tokens y el modo de razonamiento extendido.
- Agentes autonomos multi-paso: el modelo esta disenado para tareas agenticas complejas, por lo que puede emplearse en orquestacion de herramientas, navegacion web y automatizacion de flujos con multiples pasos de razonamiento.
- Razonamiento matematico y cientifico asistido: con el modo Flash-Max y un presupuesto de pensamiento ampliado, puede abordar problemas de matematicas competitivas o derivaciones cientificas que requieren cadenas de razonamiento largas.
- Procesamiento de bases de codigo completas: analisis de repositorios enteros, deteccion de vulnerabilidades y generacion de documentacion tecnica con contexto de hasta 1M tokens.

## Benchmarks y rendimiento

Los datos disponibles corresponden a los modelos base (no a las versiones instruct/chat). Se presentan los resultados publicados en la model card para DeepSeek-V4-Flash-Base frente a DeepSeek-V3.2-Base y DeepSeek-V4-Pro-Base.

| Benchmark (metrica) | Shots | V3.2-Base | V4-Flash-Base | V4-Pro-Base |
|---|---|---|---|---|
| Parametros activados | - | 37B | 13B | 49B |
| Parametros totales | - | 671B | 284B | 1,6T |
| AGIEval (EM) | 0-shot | 80,1 | 82,6 | 83,1 |
| MMLU (EM) | 5-shot | 87,8 | 88,7 | 90,1 |
| MMLU-Redux (EM) | 5-shot | 87,5 | 89,4 | 90,8 |
| MMLU-Pro (EM) | 5-shot | 65,5 | 68,3 | 73,5 |
| MMMLU (EM) | 5-shot | 87,9 | 88,8 | 90,3 |
| C-Eval (EM) | 5-shot | 90,4 | 92,1 | 93,1 |
| CMMLU (EM) | 5-shot | 88,9 | 90,4 | 90,8 |

No se han publicado en la informacion disponible resultados de benchmarks de codigo (HumanEval, LiveCodeBench) ni de matematicas (GSM8K, MATH) para la variante Flash, aunque la model card menciona un rendimiento de primer nivel en benchmarks de programacion para la familia V4.

## Requisitos de hardware

- VRAM estimada para inferencia: con 284B parametros totales en FP8, los pesos ocupan aproximadamente 284 GB. En FP4 para expertos (mezcla FP4+FP8) el peso se reduce, pero el repo de Freckle esta etiquetado como 8-bit/fp8, lo que implica del orden de 290 GB solo para pesos.
- GPU recomendadas: para inferencia en precision completa o FP8 se requieren multiples aceleradores de datacenter (H100 80GB, H200 141GB, A100 80GB). Un solo H100 no es suficiente para los pesos completos; se necesitan al menos 4-8 GPU segun la cuantizacion y el paralelismo.
- GPU de consumo: no cabe en GPUs de consumo individuales (RTX 4090 24GB, RTX 5090 32GB). Solo seria viable con cuantizaciones agresivas (por ejemplo, 4-bit) y offloading a CPU/RAM, con latencia muy elevada.
- Opciones de despliegue: transformers (libreria declarada), y previsiblemente vLLM, SGLang y TGI para servir el modelo con paralelismo tensor. llama.cpp/Ollama no son viables para el modelo completo sin cuantizacion extrema.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card indica que la atencion hibrida reduce los FLOPs por token al 27% y el KV cache al 10% respecto a V3.2 en contexto de 1M tokens (cifras para la variante Pro), lo que sugiere mejoras significativas de throughput en contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Flash | 284B | 13B | 1M | MIT | Hugging Face (DeepSeek AI y replica de Freckle) |
| DeepSeek-V4-Pro | 1,6T | 49B | 1M | MIT | Hugging Face (DeepSeek AI) |
| DeepSeek-V3.2 | 671B | 37B | no disponible | MIT (presumible) | Hugging Face (DeepSeek AI) |

Comparado con V3.2, Flash reduce los parametros totales de 671B a 284B y los activos de 37B a 13B, manteniendo o mejorando los resultados en MMLU, MMLU-Pro, AGIEval, C-Eval y CMMLU segun los datos de la model card. Frente a V4-Pro, Flash queda ligeramente por detras en conocimiento puro (MMLU-Pro 68,3 vs 73,5) pero ofrece un coste de inferencia mucho menor al activar solo 13B de parametros. No se dispone de datos de benchmarks de codigo o razonamiento agentico para comparar con alternativas cerradas.

## Limitaciones y advertencias

- El repositorio `Freckle/DeepSeek-V4-Flash` es una redistribucion no oficial: el autor es Freckle, no DeepSeek AI, y no hay garantia de que los pesos coincidan exactamente con el modelo oficial. Conviene verificar la integridad antes de usarlo en produccion.
- La model card incluida corresponde a la documentacion original de DeepSeek AI, no a la del repositorio de Freckle; no se documentan las modificaciones de cuantizacion realizadas por el redistribuidor.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en tareas de conocimiento puro donde Flash queda por detras de Pro (MMLU-Pro 68,3 vs 73,5).
- Sesgos conocidos: no documentados en la informacion disponible; se recomienda auditoria propia antes de desplegar en aplicaciones sensibles.
- Limitaciones de idioma: la lista de idiomas soportados no esta disponible; los benchmarks multilingues se centran en ingles y chino.
- Restricciones de licencia: licencia MIT, que permite uso comercial amplio, pero al ser una redistribucion conviene revisar los terminos del modelo original de DeepSeek AI.
- Requisitos de hardware muy elevados (del orden de 290 GB de pesos en FP8): no es viable en infraestructura de consumo.
- El modo Flash-Max requiere un presupuesto de pensamiento mayor, lo que incrementa la latencia y el coste por consulta en tareas de razonamiento complejo.

## Enlaces

- Repositorio de Hugging Face (redistribucion de Freckle): https://huggingface.co/Freckle/DeepSeek-V4-Flash
- Modelo oficial DeepSeek-V4-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- Modelo oficial DeepSeek-V4-Flash-Base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- Modelo oficial DeepSeek-V4-Pro: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro
- Informe tecnico (arXiv): https://arxiv.org/abs/2606.19348
- Pagina de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Perfil de DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- ModelScope (DeepSeek-V4-Flash): https://modelscope.cn/models/deepseek-ai/DeepSeek-V4-Flash
- Twitter de DeepSeek AI: https://twitter.com/deepseek_ai
