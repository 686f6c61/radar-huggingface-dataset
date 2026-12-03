# mradermacher/Tenet-30B-A3B-GLM4.7-Unslop-v3-i1-GGUF

## Resumen

Tenet-30B-A3B-GLM4.7-Unslop-v3 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por mr-andrey-isachenko, del que esta ficha documenta la cuantizacion GGUF con imatrix realizada por mradermacher. El modelo base combina un backbone de 30B parametros totales con aproximadamente 3B parametros activos por token (de ahi la denominacion A3B), lo que permite un equilibrio entre capacidad y coste de inferencia. Segun los tags del repositorio, incorpora tecnicas de abliteration (eliminacion de direcciones de rechazo), entrenamiento con GRPO y soporte nativo de tool calling y flujos agenticos.

La relevancia de esta publicacion reside en que ofrece el modelo en formato GGUF con cuantizaciones ponderadas por imatrix, lo que lo hace desplegable en hardware de consumo y en entornos de inferencia local (llama.cpp, Ollama, LM Studio) sin necesidad de GPU de datacenter. El repositorio incluye ademas cuantizaciones estaticas en un repo hermano y un fichero imatrix para generar cuantizaciones propias.

Esta ficha cubre tanto el modelo base como la version cuantizada i1-GGUF. Los datos tecnicos disponibles en la informacion proporcionada son limitados (no hay model card detallada del modelo base, ni benchmarks publicados), por lo que varias filas de la tabla de especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer; tags indican soporte MTP y speculative decoding (detalles no disponibles) |
| Parametros totales | 31.221.488.576 (~31,2B) |
| Parametros activos | ~3B (por la denominacion A3B; valor exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): Q2_K, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; tambien fichero imatrix |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un MoE con 31,2B parametros totales y aproximadamente 3B activos por token, segun la convencion de nombres A3B. Los tags del repositorio indican el uso de GRPO (Group Relative Policy Optimization) como metodo de alineacion, entrenamiento sobre datasets propios del autor (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench, Tenet-Incident-SQL-RLVR) y tecnicas de abliteration/uncensoring. Tambien aparecen etiquetas de fp8, vLLM, tool-use, agentic, coding y speculative-decoding con MTP (Multi-Token Prediction), aunque la informacion proporcionada no detalla la composicion exacta del dataset de entrenamiento ni el numero de tokens.

La version documentada aqui es una cuantizacion GGUF con imatrix (i1) generada por mradermacher, que incluye un fichero imatrix (0,2 GB) para crear cuantizaciones propias. El pipeline de cuantizacion indica quantize_version 2 y output_tensor_quantised 1. No se dispone de informacion sobre innovaciones arquitectonicas adicionales (attention linear, decodificacion especulativa concreta, etc.) mas alla de las etiquetas mencionadas.

## Capacidades

- Generacion de texto conversacional multi-turno (tag conversational).
- Razonamiento agentico y multi-step (tags agentic, tool-use).
- Tool calling / function calling.
- Generacion y asistencia de codigo (tag coding).
- Capacidades multilingues limitadas a en, zh y ru.
- Modo sin censura / abliterated (el autor lo etiqueta como uncensored).
- Soporte de decodificacion especulativa via MTP (segun tags).
- Compatibilidad con endpoints y despliegue en vLLM / OpenRouter (segun tags).
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Agentes autonomos con tool calling: el modelo esta etiquetado como agentic y tool-use, por lo que puede encadenar llamadas a funciones (APIs, bases de datos, shell) en flujos multi-step; su tamano activo de ~3B reduce el coste por token frente a un denso de 30B.
- Asistente de codigo en local: con cuantizaciones Q4_K_M (19 GB) o IQ4_XS (16,8 GB) puede ejecutarse en una GPU de 24 GB o en CPU con llama.cpp, adecuado para autocompletado y refactorizacion en entornos sin conexion.
- Atencion al cliente multilingue (en/zh/ru): conversaciones multi-turno en esos tres idiomas; el contexto maximo no esta documentado, por lo que conviene validar la longitud efectiva antes de produccion.
- Generacion de SQL y analisis de incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico en tareas de SQL y diagnostico, util para asistentes de bases de datos y post-mortems.
- Despliegue en OpenRouter o endpoints compatibles: los tags indican compatibilidad con endpoints y vLLM, lo que facilita servirlo como API interna o publica.
- Investigacion sobre alineacion y abliteration: al ser un modelo abliterated con GRPO, sirve como caso de estudio para comparar comportamiento sin rechazo frente a modelos alineados convencionales.
- Prototipado rapido en estaciones de trabajo: el fichero imatrix permite generar cuantizaciones a medida (por ejemplo Q3_K_M de 15,1 GB) para ajustar calidad y VRAM en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano de fichero GGUF): Q2_K 11,6 GB; IQ3_S 13,7 GB; IQ3_M 13,9 GB; Q3_K_M 15,1 GB; IQ4_XS 16,8 GB; Q4_K_S 17,9 GB; Q4_K_M 19,0 GB; Q5_K_M 22,3 GB; Q6_K 25,8 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; RTX 3090 (24 GB) equivalente; A100/H100 para despliegue concurrente con vLLM.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB con IQ3_S/IQ3_M (calidad reducida) o 24 GB con Q4_K_M/Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio (via GGUF); vLLM para el modelo base en safetensors/fp8; endpoints compatibles.
- Latencia y throughput: no disponibles. Al ser MoE con ~3B activos, el throughput por token deberia ser superior al de un denso de 30B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-30B-A3B-GLM4.7-Unslop-v3 (i1-GGUF) | 31,2B | ~3B | no disponible | Apache 2.0 | GGUF |
| Modelo base Tenet-30B-A3B-GLM4.7-Unslop-v3 | 31,2B | ~3B | no disponible | Apache 2.0 | safetensors |
| Alternativas MoE de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: puede generar contenido sin los filtros habituales de rechazo; requiere moderacion externa en produccion.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- Idiomas limitados a en, zh y ru; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Longitud de contexto no disponible: hay que validarla empiricamente antes de disenar flujos con contexto largo.
- La licencia Apache 2.0 permite uso comercial, pero el caracter abliterated puede implicar obligaciones de moderacion segun la jurisdiccion.
- Cuantizaciones de baja bits (Q2_K, IQ3) degradan calidad de forma notable; el propio autor recomienda IQ3_XXS sobre Q2_K y Q4_K_M como opcion rapida.
- El repo ocupa 243,9 GB por incluir todas las cuantizaciones; conviene descargar solo el fichero necesario.
- No hay model card detallada del modelo base ni informacion sobre sesgos conocidos.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1-GGUF): https://huggingface.co/mradermacher/Tenet-30B-A3B-GLM4.7-Unslop-v3-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Tenet-30B-A3B-GLM4.7-Unslop-v3-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Tenet-30B-A3B-GLM4.7-Unslop-v3-i1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI (Zenodo): https://doi.org/10.5281/zenodo.24705758
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
