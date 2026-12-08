# mradermacher/Tenet-125B-A6B-Qwen3.8-Unslop-v3-GGUF

## Resumen

Tenet-125B-A6B-Qwen3.8-Unslop-v3 es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por mr-andrey-isachenko y cuantizado a GGUF por mradermacher. El nombre indica una arquitectura con 125B de parametros nominales y aproximadamente 6B activos por token, construida sobre una base de la familia Qwen 3.8 y afinada mediante tecnicas de RL (GRPO) y un proceso de "unslop" orientado a mejorar la calidad conversacional y la utilidad agentica. La version aqui documentada es la cuantizacion estatica en formato GGUF del modelo original en safetensors.

El modelo esta pensado para cargas de trabajo agenticas: uso de herramientas, generacion de codigo, razonamiento multi-paso y conversacion. Incorpora soporte para decodificacion especulativa mediante MTP (multi-token prediction), un detalle relevante para reducir latencia en despliegues de inferencia. Los parametros totales reales declarados en safetensors son 179.551.050.368 (unos 179,6B), lo que difiere del "125B" del nombre comercial.

La relevancia actual radica en su combinacion de licencia Apache 2.0, disponibilidad de cuantizaciones GGUF de amplio rango (desde Q2_K hasta Q6_K) y orientacion explicita a tool-use y agentes. No obstante, el tamano del repositorio (1328,2 GB) y el peso minimo de las cuantizaciones (81,7 GB en Q2_K) implican requisitos de hardware muy elevados, fuera del alcance de GPU de consumo individuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), base familia Qwen 3.8 |
| Parametros totales | 179.551.050.368 (~179,6B) |
| Parametros activos | ~6B (segun denominacion A6B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (esta version); safetensors (modelo base) |

## Arquitectura y entrenamiento

La informacion disponible indica una arquitectura de mezcla de expertos con aproximadamente 6B de parametros activos por token sobre un total de ~179,6B, lo que situa la relacion de activacion en torno al 3,3%. El modelo base es mr-andrey-isachenko/Tenet-125B-A6B-Qwen3.8-Unslop-v3, del que esta ficha documenta la cuantizacion GGUF. Los tags del repositorio mencionan fp8, vllm, grpo, mtp y speculative-decoding, lo que sugiere un entrenamiento con RL mediante GRPO, soporte de prediccion multi-token para decodificacion especulativa y despliegue previsto en vLLM.

Los datasets de entrenamiento citados son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que apunta a un enfasis en contrastes de calidad, evaluacion tipo arena y tareas de SQL e incidentes con RL verificable. No se especifica el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases de RLHF o DPO adicionales. La etiqueta "unslop" sugiere un proceso de limpieza o correccion de sesgos de estilo en las respuestas, aunque no se detalla el procedimiento.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento agentico y multi-paso, con tags orientados a agentes.
- Uso de herramientas y function calling (tags tool-use, agentic).
- Generacion de codigo (tag coding).
- Tareas de SQL e ingenieria de incidentes, segun el dataset Tenet-Incident-SQL-RLVR.
- Capacidades multimodales: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica soporte de entrada visual.
- Decodificacion especulativa mediante MTP para reducir latencia.
- Compatibilidad con endpoints y despliegue en vLLM (tags endpoints_compatible, vllm, openrouter).
- Modo de razonamiento con etiquetas think (segun tags de la model card).

## Casos de uso

- Agentes autonomos de codigo: el modelo puede integrarse en pipelines de CI/CD y entornos de desarrollo para generar, revisar y corregir codigo, apoyandose en tool calling para invocar compiladores, linters y ejecutores de tests.
- Automatizacion de operaciones con SQL: gracias al entrenamiento con Tenet-Incident-SQL-RLVR, es adecuado para generar y depurar consultas SQL en tareas de analisis de incidentes y respuesta a alertas.
- Atencion al cliente multilingue: soporta conversaciones multi-turno en ingles, chino y ruso, con capacidad de invocar herramientas de consulta de estado o gestion de tickets.
- Asistentes de documentacion tecnica: puede redactar y mantener documentacion de APIs y runbooks, usando tool calling para consultar repositorios y esquemas.
- Razonamiento sobre imagenes: con los ficheros mmproj puede procesar capturas, diagramas o documentos escaneados en flujos de soporte y analisis.
- Despliegue en infraestructura propia con vLLM: la disponibilidad de cuantizaciones GGUF y el soporte de decodificacion especulativa permiten servir el modelo en clusters con GPUs de datacenter, optimizando throughput.
- Evaluacion y benchmarking interno: utilizable como modelo de referencia en pruebas de calidad conversacional y agentica gracias a su entrenamiento orientado a arena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF mas pequeno (Q2_K) ocupa 81,7 GB, por lo que se necesita al menos esa cantidad de memoria, mas overhead de contexto y cache KV. Las cuantizaciones recomendadas Q4_K_S (113,5 GB) y Q4_K_M (121,2 GB) requieren entre 115 y 125 GB aproximadamente.
- GPU recomendadas: multiples A100 (80 GB), H100 (80 GB) o combinaciones de RTX 4090 (24 GB) en configuraciones multi-GPU. Una sola GPU de 80 GB no es suficiente para las cuantizaciones disponibles.
- GPU de consumo: no cabe en una unica GPU de consumo; requeriria al menos 4-5 RTX 4090 para Q4_K_S, con las limitaciones de ancho de banda y comunicacion entre GPUs.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM para el modelo base en safetensors/fp8. Los ficheros estan divididos en partes (hasta 4 para Q6_K), lo que exige concatenacion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa via MTP deberia mejorar la latencia respecto a decodificacion autoregresiva estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-125B-A6B-Qwen3.8-Unslop-v3 | ~179,6B totales, ~6B activos | no disponible | Apache 2.0 | GGUF, safetensors | MoE agentico, MTP, multimodal |
| Qwen3 MoE (familia base) | variable | no disponible | Apache 2.0 (segun variante) | safetensors, GGUF | Base de la que deriva; referencia natural |
| DeepSeek-V3 | ~671B totales, ~37B activos | no disponible | licencia propia | safetensors | MoE de mayor escala, no comparable en hardware |
| Mixtral 8x7B | ~46,7B totales, ~12,9B activos | 32K | Apache 2.0 | safetensors, GGUF | MoE mas pequeno, menor huella de VRAM |

La comparacion con modelos de la misma categoria es limitada porque no se dispone de datos de benchmarks del modelo. La familia Qwen3 MoE es la referencia mas directa por ser su base, pero no se confirman parametros ni contexto exactos en la informacion disponible.

## Limitaciones y advertencias

- Idiomas: solo se declaran en, zh y ru; el rendimiento en castellano no esta garantizado ni documentado.
- Contexto: no se especifica la longitud de contexto soportada, lo que impide planificar cargas de contexto largo con precision.
- Alucinacion: no hay datos publicados sobre tasas de alucinacion ni evaluaciones de fidelidad.
- Sesgos: no se documentan sesgos conocidos; el proceso "unslop" sugiere correccion de estilo, pero no se detalla su alcance.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento y los terminos de los datasets citados.
- Hardware: el modelo es inviable en GPU de consumo individual; requiere infraestructura multi-GPU de datacenter.
- Cuantizaciones: las versiones Q2_K y Q3_K pueden degradar notablemente la calidad; el autor recomienda Q4_K_S y Q4_K_M como equilibrio rapido/calidad.
- Ficheros multiparte: las cuantizaciones de mayor tamano estan divididas en 3 o 4 partes que deben concatenarse antes de su uso.
- El numero de parametros del nombre (125B) no coincide con los parametros totales reales (~179,6B), lo que puede generar confusion en el dimensionamiento de hardware.
- No se dispone de informacion sobre estabilidad en produccion, latencia medida ni throughput verificado.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/Tenet-125B-A6B-Qwen3.8-Unslop-v3-GGUF
- Modelo base en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-125B-A6B-Qwen3.8-Unslop-v3
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Tenet-125B-A6B-Qwen3.8-Unslop-v3-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI de referencia: https://doi.org/10.5281/zenodo.24705758
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
