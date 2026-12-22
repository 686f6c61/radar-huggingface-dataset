# HyperionGrayAI/cybermodels-dfir-triage-2.4t

## Resumen

HyperionGrayAI/cybermodels-dfir-triage-2.4t (v0.4) es un adaptador LoRA de PEFT orientado a seguridad defensiva, forense digital y triaje de incidentes (DFIR), desarrollado por Hyperion Gray dentro de su familia Cybermodels. No es un modelo completo, sino un adaptador de rango 8 sobre `lm_head` que se aplica sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`, segun la model card.

El adaptador se ha entrenado con una tecnica que el autor denomina "GPUless native averaged MeZO + pTPU VNNI", es decir, optimizacion sin GPU basada en MeZO (zeroth-order optimization) con aceleracion VNNI sobre CPU, y con separacion estricta de pasajes entre los conjuntos de entrenamiento y evaluacion para evitar fuga de informacion. El alcance declarado es estrictamente defensivo: contencion segun NIST SP 800-61, preservacion de evidencia volatil, correlacion de logs, triaje de persistencia y recuperacion.

Su relevancia actual es limitada pero interesante como caso de estudio: propone un flujo de trabajo completo (adaptador LoRA + indice SQLite FTS5 offline + evaluacion held-out reproducible) para especializar un modelo base en un dominio tecnico concreto sin necesidad de GPU durante el entrenamiento. El repositorio aparece vacio (0.0 GB) y sin descargas ni likes en el momento de la consulta, por lo que los artefactos declarados no estan verificables publicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) de rango 8 sobre `lm_head` del modelo base `hyperiongray/qwennifer-flash-2.4t`; arquitectura del base no disponible |
| Parametros totales | No disponible (el adaptador es un LoRA; el tamano del base no se especifica) |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors` (PEFT/safetensors) + `adapter_config.json`; indice de referencia `references.sqlite` (SQLite FTS5) |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA de rango 8 y dispersion dispersa (sparse) aplicado unicamente sobre la capa `lm_head` del modelo base `hyperiongray/qwennifer-flash-2.4t`. La libreria declarada es `peft` y el unico peso publicado es `adapter_model.safetensors`. No se proporciona informacion sobre la arquitectura interna del modelo base (tipo de transformer, numero de capas, dimensiones, atencion, etc.), por lo que no es posible describirla con rigor.

El entrenamiento se realizo, segun el autor, con "GPUless native averaged MeZO + pTPU VNNI", una combinacion de optimizacion de orden cero (MeZO, que estima gradientes mediante perturbaciones sin retropropagacion completa) promediada de forma nativa y ejecutada sobre CPU con instrucciones VNNI (Vector Neural Network Instructions, propias de CPUs Intel con soporte AVX-512 VNNI). El objetivo declarado es entrenar adaptadores sin GPU y sin fuga de pasajes entre los splits de entrenamiento y evaluacion. El dataset de entrenamiento se referencia en `HyperionGrayAI/cybermodels-team` y `HyperionGrayAI/cybermodels-v0.4`, pero no se detallan numero de tokens, composicion ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles orientada a conocimiento tecnico de seguridad defensiva.
- Soporte de recuperacion aumentada (RAG) mediante un indice SQLite FTS5 offline incluido (`references.sqlite`), con evaluacion especifica en condicion `test-rag`.
- Triaje de incidentes segun NIST SP 800-61: contencion, preservacion de evidencia volatil, correlacion de logs, triaje de persistencia y recuperacion.
- Especializacion por adaptador LoRA: puede combinarse con el base sin modificar los pesos originales.
- No se declaran capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles segun el campo `language: en`.

## Casos de uso

- Triaje inicial de incidentes: el adaptador puede responder consultas sobre contencion y preservacion de evidencia volatil apoyandose en el indice FTS5 incluido, lo que permite desplegar un asistente de DFIR en entornos sin GPU y con recuperacion local.
- Analisis de logs y correlacion de eventos: el modelo, combinado con el indice de referencias, puede ayudar a interpretar patrones de logs y sugerir pasos de investigacion conforme a NIST SP 800-61.
- Documentacion de runbooks defensivos: generacion de procedimientos de respuesta a incidentes en ingles a partir de conocimiento tecnico indexado, util para equipos SOC que necesitan borradores rapidos.
- Formacion y simulacros: uso como asistente de preguntas y respuestas sobre forense digital y respuesta a incidentes en entornos de laboratorio, con recuperacion trazable a las referencias locales.
- Evaluacion de pipelines RAG: el repositorio incluye `eval/scores.json` con metricas held-out, lo que permite reproducir y comparar el efecto del adaptador frente al base en tareas de recuperacion.
- Investigacion sobre entrenamiento sin GPU: el enfoque MeZO + VNNI sobre CPU es replicable para estudiar especializacion de dominio con recursos limitados, aunque los artefactos no estan disponibles publicamente en el momento de la consulta.

## Benchmarks y rendimiento

La model card incluye una evaluacion held-out con separacion estricta de pasajes entre entrenamiento y test. Los resultados publicados son:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 239 | 31.38% | 30.96% | 4.567 | 4.271 |
| Con recuperacion FTS5 (`test-rag`) | 672 | 72.02% | 72.02% | 1.827 | 1.734 |

Observaciones: en `test-closed` el adaptador reduce ligeramente el Top-1 (de 31.38% a 30.96%) pero mejora la NLL (de 4.567 a 4.271). En `test-rag` el Top-1 es identico (72.02%) y la NLL mejora de 1.827 a 1.734. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base `hyperiongray/qwennifer-flash-2.4t`, cuyas dimensiones no se especifican. El adaptador LoRA de rango 8 sobre `lm_head` es de tamano reducido.
- GPU recomendadas: no disponible. El entrenamiento declarado es "GPUless" (CPU con VNNI), pero no se detallan requisitos de inferencia.
- Cabe en GPU de consumo: no disponible; no se puede determinar sin conocer el tamano del base.
- Opciones de despliegue: al ser un adaptador PEFT, es compatible en principio con frameworks que soporten PEFT/LoRA (por ejemplo, transformers con PEFT); no se declara compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo base `hyperiongray/qwennifer-flash-2.4t` y los datasets asociados se referencian, pero no se aportan parametros, contexto ni rendimiento de alternativas de la misma categoria (adaptadores LoRA de seguridad defensiva o modelos especializados en DFIR), por lo que la comparativa no esta disponible.

## Limitaciones y advertencias

- El repositorio aparece con tamano 0.0 GB, 0 descargas y 0 likes; los artefactos declarados (`adapter_model.safetensors`, `references.sqlite`, `eval/scores.json`, `release.json`) no son verificables publicamente en el momento de la consulta.
- El adaptador esta restringido al ingles (`language: en`); no se declara soporte multilingue.
- El alcance declarado es estrictamente defensivo; no hay informacion sobre comportamiento fuera de ese dominio ni sobre sesgos.
- Riesgo de alucinacion: no se documenta; en tareas de seguridad defensiva, cualquier salida debe validarse contra fuentes primarias, especialmente en `test-closed` donde el Top-1 es bajo (30.96%).
- La mejora del adaptador sobre el base es marginal en Top-1 (incluso ligeramente negativa en `test-closed`) y solo se aprecia en NLL; no debe asumirse una mejora sustancial de calidad.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios, pero conviene revisar las condiciones del modelo base `hyperiongray/qwennifer-flash-2.4t`, cuya licencia no se detalla en la informacion disponible.
- No se declaran capacidades de tool calling, agentes ni modo de razonamiento, por lo que no es adecuado para pipelines que dependan de esas funciones sin validacion previa.
- La ausencia de especificaciones del modelo base (parametros, contexto, cuantizacion) impide estimar requisitos de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-dfir-triage-2.4t
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base referenciado: `hyperiongray/qwennifer-flash-2.4t` (sin URL directa en la informacion disponible)
