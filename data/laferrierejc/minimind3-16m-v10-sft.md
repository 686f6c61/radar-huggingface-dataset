# LaferriereJC/minimind3-16m-v10-sft

## Resumen

MiniMind-3 16M v10 SFT es un checkpoint de ajuste supervisado (SFT) de un modelo de lenguaje de muy pequeno tamano (16.963.200 parametros) desarrollado por LaferriereJC. Forma parte de la familia MiniMind, una linea de modelos experimentales de escala reducida disenada para investigacion y experimentacion con arquitecturas transformer compactas. El modelo parte de un checkpoint de preentrenamiento continuado (`minimind3-16m-v10-cpt`) y se ha ajustado durante una epoca sobre 7.503 filas verificadas.

La relevancia de este modelo no reside en su rendimiento, que es muy limitado (4,55% de acierto global en la evaluacion reportada por el autor), sino en su valor como banco de pruebas para estudiar el comportamiento de arquitecturas transformer con parametros compartidos (4 capas con 4 bucles, `n_loops=4`), vocabulario reducido (1.000 tokens) y sin atencion global NoPE. Es un artefacto de investigacion, no un modelo listo para produccion.

El checkpoint se publica bajo licencia Apache 2.0, con pesos en formato safetensors y codigo personalizado (`custom_code`), lo que implica que requiere cargar la implementacion especifica del autor para su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas recurrentes (4 capas, `n_loops=4`), atencion multi-cabeza con 4 cabezas y 2 cabezas KV, sin atencion global NoPE |
| Parametros totales | 16.963.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `custom_code`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer compacta con 4 capas (`4L`), dimension de modelo `d=400`, 4 cabezas de atencion (`4H`) y 2 cabezas KV (`2KV`), con un vocabulario de 1.000 tokens. Una caracteristica destacable es el uso de `n_loops=4`, es decir, las capas se reutilizan en cuatro pasadas, lo que incrementa la profundidad efectiva sin aumentar el numero de parametros. El autor indica ademas la ausencia de atencion global NoPE (`no-global-nope`).

El entrenamiento SFT se realizo durante una epoca sobre 7.503 filas verificadas procedentes del checkpoint de preentrenamiento continuado `LaferriereJC/minimind3-16m-v10-cpt`. No se especifican en la informacion disponible la composicion del dataset, el numero total de tokens de preentrenamiento, ni si se aplicaron tecnicas de RLHF o DPO. El modelo incluye un modo de razonamiento con etiquetas think, segun se deduce del campo `closed_think_rate=0.6667` reportado en la evaluacion.

## Capacidades

- Generacion de texto basica, limitada por un vocabulario de solo 1.000 tokens.
- Modo de razonamiento con etiquetas think (tasa de cierre correcto del 66,67% en la evaluacion reportada).
- Respuesta a preguntas de comprension lectora y clasificacion binaria (si/no) en algunos casos.
- Tareas de instruccion simples con opciones cerradas.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- No se ha documentado vision, audio ni otras modalidades.

## Casos de uso

- Investigacion sobre arquitecturas recurrentes: el modelo permite estudiar el efecto de `n_loops=4` y la reutilizacion de capas en un entorno de bajo coste computacional, comparando con variantes sin bucles.
- Experimentacion con vocabularios reducidos: con solo 1.000 tokens de vocabulario, sirve para analizar el impacto de la tokenizacion agresiva en tareas de clasificacion y respuesta corta.
- Banco de pruebas de pipelines de evaluacion: su tamano minimo permite ejecutar suites de evaluacion completas en CPU o GPU de gama baja en segundos, util para validar infraestructura de benchmarking.
- Estudio de modos de razonamiento: la metrica `closed_think_rate` permite investigar el comportamiento de las etiquetas think en modelos pequenos y su correlacion con la precision final.
- Docencia y formacion: adecuado para explicar el ciclo completo de preentrenamiento, SFT y evaluacion en un modelo que cabe en memoria de cualquier equipo.
- Pruebas de carga de modelos con `custom_code`: util para verificar que el pipeline de despliegue (transformers con `trust_remote_code`) funciona correctamente antes de escalar a modelos mayores.
- Ablacion de datos de SFT: al conocerse el numero exacto de filas (7.503), permite reproducir experimentos de sensibilidad al tamano del dataset de ajuste.

## Benchmarks y rendimiento

Evaluacion reportada por el autor sobre `id_holdout_four_lane_512_20261205.jsonl` (N=132, Rust `rp=1.0`, seed=42):

| Metrica | Valor |
|---|---|
| Acierto global | 6/132 (4,55%) |
| Macro F1 | 0,0336 |
| Tasa de cierre de etiquetas think | 0,6667 |
| ReadingComp | 5/50 (10,0%) |
| Instruction | 1/29 (3,45%) |
| Math | 0/50 (0,0%) |
| Code | 0/3 (0,0%) |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (16,9 M de parametros ocupan aproximadamente 68 MB en fp32 y 34 MB en fp16), mas el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) es sobredimensionada; el modelo cabe en CPU.
- Cabe en cualquier GPU consumer e incluso en Raspberry Pi y dispositivos embebidos.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el `custom_code`); no se ha verificado compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles, aunque por el tamano se espera del orden de milisegundos por token en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniMind-3 16M v10 SFT | 16,9 M | no disponible | Apache 2.0 | Hugging Face |
| MiniMind-3 16M v10 CPT (checkpoint base) | 16,9 M | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos MiniMind de la familia | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento muy bajo: 4,55% de acierto global y 0% en matematicas y codigo en la evaluacion del autor; no es apto para uso en produccion.
- Vocabulario de solo 1.000 tokens, lo que limita severamente la expresividad y la calidad del texto generado.
- Riesgo elevado de alucinacion y de respuestas vacias (varios ejemplos de "PASS" en la model card muestran generaciones vacias).
- Idiomas soportados no documentados; probablemente entrenado principalmente en ingles.
- Longitud de contexto no especificada; no se recomienda su uso con prompts largos.
- Requiere `trust_remote_code=True` por el `custom_code`, lo que implica ejecutar codigo del autor; revisar antes de usar en entornos sensibles.
- Sin datos sobre sesgos, composicion del dataset ni filtrado de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el rendimiento hace inviable cualquier aplicacion real.
- Fecha de creacion en el Hub (2026-12-13) y ausencia de descargas o likes indican que es un artefacto reciente y sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LaferriereJC/minimind3-16m-v10-sft
- Checkpoint base (CPT): https://huggingface.co/LaferriereJC/minimind3-16m-v10-cpt
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.
