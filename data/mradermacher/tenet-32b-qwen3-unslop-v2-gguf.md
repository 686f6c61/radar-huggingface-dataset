# mradermacher/Tenet-32B-Qwen3-Unslop-v2-GGUF

## Resumen

Tenet-32B-Qwen3-Unslop-v2 es un modelo de lenguaje de 32.762 millones de parámetros derivado de la familia Qwen3, desarrollado por mr-andrey-isachenko y cuantizado a formato GGUF por mradermacher. El modelo se presenta como un ajuste fino orientado a razonamiento, uso de herramientas (tool-use), generación de código y flujos agénticos, con soporte declarado para modo thinking. La model card menciona entrenamiento mediante GRPO (Group Relative Policy Optimization) y el uso de tres conjuntos de datos propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR.

Este repositorio concreto no contiene los pesos originales, sino las cuantizaciones estáticas en GGUF del modelo base mr-andrey-isachenko/Tenet-32B-Qwen3-Unslop-v2, lo que permite ejecutar el modelo en llama.cpp, Ollama y otros motores compatibles con GGUF en hardware de consumo. La licencia es Apache 2.0 y los idiomas declarados son inglés, chino y ruso.

La relevancia actual radica en que ofrece una alternativa de 32B con licencia permisiva, capacidades agénticas y empaquetado GGUF listo para desplegar en local, aunque la información pública disponible sobre benchmarks y detalles de entrenamiento es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3); detalles especificos no disponibles |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes imatrix en repositorio i1 |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer derivado de Qwen3 de 32.762 millones de parámetros. La model card del repositorio GGUF no detalla la arquitectura interna (número de capas, cabezas de atención, tipo de atención o uso de atención lineal), por lo que estos datos no están disponibles. Tampoco se especifica si se trata de un modelo denso o con mezcla de expertos; el recuento de parámetros activos no se proporciona.

En cuanto al entrenamiento, la información disponible indica el uso de GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo, junto con tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El nombre del modelo y las etiquetas sugieren un ajuste orientado a reducir respuestas excesivamente verbosas o genéricas ("unslop"), reforzar el razonamiento y el uso de herramientas. No se dispone del número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo thinking (etiquetas think) según las etiquetas del repositorio.
- Generación y asistencia en código (etiqueta "coding").
- Uso de herramientas y function calling (etiquetas "tool-use" y "agentic").
- Razonamiento multi-paso orientado a agentes.
- Capacidades multilingües limitadas a inglés, chino y ruso según la model card.
- Entrenamiento específico con datos SQL (dataset Tenet-Incident-SQL-RLVR), lo que sugiere competencia en consultas y análisis de bases de datos.
- Compatibilidad con vLLM y OpenRouter según las etiquetas, además de GGUF para llama.cpp.

## Casos de uso

- Asistente de atención al cliente multi-turno: el modelo puede mantener conversaciones con contexto conversacional y, según las etiquetas, soporta tool calling para consultar sistemas internos (pedidos, incidencias) durante la conversación.
- Generación de código en pipelines de desarrollo: su orientación a coding y tool-use permite integrarlo en asistentes de IDE o en flujos de revisión automática de parches, invocando herramientas de compilación o tests.
- Análisis y generación de SQL: el entrenamiento con Tenet-Incident-SQL-RLVR lo hace adecuado para traducir preguntas en lenguaje natural a consultas SQL y para diagnosticar incidencias en bases de datos.
- Agentes autónomos de resolución de tareas: con soporte de razonamiento multi-paso y function calling, puede orquestar llamadas a APIs en flujos agénticos acotados.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (19,9 GB) y Q5_K_M (23,3 GB) permiten ejecución en GPU de consumo de gama alta con suficiente VRAM, útil para prototipado sin coste de API.
- Procesamiento multilingüe en inglés, chino y ruso: útil para equipos que necesiten un único modelo para documentación o soporte en esos tres idiomas.
- Razonamiento asistido con modo thinking: para tareas de análisis que se beneficien de una cadena de razonamiento explícita antes de la respuesta final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización GGUF: Q2_K ~12,4 GB; Q3_K_M ~16,1 GB; IQ4_XS ~18,0 GB; Q4_K_M ~19,9 GB; Q5_K_M ~23,3 GB; Q6_K ~27,0 GB; Q8_0 ~34,9 GB (tamaños de archivo; la VRAM real requiere margen adicional para contexto KV).
- GPU recomendadas: para Q4_K_M y Q5_K_M, GPU con 24 GB o más (RTX 3090, RTX 4090, A10G, L4 con offload parcial); para Q8_0 o fp16, A100 40/80 GB o H100.
- En GPU de consumo: cabe en RTX 3090/4090 con cuantizaciones Q4 y Q5; las cuantizaciones Q2/Q3 pueden caber en GPU de 16 GB con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; el modelo base admite vLLM según las etiquetas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-32B-Qwen3-Unslop-v2 (este) | 32,76B | no disponible | Apache 2.0 | GGUF / safetensors | Ajuste GRPO orientado a agentes, tool-use y SQL |
| Qwen3-32B (base de referencia) | ~32B | no disponible en esta ficha | Apache 2.0 (según familia Qwen3) | safetensors / GGUF | Modelo original de la familia; benchmarks públicos no verificados aquí |
| Alternativas de 32B de otros fabricantes | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

No se dispone de resultados de benchmarks del modelo que permitan una comparación cuantitativa fiable con alternativas.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones independientes; el rendimiento real no está verificado.
- La model card no detalla sesgos conocidos, pero al derivar de Qwen3 y entrenarse con datasets propios, puede heredar sesgos de esos datos.
- Riesgo de alucinación inherente a los modelos de 32B, especialmente en dominios especializados no cubiertos por sus datasets.
- Idiomas soportados limitados a inglés, chino y ruso; el rendimiento en castellano no está garantizado ni documentado.
- Longitud de contexto no especificada; no se debe asumir una ventana grande sin verificación empírica.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y de los datasets utilizados para uso comercial.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para producción.
- El repositorio es una cuantización de terceros (mradermacher), no los pesos oficiales; para fp8/vLLM debe usarse el modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-32B-Qwen3-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen3-Unslop-v2
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Tenet-32B-Qwen3-Unslop-v2-i1-GGUF
- Página de resumen del cuantizador: https://hf.tst.eu/model#Tenet-32B-Qwen3-Unslop-v2-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI Zenodo: https://doi.org/10.5281/zenodo.24845085
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
