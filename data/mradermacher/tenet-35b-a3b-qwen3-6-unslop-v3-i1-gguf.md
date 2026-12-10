# mradermacher/Tenet-35B-A3B-Qwen3.6-Unslop-v3-i1-GGUF

## Resumen

Tenet-35B-A3B-Qwen3.6-Unslop-v3-i1-GGUF es la distribucion en formato GGUF, con cuantizacion de tipo imatrix, del modelo Tenet-35B-A3B-Qwen3.6-Unslop-v3, publicado por el usuario mradermacher a partir del modelo original de mr-andrey-isachenko. Se trata de un modelo de lenguaje de gran tamano con 35.505.251.456 parametros totales y una arquitectura de mezcla de expertos (MoE) en la que solo se activa una fraccion de los parametros por token, lo que reduce el coste computacional en inferencia. El modelo esta afinado para tareas agenticas, uso de herramientas (tool calling) y generacion de codigo, segun las etiquetas de su model card.

La relevancia de esta publicacion radica en que ofrece versiones cuantizadas en GGUF listas para ejecutarse con llama.cpp y herramientas compatibles, algo esencial para desplegar un modelo de 35B en hardware de consumo o en entornos sin GPUs de datacenter. El repositorio incluye un amplio abanico de cuantizaciones, desde i1-Q2_K (13,3 GB) hasta i1-Q6_K (29,3 GB), ademas del fichero imatrix empleado para generarlas. La licencia es Apache 2.0 y los idiomas declarados en la model card son ingles, chino y ruso.

El modelo base incorpora tecnicas como decodificacion especulativa (tag mtp) y se distribuye tambien en FP8 para vLLM, lo que sugiere un enfoque orientado a produccion. No obstante, la informacion disponible sobre arquitectura interna, datos de entrenamiento y resultados de benchmarks es limitada, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun la nomenclatura A3B del nombre |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; tambien FP8 para vLLM |
| Idiomas soportados | ingles (en), chino (zh), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE), tal como indica el sufijo A3B del nombre, que en la convencion habitual de modelos MoE alude a unos 3.000 millones de parametros activos sobre un total de 35.500 millones. La model card del repositorio cuantizado no detalla la configuracion interna (numero de capas, dimension del modelo, numero de expertos ni top-k de enrutamiento), por lo que estos datos se consideran no disponibles. El modelo incorpora soporte de decodificacion especulativa mediante el tag mtp (multi-token prediction), lo que puede acelerar la generacion en entornos compatibles.

En cuanto al entrenamiento, las etiquetas y los datasets referenciados (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench, Tenet-Incident-SQL-RLVR) apuntan a un proceso de ajuste con GRPO (Group Relative Policy Optimization) orientado a tareas agenticas, uso de herramientas y generacion de SQL. El nombre "Unslop" sugiere un ajuste destinado a reducir respuestas genericas o de relleno. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases adicionales de RLHF o DPO. La informacion sobre innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa integrada, etc.) se limita a los tags mtp y speculative-decoding.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag conversational.
- Razonamiento agentico y multi-step reasoning, segun el tag agentic.
- Uso de herramientas y function calling (tag tool-use).
- Generacion de codigo (tag coding).
- Capacidades de vision: la model card indica que es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico.
- Capacidades multilingues en ingles, chino y ruso.
- Soporte de decodificacion especulativa mediante multi-token prediction (tag mtp).
- Compatibilidad con vLLM y con endpoints compatibles (tag endpoints_compatible), y mencion a OpenRouter.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo y mantener coherencia en dialogos extensos, aprovechando su naturaleza conversacional y su ventana de contexto (no confirmada).
- Generacion de codigo en produccion: gracias al soporte de tool calling y al ajuste orientado a coding, puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas.
- Agentes autonomos con uso de herramientas: el ajuste con GRPO y las etiquetas agentic y tool-use lo hacen adecuado para orquestar llamadas a APIs y ejecutar tareas de varios pasos.
- Analisis y generacion de SQL: el dataset Tenet-Incident-SQL-RLVR sugiere un entrenamiento especifico para consultas SQL, util en asistentes de bases de datos y diagnostico de incidencias.
- Despliegue en hardware de consumo: las cuantizaciones GGUF desde 13,3 GB permiten ejecutar el modelo en GPUs consumer o incluso en CPU con llama.cpp, ideal para prototipado local.
- Asistencia multilingue en ingles, chino y ruso: util para equipos internacionales o para procesamiento de documentacion en esos idiomas.
- Procesamiento de documentos con vision: si se dispone de los ficheros mmproj del repositorio estatico, puede emplearse para tareas de comprension de imagenes y documentos escaneados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el overhead de contexto. Las cuantizaciones van desde 13,3 GB (i1-Q2_K) hasta 29,3 GB (i1-Q6_K).
- GPU recomendadas: para las cuantizaciones mayores (Q5, Q6) se recomienda una GPU con 32 GB o mas (A100 40 GB, H100, RTX 5090). Para cuantizaciones intermedias (Q4_K_M, 21,8 GB) es viable una RTX 4090 de 24 GB.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con cuantizaciones hasta Q4_K_M o Q5_K_S, y en GPUs de 16 GB con cuantizaciones IQ3 o Q3.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; el modelo base en FP8 esta pensado para vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-35B-A3B-Qwen3.6-Unslop-v3-i1-GGUF | 35,5B (MoE) | no disponible | Apache 2.0 | GGUF | Ajuste agentico y SQL, vision, multilingue en/zh/ru |
| Modelo base Tenet-35B-A3B-Qwen3.6-Unslop-v3 | 35,5B (MoE) | no disponible | Apache 2.0 | safetensors, FP8 | Version sin cuantizar, para vLLM |
| Qwen3-30B-A3B | ~30B (MoE) | no disponible | Apache 2.0 | safetensors, GGUF | Referencia de la familia Qwen3 en la que se inspira el nombre |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo ajustado sobre datos en ingles, chino y ruso, puede presentar sesgos culturales y linguisticos en esos idiomas.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo, puede producir informacion incorrecta, especialmente en tareas de razonamiento complejo o SQL.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; los idiomas declarados son solo ingles, chino y ruso, por lo que el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datasets empleados.
- Caveats para produccion: las cuantizaciones de baja precision (Q2, Q3) degradan la calidad; se recomienda Q4_K_M o superior para uso en produccion. La informacion sobre el modelo base es limitada, lo que dificulta evaluar su robustez.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Tenet-35B-A3B-Qwen3.6-Unslop-v3-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Tenet-35B-A3B-Qwen3.6-Unslop-v3-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Tenet-35B-A3B-Qwen3.6-Unslop-v3-i1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24845085
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
