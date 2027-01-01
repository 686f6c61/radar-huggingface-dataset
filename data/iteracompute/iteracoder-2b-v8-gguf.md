# IteraCompute/IteraCoder-2B-v8-GGUF

## Resumen

IteraCoder-2B-v8-GGUF es la distribucion en formato GGUF del modelo IteraCoder-2B-v8 de IteraCompute, un modelo de lenguaje especializado en generacion de codigo y uso de herramientas (tool use) con aproximadamente 1.943 millones de parametros. Deriva del modelo base Qwen/Qwen3.5-2B y ha sido afinado por IteraCompute con un pipeline de tres etapas SFT + ORPO + KL-RLVR, segun indica la model card.

El modelo se presenta como un "agente de codigo adaptativo" orientado a entornos con recursos limitados: la propia model card lo posiciona para GPU de 2 a 4 GB de VRAM o incluso portatiles, con cuantizaciones Q4_K_M (1.23 GiB), Q6_K (1.50 GiB) y Q8_0 (1.93 GiB). Su interes reside en combinar capacidades de codigo y tool calling en un tamano muy reducido, lo que permite ejecucion local con Ollama, llama.cpp o LM Studio.

La relevancia ahora es la de un modelo de bolsillo para agentes de codigo locales: el autor declara cifras de 56,10 % Pass@1 y 84,35 % de tool use, ademas de una velocidad citada como "2,40x faster", sin detallar metodologia ni comparativas en la informacion disponible. El repositorio es de muy reciente creacion (1 de enero de 2027) y no presenta descargas ni valoraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (inferido del modelo base Qwen/Qwen3.5-2B; no detallado en la model card) |
| Parametros totales | 1.942.653.248 (≈1,94 B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (formato GGUF) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors disponible en el modelo base IteraCompute/IteraCoder-2B-v8) |

Detalle de ficheros GGUF publicados en el repositorio:

| Fichero | Cuantizacion | Tamano |
|---|---|---|
| IteraCoder-2B-v8-Q4_K_M.gguf | Q4_K_M | 1261,7 MiB (1,23 GiB) |
| IteraCoder-2B-v8-Q6_K.gguf | Q6_K | 1531,9 MiB (1,50 GiB) |
| IteraCoder-2B-v8-Q8_0.gguf | Q8_0 | 1980,5 MiB (1,93 GiB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna. Los metadatos indican que el modelo base previo al afinado es Qwen/Qwen3.5-2B, por lo que cabe esperar una arquitectura transformer decoder-only con unos 1,94 mil millones de parametros; el repositorio no publica configuracion de capas, atencion ni dimension de contexto.

El entrenamiento del modelo IteraCoder-2B-v8 (origen de esta version GGUF) se describe como un pipeline de tres etapas: SFT (supervised fine-tuning), ORPO (preference optimization) y KL-RLVR (refuerzo con verificador basado en reglas, con penalizacion KL). El autor menciona un harness oficial de evaluacion EvalPlus, BFCL y LiveCodeBench en su ecosistema de herramientas, pero no se aportan datos de volumen de tokens, composicion del dataset ni detalles del RLHF/DPO mas alla de los nombres de las etapas. La model card tambien hace referencia a un comportamiento "adaptativo" y a una reduccion del uso de etiquetas think, aunque no cuantifica ese efecto para esta variante de 2B.

## Capacidades

- Generacion de texto y generacion de codigo en varios lenguajes (la model card no enumera los lenguajes concretos).
- Uso de herramientas y function calling: la model card cita un 84,35 % de Tool-Use como metrica principal.
- Razonamiento multi-paso orientado a tareas de agente, con mencion a "adaptive coding agent".
- Modo conversacional: el tag "conversational" y el uso con `-cnv` en llama.cpp indican soporte de chat multi-turno.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos del Hub.
- Etiquetas think para razonamiento interno (la model card hace referencia a su gestion adaptativa).
- No hay evidencia en la informacion disponible de capacidades de vision, audio o multimodalidad en esta variante mientras los modelos hermanos de la familia si mencionan "Vision + MTP".

## Casos de uso

- Asistente de codigo en local para portatiles: con la cuantizacion Q4_K_M (1,23 GiB) el modelo cabe en equipos integrados o con 2-4 GB de VRAM, y puede usarse como autocompletado y explicacion de codigo en un IDE via Ollama o llama.cpp sin envio de datos a la nube.
- Agente de edicion en pipelines de CI/CD: su soporte de tool calling y modo conversacional permite integrarlo en scripts que consulten APIs internas (linters, correctores, endpoints de test) mediante function calling, con el requisito de validar previamente la fiabilidad de las llamadas declarada por el autor (84,35 % en tool use).
- Automatizacion de pruebas y generacion de tests unitarios: el modelo base esta afinado sobre harness tipo EvalPlus, por lo que es plausible su uso para proponer casos de prueba, aunque conviene revisar manualmente las propuestas por el tamano reducido.
- Prototipado de agentes de bajo coste en entornos sin GPU: con 1,23-1,93 GiB de peso se puede ejecutar en CPU con llama.cpp para demos, pruebas de concepto o bots internos con presupuesto de hardware minimo.
- Traduccion y asistencia tecnica bilingue ingles-chino: al soportar ingles y chino, puede usarse en documentacion tecnica, comentarios de codigo y atencion de dudas en ambos idiomas, siempre que la precision linguistica se valide frente a modelos mayores.
- Despliegue en ara dispositivos perifericos o edge computing: con el peso tan bajo y cuantizacion agresiva se puede incrustar en herramientas de linea de comandos o servicios ligeros que requieran un asistente de codigo sin llamadas externas.
- Evaluacion comparativa y fine-tuning posterior: el modelo, con licencia Apache 2.0, puede servir como base para investigacion academica en tecnicas de tool use o RLVR en modelos pequenos, tomando como referencia los resultados publicados por el autor.

## Benchmarks y rendimiento

Datos citados en la model card del autor (sin desglose de metodologia ni comparativa en la informacion disponible):

| Metrica | IteraCoder-2B-v8 |
|---|---|
| Pass@1 | 56,10 % |
| Tool-Use | 84,35 % |
| Velocidad relativa | 2,40x faster (referencia no especificada) |

No se han publicado resultados de benchmarks detallados (MMLU, HumanEval, GSM8K, LiveCodeBench, etc.) en la informacion disponible. La referencia a un benchmark "36-Task Deterministic" aparece solo como pie de imagen de la model card, sin resultados numericos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-1,6 GB con Q4_K_M (con overhead de contexto y runtime); 1,6-2 GB con Q6_K; unos 2-2,3 GB con Q8_0.
- GPU recomendadas: segun el autor, una GPU de 2-4 GB de VRAM o un portatil con CPU; tarjetas como RTX 3050 (4 GB), GTX 1650 (4 GB) o iGPUs modernas con memoria compartida son suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, y con llama.cpp en CPU (por ejemplo, Apple Silicon o CPUs AVX2).
- Opciones de despliegue: Ollama (`ollama run hf.co/IteraCompute/IteraCoder-2B-v8-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ... -cnv`), LM Studio y, por estar en formato GGUF estandar, herramientas compatibles con llama.cpp como servidores tipo OpenAI. No se menciona soporte para vLLM o TGI (no disponible en la model card).
- Latencia y throughput: el autor cita "2,40x faster" frente a una referencia no especificada; no se aportan tokens por segundo ni latencia absoluta en la informacion disponible.

## Comparativa con modelos similares

La informacion disponible no proporciona datos comparativos entre modelos, pero la propia organizacion publica variantes de la misma familia con los mismos ejes de diseno. Se resumen a continuacion.

| Modelo | Parametros | Contexto | Tool-Use / Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-2B-v8-GGUF (este) | 1,94 B | No disponible | 84,35 % / 56,10 % citado por el autor | Apache 2.0 | GGUF en HF; Ollama, LM Studio, llama.cpp |
| IteraCoder-2B-v3 | ~2 B (familia) | No disponible | 86,1 % "closure" (dato del autor) | No disponible en la informacion | GGUF 1,23 GiB en HF |
| IteraCoder-4B-v4-GGUF | ~4 B (familia) | No disponible | 100 % tight-budget tool-use (dato del autor) | No disponible en la informacion | GGUF 2,62 GiB en HF |
| IteraCoder-9B-v3-GGUF | ~9 B (familia) | No disponible | 100 % tight-budget tool-use (dato del autor) | No disponible en la informacion | GGUF 5,43 GiB en HF |

## Limitaciones y advertencias

- Sesgos conocidos: la model card no documenta sesgos; al ser un modelo bilingue en-ingles/chino entrenado por un tercero sobre Qwen, pueden heredarse sesgos del modelo base, pero no hay evidencia en la documentacion disponible.
- Riesgo de alucinacion: con solo ~1,94 B de parametros y sin datos de evaluaciones independientes, es esperable una mayor tasa de codigo incorrecto o llamadas a herramientas erroneas en tareas largas o complejas; no hay medicion publica de fiabilidad.
- Limites de contexto e idioma: la longitud de contexto no se publica; los idiomas soportados declarados son ingles y chino, por lo que la calidad en castellano u otros idiomas no esta garantizada.
- Restricciones de licencia: la licencia declarada es Apache 2.0 para esta distribucion; sin embargo, no se especifica la licencia del modelo base Qwen/Qwen3.5-2B ni los terminos de uso comercial de los datos de instruccion, por lo que conviene revisar la licencia del modelo base IteraCompute/IteraCoder-2B-v8 antes de uso comercial.
- Caveat de produccion: los repositorios tienen 0 descargas y 0 likes en el momento de la consulta; las cifras de Pass@1, Tool-Use y velocidad son declaraciones del autor sin terceros independientes, por lo que se recomienda validacion propia antes de desplegar en entornos criticos.
- Cuantizacion: las cuantizaciones Q4_K_M y Q6_K pueden degradar la precision en tool calling en comparacion con Q8_0; no se publican resultados de evaluacion por cuantizacion.
- Metadatos incompletos: faltan datos sobre contexto nativo, tokens de entrenamiento, arquitectura exacta, metodologia de los benchmarks y tamano de los datasets, lo que limita la reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-2B-v8-GGUF
- Modelo base en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-2B-v8
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.5-2B
- Coleccion "IteraCoder Adaptive Family": https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Organizacion IteraCompute en Hugging Face: https://huggingface.co/IteraCompute
- Plataforma de API de IteraCompute: https://iteracompute.com/
- Documentacion de la API: https://iteracompute.com/docs.html
- Catalogo de modelos: https://iteracompute.com/models/
- Herramienta IteraBot: https://iteracompute.com/harness/
- Repositorio GitHub de IteraBot-Releases: https://github.com/IteraCompute/IteraBot-Releases
- Repositorio de cuantizacion qwen4-35b-a3b-quant: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Repositorio iteracoder-4b-adaptive: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Repositorio agent-skills-mcp: https://github.com/IteraCompute/agent-skills-mcp
