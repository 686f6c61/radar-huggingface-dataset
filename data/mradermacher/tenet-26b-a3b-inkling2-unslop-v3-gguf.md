# mradermacher/Tenet-26B-A3B-Inkling2-Unslop-v3-GGUF

## Resumen

Tenet-26B-A3B-Inkling2-Unslop-v3-GGUF es la versión cuantizada en formato GGUF de un modelo de lenguaje de gran tamano desarrollado por mr-andrey-isachenko y distribuida por mradermacher. El modelo original, Tenet-26B-A3B-Inkling2-Unslop-v3, es un transformer de tipo mixture-of-experts (MoE) con 26.070.385.152 parámetros totales, del que se infiere un subconjunto activo de aproximadamente 3.000 millones de parámetros por token (de ahí la nomenclatura A3B). Está disenado para tareas agenticas, uso de herramientas (tool-use) y generación de código, y ha sido ajustado mediante GRPO (Group Relative Policy Optimization) sobre datasets propios como Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR.

La relevancia de esta ficha reside en que la versión GGUF permite ejecutar el modelo en hardware de consumo y en entornos de inferencia local mediante llama.cpp u Ollama, sin necesidad de GPUs de datacenter. La familia de cuantizaciones cubre desde Q2_K (11 GB) hasta Q8_0 (27,9 GB), lo que abarca desde equipos con 12-16 GB de VRAM hasta estaciones con 32 GB o más. Además, el repositorio incluye ficheros mmproj (multi-modal supplement) que sugieren capacidades de visión, aunque la model card no detalla su funcionamiento.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y declara soporte para inglés, chino y ruso. La información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada: la model card del cuantizador se limita a listar los ficheros y a remitir al modelo base, por lo que varios apartados de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo mixture-of-experts (MoE), segun la nomenclatura A3B del nombre; detalles internos no disponibles |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | Aproximadamente 3 B por token (inferido de la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; ademas mmproj-Q8_0 y mmproj-f16 (multi-modal) |
| Idiomas soportados | Inglés, chino y ruso (segun la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |
| Tamano del repo | 190,5 GB |
| Libreria | transformers |
| Fecha de creacion | 2026-11-27 |
| Fecha de actualizacion | 2026-12-09 |
| Descargas | 9.349 |
| Likes | 1 |

## Arquitectura y entrenamiento

La información disponible confirma que se trata de un transformer con arquitectura mixture-of-experts (MoE), dado el sufijo A3B del nombre y el recuento de 26.070 millones de parámetros totales. No obstante, la model card del cuantizador no detalla el número de expertos, la dimensión oculta, el número de capas ni el mecanismo de enrutamiento. Tampoco se especifica la longitud de contexto nativa ni el tokenizador empleado.

En cuanto al entrenamiento, las etiquetas del repositorio indican el uso de GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo, junto con datasets propios del autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. Estos nombres sugieren un enfoque en contraste de anclas, evaluación tipo arena y generación de SQL para incidentes, respectivamente, aunque no se publican detalles sobre el número de tokens de entrenamiento, la composición del corpus ni si hubo una fase de SFT previa o DPO. Las etiquetas "fp8", "vllm" y "openrouter" apuntan a que el modelo base se distribuye también en fp8 y está pensado para despliegue en vLLM y en el agregador OpenRouter.

## Capacidades

- Generación de texto conversacional multi-turno, segun la etiqueta "conversational".
- Razonamiento agentico y multi-step reasoning (etiqueta "agentic").
- Uso de herramientas y function calling (etiqueta "tool-use").
- Generación de código (etiqueta "coding").
- Generación de SQL, a partir del dataset Tenet-Incident-SQL-RLVR.
- Capacidades multimodales: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica soporte de entrada visual en el modelo base, aunque no se detalla su alcance.
- Multilingue: inglés, chino y ruso declarados.
- Compatible con endpoints (etiqueta "endpoints_compatible") y con despliegue en vLLM y OpenRouter.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un perfil conversacional declarado y un tamaño activo reducido (aproximadamente 3 B), lo que permite desplegarlo en servidores modestos con latencia aceptable.
- Generación de código en producción: la etiqueta "coding" y el soporte de tool-use permiten integrarlo en pipelines de CI/CD para autocompletar, revisar o generar pruebas, siempre que se valide la salida.
- Agentes autónomos con uso de herramientas: su naturaleza agentica y el ajuste con GRPO lo hacen adecuado para tareas de planificación y ejecución de llamadas a APIs en varios pasos.
- Generación y depuración de SQL: el dataset Tenet-Incident-SQL-RLVR sugiere un entrenamiento específico para consultas SQL y resolución de incidentes en bases de datos, útil en asistentes de analítica o en herramientas de operaciones.
- Asistencia multilingüe en inglés, chino y ruso: adecuado para equipos internacionales o para procesar documentación en esos tres idiomas.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (17,6 GB) y Q5_K_M (20 GB) permiten ejecutar el modelo en GPUs de consumo de 24 GB (RTX 3090, RTX 4090) con llama.cpp u Ollama.
- Procesamiento de documentos con imágenes: los ficheros mmproj habilitan entrada multimodal en el modelo base, aprovechable para extracción de información de capturas o formularios, aunque la model card no detalla la calidad de esta capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del cuantizador no incluye tablas de MMLU, HumanEval, GSM8K ni métricas comparativas, y remite únicamente a los ficheros de cuantización y a la página del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: 11,0 GB
  - Q3_K_S: 12,7 GB; Q3_K_M: 13,8 GB; Q3_K_L: 14,3 GB
  - IQ4_XS: 14,9 GB
  - Q4_K_S: 16,2 GB; Q4_K_M: 17,6 GB
  - Q5_K_S: 18,7 GB; Q5_K_M: 20,0 GB
  - Q6_K: 23,6 GB
  - Q8_0: 27,9 GB
  - mmproj: 0,4 GB (Q8_0) y 0,7 GB (f16), adicionales si se usa visión.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40 GB, H100 o RTX 6000 Ada para Q8_0 con contexto amplio; GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080) solo para Q2_K o Q3_K_S con contexto reducido.
- Cabe en GPU de consumo: sí, desde Q2_K en 12 GB hasta Q5_K_M en 24 GB; Q6_K y Q8_0 requieren 24 GB o más y dejan poco margen para el contexto.
- Opciones de despliegue: llama.cpp, Ollama, y el modelo base en vLLM (etiqueta "vllm") o mediante OpenRouter; también es compatible con transformers para el formato original.
- Latencia y throughput: no disponibles. Al ser un MoE con aproximadamente 3 B de parámetros activos, se espera un throughput notablemente superior al de un denso de 26 B, pero no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo orientativo, se puede contrastar con otros MoE de tamano similar en el ecosistema abierto, pero sin cifras verificadas:

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-26B-A3B-Inkling2-Unslop-v3 | 26,07 B | ~3 B (inferido) | no disponible | Apache 2.0 | GGUF, safetensors, fp8 |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card del cuantizador no documenta sesgos conocidos, pero todo modelo entrenado con corpus web y ajustado con RL presenta riesgos de sesgo en inglés, chino y ruso, sin que se hayan publicado evaluaciones al respecto.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado métricas de fidelidad ni de tasa de alucinación.
- La longitud de contexto no está documentada, lo que impide planificar despliegues con ventanas largas sin pruebas empíricas.
- El soporte multilingüe se limita a inglés, chino y ruso; el rendimiento en castellano no está garantizado ni evaluado.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de los datasets de entrenamiento declarados, ya que la model card no detalla su procedencia ni posibles restricciones adicionales.
- Las cuantizaciones Q2_K y Q3_K_S degradan la calidad de forma notable; para producción se recomienda Q4_K_M o superior.
- El uso de la capacidad multimodal (mmproj) no está documentado en detalle; su calidad y alcance deben validarse antes de integrarla en producción.
- El número de descargas (9.349) y de likes (1) es bajo, lo que sugiere una comunidad reducida y poca validación externa del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-26B-A3B-Inkling2-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Tenet-26B-A3B-Inkling2-Unslop-v3-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Tenet-26B-A3B-Inkling2-Unslop-v3-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24845085
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
