# ggufvault/keyboard-gemma4-e2b-GGUF

## Resumen

keyboard-gemma4-e2b-GGUF es la versión cuantizada en formato GGUF del modelo makes-sense/keyboard-gemma4-e2b, un modelo multimodal de tipo image-text-to-text derivado de google/gemma-4-E2B-it y afinado específicamente para tareas de teclado: autocompletado de texto, corrección de erratas y filtrado de mensajes riesgosos. Lo publica el usuario ggufvault, que actúa únicamente como cuantizador (no como autor del modelo base), y ofrece los ficheros en cuantizaciones estáticas K-Quant (Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp para su uso en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base parte de la arquitectura Gemma4ForConditionalGeneration, con aproximadamente 5,10 mil millones de parámetros según la model card (el Hub reporta 4.628.569.635 parámetros de pesos completos, discrepancia que conviene verificar). Su entrenamiento recurre a GRPO y a una técnica llamada Halo sobre el dataset makes-sense/keyboard-train, y está orientado a un caso de uso muy concreto: asistencia de escritura en tiempo real con capacidad de visión (acepta imagen y texto como entrada). La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

Su relevancia radica en que empaqueta un modelo especializado de asistencia de teclado en cuantizaciones listas para ejecutarse en local, con un chat template de Gemma 4 embebido en el GGUF y métricas de mejora frente a Gemma 4 E2B base en tareas de autocompletado, corrección y "guard" de mensajes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal, image-text-to-text) |
| Parametros totales | 5,10B según model card; 4.628.569.635 según metadatos del Hub (discrepancia no resuelta) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-Quant estáticas); también existe un repo aparte con iQuants (IQ4_NL, IQ4_XS, IQ3_M, etc.) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero mmproj para la parte de visión) |

Datos adicionales: pipeline image-text-to-text; librería transformers; tamaño del repo 13,4 GB; chat template "Gemma 4 Turn Format" embebido en el GGUF (18.566 caracteres, compatible con --jinja); valores por defecto de muestreo temperature=1.0, top_p=0.95, top_k=64; tokens de parada `<turn|>` y `<eos>`.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma4ForConditionalGeneration de google/gemma-4-E2B-it, un transformer multimodal que acepta entradas de imagen y texto y produce texto. La model card no detalla la composición interna de la torre de visión ni la del decodificador, ni el número de capas, dimensiones o mecanismo de atención; tampoco indica la longitud de contexto soportada. La parte de visión se distribuye como fichero mmproj en el ecosistema GGUF/llama.cpp.

El afinado del modelo base (makes-sense/keyboard-gemma4-e2b) se realizó sobre el dataset makes-sense/keyboard-train y emplea GRPO (Group Relative Policy Optimization, una variante de RL para modelos de razonamiento) junto con una técnica denominada Halo, cuyo funcionamiento no se describe en la información disponible. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de SFT o DPO. La cuantización de esta ficha es puramente de conversión estática K-Quant con llama.cpp, calibrada con el corpus bartowski_v6 (mezcla de chat multi-turno, tool calling, matemáticas de tipo GSM8K y código Python), sin reentrenamiento de pesos.

## Capacidades

- Generación de texto conversacional en inglés con el formato de turnos de Gemma 4.
- Autocompletado de texto orientado a teclado: la model card reporta mejoras en "keystrokes saved per prompt" frente a Gemma 4 E2B base tanto en chat como en mensajes de commit.
- Corrección de erratas ("typo-correction"), con métricas de "keystrokes saved per 100 words" en escenarios con una errata cada 50 palabras y con erratas reales extraídas de commits.
- Capacidad de "guard": clasificación de mensajes mezclados para retener mensajes riesgosos, con balanced accuracy de 0,895 y 95,1 % de retención correcta a 20 falsos bloqueos por cada 1.000.
- Entrada multimodal imagen-texto (pipeline image-text-to-text), con fichero mmproj para la torre de visión en llama.cpp.
- Soporte de plantilla de chat con tool calling y contenido de razonamiento (etiquetas think) en el chat template de Gemma 4.
- Multilingüe: no; el modelo declara únicamente inglés.
- Capacidades de audio: no disponibles.

## Casos de uso

- Autocompletado en editores de código y texto: el modelo puede sugerir continuaciones de prompt con ahorro medido de pulsaciones (+0,443 pulsaciones por prompt en chat y +0,154 en mensajes de commit frente al base), integrándose como servicio local vía llama.cpp u Ollama en el flujo de escritura.
- Corrección ortográfica y de erratas en tiempo real: las métricas de "Fix" (+10,4 pulsaciones ahorradas por cada 100 palabras en chat y +3,6 con erratas reales de commits) lo hacen adecuado para un corrector que actúa sobre el texto antes de enviarlo.
- Asistencia en la redacción de mensajes de commit: el modelo está específicamente evaluado en este dominio, por lo que puede generar y corregir mensajes de commit en pipelines de integración con Git.
- Filtrado o "guard" de mensajes en aplicaciones de mensajería: con balanced accuracy de 0,895 y 95,1 % de retención correcta a 20 falsos bloqueos por 1.000, sirve como capa de moderación previa al envío en chats corporativos o comunitarios.
- Asistencia multimodal en escritorio: al aceptar imagen y texto, puede analizar capturas de pantalla (por ejemplo, de un editor o de un formulario) y proponer texto o correcciones, desplegado en local con LM Studio u Ollama.
- Despliegue en local sin conexión para privacidad: al ser GGUF con cuantizaciones Q4_K_M a Q6_K, puede ejecutarse en estaciones de trabajo sin GPU de datacenter, manteniendo los datos del usuario en el dispositivo.
- Integración en asistentes de escritura con tool calling: el chat template de Gemma 4 incluye soporte de herramientas, lo que permite conectar el modelo a funciones de edición, búsqueda o envío de texto en aplicaciones de productividad.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas del modelo base (pre-cuantización) copiadas de makes-sense/keyboard-gemma4-e2b:

| Tarea (unidad) | Conjunto | Gemma 4 E2B base | Este modelo | Cambio |
|---|---|---|---|---|
| Complete (pulsaciones ahorradas por prompt) | chat | -1,148 | +0,443 | +1,591 [+1,512, +1,665] |
| Complete (pulsaciones ahorradas por prompt) | mensajes de commit | -1,287 | +0,154 | +1,441 [+1,364, +1,513] |
| Fix (pulsaciones ahorradas por 100 palabras, 1 errata cada 50) | chat | -218,6 | +10,4 | +229,3 [+208,5, +251,5] |
| Fix (pulsaciones ahorradas por 100 palabras, 1 errata cada 50) | mensajes de commit | -83,9 | +7,4 | +91,2 [+70,0, +116,2] |
| Fix (pulsaciones ahorradas por 100 palabras, 1 errata cada 50) | erratas reales de commits | -121,3 | +3,6 | +124,9 [+100,7, +153,3] |
| Guard (balanced accuracy) | mensajes mezclados | 0,866 | 0,895 | +0,029 [+0,016, +0,043] |
| Guard (retención correcta a 20 falsos bloqueos por 1.000) | mensajes mezclados | 78,1 % | 95,1 % | +19,1 pts [+10,4, +24,9] |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni métricas específicas de las versiones cuantizadas Q6_K, Q5_K_M o Q4_K_M.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia orientativa a partir de los 4,63B parámetros de los metadatos del Hub, Q4_K_M ocuparía aproximadamente 2,8-3,2 GB, Q5_K_M en torno a 3,3-3,7 GB y Q6_K alrededor de 3,8-4,3 GB, más el fichero mmproj y el overhead de contexto; estas cifras son estimaciones, no datos publicados.
- GPU recomendadas: no disponibles en la información. Por tamaño, el modelo cabe en GPU de consumo como RTX 4090, RTX 3090 o RTX 4070 Ti, y en GPUs de datacenter como A100 o H100 con holgura.
- Compatibilidad con GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más de VRAM usando Q4_K_M o Q5_K_M; no confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card. También es compatible con transformers (librería declarada) aunque el formato GGUF está pensado para llama.cpp y derivados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/keyboard-gemma4-e2b-GGUF (este) | 5,10B (card) / 4,63B (Hub) | no disponible | Apache 2.0 | GGUF (Q6_K, Q5_K_M, Q4_K_M) | Hugging Face |
| makes-sense/keyboard-gemma4-e2b | no disponible | no disponible | Apache 2.0 | pesos originales | Hugging Face |
| google/gemma-4-E2B-it | no disponible | no disponible | no disponible en la información | no disponible | Hugging Face |
| ggufvault/keyboard-gemma4-e2b-i1-GGUF | no disponible | no disponible | Apache 2.0 (heredada) | GGUF con iQuants (IQ4_NL, IQ4_XS, IQ3_M, etc.) | Hugging Face |

La comparativa se limita a la propia familia del modelo, ya que la información disponible no incluye datos de modelos alternativos de asistencia de teclado ni de cuantizaciones de terceros. En rendimiento, la referencia es la tabla de benchmarks frente a Gemma 4 E2B base incluida en la sección anterior.

## Limitaciones y advertencias

- Idioma: el modelo declara únicamente inglés; su rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- Longitud de contexto: no disponible; no debe asumirse una ventana amplia sin verificarla en la configuración de llama.cpp.
- Discrepancia de parámetros: la model card indica 5,10B y los metadatos del Hub 4.628.569.635; conviene comprobar el tamaño real antes de dimensionar hardware.
- Cuantización: las métricas publicadas corresponden al modelo base sin cuantizar; las versiones Q6_K, Q5_K_M y Q4_K_M pueden degradar ligeramente el rendimiento, especialmente en Q4_K_M.
- Riesgo de alucinación: no hay evaluación publicada de alucinación; al estar afinado para autocompletado y corrección, puede generar texto plausible pero incorrecto en contextos fuera de dominio.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de google/gemma-4-E2B-it y la información no detalla si existen términos adicionales de Google aplicables al modelo base.
- Uso en producción: el modelo está especializado en teclado (autocompletado, erratas, guard); no es un modelo de propósito general y su uso fuera de esas tareas no está validado.
- El repositorio no tiene "likes" ni documentación de terceros que confirme su estabilidad; fue creado y actualizado en diciembre de 2026.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/keyboard-gemma4-e2b-GGUF
- Modelo base: https://huggingface.co/makes-sense/keyboard-gemma4-e2b
- Linaje upstream: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio de iQuants: https://huggingface.co/ggufvault/keyboard-gemma4-e2b-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset de entrenamiento: makes-sense/keyboard-train (referenciado en la model card; no se proporciona URL directa)
- llama.cpp: https://github.com/ggml-org/llama.cpp
