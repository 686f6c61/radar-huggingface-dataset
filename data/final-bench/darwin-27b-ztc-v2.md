# FINAL-Bench/Darwin-27B-ZTC-v2

## Resumen

Darwin-27B-ZTC-v2 es un motor de decisión de "cero tokens" (zero-token classifier, ZTC) desarrollado por FINAL-Bench y VIDRAFT, construido sobre una arquitectura de backbone de texto tipo Qwen 3.5. A diferencia de un modelo generativo convencional, no produce texto: recibe un estado (state) y una pregunta tipada y devuelve una distribución de probabilidad sobre las opciones posibles. Admite tres tipos de consulta: `noul` (sí/no), `choice` (una entre N etiquetas) y `score` (rúbrica ordenada).

La segunda versión amplía la v1 con decisiones de control y flujo de trabajo (juegos, drones, control de recuperación, alineación de entidades, flujos de atención al cliente e incidentes), partiendo de la v1 y aplicando entrenamiento continuo sobre el split `train` de Open-Jev, seguido de un promediado de pesos 50/50 entre v1 y el modelo continuado. El modelo tiene 25.624.600.064 parámetros reales según safetensors y un repositorio de 51,3 GB.

Su relevancia actual radica en que ocupa el primer puesto del leaderboard S1MB (System One Mosaic Benchmark) tanto en puntuación Borda (89,58) como en Task Avg (66,46) sobre 137 benchmarks, lo que lo posiciona como referencia en clasificación probabilística calibrada frente a alternativas como openjev, AutoJev-27B o Eikos-27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (backbone `qwen3_5_text`), readout de clasificación probabilística |
| Parametros totales | 25.624.600.064 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens documentados en evaluación (`--context-limit 32768`); límite nativo del backbone no disponible |
| Tipos de cuantizacion | Pesos en BF16; cuantizaciones GGUF no disponibles para esta variante (existe una build POCKET GGUF para la variante hermana Darwin-35B-ZTC-ColdWeight) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, backbone ~54 GB) + `readout.safetensors` + `decision_config.json` + tokenizer |

## Arquitectura y entrenamiento

El modelo reutiliza un backbone transformer de texto (`qwen3_5_text`) al que se añade una cabeza de lectura (`readout.safetensors`) que transforma el estado oculto en una distribución de probabilidad sobre las opciones de la pregunta tipada. La inferencia es de un único forward pass por pregunta, sin generación autoregresiva de tokens, lo que elimina la latencia de decodificación y el riesgo de alucinación textual: la salida es siempre una probabilidad acotada entre las opciones definidas por el usuario.

El entrenamiento parte de Darwin-27B-ZTC (v1) y aplica entrenamiento continuo de pesos completos sobre el split `train` del dataset Open-Jev (ZefanCai/Open-Jev, licencia CC0), mezclado con los datos originales de v1, seleccionando el checkpoint únicamente sobre filas de desarrollo reservadas. Posteriormente se promedian los pesos de v1 y del modelo continuado al 50/50, técnica que preserva las habilidades originales de v1 e incorpora las nuevas capacidades de control y flujo de trabajo. El autor declara explícitamente que no se usaron casos de test de S1MB y que un filtro de coincidencia exacta sobre estados, consultas y documentos de test de S1MB eliminó cero filas de entrenamiento.

## Capacidades

- Clasificación probabilística tipada: devuelve una probabilidad por opción para preguntas `noul` (sí/no), `choice` (una entre N etiquetas) y `score` (rúbrica ordenada).
- Decisión de un solo paso (system-one): un forward pass por pregunta, sin generación de tokens.
- Decisiones de control: juegos, drones y control de recuperación (retrieval control).
- Alineación de entidades (entity alignment).
- Flujos de trabajo de atención al cliente e incidentes.
- Calibración probabilística: las salidas son distribuciones normalizadas, aptas para umbrales y políticas de decisión.
- Procesamiento de contexto largo: soporta decisiones con hasta 32.768 tokens de contexto sin truncado.
- Integración como servicio: servidor `POST /v1/systemone` (`ztc_server.py`) y motor en proceso (`ztc_engine.py`) para el kit Decision Index.
- No soporta generación de texto libre, tool calling generativo ni razonamiento multi-paso explícito; su función es exclusivamente clasificatoria.

## Casos de uso

- Enrutado de tickets de soporte: dado el texto de un ticket y una pregunta `choice` con criterios como `refund`, `escalate` o `close`, el modelo devuelve la probabilidad de cada acción; el ejemplo de la model card ilustra exactamente este escenario ("Charged twice for one order").
- Triaje de incidentes: clasificar alertas en severidades o equipos responsables mediante preguntas `choice`, usando el contexto largo para incluir trazas y logs extensos.
- Control de recuperación (RAG): decidir si el contexto recuperado es suficiente o si hay que reformular la consulta, con preguntas `noul` calibradas.
- Alineación de entidades: resolver si dos menciones (por ejemplo, nombres de empresa en fuentes distintas) se refieren a la misma entidad, con umbral de probabilidad configurable.
- Decisión en agentes de juego o simulación: seleccionar la siguiente acción entre un conjunto finito de movimientos mediante preguntas `choice`, con latencia de un solo forward pass.
- Moderación y políticas de contenido: aplicar rúbricas ordenadas (`score`) para graduar la severidad de un texto según criterios definidos por el equipo.
- Automatización de flujos internos: aprobación o denegación de solicitudes (gastos, accesos) con preguntas `noul` y umbrales calibrados por política.

## Benchmarks y rendimiento

Resultados publicados en el leaderboard S1MB (english-v1), 137 benchmarks, 102 modelos con resultados completos, datos del 2026-10-09:

| Rank | Modelo | Borda | Task Avg | Noul (59) | Choice (57) | Score (21) |
|---|---|---|---|---|---|---|
| 1 | Darwin-27B-ZTC-v2 | 89,58 | 66,46 | 67,66 | 71,51 | 60,21 |
| 2 | openjev/openjev | 87,50 | 62,60 | 65,22 | 67,74 | 54,83 |
| 3 | denis-pplx/AutoJev-27B | 87,07 | 60,80 | 64,96 | 68,11 | 49,34 |
| 4 | caiovicentino1/Eikos-27B | 85,43 | 59,86 | 64,14 | 67,61 | 47,83 |
| 5 | TypeSafe Jev 1.13 | 85,05 | 59,59 | 64,63 | 67,22 | 46,92 |

El benchmark `qasper-noul-test-v1` se ejecutó con `--context-limit 32768` (12 decisiones superan el límite por defecto de 8192 tokens, sin truncado), según los metadatos del resultado. No se han publicado resultados de benchmarks generativos (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 54 GB solo para el backbone, más el readout y el overhead del runtime; en la práctica se necesita una GPU de 80 GB (A100 80GB, H100 80GB) para una ejecución holgada.
- Con cuantización a 8 bits el peso se reduce a unos 27 GB, lo que permitiría GPUs de 40-48 GB (A6000, L40S); con 4 bits, unos 14 GB, viable en RTX 4090 (24 GB), aunque no se documentan cuantizaciones oficiales para esta variante.
- GPU recomendadas: A100 80GB o H100 80GB para BF16; A6000/L40S con cuantización 8 bits; RTX 4090 solo con cuantización 4 bits y sin garantía oficial.
- Despliegue: `ztc_server.py` (servidor HTTP `POST /v1/systemone`) y `ztc_engine.py` (motor en proceso) del paquete `autojev/`; compatible con `transformers` y `endpoints_compatible`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un único forward pass por pregunta, la latencia equivale a una pasada de prefill del backbone sobre el contexto de entrada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Borda S1MB | Task Avg | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Darwin-27B-ZTC-v2 | 25,6B | 32.768 (evaluado) | 89,58 | 66,46 | Apache 2.0 | Hugging Face |
| openjev/openjev | no disponible | no disponible | 87,50 | 62,60 | no disponible | Hugging Face |
| AutoJev-27B | 27B (por nombre) | no disponible | 87,07 | 60,80 | no disponible | Hugging Face |
| Eikos-27B | 27B (por nombre) | no disponible | 85,43 | 59,86 | no disponible | Hugging Face |

Darwin-27B-ZTC-v2 lidera la comparativa en las tres métricas (Borda, Task Avg y las tres subcategorías Noul, Choice y Score), con una ventaja de 2,08 puntos Borda sobre el segundo clasificado.

## Limitaciones y advertencias

- Solo inglés: el modelo declara únicamente `en` como idioma soportado; el rendimiento en castellano u otros idiomas no está evaluado.
- No es generativo: no puede producir texto, explicaciones ni cadenas de razonamiento; solo devuelve probabilidades sobre opciones predefinidas.
- Riesgo de calibración fuera de distribución: las probabilidades pueden no estar bien calibradas en dominios alejados de los datos de entrenamiento (Open-Jev y datos de v1), por lo que conviene validar umbrales con datos propios.
- Solapamiento de entrenamiento declarado: v2 se entrenó con el split `train` de Open-Jev, y S1MB incluye 22 benchmarks derivados del split `test` de las mismas tareas; el autor afirma que no usó casos de test de S1MB, pero la cercanía de dominio debe tenerse en cuenta al interpretar los resultados.
- Licencia Apache 2.0: permite uso comercial, pero el modelo incorpora un backbone derivado de Qwen 3.5 cuyas condiciones adicionales no se detallan en la información disponible; conviene revisar la licencia del backbone antes de desplegar en producción.
- Requisitos de memoria elevados en BF16 (~54 GB), lo que limita el despliegue a GPUs de gama alta salvo cuantización no oficial.
- Sin benchmarks generativos ni de razonamiento general: no es comparable con modelos de chat o instrucción en tareas de generación.
- Dependencia del formato de pregunta tipada: la calidad depende de que las opciones y criterios estén bien definidos; opciones ambiguas degradan la calibración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-27B-ZTC-v2
- Modelo v1: https://huggingface.co/FINAL-Bench/Darwin-27B-ZTC
- Variante hermana (POCKET GGUF): https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight
- Variante Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- Leaderboard S1MB: https://huggingface.co/spaces/hotchpotch/S1MB-leaderboard
- Resultados S1MB del modelo: https://huggingface.co/datasets/hotchpotch/s1mb-result/tree/main/FINAL-Bench__Darwin-27B-ZTC-v2
- Dataset Open-Jev: https://huggingface.co/datasets/ZefanCai/Open-Jev
- Repositorio autojev: https://github.com/denis-pplx/autojev
