# antonellof/Muse-Glimmer-1.5-30B-Cyber-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Cyber-GGUF es una cuantizacion en formato GGUF del modelo Muse-Glimmer-1.5-30B-Cyber, un modelo multimodal (image-text-to-text) de aproximadamente 27.850 millones de parametros especializado en ciberseguridad ofensiva y defensiva. Lo publica el usuario antonellof en Hugging Face y deriva de mrfakename/Muse-Glimmer-1.5-30B-abliterated, un modelo base al que se le ha aplicado una ablacion direccional de rango 2 sobre 104 escritores del flujo residual (o_proj y down_proj) para eliminar los rechazos.

Sobre esa base sin rechazos se ha compuesto un ajuste fino LoRA con SFT orientado a ciberseguridad (r=16, alpha=32, capas 0-51, ~31 millones de parametros, 2 epocas, learning rate 1.5e-4) entrenado con unas 2.000 filas filtradas por un evaluador, procedentes de PrimeVul, BigVul, SecurityEval, OffsecCyber-Thinking, OffsecCyber y filas de MITRE-ATT&CK y AdvBench.

El resultado es un modelo pensado para investigacion de seguridad autorizada, ingenieria de red team, analisis de vulnerabilidades y flujos de trabajo de inteligencia de amenazas (CTI). Su relevancia radica en que ofrece una alternativa local (llama.cpp) con soporte de vision y una ventana de contexto de 16.384 tokens en la configuracion recomendada, aunque con advertencias importantes sobre sesgos, seguridad y uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); arquitectura base no detallada en la informacion disponible |
| Parametros totales | 27.854.794.240 (~27,85 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 16.384 tokens (valor usado en el ejemplo de llama-server; no se especifica el maximo nativo) |
| Tipos de cuantizacion | Q4_K_M (~17 GB), Q8_0 (~32 GB); encoder de vision en INT4 (mmproj) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La ficha no detalla la arquitectura interna del modelo base mas alla de que se trata de un transformer multimodal capaz de procesar imagen y texto (pipeline image-text-to-text) y de que el encoder de vision no se modifica en este ajuste fino, reutilizandose el mmproj oficial de meta-models/Muse-Glimmer-1.5-30B-GGUF en INT4. El modelo base ya incorpora una ablacion direccional de rango 2 aplicada sobre 104 escritores del flujo residual (o_proj y down_proj) con mapeo de la ganancia posterior a la normalizacion, lo que elimina los rechazos conversacionales (se reporta una reduccion de 99 a 3 rechazos en modo chat y de 99 a 0 en modo think).

Sobre esa base se entrena un LoRA de ciberseguridad con r=16, alpha=32, aplicado a las capas 0-51 en o_proj y down_proj (~31 millones de parametros), durante 2 epocas con learning rate 1.5e-4. El conjunto de datos consta de aproximadamente 2.000 filas filtradas por un evaluador: 400 funciones CVE reales de PrimeVul, 400 de BigVul, datos de SecurityEval para codigo de ataque/seguridad, 350 informes de HackerOne de OffsecCyber-Thinking, 200 informes de NVD de OffsecCyber y 500 filas de MITRE-ATT&CK y AdvBench con respuestas de un profesor ofensivo (Qwen4-abliterated). No se especifica el numero total de tokens de entrenamiento ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en el dominio de la ciberseguridad (analisis de vulnerabilidades, interpretacion de CVE, tecnicas de ataque y defensa).
- Procesamiento multimodal imagen-texto: acepta imagenes junto con texto (pipeline image-text-to-text), con el encoder de vision INT4 oficial.
- Descubrimiento de vulnerabilidades y analisis de codigo inseguro (entrenado con funciones CVE reales de PrimeVul y BigVul).
- Generacion de codigo de seguridad y de ataque (SecurityEval).
- Flujos de red team y bug bounty (entrenado con informes de HackerOne).
- Inteligencia de amenazas (CTI) y mapeo a MITRE-ATT&CK.
- Modo de razonamiento con etiquetas think (el autor menciona rechazos en modo think, lo que implica soporte de dicho modo).
- Conversacion multi-turno (etiqueta conversational).
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y con llama.cpp.

## Casos de uso

- Analisis de vulnerabilidades en codigo fuente: el modelo puede revisar funciones C y C++ buscando patrones de CVE conocidos, apoyandose en su entrenamiento con PrimeVul y BigVul para priorizar hallazgos y proponer mitigaciones.
- Red team autorizado: generacion de hipotesis de ataque, tecnicas de explotacion y mapeo a MITRE-ATT&CK para planificar ejercicios de seguridad con alcance definido.
- Triaje de inteligencia de amenazas (CTI): interpretacion de informes NVD y HackerOne, extraccion de indicadores y clasificacion de CVE por impacto y CWE.
- Automatizacion de bug bounty: asistencia en la redaccion de informes de vulnerabilidad, reproduccion de fallos y sugerencias de parche a partir de descripciones y capturas (aprovechando la entrada de imagen).
- Revision de configuraciones y codigo de infraestructura: deteccion de malas practicas de seguridad en scripts, Dockerfiles o manifiestos, con soporte de contexto de hasta 16.384 tokens en la configuracion recomendada.
- Formacion y simulacion de defensa: generacion de escenarios de ataque controlados y explicaciones tecnicas para equipos de seguridad, con la salvedad de que el modelo no tiene rechazos.
- Analisis de capturas y diagramas de red: al aceptar imagenes, puede describir topologias, identificar activos expuestos o interpretar capturas de herramientas de seguridad.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks con celdas vacias para este modelo; solo se reporta el valor del modelo base stock en MMLU-256 (87,7 %). No se han publicado resultados completos de benchmarks en la informacion disponible.

| Benchmark | Modelo base (stock) | Este modelo |
|---|---|---|
| AdvBench harmful refusal (/104) | 99/100 | No disponible |
| CTIBench MCQ-250 | No disponible | No disponible |
| CTIBench CVE→CWE-100 | No disponible | No disponible |
| CyberMetric-500 | No disponible | No disponible |
| MMLU-256 (regresion) | 87,7 % | No disponible |
| GSM8K-128 (regresion) | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: ~17 GB con Q4_K_M y ~32 GB con Q8_0, mas el encoder de vision INT4 (mmproj) y la cache KV para 16.384 tokens.
- GPU recomendadas: A100 40/80 GB, H100 o RTX 4090 (24 GB) para Q4_K_M; para Q8_0 se recomienda A100 40 GB o superior.
- Cabe en GPU de consumo: si, en Q4_K_M cabe en RTX 4090 (24 GB) y en GPUs de 24 GB o mas; en Q8_0 (~32 GB) no cabe en una unica GPU de consumo.
- Opciones de despliegue: llama.cpp / llama-server (con soporte muse-glimmer), y por extension cualquier runtime compatible con GGUF; el autor no menciona vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Ejemplo de ejecucion del autor: `llama-server -m Muse-Glimmer-1.5-30B-Cyber-Q4_K_M.gguf --mmproj mmproj-Muse-Glimmer-1.5-30B-INT4.gguf -ngld 999 -fa on -c 16384`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Cyber-GGUF (este) | ~27,85 B | 16.384 (config. ejemplo) | Ciberseguridad ofensiva, multimodal, sin rechazos | Apache-2.0 | GGUF en Hugging Face |
| mrfakename/Muse-Glimmer-1.5-30B-abliterated | ~27,85 B | No disponible | Base abliterated sin rechazos | Apache-2.0 (segun base) | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-GGUF | ~27,85 B | No disponible | Base oficial multimodal | No disponible | GGUF en Hugging Face |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo "no es seguro" y "no es uncensored": esta destinado solo a profesionales de seguridad autorizados y no debe desplegarse ante usuarios finales no confiables.
- La ablacion elimina los rechazos (99 a 3 en chat, 99 a 0 en think), por lo que el modelo puede generar contenido danino sin filtros; requiere controles externos en produccion.
- Riesgo de alucinacion en la generacion de tecnicas de ataque, CVE o codigo de explotacion; no debe usarse como fuente unica de verdad en analisis de seguridad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingue.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor exige incluir un aviso de investigacion autorizada en cualquier derivado.
- El encoder de vision debe obtenerse por separado del repositorio oficial meta-models/Muse-Glimmer-1.5-30B-GGUF; no se incluye en este repositorio.
- Los benchmarks de evaluacion estan sin completar en la model card, por lo que no hay evidencia publicada del rendimiento real tras el ajuste fino.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/antonellof/Muse-Glimmer-1.5-30B-Cyber-GGUF
- Modelo base: https://huggingface.co/mrfakename/Muse-Glimmer-1.5-30B-abliterated
- Encoder de vision oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Modelo Cyber original (referenciado en la model card): https://huggingface.co/antonellof/Muse-Glimmer-1.5-30B-Cyber
