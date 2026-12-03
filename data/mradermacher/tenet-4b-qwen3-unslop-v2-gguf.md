# mradermacher/Tenet-4B-Qwen3-Unslop-v2-GGUF

## Resumen

Tenet-4B-Qwen3-Unslop-v2-GGUF es la distribucion en formato GGUF del modelo Tenet-4B-Qwen3-Unslop-v2, desarrollado originalmente por mr-andrey-isachenko y cuantizado por mradermacher. Se trata de un ajuste fino (fine-tune) de la familia Qwen3 con 4.022.468.096 parametros totales, orientado a razonamiento con modo thinking, uso de herramientas (tool-use), generacion de codigo y comportamiento agentico. La denominacion "Unslop" y las etiquetas asociadas indican un entrenamiento dirigido a reducir respuestas genericas y a eliminar restricciones de rechazo (abliterated/uncensored) mediante tecnicas de RL (GRPO) sobre datasets propios.

El modelo parte de la arquitectura Qwen3, un transformer denso (no MoE) de aproximadamente 4.000 millones de parametros, lo que lo situa en la gama de modelos pequenos desplegables en hardware de consumo. Su interes practico radica en que combina capacidades de razonamiento explicito con una licencia Apache 2.0 permisiva y disponibilidad en multiples cuantizaciones GGUF, desde 1,8 GB (Q2_K) hasta 8,2 GB (f16), lo que permite ejecutarlo en GPUs de gama media e incluso en CPU.

Esta ficha se centra en la version GGUF publicada por mradermacher, que incluye cuantizaciones estaticas (Q2_K a Q8_0 y f16) y remite a una version separada con cuantizaciones ponderadas/imatrix (i1-GGUF). El repositorio ocupa 36,4 GB e incluye los pesos en safetensors del modelo base ademas de los ficheros GGUF. La model card no proporciona detalles sobre el proceso de entrenamiento, la composicion del dataset ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3 (no MoE) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; version i1-GGUF con cuantizaciones ponderadas/imatrix |
| Idiomas soportados | en, zh, ru (segun metadatos de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors (modelo base) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen3 de aproximadamente 4.000 millones de parametros, una arquitectura transformer densa con atencion estandar (no se documentan variantes hibridas ni SSM). La model card no detalla el numero de capas, dimensiones ocultas, cabezas de atencion ni la longitud de contexto nativa, por lo que estos datos deben consultarse en la documentacion de la familia Qwen3 subyacente. Tampoco se especifica si incorpora innovaciones como decodificacion especulativa o atencion lineal.

En cuanto al entrenamiento, los metadatos y etiquetas indican el uso de GRPO (Group Relative Policy Optimization) sobre datasets propios del autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. Las etiquetas "unslop", "abliterated" y "uncensored" sugieren un proceso deliberado de reduccion de rechazos y de respuestas genericas, mientras que "reasoning", "thinking" y "agentic" apuntan a un entrenamiento orientado a cadenas de razonamiento y uso de herramientas. No se publica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases adicionales de RLHF o DPO mas alla del RL con GRPO mencionado.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking (cadenas de razonamiento explicitas).
- Generacion y asistencia en codigo, incluida la etiqueta "coding" y el dataset de RLVR orientado a SQL (Tenet-Incident-SQL-RLVR).
- Tool calling / function calling, segun la etiqueta "tool-use".
- Comportamiento agentico y razonamiento multi-paso ("agentic").
- Capacidades multilingues limitadas a ingles, chino y ruso segun los metadatos.
- Comportamiento "abliterated/uncensored": menor tendencia a rechazar peticiones.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible") y despliegue en vLLM segun las etiquetas.

## Casos de uso

- Asistente de codigo en local: con cuantizaciones Q4_K_M (2,6 GB) o Q5_K_M (3,0 GB) el modelo cabe en GPUs de consumo y puede integrarse en editores o pipelines de CI/CD para autocompletado, generacion de tests y revision de parches, apoyandose en su soporte de tool calling.
- Agente de automatizacion con herramientas: su etiqueta "agentic" y "tool-use" permiten construir agentes que encadenen llamadas a APIs, ejecucion de comandos y consultas a bases de datos en varios pasos.
- Generacion y depuracion de SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico en consultas SQL y analisis de incidentes, adecuado para asistentes de analitica de datos.
- Razonamiento asistido con modo thinking: para tareas de analisis, planificacion o resolucion de problemas donde interesa exponer el razonamiento intermedio antes de la respuesta final.
- Despliegue en entornos con recursos limitados: la cuantizacion Q2_K (1,8 GB) permite ejecucion en CPU o GPUs con poca VRAM mediante llama.cpp u Ollama, util para prototipos y demos offline.
- Procesamiento multilingue en ingles, chino y ruso: traduccion, resumen y atencion al cliente en esos tres idiomas, siempre que se valide la calidad real por idioma.
- Experimentacion en investigacion: al ser Apache 2.0 y estar disponible en GGUF y safetensors, sirve como base para estudios de alineacion, abliteration y evaluacion de sesgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~1,8 GB; Q3_K_M ~2,2 GB; IQ4_XS ~2,4 GB; Q4_K_M ~2,6 GB; Q5_K_M ~3,0 GB; Q6_K ~3,4 GB; Q8_0 ~4,4 GB; f16 ~8,2 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4/Q5 (por ejemplo, RTX 3060, RTX 4060, RTX 4090); A100/H100 no son necesarias para este tamano, aunque pueden usarse para mayor throughput.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas con 6 GB o mas para Q4_K_M; las cuantizaciones Q2/Q3 pueden ejecutarse incluso en iGPU o CPU.
- Opciones de despliegue: llama.cpp, Ollama, y segun las etiquetas vLLM y endpoints compatibles; el formato GGUF es directamente compatible con llama.cpp y derivados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-4B-Qwen3-Unslop-v2 (este) | 4,02 B | no disponible | Apache 2.0 | GGUF, safetensors | Fine-tune Qwen3 con RL (GRPO), abliterated, thinking y tool-use |
| Qwen3-4B (base de la familia) | ~4 B | no disponible en esta ficha | Apache 2.0 (segun familia Qwen3) | safetensors, GGUF (terceros) | Modelo original sin el ajuste Unslop; referencia de capacidades base |
| Otros fine-tunes Qwen3 de ~4B en GGUF | ~4 B | variable | variable | GGUF | Alternativas de la comunidad; no se dispone de datos comparativos de rendimiento |

No se dispone de resultados de benchmarks que permitan una comparacion cuantitativa con alternativas; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real frente a Qwen3-4B base u otros fine-tunes es desconocido.
- El caracter "abliterated/uncensored" implica menor filtrado de contenido: puede generar respuestas inapropiadas, ofensivas o inseguras, lo que requiere moderacion adicional en produccion.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Idiomas limitados a ingles, chino y ruso segun los metadatos; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Longitud de contexto no documentada en la model card; debe verificarse antes de usarla en tareas de contexto largo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets de entrenamiento pueden tener sus propias condiciones; conviene revisar la licencia del modelo original de Qwen3 y de los datasets citados.
- El repositorio incluye pesos safetensors y GGUF (36,4 GB), lo que exige espacio en disco considerable si se descarga completo.
- Al ser un fine-tune de la comunidad, no cuenta con el soporte ni las garantias de un modelo oficial.

## Enlaces

- Hugging Face (esta version GGUF): https://huggingface.co/mradermacher/Tenet-4B-Qwen3-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-4B-Qwen3-Unslop-v2
- Cuantizaciones i1 (ponderadas/imatrix): https://huggingface.co/mradermacher/Tenet-4B-Qwen3-Unslop-v2-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Tenet-4B-Qwen3-Unslop-v2-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24705758
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
