# lovetech-ai/multimodal-classifier-small

## Resumen

`lovetech-ai/multimodal-classifier-small` es un codificador multimodal de 74,84 M de parámetros desarrollado por LoveTech AI, orientado a clasificación y regresión sobre tablas que combinan texto libre, variables numéricas y variables categóricas. Emplea la arquitectura propietaria `A6_tri_k64`, con un codificador numérico de tres vistas (`TriViewNumEncoder`: embeddings posicionales lineales de 32 dimensiones, codificación `sin/cos/sign-log10` y representación legible a 3 cifras significativas), empalme de capas 9 y 19, conexiones residuales tabulares y modulación FiLM. Soporta hasta 7.991 tokens de texto con atención global completa y hasta 64 columnas nativas, con compresión mediante Perceiver para tablas más anchas.

El modelo se presenta como el punto de equilibrio de la familia: según el autor, rinde a 0,26 puntos de la variante `base` de 162 M en el conjunto sellado de 29 tablas, con menos de la mitad de parámetros, y alcanza 1.335 documentos por segundo en GPU (RTX 5090, `bf16`, L=512, K=16) y 83,6 ms por documento en CPU. Se distribuye con licencia Apache-2.0 y solo soporta inglés. Es relevante porque cubre clasificación binaria, multiclase, ordinal, multietiqueta y regresión continua (HL-Gauss de 64 bins) en un único modelo de 299 MB en `fp32` o 150 MB en `bf16`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `A6_tri_k64` (encoder transformer multimodal con `TriViewNumEncoder`, empalme de capas 9/19, tabular skip y FiLM) |
| Parametros totales | 74.843.484 (74,84 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 7.991 tokens de texto con atención global completa; hasta 64 columnas nativas (compresión Perceiver para K > 64) |
| Tipos de cuantizacion | No disponible (pesos publicados en `safetensors`; el autor cita `fp32` y `bf16`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (atribución obligatoria mediante fichero `NOTICE`) |
| Formato de pesos | `safetensors` (`transformers`, con `custom_code`) |

## Arquitectura y entrenamiento

La arquitectura `A6_tri_k64` es un codificador multimodal que procesa tres modalidades de forma conjunta: texto libre, valores numéricos y categorías. El componente diferencial es `TriViewNumEncoder`, que representa cada valor numérico desde tres perspectivas complementarias (PLE-32, codificación trigonométrica con signo y escala logarítmica en base 10, y una representación textual del valor redondeada a 3 cifras significativas). El texto se procesa con atención global completa sobre ventanas de hasta 7.991 tokens, y las columnas tabulares se incorporan mediante conexiones residuales y modulación FiLM. Para tablas con más de 64 columnas se aplica compresión con Perceiver.

El autor indica que el modelo se destiló a partir de un profesor de 417 M y de bloques `LightGBM` con validación cruzada OOF de 4 particiones sobre 549 "mundos" (conjuntos de datos sintéticos y reales), combinando los pesos mediante un promedio coseno tardío 50/50. No se detalla el número de tokens de entrenamiento, la composición exacta del corpus ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card afirma que no se emplearon conjuntos de datos no comerciales en el entrenamiento.

## Capacidades

- Clasificación binaria, multiclase, ordinal y multietiqueta sobre registros tabulares con texto asociado.
- Regresión continua mediante discretización en 64 bins con pérdida HL-Gauss.
- Integración nativa de tres modalidades: texto libre (hasta 7.991 tokens), valores numéricos y variables categóricas.
- Modo de texto puro (`K = 0`) para clasificación cuando no hay columnas tabulares.
- Modelado de interacciones entre modalidades (texto × número), evaluado en el diagnóstico contrafactual de 36 mundos.
- Contexto largo en texto con atención global completa (sin mecanismos de atención dispersa ni ventana deslizante).
- No se documentan capacidades de generación de texto, código, matemáticas complejas, visión por imagen, audio, tool calling ni agentes.

## Casos de uso

- Puntuación de riesgo crediticio: cada solicitud combina texto libre (descripción del solicitante, notas del analista) con variables numéricas y categóricas; el modelo produce una probabilidad de impago o un score continuo con la ventana de contexto suficiente para absorber informes textuales extensos.
- Detección de fraude en transacciones: clasificación binaria o multietiqueta sobre registros con descripción textual del comercio, importes, frecuencias y categorías de comercio, con throughput de 1.335 documentos por segundo en GPU para procesamiento por lotes.
- Regresión de valoración de activos: predicción continua de precios o tasaciones usando descripciones textuales largas de inmuebles o vehículos junto a superficies, antigüedad y ubicación codificada.
- Clasificación de incidencias de soporte con metadatos: asignación de categorías y prioridades a tickets que incluyen texto del usuario más plan, versión, tiempo de respuesta y tipo de cuenta; el modo de texto puro permite cubrir tickets sin columnas.
- Moderación y triaje de contenidos con señales tabulares: clasificación multietiqueta de publicaciones combinando el texto con métricas de la cuenta, historial y señales de interacción.
- Microservicio en CPU para preprocesado o clasificación de baja latencia: con 83,6 ms por documento en CPU (L=128, K=16) y 150 MB en `bf16`, encaja en entornos sin GPU con requisitos de respuesta por debajo de 100 ms.
- Enriquecimiento de catálogos y normalización de productos: asignación de taxonomías multietiqueta a partir de título y descripción junto a atributos numéricos como peso, precio o dimensiones.
- Evaluación ordinal de satisfacción o severidad: el soporte de clasificación ordinal permite modelar escalas ordenadas (por ejemplo, niveles de gravedad de 1 a 5) sobre texto y metadatos.

## Benchmarks y rendimiento

Resultados declarados por el autor (`verified: false`):

| Tarea / conjunto | Metrica | Valor |
|---|---|---|
| Sealed 29-Untouched-Table Holdout (13 dominios) | Media 29 tablas intactas (N=1.000, 3 semillas) | 47,28 |
| Sealed 29-Untouched-Table Holdout | Clasificación (F1, N=1.000) | 49,10 |
| Sealed 29-Untouched-Table Holdout | Regresión (R², N=1.000) | 43,24 |
| Sealed 29-Untouched-Table Holdout | Media 29 tablas intactas (N=500, 3 semillas) | 43,27 |
| Suite completa de 31 tablas | Media 31 tablas (N=1.000, 3 semillas) | 46,04 |
| 36-World Held-Out Cross-Modal Counterfactual | Clasificación (F1) | 76,88 |
| 36-World Held-Out Cross-Modal Counterfactual | Habilidad de interacción 2×2 (clasificación) | 15,08 |
| 36-World Held-Out Cross-Modal Counterfactual | Regresión (R²) | 75,06 |
| 36-World Held-Out Cross-Modal Counterfactual | Habilidad de interacción 2×2 (regresión) | 69,67 |

Tasas de victoria declaradas por el autor sobre las 29 tablas intactas (N=1.000): 26/29 frente a `LightGBM`, 26/29 frente a `LightGBM+TF-IDF`, 21/29 frente a un híbrido GBDT de 4 particiones y 14/29 frente a un modelo solo de texto de 150 M. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

Throughput declarado (K=16): 3.388 / 1.335 / 226,5 documentos por segundo en RTX 5090 con `bf16` para L=128/512/2048; 83,6 ms por documento en CPU (12,0 documentos por segundo con L=128).

## Requisitos de hardware

- Huella de pesos: 299 MB en `fp32` y 150 MB en `bf16`; el repositorio completo ocupa 0,3 GB.
- Inferencia en GPU: el modelo cabe en cualquier GPU consumer con al menos 2 GB de VRAM libre. El autor reporta 3.388 documentos por segundo en `bf16` con L=128 y 1.335 con L=512 sobre una RTX 5090.
- Inferencia en CPU: 83,6 ms por documento con L=128 y 12,0 documentos por segundo; no se especifica el número de núcleos ni el modelo de CPU empleado.
- GPU recomendadas: RTX 5090 como referencia del autor; cualquier A100, H100, L40S o RTX 4090 ofrece margen sobrado por tamaño, aunque no hay cifras publicadas para ellas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere `custom_code`) y la API propietaria `MultimodalTablePreprocessor`. No se confirma disponibilidad de pesos GGUF, ni compatibilidad con vLLM, llama.cpp u Ollama.
- Latencia: 226,5 documentos por segundo con L=2048 en RTX 5090, lo que equivale a unos 4,4 ms por documento en la configuración del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Media 29 tablas (1k) | Cls F1 (1k) | Reg R² (1k) | GPU L=512, K=16 | CPU L=128, K=16 |
|---|---|---|---|---|---|---|
| `lovetech-ai/multimodal-classifier-large` | 417,1 M | 49,02 | 50,51 | 45,69 | 293 docs/s | 441,9 ms |
| `lovetech-ai/multimodal-classifier-base` | 162,3 M | 47,54 | 49,53 | 43,13 | 685 docs/s | 202,3 ms |
| `lovetech-ai/multimodal-classifier-small` (este) | 74,8 M | 47,28 | 49,10 | 43,24 | 1.335 docs/s | 83,6 ms |
| `lovetech-ai/multimodal-classifier-tiny` | 35,7 M | 45,50 | 47,12 | 41,92 | 2.493 docs/s | 32,9 ms |

Todas las variantes comparten arquitectura `A6_tri_k64`, API y licencia Apache-2.0. Frente a `base` (162,3 M), `small` pierde 0,26 puntos de media pero duplica el throughput en GPU y reduce a menos de la mitad el tiempo en CPU. Frente a `tiny`, gana 1,78 puntos de media a cambio de 1,15× menos throughput. El autor compara además con un `LightGBM+TF-IDF` y un híbrido GBDT de 4 particiones, sin publicar parámetros de esos baselines.

## Limitaciones y advertencias

- Todos los resultados de benchmark están marcados como `verified: false` en el `model-index`; proceden del autor y no se han reproducido de forma independiente.
- El modelo solo declara inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- La evaluación cubre tareas de clasificación y regresión tabular; no es un modelo generativo y no debe esperarse generación de texto libre ni razonamiento en múltiples pasos.
- La habilidad de interacción 2×2 en el diagnóstico contrafactual es baja en clasificación (15,08), lo que sugiere captura limitada de interacciones no lineales entre modalidades en ese escenario.
- El número de descargas (18) y de likes (0) es muy reducido, por lo que no hay evidencia de comunidad amplia ni de despliegues en producción verificados.
- Requiere `trust_remote_code=True` (`custom_code`), lo que implica ejecutar código del autor y supone un riesgo adicional de auditoría en entornos regulados.
- La licencia Apache-2.0 exige atribución mediante el fichero `NOTICE`; la afirmación de "cero conjuntos de datos no comerciales en el entrenamiento" es del autor y no es verificable con la información disponible.
- Riesgo de sesgo desconocido: no se publican análisis de sesgo ni composición demográfica del corpus de entrenamiento.
- Riesgo de alucinación no aplica como tal (modelo de clasificación), pero los umbrales de decisión y la calibración de probabilidades no se documentan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lovetech-ai/multimodal-classifier-small
- `lovetech-ai/multimodal-classifier-large`: https://huggingface.co/lovetech-ai/multimodal-classifier-large
- `lovetech-ai/multimodal-classifier-base`: https://huggingface.co/lovetech-ai/multimodal-classifier-base
- `lovetech-ai/multimodal-classifier-tiny`: https://huggingface.co/lovetech-ai/multimodal-classifier-tiny
- `lovetech-ai/multimodal-regressor-base`: https://huggingface.co/lovetech-ai/multimodal-regressor-base
