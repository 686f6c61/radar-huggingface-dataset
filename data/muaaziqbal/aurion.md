# muaaziqbal/AURION

## Resumen

AURION V5.0 es un proyecto de ecosistema de IA local-first publicado por Muaaz Iqbal (Kasur, Punjab, Pakistan) bajo el identificador `muaaziqbal/AURION` en Hugging Face. El componente central publicado es un modelo de lenguaje de 8.190.735.360 parámetros en formato GGUF (cuantización Q4_K_M de aproximadamente 5 GB), etiquetado como `text-generation` y distribuido con licencia Apache 2.0. Alrededor de ese modelo base, la model card describe una capa de ecosistema escrita en Python con solo biblioteca estándar: gateway de proveedores, perfiles de prompt especializados, gestión de proyectos y tareas, memoria con RAG y centro de seguridad.

El modelo está orientado a un caso de uso muy concreto: asistente personal multilingüe con énfasis en urdu, roman-urdu, hindi y árabe, con soporte declarado de tool calling, agentes, código, documentos de oficina y tareas administrativas. La versión V5.0 mantiene sin cambios los pesos del modelo base de 8B respecto a versiones anteriores y añade únicamente la capa de ecosistema y los perfiles de prompt; la propia model card advierte que los 27 perfiles especializados no son 27 modelos independientes.

Su relevancia actual es limitada pero identificable: se trata de uno de los pocos repositorios GGUF que declara soporte explícito de urdu y roman-urdu junto a inglés, hindi y árabe, con despliegue local vía Ollama y sin dependencias externas. No obstante, la documentación mezcla especificaciones verificables con afirmaciones de marketing no respaldadas por benchmarks públicos, por lo que debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no especifica la arquitectura del transformer base) |
| Parametros totales | 8.190.735.360 (8B) |
| Parametros activos | No aplica (no se declara MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, ~5 GB); no se detallan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | ur, en, hi, ar, zh, es, fr, tr, ps, fa, ru, de, bn (13 idiomas en metadatos); la model card afirma "119+ languages" sin desglose |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con Ollama y endpoints) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base: no se indica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones de atencion o mecanismo de atencion empleado. Los metadatos del Hub confirman 8.190.735.360 parametros de pesos completos y un tamano de repositorio de 33,7 GB, lo que sugiere que el repositorio contiene multiples artefactos ademas del GGUF Q4_K_M de 5 GB (posiblemente pesos en otros formatos, media y codigo del ecosistema).

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. La model card menciona un "updated AURION model prompt" en V5.0 y la existencia de 27 perfiles de prompt especializados en 8 departamentos, pero aclara explicitamente que se trata de perfiles de prompt y no de modelos independientes. La capa de ecosistema V5 (gateway, AgentOS, ProjectOS, Memory v5 + RAG, Security Center) esta implementada en Python con solo biblioteca estandar y no forma parte de los pesos del modelo.

## Capacidades

- Generacion de texto conversacional multilingue, con enfasis declarado en urdu, roman-urdu, hindi y arabe, y soporte de ingles, chino, espanol, frances, turco, pashto, persa, ruso, aleman y bengali segun metadatos.
- Tool calling y function calling, segun los tags del repositorio (`tool-use`, `agent`).
- Soporte de agentes y razonamiento multi-paso mediante la capa AgentOS del ecosistema (cola de workers acotada y contratos de tarea despachados por modelo).
- Generacion de codigo, segun el tag `coding` y la descripcion del ecosistema.
- Memoria persistente y recuperacion aumentada (Memory v5 + RAG) a nivel de ecosistema, no del modelo base.
- Capacidades multimodales declaradas en tags: vision, text-to-image, image-to-image, image-editing, image-generation, text-to-video, video-generation, text-to-speech, speech-to-text y text-to-audio. La model card asocia estas capacidades a componentes del ecosistema (Piper, Whisper, Stable Diffusion) y no al modelo GGUF de 8B, que es exclusivamente de generacion de texto.
- Dominio medico y quirurgico declarado en tags (`medical`, `surgical`, `medicine`), sin documentacion tecnica que lo respalde.
- Gestion de documentos de oficina, tareas administrativas y control del PC, segun la descripcion del ecosistema.

## Casos de uso

- Asistente personal multilingue en urdu y roman-urdu: el modelo puede mantener conversaciones multi-turno en escritura urdu y en transliteracion latina, un nicho poco cubierto por modelos abiertos. Es adecuado porque los metadatos declaran explicitamente `ur` y el tag `roman-urdu`, aunque no se publica evaluacion de calidad por idioma.
- Atencion al cliente en mercados de Asia del Sur: con soporte de hindi, urdu, arabe y bengali, puede gestionar consultas en varios idiomas desde un unico despliegue local via Ollama, evitando costes de API en entornos con conectividad limitada.
- Despliegue offline en equipos de sobremesa: el GGUF Q4_K_M de 5 GB cabe en GPUs de consumo con 8 GB de VRAM o en CPU con RAM suficiente, lo que permite ejecutar el asistente sin conexion en oficinas o administraciones con requisitos de privacidad.
- Automatizacion de tareas administrativas y documentos de oficina: la capa ProjectOS permite registrar proyectos y tareas secuenciales con dependencias, util para flujos de gestion documental en pequenas organizaciones.
- Integracion en pipelines de codigo asistido: el tag `coding` y el soporte de tool calling permiten conectarlo a un gateway compatible con OpenAI para autocompletado o generacion de scripts en entornos locales.
- Prototipado de agentes con memoria: Memory v5 + RAG y AgentOS permiten construir asistentes con memoria persistente y perfiles de prompt por departamento sin instalar dependencias externas, adecuado para pruebas de concepto en investigacion aplicada.
- Evaluacion de modelos multilingues de bajo coste: investigadores que necesiten una linea base GGUF para urdu o roman-urdu pueden usar el modelo como referencia, siempre que validen su calidad con benchmarks propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones multilingues, y las afirmaciones de capacidades no van acompanadas de metricas verificables.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantizacion Q4_K_M publicada (5 GB de pesos mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090). En GPUs de datacenter como A100 o H100 el modelo cabe con holgura, pero el rendimiento estara limitado por el propio tamano del modelo, no por la GPU.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM usando Q4_K_M. En configuraciones con menos VRAM puede ejecutarse parcialmente en CPU.
- Opciones de despliegue: Ollama (soporte declarado en tags), llama.cpp (formato GGUF), y servidores compatibles con endpoints de Hugging Face. La capa de ecosistema V5 usa un gateway propio que enruta entre Ollama local, APIs compatibles con OpenAI y la Inference API de Hugging Face.
- Latencia y throughput estimados: no disponibles. No se publican mediciones de tokens por segundo ni latencia en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas destacados | Licencia | Formato |
|---|---|---|---|---|---|
| AURION V5.0 (8B) | 8,19B | No disponible | ur, roman-urdu, hi, ar, en (13 en metadatos) | Apache 2.0 | GGUF |
| Llama 3.1 8B Instruct | 8,03B | 128K | en, es, fr, de, hi, ar y otros | Llama 3.1 Community | safetensors, GGUF |
| Qwen2.5 7B Instruct | 7,62B | 128K | zh, en, ar, es y otros | Apache 2.0 | safetensors, GGUF |
| Mistral 7B Instruct v0.3 | 7,24B | 32K | en, fr, de, es, it | Apache 2.0 | safetensors, GGUF |

AURION comparte el rango de parametros y la licencia Apache 2.0 con Qwen2.5 y Mistral, y el formato GGUF con todos ellos. Su diferenciador declarado es el soporte de urdu y roman-urdu, ausente o debil en los comparables. En cambio, no publica longitud de contexto ni benchmarks, frente a los 128K y evaluaciones publicas de Llama 3.1 y Qwen2.5. La comparativa de rendimiento no puede establecerse con datos disponibles.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de calidad en generacion, codigo, matematicas ni multilingue.
- Arquitectura y datos de entrenamiento no documentados: se desconoce el modelo base, el corpus y el proceso de alineacion, lo que impide auditar sesgos o procedencia de datos.
- Longitud de contexto no especificada: no se puede planificar el uso en tareas de contexto largo sin medirla empiricamente.
- Discrepancia entre metadatos y model card: los metadatos listan 13 idiomas, mientras la model card afirma "119+ languages" sin desglose ni evaluacion.
- Capacidades multimodales y medicas declaradas en tags pero no atribuidas al modelo GGUF: la vision, generacion de imagen/video/audio y el dominio medico corresponden a componentes del ecosistema (Piper, Whisper, Stable Diffusion) o a afirmaciones sin respaldo tecnico. No deben asumirse en el modelo de 8B.
- Riesgo de alucinacion elevado en dominios especializados, especialmente medico y quirurgico, donde no hay validacion publicada y el uso en produccion sanitaria seria irresponsable sin evaluacion clinica.
- La model card mezcla especificaciones verificables con lenguaje promocional (trailers, "0.6B a 671B", edicion gobierno): la escalera de tamanos anunciada no esta respaldada por artefactos publicados en la informacion disponible.
- Licencia Apache 2.0 permisiva para uso comercial, pero la model card menciona una "Organization/Government edition" con "licensed code words" cuya condiciones no se detallan; conviene revisar el archivo LICENSE y cualquier termino adicional del repositorio.
- El ecosistema V5 (gateway, AgentOS, ProjectOS) se describe con limitaciones reconocidas por el autor: sin ejecucion paralela, sin recuperacion robusta de tareas interrumpidas y con perfiles de prompt que no son agentes independientes con uso de herramientas.
- Repositorio de 33,7 GB con multiples artefactos y media: el despliegue debe seleccionar solo el GGUF necesario, no el repositorio completo.

## Enlaces

- Hugging Face: https://huggingface.co/muaaziqbal/AURION
- Licencia: https://huggingface.co/muaaziqbal/AURION/blob/main/LICENSE
- GGUF Q4_K_M: https://huggingface.co/muaaziqbal/AURION/blob/main/AURION-8B-Q4_K_M.gguf
- Perfil del autor en GitHub: https://github.com/muaaz-iqbal
- Plataforma Mizanora: https://mizanoraorg.web.app
- Ollama: https://ollama.com
- Trailer AURION 4.0 (Google Drive): https://drive.google.com/file/d/1waRWDgCwHPFc_hMz4VoD1asu9GvZ7av4/view
- Trailer AURION 3.1 (Google Drive): https://drive.google.com/file/d/1dJuz0r8Bs3arl_WxcrybM6FQ0zs-mVr1/view
