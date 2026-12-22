# mradermacher/AgentSafeEvo-Defender-Qwen3-14B-GGUF

## Resumen

AgentSafeEvo-Defender-Qwen3-14B-GGUF es la version cuantizada en formato GGUF del modelo AgentSafeEvo-Defender-Qwen3-14B, un ajuste fino de Qwen3-14B orientado a la seguridad de agentes y al uso de herramientas. Lo publica mradermacher, que actua como cuantizador del modelo original de lalalamdbf, y esta pensado para ejecutarse en entornos locales mediante llama.cpp u Ollama.

El modelo hereda la arquitectura Qwen3 de 14.768.307.200 parametros y se ha entrenado con tecnicas de aprendizaje por refuerzo (GRPO) segun las etiquetas de la model card, con foco en agent safety y tool-use. Su relevancia inmediata reside en la disponibilidad de cuantizaciones estaticas desde Q2_K (5,9 GB) hasta Q8_0 (15,8 GB), lo que permite desplegarlo en GPU de consumo con cuantizaciones de 4 y 5 bits.

La informacion disponible es limitada: la model card no detalla longitud de contexto, licencia, datos de entrenamiento ni resultados de benchmarks, por lo que varios campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion del modelo base en transformers) |

## Arquitectura y entrenamiento

El modelo base es AgentSafeEvo-Defender-Qwen3-14B, un ajuste de Qwen3-14B. Las etiquetas del repositorio indican entrenamiento con aprendizaje por refuerzo mediante GRPO (Group Relative Policy Optimization), orientado a la seguridad de agentes y al uso de herramientas. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases adicionales de RLHF o DPO.

Esta version concreta es una cuantizacion estatica generada por mradermacher a partir del modelo base. La model card indica que las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicacion, y que las cuantizaciones IQ suelen ser preferibles frente a cuantizaciones no-IQ de tamano similar.

## Capacidades

- Generacion de texto conversacional en ingles.
- Uso de herramientas (tool calling / function calling), segun las etiquetas del modelo.
- Comportamiento orientado a agentes y a seguridad de agentes (agent safety).
- Razonamiento multi-paso como parte del entrenamiento con RL/GRPO.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Evaluacion de seguridad de agentes: el modelo puede emplearse como componente de defensa o filtro en pipelines de agentes que ejecutan herramientas, aprovechando su ajuste especifico en agent safety.
- Despliegue local de un asistente con tool calling: con cuantizaciones Q4_K_M (9,1 GB) puede ejecutarse en una GPU de consumo y gestionar llamadas a funciones en aplicaciones de escritorio.
- Prototipado de agentes en entornos sin conexion: las cuantizaciones Q2_K y Q3_K permiten ejecutar el modelo en equipos con 8-12 GB de VRAM para pruebas de concepto.
- Investigacion sobre RL aplicado a seguridad: util como punto de partida para comparar comportamientos de agentes entrenados con GRPO frente a modelos base.
- Integracion en pipelines de CI/CD para validacion de prompts y herramientas: el modelo puede actuar como verificador de acciones propuestas por otros agentes antes de su ejecucion.
- Servidores de inferencia ligeros con llama.cpp u Ollama: la disponibilidad de multiples cuantizaciones permite ajustar el equilibrio entre calidad y latencia segun el hardware.
- Educacion y demostraciones: su tamano de 14B y formato GGUF facilitan ejecuciones reproducibles en portatiles y estaciones de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): aproximadamente 6-7 GB con Q2_K, 9-10 GB con Q4_K_M, 12-13 GB con Q6_K y 16-17 GB con Q8_0.
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K y Q8_0 con margen; RTX 4080/4070 Ti (16 GB) para Q5_K_M y Q6_K; RTX 4060 Ti (16 GB) o RTX 3060 (12 GB) para Q4_K_M.
- Cabe en GPU de consumo: si, desde Q2_K hasta Q6_K en tarjetas de 12-16 GB; Q8_0 requiere 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base en transformers puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AgentSafeEvo-Defender-Qwen3-14B-GGUF | 14,77B | no disponible | no disponible | GGUF | Ajuste GRPO para agent safety y tool-use |
| Qwen3-14B (base) | 14,77B | no disponible | no disponible | safetensors, GGUF | Modelo base sin ajuste de seguridad de agentes |
| Alternativas de 14B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La licencia no esta indicada en la informacion disponible, por lo que debe verificarse antes de cualquier uso comercial.
- El modelo esta orientado al ingles; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su rendimiento frente al modelo base.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad; la model card recomienda Q4_K_S, Q4_K_M y Q8_0 para un buen equilibrio.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Al ser un ajuste con RL orientado a seguridad de agentes, su comportamiento fuera de ese dominio no esta caracterizado.
- La model card advierte de que las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/AgentSafeEvo-Defender-Qwen3-14B-GGUF
- Modelo base: https://huggingface.co/lalalamdbf/AgentSafeEvo-Defender-Qwen3-14B
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#AgentSafeEvo-Defender-Qwen3-14B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
