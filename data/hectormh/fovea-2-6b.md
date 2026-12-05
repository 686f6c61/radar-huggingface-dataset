# hectormh/fovea-2.6b

## Resumen

Fovea v0.2 es un adaptador LoRA publicado por el usuario hectormh sobre el modelo base ByteDance/Ouro-2.6B, un transformer con capas compartidas (universal transformer) de 2.600 millones de parametros, 48 capas y ventana de contexto de 64k tokens. El adaptador reconvierte el modelo generativo en un motor de decisiones tipadas: en lugar de producir texto, emite distribuciones de probabilidad calibradas sobre preguntas de tipo `choice` (eleccion multiple), `noul` (booleano) y `score` (ordinal), sin generar ningun token de salida.

La propuesta tecnica se apoya en la profundidad recurrente nativa de Ouro: el adaptador ejecuta entre 1 y 4 bucles del universal transformer (de 48 a 192 capas efectivas) con una salida temprana calibrada cuando la probabilidad maxima supera un umbral, y anade una cabeza de lectura compacta de 32 simbolos (A-Z, 1-6) sobre la que se calcula la distribucion. Incorpora una cache de prefijo por bucle en GPU que acelera entre 2,24x y 2,62x las peticiones multi-pregunta sobre documentos largos.

El modelo es relevante para quienes necesitan evaluar decisiones estructuradas (clasificacion, verificacion booleana, puntuacion ordinal) con latencia baja y sin coste de decodificacion, ya que no genera tokens. Se distribuye bajo licencia Apache-2.0, solo en ingles, con pesos en safetensors de tipo PEFT/LoRA (0,1 GB) y una variante FP8 que reduce el pico de VRAM a 2,85-2,91 GB frente a 5,00-5,07 GB en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Universal transformer con capas compartidas (looped transformer) sobre ByteDance/Ouro-2.6B; adaptador LoRA + cabeza de lectura de 32 simbolos |
| Parametros totales | 2,6B (modelo base; el adaptador LoRA es de 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64k tokens (RoPE del modelo base); entrenamiento hasta 3.584 tokens |
| Tipos de cuantizacion | bf16 y FP8 (variantes nativas documentadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA, fusionado al cargar) |

## Arquitectura y entrenamiento

El modelo base Ouro-2.6B es un universal transformer de 48 capas compartidas con `hidden_size=2048` y contexto de 64k tokens. Fovea aplica LoRA con `r=32` y `alpha=64` sobre las proyecciones `q/k/v/o/gate/up/down`, fusionado en carga, y anade una cabeza de lectura de 32 simbolos sobre la que se calcula la distribucion de probabilidad. La profundidad es adaptativa: de 1 a 4 bucles (48 a 192 capas efectivas) con salida temprana calibrada mediante el umbral `adaptive_exit_threshold=0.90` (perfil por defecto), `fast_exit_threshold=0.85` en perfil rapido, o ejecucion fija de 1, 2, 3 o 4 bucles segun el perfil `fovea-ut1`/`ut2`/`ut3`/`deep`. Incluye una cache de prefijo KV por bucle (`LoopedPrefixCache`, LRU con `max_entries=4` y `max_total_tokens=4096`).

El entrenamiento se realizo en tres etapas mas un pulido de salida temprana, con 32.000 registros iniciales (BPTT completo de 4 pasos), 6.000 registros de contexto largo a LR bajo (2,5e-5), 18.000 registros nuevos con `max_train_len=3584` y 3.600 registros de pulido con supervision BCE sobre la compuerta nativa `early_exit_gate` de Ouro (`gate_weight=0.15`). La procedencia de datos es publica y permisiva: `totum-labs/plumb-decisions`, `mghafiri/decision-model-scenarios-v2`, `amyrmahdy/decima-system-one-tasks`, `caiovicentino1/eikos-decisions`, `decisionmodels/sn92-generalist-train`, `totum-labs/plumb-data` y datos sinteticos programaticos. El autor documenta una metodologia anti-contaminacion con cero solapamientos exactos, de estado normalizado y de 8-gramas sobre JevBench publico (231 casos) y DecisionBench (23.900 filas); el unico caveat reconocido es la exposicion del preentrenamiento upstream de Ouro, no auditable retroactivamente.

## Capacidades

- Decision tipada `choice`: devuelve distribucion calibrada sobre opciones de eleccion multiple.
- Decision tipada `noul`: devuelve probabilidad calibrada para preguntas booleanas.
- Decision tipada `score`: devuelve distribucion sobre valores ordinales.
- Cero tokens de salida generados: la respuesta es una distribucion de probabilidad, no texto libre.
- Salida temprana adaptativa por confianza calibrada (hasta 3 bucles antes del maximo de 4).
- Cache de prefijo por bucle para peticiones multi-pregunta sobre un mismo documento.
- Helper determinista local (`facts.py`, <0,5 ms en CPU) para fechas ISO y en lenguaje natural, intervalos de dias laborables, sumas y diferencias monetarias, y conteos de frases, palabras, elementos de lista y citas.
- Sin llamadas externas ni peticiones de red en inferencia.
- Interfaz compatible con API `/v1/systemone` de TypeSafe.
- Capacidad multilingue: no disponible (solo ingles).

## Casos de uso

- Verificacion booleana de respuestas: dado un par `{request, response}`, el modelo emite una probabilidad calibrada de que la respuesta sea correcta, con el helper de conteo para validar longitudes y citas; adecuado porque no genera texto y evita alucinacion en la salida.
- Clasificacion de documentos en categorias cerradas: con 64k de contexto y cache de prefijo por bucle, se puede clasificar un documento largo una sola vez y lanzar multiples preguntas `choice` reutilizando el prefijo, con la aceleracion documentada de 2,24x-2,62x.
- Enrutado de tickets de soporte: preguntas `choice` sobre categoria y `score` sobre urgencia en un unico motor, sin coste de decodificacion, lo que reduce latencia frente a un LLM generativo.
- Evaluacion de politicas y reglas: el helper determinista extrae fechas e importes y el modelo puntua el cumplimiento ordinal, util en auditoria de politicas internas.
- Moderacion y filtrado de contenido: preguntas `noul` calibradas con umbral de salida temprana para decidir si un contenido requiere revision, con perfil `fovea-fast` para latencia minima.
- Puntuacion de relevancia en busqueda o RAG: `score` ordinal sobre pares consulta-documento, con distribucion calibrada para ordenar resultados sin generacion.
- Control de calidad en pipelines de datos: verificacion automatica de estructura y contenido de registros con el helper de conteo y decisiones tipadas sobre cada registro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona resultados completos en `bf16` y `FP8`, pero no incluye las cifras numericas en el texto proporcionado. Los datos de rendimiento documentados son operativos: pico de VRAM de 2,85-2,91 GB en FP8 y 5,00-5,07 GB en bf16, y aceleracion de 2,24x-2,62x con cache de prefijo en peticiones de 5 preguntas sobre un documento publico de 7,25k caracteres.

## Requisitos de hardware

- VRAM estimada: 5,00-5,07 GB en bf16; 2,85-2,91 GB en FP8 nativo (carga fusionada capa a capa en CPU).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para bf16 o 3-4 GB para FP8; A100, H100 y RTX 4090 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas (por ejemplo RTX 3060, RTX 4060, RTX 4070) en bf16, y en tarjetas con 4 GB en FP8.
- Opciones de despliegue: la model card no detalla soporte explicito de vLLM, llama.cpp, Ollama o TGI; el adaptador se carga con PEFT sobre Ouro-2.6B y la API `/v1/systemone` es propia del proyecto.
- Latencia y throughput: no disponible de forma absoluta; la cache de prefijo aporta 2,24x-2,62x de aceleracion en el escenario multi-pregunta descrito, y el helper determinista opera en menos de 0,5 ms en CPU.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de decision tipada calibrada con cero tokens de salida. Como referencia del modelo base, Ouro-2.6B es un universal transformer de 2,6B parametros con 48 capas compartidas y 64k de contexto, pero no se dispone de datos de rendimiento de Fovea frente a alternativas.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- No es un modelo generativo: no produce texto, codigo ni razonamiento en lenguaje natural; solo distribuciones sobre opciones predefinidas.
- La calibracion de probabilidades depende de los umbrales de `calibration.json`; cambios en el umbral alteran el equilibrio entre latencia y precision.
- La exposicion del preentrenamiento de Ouro-2.6B no es auditable, por lo que la contaminacion de benchmarks upstream no puede descartarse por completo.
- El helper determinista solo cubre fechas, importes monetarios y conteos; fuera de esos dominios no inyecta informacion.
- Licencia Apache-2.0 permite uso comercial, pero el autor no documenta garantias de calibracion en dominios distintos a los de entrenamiento.
- Riesgo de alucinacion: bajo en la salida (no genera texto), pero la distribucion puede estar mal calibrada en dominios fuera de distribucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hectormh/fovea-2.6b
- Modelo base: https://huggingface.co/ByteDance/Ouro-2.6B
- Dataset `totum-labs/plumb-decisions`: https://huggingface.co/datasets/totum-labs/plumb-decisions
- Dataset `mghafiri/decision-model-scenarios-v2`: https://huggingface.co/datasets/mghafiri/decision-model-scenarios-v2
- Dataset `amyrmahdy/decima-system-one-tasks`: https://huggingface.co/datasets/amyrmahdy/decima-system-one-tasks
- Dataset `caiovicentino1/eikos-decisions`: https://huggingface.co/datasets/caiovicentino1/eikos-decisions
- Dataset `decisionmodels/sn92-generalist-train`: https://huggingface.co/datasets/decisionmodels/sn92-generalist-train
- Dataset `totum-labs/plumb-data`: https://huggingface.co/datasets/totum-labs/plumb-data
