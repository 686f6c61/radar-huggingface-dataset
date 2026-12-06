# Housto4/uadetox-gate

## Resumen

UADetox gate es un clasificador binario de texto que decide si un comentario en ucraniano es lo bastante descortés o tóxico como para enviarse a un reescritor de estilo. Lo desarrolla el usuario Housto4 dentro del proyecto UADetox y se publica como un fine-tuning completo de `intfloat/multilingual-e5-small` (118M parámetros) convertido en clasificador de secuencias. Su función no es moderar ni sancionar, sino actuar como puerta de enrutado barata dentro de un pipeline de detoxificación: solo los comentarios marcados pasan al modelo reescritor `Housto4/uadetox-e2b`.

El modelo es relevante por su coste operativo: procesa un comentario en unos 11 ms sobre 4 hilos de CPU, con pesos fp16 y una exportación ONNX equivalente, lo que permite desplegarlo como filtro de primera línea sin GPU. Trabaja con entradas truncadas a 128 tokens y produce `P(needs rewrite) = softmax(logits)[1]`, con un punto de operación en producción fijado en el umbral 0,5 desde el 26 de noviembre de 2026.

El ámbito es deliberadamente estrecho: comentarios de Telegram sobre noticias y política en ucraniano, con etiquetas generadas por un LLM a partir de una política escrita de reescritura. La licencia MIT y la disponibilidad de safetensors y ONNX facilitan su integración, pero el propio autor advierte que se trata de un filtro de enrutado y no de una decisión de moderación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT), fine-tuning completo de `intfloat/multilingual-e5-small` como clasificador de secuencias |
| Parametros totales | 117.654.530 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 tokens (truncado en entrada) |
| Tipos de cuantizacion | Pesos fp16 en safetensors; exportación ONNX en fp32 (opset 17) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp16), ONNX (fp32), tokenizer.json, config.json |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder tipo BERT heredado de `multilingual-e5-small`, con la cabeza de clasificación de secuencias sustituida para producir dos logits. El modelo se entrenó durante dos épocas con tasa de aprendizaje 5e-5 sobre 227.552 comentarios de Telegram procedentes de 74 canales públicos ucranianos. La etiqueta positiva corresponde a comentarios del dataset UADetox y otros comentarios raspados que un LLM juzgó tóxicos bajo una política escrita; la negativa incluye comentarios juzgados no tóxicos, negativos duros con palabras marcadas o puntuaciones altas en toxicidad automática, y una muestra amplia de comentarios sin filtrar de los mismos canales como negativos débiles.

Los candidatos a etiquetado por LLM se prefiltraron con una puntuación automática de toxicidad y coincidencias de palabras clave. Para la evaluación se reservaron canales completos nunca vistos en entrenamiento y se eliminaron los comentarios solapados con las particiones de validación y test de UADetox. No se menciona RLHF ni DPO; el ajuste es supervisado sobre etiquetas generadas por LLM, con un acuerdo moderado frente a un pequeño conjunto dorado anotado por humanos (κ ≈ 0,4).

## Capacidades

- Clasificación binaria de toxicidad y descortesía en comentarios ucranianos, con salida de probabilidad calibrada.
- Detección fiable de insultos con tacos: 84% de captura al umbral 0,5 y 100% al umbral 0,127 con 6% de falsos positivos.
- Detección parcial de ataques a la identidad (63% al 0,5; 76% al 0,208) e insultos sin tacos (62% al 0,5; 73% al 0,208).
- Detección limitada de amenazas (40% al 0,5; 52% al 0,208) y de toxicidad implícita (17% al 0,5; 26% al 0,208).
- Umbral configurable mediante `gate_config.json` para ajustar el equilibrio entre recall y falsos positivos.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento: es exclusivamente un clasificador.
- Capacidad multilingüe: no disponible; el modelo está entrenado y evaluado solo en ucraniano.

## Casos de uso

- Enrutado previo a un reescritor de estilo: el clasificador filtra comentarios y solo los marcados pasan a `Housto4/uadetox-e2b`, reduciendo el coste de inferencia del modelo generativo al 20,5% del volumen total con el umbral 0,5.
- Moderación asistida en comunidades de Telegram: integrado como señal adicional en paneles de moderación, permite priorizar la revisión humana de los comentarios con mayor probabilidad de toxicidad sin bloquear automáticamente.
- Filtro de primera línea en plataformas de comentarios ucranianas: al ejecutarse en CPU a unos 11 ms por comentario, puede desplegarse en el mismo servidor de la aplicación sin GPU dedicada.
- Investigación sobre toxicidad en ucraniano: sirve como línea base reproducible para comparar políticas de etiquetado y umbrales, dado que el autor publica métricas por tipo de toxicidad y por casos difíciles.
- Preprocesado de datasets: permite separar comentarios que requieren reescritura de los que no antes de construir corpus detoxificados o de entrenar otros modelos.
- Monitorización de comunidades en tiempo casi real: con la exportación ONNX y `onnxruntime` puede procesar lotes en streaming y generar métricas agregadas de toxicidad por canal.
- Servicio de inferencia ligero: compatible con text-embeddings-inference y endpoints compatibles, lo que facilita exponerlo como API HTTP de clasificación.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo, no verificados de forma independiente.

| Conjunto | n | Etiquetas | PR-AUC | Otras metricas |
|---|---|---|---|---|
| Canales reservados (canales completos nunca vistos en entrenamiento) | 55.503 | Etiquetas estilo entrenamiento | 0,896 | Recall 86,5% con 5% de falsos positivos |
| Test bloqueado de política (mezcla natural de canales reservados, 39% requieren reescritura) | 2.000 | Política escrita de reescritura aplicada por un LLM | 0,861 | Recall 0,498, precisión 0,951 al umbral 0,5 |

| Umbral | Uso | Recall | Falsos positivos | Precisión | Comentarios marcados |
|---|---|---|---|---|---|
| 0,5 | Punto de operación en producción desde 2026-11-26 | 49,8% | 1,6% | 0,95 | 20,5% |
| 0,208 | Punto de operación anterior | 59,9% | 3,9% | 0,91 | 25,8% |
| 0,127 | 95% de recall en el conjunto de desarrollo | 65,8% | 6,3% | 0,87 | 29,6% |

Captura por tipo de toxicidad al umbral 0,5: tacos 84%, ataque a la identidad 63%, insulto 62%, amenaza 40%, implícita 17%. Al umbral 0,208: 90%, 76%, 73%, 52% y 26%. Al umbral 0,127 con 6% de falsos positivos, por caso difícil: comentarios con taco 100%, ataques sin taco 57%, solo burla o sarcasmo 17%, comentarios leves 33%.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp16 (117,6M parámetros); el repo completo ocupa 0,7 GB.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) sobra para lotes grandes. En servidor, A100 o H100 solo tendrían sentido para procesar volúmenes muy altos en paralelo.
- Cabe en cualquier GPU consumer y también en CPU: el autor reporta unos 11 ms por comentario con 4 hilos de CPU.
- Opciones de despliegue: `transformers` con PyTorch, `onnxruntime` con el modelo ONNX, y text-embeddings-inference por los tags del repo; también es compatible con endpoints compatibles.
- Latencia y throughput: 11 ms por comentario en CPU con 4 hilos; el throughput exacto en GPU no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UADetox gate | 117,6M | 128 tokens | Clasificación de necesidad de reescritura en ucraniano | MIT | Hugging Face (safetensors y ONNX) |
| `intfloat/multilingual-e5-small` (modelo base) | 118M | 512 tokens | Embeddings multilingües | MIT | Hugging Face |
| `Housto4/uadetox-e2b` (reescritor del mismo proyecto) | No disponible | No disponible | Reescritura de estilo | No disponible | Hugging Face |

No se dispone de datos de benchmarks de clasificadores de toxicidad comparables en la información proporcionada, por lo que la comparación de rendimiento entre alternativas no está disponible.

## Limitaciones y advertencias

- Detecta tacos casi siempre, pero la burla, el sarcasmo y los insultos sin tacos se capturan mucho menos: 17% y 57% respectivamente con 6% de falsos positivos. Las etiquetas de entrenamiento marcaron muchos de esos comentarios como limpios.
- La descortesía leve se deja pasar a menudo: alrededor de un tercio se detecta.
- Entrenado con comentarios de Telegram sobre noticias y política; otras plataformas y temáticas están menos probadas.
- Las etiquetas proceden de un LLM siguiendo una política escrita, no de anotadores humanos; el acuerdo con un pequeño conjunto dorado humano es moderado (κ ≈ 0,4).
- Es un filtro de enrutado para un reescritor, no una decisión de moderación: no debe usarse por sí solo para bloquear o sancionar usuarios.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas por dominio y de falsos negativos en toxicidad implícita.
- Licencia MIT, sin restricciones conocidas para uso comercial, igual que el modelo base.
- El truncado a 128 tokens puede perder contexto relevante en comentarios largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Housto4/uadetox-gate
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Reescribor del proyecto: https://huggingface.co/Housto4/uadetox-e2b
- Dataset UADetox: https://huggingface.co/datasets/Housto4/uadetox
- Página del proyecto: https://uadetox.pp.ua
- Demo en vivo (gate + rewriter): https://huggingface.co/spaces/Housto4/uadetox
