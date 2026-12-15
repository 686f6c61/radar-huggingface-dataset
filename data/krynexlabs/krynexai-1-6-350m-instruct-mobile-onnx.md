# KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile-ONNX

## Resumen

KrynexAI-1.6-350M-Instruct-Mobile-ONNX es la version en formato ONNX de KrynexAI 1.6 Instruct, un modelo de lenguaje causal de 350 millones de parametros desarrollado por KrynexLabs. El modelo esta disenado para ejecucion en dispositivo (on-device) y entornos edge, con un peso lo suficientemente reducido como para funcionar en hardware modesto, incluidos navegadores mediante Transformers.js.

Se trata de un transformer decoder preentrenado con 4 billones de tokens sobre una mezcla de datasets que incluye FineWeb-Edu, DCLM y The Stack, seguido de un ajuste supervisado (SFT) y una fase de optimizacion de preferencias directa (DPO) con UltraFeedback. La version instruct anade capacidades de reescritura de texto, resumen y llamada a funciones, gracias a datasets como Synth-APIGen-v0.1 de Argilla.

Su relevancia actual radica en la tendencia hacia modelos pequenos de lenguaje (SLM) optimizados para inferencia local y privacidad, donde un modelo de 350M en formato ONNX permite despliegues en navegador, movil o dispositivos sin GPU dedicada, manteniendo una licencia permisiva Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (causal LM) |
| Parametros totales | 350M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX (optimizado), bfloat16, GGUF (mencionado en tags) |
| Idiomas soportados | Ingles (segun model card); tags indican en, fr, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, safetensors, Transformers.js |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder estandar de tipo causal LM, con 350 millones de parametros en precision bfloat16. El preentrenamiento se realizo sobre 4 billones de tokens procedentes de una combinacion diversa de datasets: FineWeb-Edu, DCLM, The Stack y datasets filtrados propios del autor. El entrenamiento se llevo a cabo con 64 GPUs H100 utilizando el framework nanotron.

La fase de post-entrenamiento consistio en un ajuste supervisado (SFT) con datasets publicos y propios, seguido de Direct Preference Optimization (DPO) usando UltraFeedback. La version instruct incorpora ademas datos de Argilla (Synth-APIGen-v0.1) para habilitar capacidades de llamada a funciones. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto coherente en ingles para una variedad de temas.
- Seguimiento de instrucciones y conversacion multiturno.
- Conocimiento general y razonamiento de multiples pasos.
- Reescritura de texto y resumen (en la version instruct).
- Llamada a funciones (function calling) mediante datos de entrenamiento especificos.
- Ejecucion en dispositivo (on-device) gracias a su tamano reducido.
- Compatibilidad con Transformers.js para inferencia en JavaScript.
- Soporte multilingue limitado segun tags (en, fr, zh), aunque la model card solo declara ingles.

## Casos de uso

- Asistente conversacional en navegador: al estar disponible en ONNX y Transformers.js, el modelo puede ejecutarse directamente en el cliente sin backend, ofreciendo respuestas a consultas sencillas con privacidad total y sin latencia de red.
- Clasificacion y reescritura de texto en aplicaciones moviles: su tamano de 350M permite integrarlo en apps Android o iOS para tareas de resumen, reformulacion o generacion de respuestas cortas en local.
- Automatizacion de tareas con function calling: la version instruct soporta llamada a funciones, lo que permite integrarlo en agentes ligeros que invocan APIs o herramientas en entornos con recursos limitados.
- Prototipado rapido de pipelines de generacion de texto: al ser compatible con la libreria transformers y tener licencia Apache 2.0, es adecuado para experimentacion academica y pruebas de concepto sin coste de licencia.
- Sistemas de atencion al cliente en dispositivos edge: puede gestionar conversaciones basicas multi-turno en kioscos o terminales locales, reduciendo la dependencia de servicios en la nube.
- Generacion de contenido auxiliar en herramientas de escritorio: integrable en editores o IDE como asistente de texto para autocompletado o sugerencias, aprovechando su bajo consumo de recursos.
- Educacion y demostraciones de IA local: util para ensenar conceptos de inferencia en dispositivo y despliegue de modelos pequenos en entornos con hardware modesto.

## Benchmarks y rendimiento

Resultados del modelo base preentrenado (evaluacion zero-shot con lighteval):

| Metrica | KrynexAI 1.6 |
|---|---|
| HellaSwag | 54.5 |
| ARC (Average) | 53.0 |
| PIQA | 71.7 |
| MMLU (cloze) | 35.8 |
| CommonsenseQA | 38.0 |
| TriviaQA | 16.9 |
| Winogrande | 52.5 |
| OpenBookQA | 37.4 |
| GSM8K (5-shot) | 3.2 |

Resultados del modelo instruct:

| Metrica | KrynexAI 1.6 |
|---|---|
| IFEval (Average prompt/inst) | 41.0 |
| MT-Bench | 3.66 |
| HellaSwag | 52.1 |
| ARC (Average) | 43.7 |
| PIQA | 70.8 |
| MMLU (cloze) | 32.8 |
| BBH (3-shot) | 27.3 |
| GSM8K (5-shot) | 7.43 |

No se proporcionan comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.7 GB en bfloat16 (350M parametros x 2 bytes), reducible a menos de 0.4 GB con cuantizacion de 8 bits o inferior en ONNX/GGUF.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, e incluso en GPUs integradas. En entornos de servidor, A100 o H100 no son necesarias pero funcionarian.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (Python), ONNX Runtime, Transformers.js (navegador/Node.js), llama.cpp mediante GGUF (segun tags), TRL CLI para chat.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| KrynexAI 1.6 350M Instruct ONNX | 350M | No disponible | Apache 2.0 | ONNX, safetensors, Transformers.js | Hugging Face |
| SmolLM-360M (referencia por tags) | 360M | No disponible | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Modelos comparables adicionales | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card menciona el tag "smollm" y "360m", lo que sugiere que el modelo esta inspirado o es comparable con la familia SmolLM de Hugging Face, aunque no se aportan datos comparativos directos. No se dispone de informacion suficiente para una comparativa detallada con alternativas concretas.

## Limitaciones y advertencias

- El modelo esta declarado principalmente en ingles; aunque los tags incluyen fr y zh, la model card solo confirma ingles, por lo que el rendimiento en otros idiomas puede ser deficiente.
- Riesgo de alucinacion elevado en un modelo de 350M, especialmente en tareas de conocimiento factual (TriviaQA 16.9, MMLU 35.8).
- Razonamiento matematico muy limitado (GSM8K 3.2 en base, 7.43 en instruct).
- La longitud de contexto no esta especificada en la informacion disponible, lo que dificulta planificar casos de uso con conversaciones largas.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo es una version ONNX derivada de un modelo base; conviene verificar que la cadena de licencias se mantiene en todos los formatos distribuidos.
- El rendimiento en tareas complejas de razonamiento (BBH 27.3, MT-Bench 3.66) es bajo, por lo que no es adecuado para aplicaciones que requieran alta precision.
- No se han publicado datos de latencia ni throughput, por lo que el rendimiento real en produccion debe medirse en el entorno objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile-ONNX
- Modelo base: https://huggingface.co/KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile
- Repositorio de Transformers.js: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
