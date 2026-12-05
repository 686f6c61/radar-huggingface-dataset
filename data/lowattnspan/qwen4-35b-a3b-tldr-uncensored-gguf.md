# lowattnspan/Qwen4-35B-A3B-TLDR-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-TLDR-Uncensored-GGUF es un derivado cuantizado en formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, adaptado por el usuario lowattnspan. Se trata de un modelo multimodal (image-text-to-text) de arquitectura Mixture-of-Experts con 35B parametros totales y aproximadamente 3B activos, sobre el que se ha aplicado un adaptador LoRA que reduce la longitud de las cadenas de razonamiento (thinking tokens) y, adicionalmente, una edicion de direccion de rechazo (abliteration) para eliminar negativas a peticiones que el modelo base rechazaria.

La relevancia del modelo reside en su enfoque metodologico: el autor fija publicamente de antemano (pre-registro) el conjunto de pruebas, la configuracion y el criterio de exito, y reporta honestamente que el modelo no cumple dicho criterio. El adaptador reduce los tokens de razonamiento en solo un 1,1% de media a costa de perder 1,9 puntos de precision, muy por debajo del objetivo declarado (al menos 10% menos tokens con perdida maxima de 1,5 puntos). Esta transparencia es poco habitual en el ecosistema de modelos derivados.

El paquete GGUF incluye pesos en Q4_K_M (33,6 GB) y Q8_0 (55,9 GB), el proyector de vision en BF16 (0,8 GB) y la cabeza de prediccion multi-token (MTP) en Q8_0 (1,9 GB). Esta pensado para su uso con llama.cpp (release b12992) y mantiene la misma arquitectura, archivos y niveles de `reasoning_effort` que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer multimodal, derivada de Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base); ~35B nominales en la nomenclatura |
| Parametros activos | ~3B (indicado por el sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (33,6 GB), Q8_0 (55,9 GB); proyector de vision en BF16; cabeza MTP en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b12992); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con aproximadamente 35B parametros totales y unos 3B activos por token, e incluye capacidad multimodal (procesamiento de imagen y texto) mediante un proyector de vision separado. Dispone de niveles de `reasoning_effort` (al menos `high` y `low`) que controlan la extension del razonamiento interno, y de una cabeza de prediccion multi-token (MTP) que actua como borrador para decodificacion especulativa.

Sobre este base, el autor entrena un pequeno adaptador LoRA plegado en los pesos. El adaptador se entrena con las propias respuestas del modelo, recortando en el punto donde el modelo ya habia alcanzado la respuesta correcta aquellas respuestas desbocadas que concentran la mayor parte de los thinking tokens; las respuestas normales se dejan intactas. Encima se aplica la edicion de direccion de rechazo de OpenUncensored. No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el base. Los archivos GGUF no se evaluaron por separado: todas las metricas se midieron sobre los pesos BF16 en vLLM.

## Capacidades

- Generacion de texto y razonamiento multi-paso con cadenas de pensamiento extensas (thinking tokens) y niveles de `reasoning_effort` configurables.
- Razonamiento matematico y cientifico de nivel competitivo (resultados en HMMT, AIME, GPQA-Diamond, SuperGPQA, MMLU-Pro).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector de vision incluido.
- Decodificacion especulativa mediante la cabeza MTP incluida en el paquete.
- Respuestas sin rechazo (abliterated) para peticiones que el modelo base declinaria.
- Conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento cientifico asistido: el modelo mantiene precision cercana al base en GPQA-Diamond (85,5% frente a 87,2%) y SuperGPQA hard (62,2% frente a 63,2%), por lo que es util para responder preguntas de nivel experto en fisica, quimica y biologia donde se prioriza la correccion sobre la brevedad.
- Investigacion sobre eficiencia de razonamiento: sirve como caso de estudio replicable de como un adaptador LoRA sobre thinking tokens afecta a precision y longitud, con pre-registro publico y datos de bootstrap pareado; util para quienes investigan destilacion de cadenas de pensamiento.
- Evaluacion de metodologia de benchmarks: el paquete incluye comparaciones contra el base en `high` y `low` y contra otro modelo uncensored, lo que lo convierte en material didactico sobre diseno experimental y criterios de exito fijados a priori.
- Despliegue local con llama.cpp: los archivos Q4_K_M (33,6 GB) permiten ejecutar el modelo en estaciones de trabajo con GPU de 48 GB o en configuraciones CPU+GPU, integrandolo en herramientas que ya usan llama.cpp.
- Procesamiento de documentos con imagen: al conservar el proyector de vision, puede emplearse para extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados en pipelines locales.
- Experimentacion con decodificacion especulativa: la cabeza MTP incluida permite probar aceleracion por multi-token prediction en llama.cpp sin reentrenar nada.
- Escenarios que requieren respuestas sin filtros de rechazo: para investigacion sobre comportamiento de modelos abliterated, comparando sus respuestas con las del base y con OpenUncensored/Qwen4-35B-A3B-Uncensored.

## Benchmarks y rendimiento

Resultados pre-registrados frente a Qwen4-35B-A3B, ambos en `reasoning_effort="high"`, sobre conjunto de prueba nuevo (primera medicion). Intervalos al 95% por bootstrap pareado.

| Benchmark | Precision base | Precision modelo | Diferencia (IC 95%), puntos | Tokens de pensamiento base | Tokens modelo | Reduccion (IC 95%) |
|---|---|---|---|---|---|---|
| SuperGPQA, hard (500 x 2 semillas) | 63,2% | 62,2% | -1,0 (-3,1 a +1,1) | 9.251 | 9.252 | -0,0% (-10,5% a 9,1%) |
| HMMT Feb 2026 (33 x 8 semillas) | 87,1% | 82,6% | -4,5 (-9,8 a +0,8) | 20.829 | 18.876 | 9,4% (0,5% a 18,1%) |
| MMLU-Pro (segundo corte de 1.000 preguntas) | 85,1% | 84,9% | -0,2 (-1,8 a +1,3) | 1.298 | 1.379 | -6,2% (-23,8% a 8,6%) |

Misma comparacion sobre el primer conjunto de prueba (cuarta vez que se usaban esas preguntas): media de 6,5% menos tokens de pensamiento y -1,9 puntos de precision (peor benchmark -3,3).

| Benchmark | Precision base | Precision modelo | Diferencia (IC 95%), puntos | Tokens base | Tokens modelo | Reduccion (IC 95%) |
|---|---|---|---|---|---|---|
| GPQA-Diamond (198 x 4 semillas) | 87,2% | 85,5% | -1,8 (-4,0 a +0,5) | 7.008 | 5.680 | 18,9% (4,7% a 30,0%) |
| AIME 2026 (30 x 8 semillas) | 92,5% | 89,2% | -3,3 (-7,5 a +0,4) | 12.537 | 11.209 | 10,6% (-0,0% a 22,8%) |
| MMLU-Pro (corte de 1.000 preguntas) | 85,9% | 85,3% | -0,6 (-2,1 a +0,9) | 1.190 | 1.310 | -10,0% (-27,2% a 4,2%) |

Comparacion contra el base en `low` (mismas preguntas): el base en `low` usa 22,5% menos tokens de pensamiento con -1,3 puntos de precision media (peor -1,9), mientras que este modelo en `high` solo reduce un 1,1% con -1,9 puntos.

| Benchmark | Precision base high | Precision base low | Diferencia (IC 95%), puntos | Reduccion de tokens (IC 95%) |
|---|---|---|---|---|
| SuperGPQA, hard | 63,2% | 62,9% | -0,3 (-2,6 a +2,0) | 28,7% (21,6% a 35,5%) |
| HMMT Feb 2026 | 87,1% | 85,2% | -1,9 (-4,5 a +0,8) | -0,8% (-7,1% a 7,1%) |
| MMLU-Pro (segundo corte) | 85,1% | 83,3% | -1,8 (-3,4 a -0,2) | 39,6% (27,3% a 51,1%) |

Conclusion del autor: el modelo no cumple la regla pre-registrada (al menos 10% menos tokens, perdida maxima de 1,5 puntos de media y no mas de 3 puntos en ningun benchmark) y no reclama paridad de precision con el base.

## Requisitos de hardware

- VRAM estimada en inferencia: aproximadamente 34 GB para Q4_K_M y 56 GB para Q8_0, mas overhead de contexto KV cache y del proyector de vision (0,8 GB).
- GPU recomendadas: A100 80 GB o H100 para Q8_0 con contexto largo; A6000, L40S o A100 40 GB para Q4_K_M; configuraciones multi-GPU o CPU+GPU para Q8_0 en consumer.
- Consumer GPU: Q4_K_M no cabe en una RTX 4090 (24 GB) de forma completa; requiere reparto parcial en CPU o configuracion multi-GPU. Q8_0 queda fuera del alcance de cualquier GPU consumer individual.
- Opciones de despliegue: llama.cpp (release b12992, el usado para la conversion), con soporte de la cabeza MTP para decodificacion especulativa y del proyector mmproj para vision. vLLM se uso para las mediciones, pero sobre pesos BF16, no sobre los GGUF.
- Latencia y throughput: no disponible; los archivos cuantizados no se evaluaron por separado y no se publican cifras de rendimiento para ellos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | ~35B totales, ~3B activos | no disponible | Apache 2.0 | Referencia de precision; niveles `high` y `low`; sin abliteration |
| Qwen4-35B-A3B-TLDR-Uncensored (este modelo) | ~35B totales, ~3B activos | no disponible | Apache 2.0 | -1,9 puntos medios de precision, -1,1% de tokens a `high`; sin rechazo |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~35B totales, ~3B activos | no disponible | no disponible | Version uncensored de referencia; frente a el, este modelo usa 21,9% menos tokens con -1,3 puntos (comparacion secundaria) |

## Limitaciones y advertencias

- No cumple su propio criterio de exito pre-registrado: la reduccion de thinking tokens es marginal (-1,1% de media en el conjunto nuevo) y la perdida de precision alcanza -4,5 puntos en HMMT Feb 2026.
- Los archivos GGUF no se han evaluado por separado; todas las metricas proceden de pesos BF16 en vLLM, por lo que el rendimiento real en llama.cpp con Q4_K_M puede diferir.
- La abliteration elimina la direccion de rechazo del modelo base: puede generar contenido danino, ilegal o inexacto sin advertencia, lo que exige filtros externos en cualquier despliegue orientado al publico.
- Riesgo de alucinacion inherente a los modelos de razonamiento; la reduccion de tokens de pensamiento puede aumentar la probabilidad de respuestas erroneas confiadas, especialmente en matematicas (AIME 2026: -3,3 puntos).
- El pre-registro se aplico a un tercer modelo tras fallar dos anteriores en el mismo conjunto de pruebas; parte de las comparaciones secundarias usan conjuntos ya vistos hasta cuatro veces, con posible inflacion de resultados.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue mas alla del que ofrezca el base.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y el modelo derivado no ha pasado evaluaciones de seguridad.
- Longitud de contexto no documentada en la informacion disponible; conviene verificar la del base antes de planificar cargas con contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lowattnspan/Qwen4-35B-A3B-TLDR-Uncensored-GGUF
- Modelo original sin cuantizar: https://huggingface.co/lowattnspan/Qwen4-35B-A3B-TLDR-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo uncensored de referencia: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Pre-registro y resultados: https://github.com/CarlKho-Minerva/qwen4-short-thinking/blob/main/PREREG.md
