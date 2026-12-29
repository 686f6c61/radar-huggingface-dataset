# ggufvault/keyboard-gemma4-e2b-GGUF

## Resumen

keyboard-gemma4-e2b-GGUF es la version cuantizada en formato GGUF del modelo makes-sense/keyboard-gemma4-e2b, un ajuste fino de google/gemma-4-E2B-it orientado a tareas de teclado: autocompletado de texto, correccion de erratas y clasificacion de seguridad de mensajes. La cuantizacion la ha realizado el usuario ggufvault mediante llama.cpp en variantes estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M), pensadas para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base emplea la arquitectura Gemma4ForConditionalGeneration, con unos 5,10B de parametros segun la model card (4.628.569.635 segun los metadatos del Hub) y capacidad multimodal de vision con soporte de proyector mmproj. El repositorio ocupa 13,4 GB e incluye la plantilla de chat de Gemma 4 en formato turno con soporte de tool calling y etiquetas think para el razonamiento.

Su relevancia radica en que ofrece un asistente especializado de teclado ejecutable en hardware local, con mejoras medidas frente al Gemma 4 E2B base en ahorro de pulsaciones, correccion de erratas y precision en la deteccion de mensajes de riesgo, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (multimodal, vision) |
| Parametros totales | 5,10B (model card); 4.628.569.635 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1 separado |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj para vision) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it y se ajusta sobre el dataset makes-sense/keyboard-train para tareas ligadas al teclado. La arquitectura declarada es Gemma4ForConditionalGeneration, con soporte multimodal de imagen y texto mediante un proyector mmproj. La model card menciona GRPO y "halo" entre las etiquetas, lo que indica entrenamiento con refuerzo mediante Group Relative Policy Optimization, aunque no se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset.

Las cuantizaciones se generan con llama.cpp en formato K-Quant estatico, calibradas con el corpus bartowski_v6 de GGUFVault (mezcla de chat multi-turno, tool calling, matematicas de cadena de pensamiento y codigo, combinando Bartowski calibration_datav5, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca). La plantilla de chat es la canonica de Gemma 4 con formato de turno y etiquetas think.

## Capacidades

- Autocompletado de texto orientado a teclado, con ahorro medido de pulsaciones por prompt.
- Correccion de erratas en chat, mensajes de commit y erratas reales de commits.
- Clasificacion de seguridad de mensajes ("guard") con held-out de mensajes de riesgo.
- Generacion de texto conversacional en ingles.
- Procesamiento de imagen y texto (pipeline image-text-to-text) con proyector mmproj.
- Tool calling y function calling mediante la plantilla Jinja de Gemma 4.
- Razonamiento con etiquetas think integrado en la plantilla canonica.
- Ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Autocompletado en editores de codigo o texto: el modelo completa lineas o frases a partir del contexto y la mejora medida de +0,443 pulsaciones ahorradas por prompt en chat lo hace util para asistentes de escritura locales.
- Correccion de erratas en mensajes de chat: con +10,4 pulsaciones ahorradas por cada 100 palabras y 1 error cada 50, es adecuado para revision ortografica en tiempo real en aplicaciones de mensajeria.
- Generacion de mensajes de commit: la mejora de +0,154 pulsaciones por prompt en commits permite redactar descripciones de commit corregidas y concisas desde un cliente Git local.
- Moderacion o pre-filtrado de mensajes: la metrica de guard alcanza 0,895 de precision balanceada y 95,1 % con 20 retenciones falsas por cada 1.000 mensajes, adecuado para clasificar mensajes de riesgo en un chat.
- Asistente de escritura con imagen: al ser multimodal con mmproj, puede recibir una captura de pantalla y sugerir texto o corregir contenido visible.
- Despliegue en portatil con Ollama o LM Studio: los cuants Q4_K_M y Q5_K_M permiten ejecucion local sin GPU dedicada, util para prototipos en estaciones de trabajo.
- Integracion en agentes conversacionales con tool calling: la plantilla Gemma 4 con function calling permite encadenar herramientas en flujos de asistente de escritura.

## Benchmarks y rendimiento

Datos tomados de la model card del modelo base (cifras previas a la cuantizacion):

| Tarea (unidad) | Conjunto | Gemma 4 E2B base | Este modelo | Cambio |
|---|---|---|---|---|
| Complete (pulsaciones ahorradas por prompt) | chat | -1,148 | +0,443 | +1,591 [+1,512, +1,665] |
| Complete (pulsaciones ahorradas por prompt) | mensajes de commit | -1,287 | +0,154 | +1,441 [+1,364, +1,513] |
| Fix (pulsaciones ahorradas por 100 palabras, 1 error en 50) | chat | -218,6 | +10,4 | +229,3 [+208,5, +251,5] |
| Fix (pulsaciones ahorradas por 100 palabras, 1 error en 50) | mensajes de commit | -83,9 | +7,4 | +91,2 [+70,0, +116,2] |
| Fix (erratas reales de commits) | erratas reales | -121,3 | +3,6 | +124,9 [+100,7, +153,3] |
| Guard (precision balanceada) | mensajes mixtos | 0,866 | 0,895 | +0,029 [+0,016, +0,043] |
| Guard (riesgo retenido con 20 falsas retenciones/1.000) | mensajes mixtos | 78,1 % | 95,1 % | +19,1 pts [+10,4, +24,9] |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo ocupa 13,4 GB, pero cada fichero GGUF individual es menor. Con ~5,1B de parametros, Q4_K_M suele situarse en el entorno de 3-4 GB y Q8_0 en torno a 5-6 GB, aunque la model card no publica cifras exactas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion; al ser cuantizaciones GGUF de un modelo de ~5B, es plausible en GPU de consumo con suficiente VRAM, pero no hay datos oficiales.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (con mmproj para vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keyboard-gemma4-e2b-GGUF | 5,10B | no disponible | si (mmproj) | apache-2.0 | GGUF en Hugging Face |
| makes-sense/keyboard-gemma4-e2b | no disponible | no disponible | si | apache-2.0 | Hugging Face (modelo base) |
| google/gemma-4-E2B-it | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face (modelo upstream) |

No se dispone de datos de rendimiento comparable para los modelos de la tabla en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: solo soporta ingles; no hay evidencia de rendimiento en castellano.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Alucinacion: no hay evaluacion publicada de alucinacion para este ajuste.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo upstream google/gemma-4-E2B-it antes de produccion.
- Especializacion: el modelo esta optimizado para tareas de teclado; su rendimiento en tareas generales puede degradarse frente al Gemma 4 E2B original.
- Vision: requiere cargar el fichero mmproj correspondiente; sin el, las capacidades de imagen no estan disponibles.
- Metadatos inconsistentes: la model card indica 5,10B de parametros mientras el Hub reporta 4.628.569.635; conviene verificar al desplegar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/keyboard-gemma4-e2b-GGUF
- Modelo base: https://huggingface.co/makes-sense/keyboard-gemma4-e2b
- Modelo upstream: https://huggingface.co/google/gemma-4-E2B-it
- Cuantizaciones iMatrix iQuants: https://huggingface.co/ggufvault/keyboard-gemma4-e2b-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset de entrenamiento: https://huggingface.co/datasets/makes-sense/keyboard-train
- llama.cpp: https://github.com/ggml-org/llama.cpp
