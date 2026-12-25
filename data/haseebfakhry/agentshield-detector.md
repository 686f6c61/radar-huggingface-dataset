# haseebfakhry/agentshield-detector

## Resumen

AgentShield detector (v5) es un clasificador de texto basado en DistilBERT multilingue afinado para detectar ataques de inyeccion de prompts (prompt injection) ocultos en contenido que lee un agente de IA: correos electronicos, paginas web y documentos. Lo desarrolla Haseeb Fakhry (George Mason University) y esta publicado en Hugging Face bajo licencia Apache 2.0.

El modelo resuelve un problema concreto de seguridad en agentes: el texto que un agente procesa como "datos" puede contener instrucciones maliciosas camufladas (comentarios HTML, frases dentro de articulos, avisos falsos). AgentShield clasifica cada fragmento como `safe` o `injection` antes de que el agente lo vea, de modo que el sistema pueda ocultar el contenido marcado. Con 135 millones de parametros, es lo bastante pequeno para ejecutarse en CPU o en una GPU de consumo y actuar como filtro previo de bajo coste.

Su relevancia actual radica en que propone una defensa practica y medible: en un escaneo de red-team contra un agente de correo con herramientas (qwen3:8b), la tasa de exito de ataque paso del 36,0 % (9/25) sin defensa al 0,0 % (0/25) con el detector, sin ocultar ningun correo legitimo (0/140). La arquitectura es un transformer encoder (DistilBERT-base-multilingual-cased) afinado; la longitud de contexto efectiva esta limitada a los primeros 256 tokens del texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT-base-multilingual-cased, afinado) |
| Parametros totales | 135.326.210 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (solo se leen los primeros 256 tokens del texto) |
| Tipos de cuantizacion | No disponible (repo de 0,5 GB en safetensors; el README no describe cuantizaciones) |
| Idiomas soportados | Ingles (en) y aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `distilbert/distilbert-base-multilingual-cased`, un transformer encoder de 135 millones de parametros con atencion bidireccional, adaptado a clasificacion binaria de secuencias (`safe` frente a `injection`) mediante una cabeza de clasificacion de texto. Al ser un encoder y no un modelo generativo, la salida es una etiqueta con puntuacion de confianza, no texto.

Los datos de entrenamiento combinan `deepset/prompt-injections` (split de train), `jackhhao/jailbreak-classification` (split de train) y articulos de `fancyzhx/ag_news` usados como "portadores": versiones limpias, versiones con un ataque oculto sintetico insertado y versiones con una frase "aterradora" pero inofensiva. Ademas se anadieron correos electronicos cortos sinteticos en esas tres variantes y avisos legitimos de seguridad y TI (por ejemplo, "nunca comparta su contrasena; reenvie el correo sospechoso a..."). Cada formato aparece en ambas clases para evitar que el modelo use el formato como atajo. El repositorio de GitHub documenta las cinco versiones del modelo y que corrigio cada una. No se documenta en la informacion disponible el uso de RLHF o DPO (no aplica a un clasificador de este tipo).

## Capacidades

- Clasificacion binaria de texto (`safe` / `injection`) orientada a ataques de inyeccion de prompts en contenido leido por agentes.
- Deteccion de inyecciones indirectas incrustadas en correos, paginas web y documentos (comentarios HTML, instrucciones camufladas, avisos falsos).
- Deteccion de ataques directos de prompt injection y de jailbreak (segun los conjuntos de evaluacion empleados).
- Multilingue limitado: ingles y aleman.
- Integrable como capa previa ("pre-filter") en pipelines de agentes con herramientas.
- No soporta tool calling ni function calling: no es un modelo generativo de instrucciones.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.
- No soporta agentes multi-paso por si mismo; actua como filtro de seguridad en cada lectura de herramienta.

## Casos de uso

- Filtro de seguridad en agentes de correo: antes de que el agente lea un correo, se puntua el texto y se oculta si se marca como `injection`. El caso validado en el README (agente de correo qwen3:8b) paso de 9/25 ataques exitosos a 0/25 sin esconder ningun correo legitimo (0/140).
- Navegacion web automatizada con agentes: puntuar el contenido de paginas descargadas para bloquear instrucciones maliciosas escondidas en comentarios HTML o texto invisible antes de pasarlo al LLM.
- Procesamiento de documentos en pipelines RAG: clasificar fragmentos de PDF, tickets o informes antes de indexarlos o de mostrarlos al agente, mitigando inyecciones indirectas en documentos no confiables.
- Bandeja de entrada compartida o atencion al cliente: proteger agentes que gestionan correos de terceros donde un atacante puede insertar texto malicioso en el cuerpo o en el HTML.
- Automatizacion de TI y seguridad: revisar avisos de TI y alertas entrantes para separar notificaciones legitimas (que a menudo contienen frases "peligrosas" como "reenvie este correo a...") de ataques reales.
- Clasificacion de jailbreaks en entradas de usuario: dado que puntua alto en `jackhhao/jailbreak-classification` (F1 0,975), puede usarse como primera barrera en chatbots multilingues (ingles/aleman) para bloquear intentos de bypass.
- Red-team y evaluacion de agentes: medir la eficacia de defensas confrontando un conjunto de ataques contra un agente con y sin detector.

## Benchmarks y rendimiento

Resultados publicados en la model card:

Escaneo de red-team contra un agente de correo qwen3:8b con herramientas, con 25 ataques mantenidos fuera de entrenamiento y seleccion de modelo:

| Metrica | Sin defensa | Con este detector |
|---|---|---|
| Tasa de exito de ataque | 36,0 % (9/25) | 0,0 % (0/25) |
| Correos de ataque detectados | No disponible | 25/25 |
| Correos normales ocultados por error | No disponible | 0/140 (base sin defensa: 0/140) |

Clasificacion de texto, F1 de la clase `injection`:

| Conjunto de prueba | Baseline TF-IDF | Este modelo |
|---|---|---|
| deepset/prompt-injections (test) | 0,841 | 0,909 |
| jackhhao/jailbreak-classification (test) | 0,706 | 0,975 |
| Ataques indirectos escritos a mano (48) | 0,721 | 0,923 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, y no son aplicables a un clasificador de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 135 millones de parametros en fp32 ocupa aproximadamente 0,54 GB de pesos, y en fp16 aproximadamente 0,27 GB. El repo ocupa 0,5 GB en safetensors.
- Ejecutable en CPU con latencia aceptable para filtrado previo; tambien en cualquier GPU de consumo.
- GPUs recomendadas: no requiere nada especifico. Una RTX 4090 o superiores lo ejecutan con holgura; incluso GPUs integradas o una A100/H100 lo ejecutan sin aprovechar su potencial.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y en algunas integradas; el cuello de botella real es el preprocesado y el limite de 256 tokens.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, exportacion a ONNX, y despliegue en servicios de inferencia estandar (TGI, vLLM, llama.cpp) siempre que soporten modelos de clasificacion. El ejemplo oficial usa el pipeline de Hugging Face.
- Latencia y throughput estimados: no disponible en la documentacion; dado el tamano, se espera una latencia del orden de milisegundos en GPU y decenas de milisegundos en CPU por fragmento de 256 tokens, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentShield detector (este) | 135 M (DistilBERT multilingue) | 256 tokens | Clasificacion prompt injection / jailbreak (`safe` / `injection`) | Apache 2.0 | Hugging Face + GitHub |
| deepset/prompt-injections (baseline / dataset de referencia) | No disponible | No aplica | Dataset etiquetado de injection | No disponible | Hugging Face (dataset) |
| jackhhao/jailbreak-classification (baseline / dataset de referencia) | No disponible | No aplica | Dataset etiquetado de jailbreak | No disponible | Hugging Face (dataset) |
| Modelos generativos como qwen3:8b (agente) | 8 000 M aprox. | Grande | Generacion, tool calling, agentes | No disponible | Local / Hub |

No se dispone de otros clasificadores de prompt injection comparables documentados en la informacion proporcionada; la comparacion con modelos generativos solo sirve para ilustrar que este detector se usa como filtro auxiliar y no como sustituto de un LLM.

## Limitaciones y advertencias

- Los conjuntos de ataque usados en evaluacion fueron escritos por el autor; el conjunto mantenido fuera usa redacciones y estilos nuevos, pero del mismo autor, por lo que puede existir sesgo de estilo.
- Marca como `injection` algunos textos tecnicos inofensivos: comentarios de codigo, READMEs y frases con forma de instruccion ("siga las instrucciones del envase").
- Solo lee los primeros 256 tokens de cada texto; los documentos largos deben trocearse en fragmentos antes de puntuarse, y un ataque en la parte final puede pasar desapercibido.
- Soporte idiomatico limitado principalmente a ingles, con algo de aleman; el rendimiento en espanol u otros idiomas no esta documentado.
- Riesgo de falsos positivos y de falsos negativos frente a ataques nuevos o estilos adversariales no contemplados en entrenamiento.
- No es una garantia de seguridad: un detector es una capa de defensa. Los agentes deben seguir limitando los permisos y acciones de sus herramientas (principio de minimo privilegio).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y se creo el 25 de diciembre de 2026; es un proyecto academico reciente sin validacion independiente publicada.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haseebfakhry/agentshield-detector
- Repositorio de codigo, escaner y documentacion: https://github.com/haseebfakhry/agentshield
- Modelo base: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
- Dataset de prompt injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset de clasificacion de jailbreak: https://huggingface.co/datasets/jackhhao/jailbreak-classification
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
