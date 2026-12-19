# ahrazzle/aletheia-scribe-0.5b

## Resumen

Aletheia-Scribe-0.5B es un micro-modelo especializado de 502.830.976 parámetros desarrollado por Moissanite Labs / Foundation-0. Se trata de un fine-tune LoRA (rango 16, alpha 32, 8.798.208 parámetros entrenables sobre 168 capas lineales) de Qwen2.5-0.5B, fusionado de vuelta en los pesos base, por lo que se carga como un checkpoint Qwen2 estándar sin necesidad de infraestructura de adaptadores.

Su función concreta es leer informes científicos y devolver metadatos estructurados en JSON, además de marcar problemas de higiene y fugas de información. No está pensado como asistente general: el autor lo describe explícitamente como una etapa intermedia dentro de un router determinista de verificación (Aletheia Method) que rechaza cualquier salida que no pase un esquema estricto. Es relevante porque demuestra que un modelo de 0,5B puede alcanzar un 100% de cumplimiento de esquema JSON en una tarea acotada donde el modelo base obtiene un 0%, con un coste de entrenamiento de 103,33 segundos en una GPU de portátil de 8 GiB.

El contexto y los idiomas soportados no están detallados en la información disponible; la model card solo declara inglés (`en`) y hereda la arquitectura Qwen2.5-0.5B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (`Qwen2ForCausalLM`), 24 capas, fine-tune LoRA fusionado |
| Parametros totales | 502.830.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 (heredada de Qwen2.5-0.5B) |
| Formato de pesos | safetensors (`model.safetensors`, 988.097.824 bytes) |

Datos adicionales verificados en la model card: SHA-256 del checkpoint `e9dc8ec52ff575c110279ab54cf8094513a6eb4a412eb0bff359d8a382f3106e`; LoRA de rango 16 y alpha 32 sobre 168 capas lineales (24 capas x 7); tamaño del repositorio 1,0 GB.

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder-only con 24 capas. Sobre esa base se entrenó un adaptador LoRA de rango 16 y alpha 32 aplicado a 168 capas lineales (7 por capa), con 8.798.208 parámetros entrenables, que posteriormente se fusionó en los pesos del modelo base para producir un checkpoint `Qwen2ForCausalLM` convencional. El entrenamiento se realizó con el dataset `ahrazzle/aletheia-specialists-s95-datasets` y consumió 103,33 segundos de reloj en una RTX 3080 Laptop de 8 GiB, con un pico de 2.181 MiB de VRAM.

La innovación principal no es arquitectónica sino de integración: el modelo está diseñado para operar en modo fail-closed detrás de un router determinista (`aletheia_specialist_router.py`), de forma que ninguna salida que falle la validación de esquema o de higiene llegue a etapas posteriores. La evaluación held-out se realiza con aritmética racional exacta (`fractions.Fraction`, sin coma flotante), lo que elimina ambigüedades de redondeo. El lanzamiento se acompaña de 16 teoremas en Lean 4.36.0 verificados por máquina, que formalizan parte del comportamiento. No se documentan datos sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Extracción de metadatos estructurados en JSON a partir de informes científicos, con cumplimiento estricto de esquema (7 campos).
- Detección de problemas de higiene y fugas de información (hygiene/leak detection), con F1 de 1,0000 en el conjunto held-out.
- Generación de texto conversacional básica heredada del modelo base Qwen2.5-0.5B.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo está pensado como etapa única dentro de un router, no como agente autónomo.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: ninguna adicional documentada (sin modo thinking, visión ni audio).

## Casos de uso

- Auditoría de informes científicos en pipelines de publicación: el modelo recibe el texto de un informe y devuelve un JSON con los 7 campos de metadatos esperados; al alcanzar 48/48 de cumplimiento de esquema en held-out, puede integrarse como etapa de extracción previa a un validador determinista que rechace salidas mal formadas.
- Detección de fugas de información en documentos internos: con F1 de 1,0000 (36 verdaderos positivos, 0 falsos positivos, 0 falsos negativos, 12 verdaderos negativos), es adecuado como filtro de primera línea para marcar posibles leaks antes de revisión humana.
- Verificación de higiene documental en repositorios de datos: el modelo puede ejecutarse sobre lotes de informes para etiquetar problemas de higiene y bloquear su incorporación a un corpus de entrenamiento.
- Enrutamiento fail-closed en sistemas de verificación: colocado detrás de `aletheia_specialist_router.py`, actúa como guardia de entrada que solo deja pasar salidas que cumplan el esquema, lo que permite construir pipelines donde un error del modelo no se propaga silenciosamente.
- Procesamiento en local o en hardware modesto: con 502 millones de parámetros y 2.181 MiB de VRAM en entrenamiento, cabe en GPU de consumo (RTX 3080 Laptop de 8 GiB) y puede ejecutarse en CPU mediante `transformers`, lo que lo hace viable para auditorías offline en estaciones de trabajo sin aceleradores dedicados.
- Extracción de metadatos para catalogación de literatura científica: en un flujo de ingesta de artículos, el modelo genera el JSON de metadatos que alimenta un índice o base de datos, con validación posterior contra el esquema.
- Evaluación comparativa de especialistas: sirve como referencia reproducible (checkpoint con SHA-256 verificado, evaluación con aritmética racional exacta) para medir cuánto gana un micro-modelo especializado frente al modelo base en una tarea acotada.

## Benchmarks y rendimiento

Evaluación sobre N = 48 informes estrictamente held-out (`seed = 42`), aritmética racional exacta, RTX 3080 Laptop de 8 GiB.

| Metrica | Qwen2.5-0.5B base | Aletheia-Scribe-0.5B |
|---|---|---|
| Cumplimiento estricto de esquema JSON | 0/48 (0,00%) | 48/48 (100,00%) |
| Coincidencia exacta de los 7 campos | 0/48 (0,00%) | 48/48 (100,00%) |
| F1 de deteccion de higiene/fugas (TP/FP/FN/TN) | 0,0000 | 1,0000 (36/0/0/12) |
| NLL objetivo held-out (desde 0,2719) | 0,2719 | 0,0000 |
| NLL de retencion en dominio base (desde 2,0399) | 2,0399 | 2,1840 (+0,1441; F/L = 0,5300) |
| Throughput de inferencia (RTX 3080) | 294,23 ms/llamada | 193,45 ms/llamada (362,71 tok/s) |

La model card menciona además una auditoría externa multifamilia con barrido de manipulación de 1.428/1.428 y 16/16 teoremas Lean 4.36.0 verificados. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se documenta explícitamente; el entrenamiento alcanzó un pico de 2.181 MiB en una RTX 3080 Laptop de 8 GiB, por lo que la inferencia en precisión nativa cabe holgadamente en GPU de consumo.
- GPU recomendadas: RTX 3080 Laptop (8 GiB) es la hardware de referencia usada en las mediciones publicadas; cualquier GPU con al menos ~3-4 GiB de VRAM debería ser suficiente para inferencia.
- Cabe en GPU de consumo: sí, con margen amplio, al tratarse de un modelo de 502 millones de parámetros (checkpoint de 988 MB).
- Opciones de despliegue: `transformers` (librería declarada en la model card), text-generation-inference y endpoints compatibles (tags del repositorio). No se documentan instrucciones para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: 193,45 ms por llamada y 362,71 tok/s en RTX 3080 Laptop, frente a 294,23 ms por llamada del modelo base en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aletheia-Scribe-0.5B | 502.830.976 | no disponible | 48/48 esquema JSON, F1 higiene 1,0000 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B (base) | ~0,5B | no disponible | 0/48 esquema JSON, F1 higiene 0,0000 | Apache 2.0 | Hugging Face |
| Otros especialistas de la coleccion Aletheia | no disponible | no disponible | no disponible | no disponible | Coleccion en Hugging Face |

La comparación natural es contra el propio modelo base Qwen2.5-0.5B, que falla por completo en la tarea de esquema JSON (0/48) y en detección de higiene (F1 0,0000), mientras que el especialista alcanza el 100% en ambas. El coste de esa especialización es una pérdida de retención en dominio general: la NLL de retención sube de 2,0399 a 2,1840 (+0,1441). No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un asistente de propósito general: el autor indica explícitamente que debe situarse detrás de un router determinista de verificación y que su salida siempre debe validarse con un verificador estricto de esquema e higiene.
- Pérdida de capacidad general: la NLL de retención en dominio base aumenta de 2,0399 a 2,1840 (+0,1441), lo que indica un deterioro medible fuera de la tarea especializada.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación; el diseño fail-closed mitiga el impacto de salidas incorrectas, pero no las elimina.
- Idioma: solo inglés según la model card; no hay soporte multilingüe declarado.
- Longitud de contexto: no disponible en la información proporcionada, por lo que no puede garantizarse el procesamiento de informes largos.
- Licencia: Apache 2.0, permisiva para uso comercial, heredada de Qwen2.5-0.5B; debe conservarse el aviso de licencia y atribución correspondiente.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Caveat de producción: las métricas de 100% se obtienen sobre 48 informes held-out de un dataset concreto; no hay evidencia publicada de generalización a dominios o formatos de informe distintos.
- El recuento de parámetros del repositorio no está verificado por la plataforma; los datos de tamaño y VRAM provienen de la model card del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/aletheia-scribe-0.5b
- Colección Aletheia Specialists: https://huggingface.co/collections/ahrazzle/aletheia-specialists-verified-local-micro-models-6b06db93095bca54db37fd87
- Dataset de entrenamiento: https://huggingface.co/datasets/ahrazzle/aletheia-specialists-s95-datasets
- Repositorio Aletheia Method: https://github.com/Foundation-0/aletheia
- Pull request de entrenamiento: https://github.com/Foundation-0/aletheia/pull/95
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B/blob/main/LICENSE
