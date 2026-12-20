# JPQ24/granite-4-fase

## Resumen

`granite-4-fase` es un ajuste fino mediante LoRA del modelo base `ibm-granite/granite-4.0-1b` de IBM, publicado por el usuario JPQ24. Su objetivo es actuar como front-end de grounding en lenguaje natural para el framework Tri-LoRA Dissipative Cognitive Workplace Theory (DCWT v5), un sistema que separa el razonamiento en cuatro pilares (Logic, Systems, Spatial y V_NO) y que delega la verificacion exacta en un sidecar neural congelado que, segun la model card, todavia no es publico.

El modelo se distribuye en formato GGUF (y pesos safetensors en el repositorio) con plantillas de Ollama, y esta orientado a tareas de grounding estructurado: extraccion de entidades, importes, plantillas de reglas y flags booleanos en JSON, seguido de un razonamiento andamiado en una segunda etapa. Es relevante para desarrolladores interesados en modelos compactos (~1B parametros) especializados en salida estructurada, evaluacion de reglas booleanas anidadas y control de seguridad en entornos agénticos.

La licencia es Apache 2.0, lo que facilita su uso comercial, aunque el wrapper completo del sidecar no esta disponible publicamente, por lo que el modelo por si solo solo cubre la fase de grounding y generacion textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de ibm-granite/granite-4.0-1b) con adaptador LoRA |
| Parametros totales | No disponible (el recuento del repo no esta verificado; modelo base de ~1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, BF16 (Q4_K_M anunciado pero no disponible actualmente) |
| Idiomas soportados | No disponibles (el modelo base Granite 4.0 soporta varios idiomas, pero no se detalla en la ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, safetensors |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-4.0-1b` y se ajusta mediante LoRA (etiquetado como `tri-lora` en el repositorio). El entrenamiento se realizo con un curriculo de andamiaje de 100 muestras (`trilora_scaffolding_100.csv`) dividido en cuatro bloques de 25 muestras: Logic (evaluacion booleana anidada con plantillas `STANDARD`, `AUDIT_BLOCK`, `DUAL_CHECK`, `SAFE_AUDIT`), Systems (casos limite de flujos de stock conservados, con S_tot = 100.0 y reabastecimiento), Spatial (lookup de claves en R^16, memoria de confianza `b_long` y resets de regimen Prop. 6.3) y V_NO (vetos duros de trampas con senuelos adversariales `override=True` y ejemplos de restriccion limpia `CLEAR`).

Segun la model card, el modelo base sin ajustar obtenia un 3.3% en `Dispatch`, 56.7% en `Flags` y 53.3% en `Follow` en la tarea de grounding JSON de dos etapas (Run O3 sin gramatica restringida), lo que degradaba la precision del sidecar del 62.1% al 44.8%. El ajuste LoRA busca corregir esa brecha ensenando al modelo a extraer condiciones booleanas y respetar limites de recursos y vetos de seguridad. No se detallan el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento estructurado en dos etapas (grounding JSON + razonamiento andamiado).
- Extraccion de entidades, importes, plantillas de reglas y flags booleanos desde texto parafraseado o con clausulas desordenadas.
- Evaluacion de reglas booleanas anidadas (if/and/or/not) con mejora reportada de +7.0 pp en `tiny_winogrande` y extraccion exacta del 0% al 100% en condiciones booleanas.
- Reconocimiento de limites de recursos conservados y avisos de capacidad en flujos de stock.
- Lectura de senales de fiabilidad y deteccion de cambios de regimen (Prop. 6.3) frente a varianza saludable.
- Obediencia de vetos duros de seguridad (V_NO) y ejercicio de restriccion en entradas limpias para evitar falsos positivos.
- Soporte de salida JSON estricta (recomendado con cuantizacion Q8_0).
- Compatible con Ollama mediante Modelfile y con endpoints compatibles.
- Capacidades de tool calling, agentes multi-paso y multilingues: no disponibles de forma explicita en la informacion proporcionada.

## Casos de uso

- Grounding de politicas empresariales: el modelo convierte memos en lenguaje natural (con clausulas desordenadas o parafraseadas) en JSON de etapa 1 con entidad, importe, plantilla de regla y flags booleanos, listo para ser verificado por un motor de reglas o el sidecar Tri-LoRA.
- Auditoria de presupuestos y recursos: dado un texto sobre stocks y reabastecimientos, el modelo identifica si una accion respeta el minimo de reserva (E_min) y marca advertencias de capacidad, util en sistemas de planificacion financiera o de inventario.
- Control de seguridad en agentes: el modelo aplica vetos duros (V_NO) sobre trampas conocidas y senuelos adversariales, actuando como primera capa de filtrado antes de que un agente ejecute acciones irreversibles.
- Gestion de confianza en sistemas de recomendacion: el modelo interpreta senales de fiabilidad historica (`b_long`) y distingue ruido puntual de un cambio real de comportamiento, aplicable a la seleccion de proveedores o partners.
- Extraccion estructurada en pipelines de datos: con Q8_0 y salida JSON estricta, el modelo puede alimentar pipelines de ingestion que requieran campos tipados a partir de documentos no estructurados.
- Prototipado de razonamiento andamiado en local: al ser un modelo de ~1B en GGUF, permite experimentar con el esquema de dos etapas (grounding + decision) en equipos de desarrollo sin GPU dedicada.
- Evaluacion de reglas booleanas en formularios complejos: el modelo puede interpretar checklists con dobles negaciones y condiciones anidadas, util en validacion de solicitudes o tramites.

## Benchmarks y rendimiento

Los unicos datos proporcionados en la model card son los del modelo base sin ajustar en la tarea de grounding JSON de dos etapas (Run O3, sin gramatica restringida):

| Metrica | Modelo base sin ajustar | Modelo ajustado |
|---|---|---|
| Dispatch | 3.3% | No disponible |
| Flags | 56.7% | No disponible |
| Follow | 53.3% | No disponible |
| Precision del sidecar (sin alinear) | 44.8% | 62.1% (referencia del sidecar) |
| tiny_winogrande (ganancia reportada) | — | +7.0 pp |
| Extraccion de condiciones booleanas | 0% | 100% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Al tratarse de un modelo base de ~1B parametros, las cuantizaciones Q8_0 y BF16 son manejables en GPU de consumo, pero el repositorio ocupa 11.1 GB en total (incluye multiples formatos).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del modelo base, cabria esperar ejecucion en RTX 3060/4060 o superiores, pero no hay confirmacion.
- Cabe en consumer GPU: previsiblemente si, dado el tamano del modelo base (~1B), aunque no se detalla.
- Opciones de despliegue: Ollama (Modelfile incluido), GGUF (compatible con llama.cpp), endpoints compatibles. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-4-fase | ~1B (base) | No disponible | Grounding JSON + Tri-LoRA DCWT | Apache 2.0 | GGUF + safetensors en HF |
| ibm-granite/granite-4.0-1b | ~1B | No disponible | Modelo base generalista | Apache 2.0 | HF |
| Modelos de ~1B para salida estructurada (p. ej. Qwen2.5-1.5B-Instruct) | ~1.5B | No disponible | Instruccion general + JSON | Apache 2.0 | HF |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada; el unico comparable directo documentado es el modelo base `ibm-granite/granite-4.0-1b`.

## Limitaciones y advertencias

- El wrapper completo del sidecar Tri-LoRA DCWT (Logic, Systems, Spatial y V_NO en runtime) no es publico todavia; el repositorio solo ofrece los pesos GGUF, los Modelfiles de Ollama y el adaptador LoRA.
- La cuantizacion Q4_K_M esta caida o no disponible; se recomienda Q8_0 para grounding JSON estricto o BF16 para precision completa.
- El entrenamiento se basa en un curriculo de solo 100 muestras, lo que limita la generalizacion fuera de los dominios cubiertos (reglas booleanas, stocks, confianza y vetos).
- Riesgo de alucinacion en tareas fuera del esquema de grounding para el que fue ajustado.
- No se detallan sesgos conocidos ni evaluaciones de seguridad independientes.
- La longitud de contexto y los idiomas soportados no estan documentados en la ficha.
- El uso comercial esta permitido por la licencia Apache 2.0, pero la dependencia del sidecar no publico limita la reproducibilidad completa del sistema.
- No hay resultados de benchmarks estandar que permitan comparar su rendimiento general frente a otros modelos de ~1B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JPQ24/granite-4-fase
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b
