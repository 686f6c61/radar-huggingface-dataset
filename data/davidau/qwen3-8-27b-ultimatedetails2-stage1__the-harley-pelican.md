# DavidAU/Qwen3.8-27B-UltimateDetails2-stage1__The-Harley-Pelican

## Resumen

Qwen3.8-27B-UltimateDetails2-stage1__The-Harley-Pelican es un ajuste fino (finetune) del modelo Qwen/Qwen3.8-27B publicado por el usuario DavidAU en Hugging Face. Se trata de la primera etapa (stage1) de un pipeline de ajuste multi-etapa que el autor denomina "Cold Fusion" y "GAIN Training", orientado a eliminar restricciones de seguridad (variante "heretic", "uncensored") y a incorporar un sistema propio de modos de razonamiento e instruccion denominado "Turbo Brilliance". El modelo conserva la arquitectura del base Qwen3.8-27B, con 27.781.427.952 parametros reales segun los pesos en safetensors y un repositorio de 55,6 GB.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors y bfloat16, y esta etiquetado como pipeline image-text-to-text, lo que sugiere que hereda capacidades multimodales del modelo base. La model card declara soporte para 16 idiomas (arabe, chino, ingles, frances, aleman, hindi, indonesio, italiano, japones, coreano, polaco, portugues, ruso, espanol, tailandes y vietnamita), aunque el campo `language` del repositorio solo lista ingles, lo que constituye una discrepancia a tener en cuenta.

La relevancia de esta publicacion es doble: por un lado, demuestra el ecosistema de ajustes comunitarios agresivos sobre modelos Qwen de gran tamano; por otro, su model card es un ejemplo de documentacion atipica, con sistemas embebidos de ayuda interactiva (introducir "help" en el prompt activa menus de modos), 27 modos de razonamiento, 27 modos de instruccion y lo que el autor llama "AI Constructs" y "AGI Constructs". No se han publicado resultados de benchmarks verificables en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.8-27B; tag `qwen3_5` en transformers) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 256.000 tokens (maximo declarado); minimo recomendado 32k, sugerido 64k-128k |
| Tipos de cuantizacion | bfloat16 en el repositorio fuente; GGUFs publicados en repositorios separados del mismo autor (no disponibles en este repo) |
| Idiomas soportados | 16 segun la model card: ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (el campo `language` del repo solo declara en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16); GGUF en repositorios derivados |
| Libreria | transformers |
| Tamano del repositorio | 55,6 GB |
| Modelo base | Qwen/Qwen3.8-27B |
| Pipeline | image-text-to-text |
| Datasets de ajuste | DavidAU/Polar-STRICT-Datasets, DavidAU/F451-STRICT-Datasets |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de aproximadamente 27,8 mil millones de parametros. El autor no documenta en esta ficha la arquitectura interna del base (numero de capas, dimension oculta, mecanismo de atencion), por lo que esos detalles deben consultarse en la model card de Qwen. El ajuste se realizo con la libreria Unsloth, segun los tags, y se describe como "multi-stage tuned": esta publicacion corresponde a la etapa 1 de un proceso mayor, derivado de un proyecto mas amplio denominado "TURBO Fable Cold Fusion 735-882".

El entrenamiento utiliza dos datasets propios del autor, Polar-STRICT-Datasets y F451-STRICT-Datasets, cuyos contenidos y volumen de tokens no se detallan. La model card menciona tecnicas propietarias con nombres comerciales ("Cold Fusion", "GAIN Training", "Turbo Brilliance V2 50X AGI") sin especificar metodos tecnicos verificables como RLHF, DPO o SFT con cantidades concretas de datos. La innovacion declarada mas concreta es un sistema embebido de modos: 27 modos de razonamiento, 27 modos de instruccion, 9 modos de razonamiento "Xhigh", 15 "AI Constructs", 5 "Super AI Constructs" y 21 "AGI Constructs", activables mediante el prompt "help". No hay evidencia publica independiente de como se implementan estos modos a nivel de pesos.

## Capacidades

- Generacion de texto conversacional y creativo, con enfasis declarado en escritura creativa, ficcion, narrativa de todos los generos y roleplaying.
- Razonamiento multi-paso mediante los modos de razonamiento declarados (27 modos, 9 de ellos "Xhigh"), con etiquetas think para el modo de pensamiento.
- Generacion de codigo: el autor incluye un "Coder AI Construct" entre los modos disponibles.
- Capacidades multimodales de entrada imagen-texto, heredadas del pipeline image-text-to-text del modelo base.
- Soporte de tool calling y function calling: la model card recomienda temperatura 0,6-0,7 para herramientas y agentes, lo que implica uso previsto en flujos con herramientas, aunque no se detalla el formato.
- Uso como agente: incluye un "Agent AI Construct" y un "Brainstorm Business AI Construct" orientados a flujos de trabajo y tareas de negocio.
- Multilingue: 16 idiomas declarados en la model card.
- Sistema de ayuda interactiva embebido: introducir "help" como prompt activa menus de modos y documentacion interna.
- Generacion de SVG y contenido estructurado (se muestran ejemplos de SVG de pelicanos en la model card).
- Modo "uncensored"/"heretic": el ajuste elimina total o parcialmente las capas de rechazo del modelo base.

## Casos de uso

- Escritura creativa y narrativa larga: el modelo esta ajustado especificamente para ficcion, cuentos y generacion por generos; sus 256k tokens de contexto permiten mantener coherencia en novelas o sagas con tramas y personajes extensos.
- Roleplaying y simulacion de personajes: los modos de instruccion y el ajuste "uncensored" lo hacen adecuado para chatbots de personaje sin las restricciones del base, con temperatura recomendada de 1,0.
- Asistencia a guionistas y autores: generacion de borradores, reescrituras y continuaciones de manuscritos de decenas de miles de palabras gracias a la ventana de contexto extendida.
- Agentes autonomos con herramientas: el "Agent AI Construct" y la recomendacion de temperatura 0,6-0,7 para tools sugieren su uso en pipelines de agentes que encadenan llamadas a funciones y razonamiento multi-paso.
- Generacion de codigo en entornos controlados: el "Coder AI Construct" permite tareas de autocompletado, explicacion y refactorizacion; conviene validar la salida porque no hay benchmarks publicados de HumanEval o similares.
- Procesamiento de documentos largos con imagen: al heredar el pipeline image-text-to-text, puede emplearse en extraccion y resumen de informes con graficos o capturas, dentro de los 256k tokens de contexto.
- Generacion de graficos vectoriales (SVG): la model card muestra ejemplos de SVG generados, util para prototipado rapido de iconos o ilustraciones simples.
- Experimentacion en investigacion sobre alineacion: al ser una variante "heretic" con licencia Apache 2.0, sirve como caso de estudio de eliminacion de rechazos y de sus efectos en calidad y seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye ejemplos cualitativos (una prueba con 8.000 tokens de instrucciones procesados en unos 60 segundos y una salida de 3.000 tokens, y un ejemplo de 30 paginas sobre "como salvar el planeta"), pero no tablas de MMLU, HumanEval, GSM8K ni comparaciones numericas verificables.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 55,6 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 80 GB para inferencia comoda con contexto moderado.
- VRAM con cuantizacion: en Q8 ronda los 28-30 GB; en Q4_K_M alrededor de 16-18 GB (estimaciones para un denso de 27,8B; los GGUFs se publican en repositorios separados del autor).
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para bfloat16 con contexto largo; en consumer, RTX 4090 (24 GB) solo con cuantizacion agresiva y contexto recortado; configuraciones multi-GPU (2x RTX 4090 o 2x RTX 3090) para cuantizaciones intermedias.
- Cabe en GPU consumer: si, con cuantizacion Q4/Q5 en GPUs de 24 GB, aceptando reduccion de contexto efectivo; el contexto de 256k completo exige hardware de datacenter.
- Opciones de despliegue: transformers (formato nativo del repo), vLLM y TGI para serving en bfloat16, llama.cpp/Ollama/LM Studio con los GGUFs derivados; Unsloth para reajuste.
- Latencia y throughput: no disponibles de forma medida; el unico dato cualitativo es el ejemplo del autor (procesamiento de ~8.000 tokens de entrada y generacion de ~3.000 tokens en unos 60 segundos), sin especificar hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-UltimateDetails2-stage1 (este) | 27,8B | 256k | Apache 2.0 | Finetune comunitario "uncensored" con modos embebidos; sin benchmarks publicados |
| Qwen/Qwen3.8-27B (base) | ~27B | 256k (heredado) | Apache 2.0 | Modelo original con alineacion estandar; referencia de calidad y seguridad |
| Variantes del mismo autor (Qwen3.8-40B-Ultimate-Heretic, Qwen3.8-31B-Looping-Transformer) | 31B-40B | no disponible | Apache 2.0 | Ajustes relacionados del mismo autor; el de 31B es un transformer con looping experimental |
| Alternativas densas de ~27-32B de otros laboratorios | ~27-32B | variable | variable | No disponibles en la informacion proporcionada; la comparacion cuantitativa exigiria benchmarks que este modelo no publica |

La comparacion mas directa es con el modelo base Qwen3.8-27B: este finetune anade modos de operacion y elimina rechazos, pero no aporta evidencia de mejoras medibles en tareas estandar y puede degradar el rendimiento del base en tareas que dependian de su alineacion.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad, por lo que la calidad real frente al base es desconocida.
- Modelo "uncensored"/"heretic": se ha eliminado o reducido deliberadamente la alineacion de seguridad; puede generar contenido danino, ilegal o sexualmente explicito. No apto para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo elevado de alucinacion: los finetunes con enfasis en creatividad y roleplaying tienden a priorizar coherencia narrativa sobre veracidad; no recomendado para tareas factuales sin verificacion.
- Documentacion no verificable: terminos como "Cold Fusion", "GAIN Training" o "Turbo Brilliance V2 50X AGI" no describen metodos tecnicos comprobables; los "AGI Constructs" son etiquetas comerciales, no capacidades AGI reales.
- Discrepancia de idiomas: la model card declara 16 idiomas, pero el campo `language` del repositorio solo indica ingles; el rendimiento multilingue real no esta verificado.
- Contexto de 256k: aunque se declara, el rendimiento en contextos muy largos no esta medido y el coste de VRAM es prohibitivo en consumer.
- Es una etapa 1 de un pipeline multi-etapa: puede presentar comportamientos inestables o incompletos respecto a versiones posteriores del mismo autor.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado sin alineacion.
- Dependencia de configuracion especifica (temperatura, top-k, top-p, min-p) documentada por el autor; usar otros valores puede degradar la calidad de los modos embebidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DavidAU/Qwen3.8-27B-UltimateDetails2-stage1__The-Harley-Pelican
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- Repositorio de GGUFs y documentacion critica de uso: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Proyecto del que deriva: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Variante 40B relacionada: https://huggingface.co/DavidAU/Qwen3.8-40B-Ultimate-Heretic-Uncensored
- Variante 31B looping transformer: https://huggingface.co/DavidAU/Qwen3.8-31B-Looping-Transformer-Ablit-Heretic-ARA-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset Polar-STRICT: https://huggingface.co/datasets/DavidAU/Polar-STRICT-Datasets
- Dataset F451-STRICT: https://huggingface.co/datasets/DavidAU/F451-STRICT-Datasets
