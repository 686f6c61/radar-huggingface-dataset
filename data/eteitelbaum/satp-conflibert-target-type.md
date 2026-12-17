# eteitelbaum/satp-conflibert-target-type

## Resumen

El modelo `eteitelbaum/satp-conflibert-target-type` es un clasificador de texto multi-etiqueta basado en BERT, derivado de `snowood1/ConfliBERT-scr-cased` y ajustado por el autor (eteitelbaum) para identificar el tipo de objetivo (target type) en resúmenes de incidentes de violencia política del South Asia Terrorism Portal (SATP). Clasifica cada incidente en categorías como civiles, maoístas, funcionarios gubernamentales, fuerzas de seguridad, propiedad privada, empresas mineras, infraestructura gubernamental, grupos armados no maoístas o ausencia de objetivo.

El modelo forma parte del proyecto Maoist Conflict Monitor y se entrenó con 7.943 incidentes de entrenamiento, 996 de validación y 982 de test, todos resúmenes en inglés codificados manualmente sobre la insurgencia maoísta en India. Con 109 millones de parámetros y una ventana de contexto de 512 tokens, su relevancia radica en la automatización asistida de la codificación de eventos de conflicto, una tarea tradicionalmente manual y costosa en investigación de ciencias políticas y estudios de seguridad.

La decisión de clasificación usa una regla calibrada: sigmoide del logit dividido por temperatura T = 1,151 comparado contra un umbral global de 0,40, seleccionado para maximizar el micro F1 en el conjunto de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) |
| Parametros totales | 109.088.265 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BERT base ajustado (fine-tuned) a partir de `snowood1/ConfliBERT-scr-cased`, un modelo preentrenado específicamente sobre corpus de conflicto político. La tarea es clasificación multi-etiqueta sobre texto: para cada resumen de incidente se predice un vector de probabilidades independientes por etiqueta, aplicando sigmoide sobre los logits y comparando con un umbral.

El entrenamiento se realizó durante 2 épocas con semilla 42 y longitud máxima de 512 tokens, usando muestreo ponderado para sobremuestrear incidentes con etiquetas raras. Posteriormente se calibró en el conjunto de validación: temperatura T = 1,151 y umbral global de 0,40 elegido para maximizar micro F1. La mejor época se seleccionó según `pr_auc_macro` en validación. El conjunto de datos proviene de resúmenes de incidentes del SATP sobre la insurgencia maoísta en India, codificados manualmente, con partición de 7.943/996/982 incidentes (entrenamiento/validación/test).

## Capacidades

- Clasificación multi-etiqueta de texto en inglés sobre resúmenes de incidentes de violencia política.
- Identificación de hasta nueve categorías de objetivo: civiles, maoístas, funcionarios gubernamentales, fuerzas de seguridad, propiedad privada, empresas mineras, infraestructura gubernamental, grupos armados no maoístas y ausencia de objetivo.
- Inferencia mediante `transformers.pipeline("text-classification", top_k=None)`.
- Regla de decisión calibrada (temperatura y umbral) incluida en `inference_config.json`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Codificación asistida de eventos de conflicto para investigadores: el modelo clasifica automáticamente miles de resúmenes del SATP, reduciendo el trabajo manual de codificación y permitiendo que los codificadores humanos revisen solo los casos de baja confianza.
- Monitorización de la insurgencia maoísta en India: integrado en el pipeline de Maoist Conflict Monitor para generar series temporales de tipos de objetivo a partir de flujos de noticias.
- Análisis de patrones de violencia política: al clasificar sistemáticamente los objetivos de cada incidente, permite estudiar tendencias como el aumento de ataques contra civiles o infraestructura a lo largo del tiempo.
- Construcción de datasets etiquetados: el modelo puede preetiquetar corpus nuevos de noticias sobre conflictos para acelerar la anotación humana posterior.
- Filtrado y triaje de alertas: en sistemas de seguimiento de seguridad, clasificar incidentes por tipo de objetivo para priorizar la revisión de aquellos que afectan a civiles o infraestructura crítica.
- Investigación comparada sobre violencia política: usar las predicciones como variable dependiente en estudios cuantitativos sobre conflictos en el sur de Asia, con la advertencia de validar en la muestra concreta.
- Evaluación de metodologías de event coding automatizado: el modelo sirve como referencia reproducible (semilla, hiperparámetros y código publicados) para comparar enfoques de codificación automática.

## Benchmarks y rendimiento

| Modelo | Micro F1 | Macro F1 | Subset accuracy |
|---|---|---|---|
| Este modelo (test) | 0,853 | 0,787 | 0,790 |
| Paper de referencia (test) | 0,859 | 0,786 | No disponible |

Los resultados se obtuvieron sobre el mismo conjunto de test de 982 incidentes que el paper de referencia. La mejor época se eligió por `pr_auc_macro` en validación.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB para los pesos (109 M de parámetros), más overhead de activaciones y tokenizador; en fp16 alrededor de 0,22 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; para procesamiento por lotes de miles de resúmenes, una RTX 4090 o A100 acelera notablemente el throughput.
- Opciones de despliegue: `transformers` (pipeline), y potencialmente exportación a ONNX o TorchScript; no se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI (orientados a modelos generativos).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eteitelbaum/satp-conflibert-target-type | 109 M | 512 tokens | Clasificación multi-etiqueta de target type | GPL-3.0 | Hugging Face |
| snowood1/ConfliBERT-scr-cased | ~110 M (BERT base) | 512 tokens | Modelo base preentrenado en conflictos | No disponible | Hugging Face |
| BERT base uncased (Google) | 110 M | 512 tokens | Clasificación general de texto | Apache 2.0 | Hugging Face |

La comparativa con alternativas específicas de codificación de eventos de conflicto no está disponible en la información proporcionada. Frente a BERT base genérico, ConfliBERT está preentrenado en corpus de conflicto político, lo que suele mejorar el rendimiento en dominios de violencia política; frente al modelo base ConfliBERT, este checkpoint está especializado en la tarea concreta de target type sobre datos del SATP.

## Limitaciones y advertencias

- Entrenado únicamente con resúmenes en inglés del SATP sobre una sola insurgencia (maoísta en India); se espera menor precisión en otras fuentes, regiones o conflictos.
- Las categorías raras son las menos fiables; el muestreo ponderado mitiga el desequilibrio pero no lo elimina.
- Las predicciones están pensadas para asistir a codificadores humanos, no para reemplazarlos.
- Riesgo de alucinación de etiquetas en textos ambiguos o fuera de dominio; el umbral calibrado de 0,40 puede producir falsos positivos en categorías poco representadas.
- Licencia GPL-3.0 (heredada del modelo base): impone obligaciones de copyleft para uso comercial y redistribución; revisar compatibilidad antes de integrarlo en productos propietarios.
- Ventana de contexto limitada a 512 tokens: resúmenes más largos se truncan.
- No disponible información sobre sesgos específicos más allá de los derivados del corpus SATP y de la codificación manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eteitelbaum/satp-conflibert-target-type
- Modelo base ConfliBERT: https://huggingface.co/snowood1/ConfliBERT-scr-cased
- Repositorio Maoist Conflict Monitor: https://github.com/gw-code-satp/maoist-conflict-monitor
- Código de entrenamiento: https://github.com/gw-code-satp/satp-classification/blob/main/models/classification-models/train_production.py
- Repositorio del proyecto y datos: https://github.com/gw-code-satp/satp-classification
