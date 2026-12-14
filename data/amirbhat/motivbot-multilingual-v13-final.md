# amirbhat/motivbot-multilingual-v13-final

## Resumen

MotivBot v13 Ultra es un sistema de clasificación de texto clínico multilingüe desarrollado por el equipo MotivBot Research Team y publicado por el usuario amirbhat en Hugging Face. Está diseñado para evaluar dimensiones de salud mental (ansiedad, afecto negativo, afecto positivo, depresión y autoestima) en narrativas clínicas en turco (tr) y persa (fa), fusionando el texto con puntuaciones psicométricas continuas (PHQ-9 y Rosenberg Self-Esteem).

Técnicamente no es un modelo generativo, sino un ensemble de clasificación multi-tarea construido sobre `xlm-roberta-base` como encoder, con pooling dinámico de capas, adaptadores específicos por tarea y una rama tabular de fusión multimodal. El repositorio ocupa 5,7 GB, lo que sugiere la presencia de múltiples checkpoints de fold y pesos asociados.

Su relevancia radica en el enfoque de evaluación sin fuga de datos (validación cruzada estratificada por ID de participante) y en la combinación de señales textuales con cuestionarios estandarizados, algo poco habitual en modelos de NLP clínico open source. La licencia MIT facilita su reutilización, aunque el dominio de aplicación exige cautela extrema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble multi-tarea sobre encoder `xlm-roberta-base` con pooling softmax dinámico de capas 9-12, adaptadores por tarea y MLP tabular residual de 128 dimensiones |
| Parametros totales | No disponible (repo de 5,7 GB; el backbone `xlm-roberta-base` tiene ~278M, pero el total del ensemble no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el backbone `xlm-roberta-base` soporta 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (tr), persa (fa) |
| Licencia | MIT |
| Formato de pesos | No disponible (repo de 5,7 GB; probablemente safetensors o bin, no confirmado) |

## Arquitectura y entrenamiento

El sistema se construye sobre `xlm-roberta-base` y aplica un pooling softmax dinámico sobre las capas 9, 10, 11 y 12, ponderando su contribución de forma aprendida. Sobre la representación resultante se añaden adaptadores específicos por tarea con cuellos de botella de proyección de 512 dimensiones, uno por cada una de las cinco dimensiones clínicas evaluadas. Además, una rama tabular residual (MLP de 128 dimensiones) fusiona las puntuaciones continuas de PHQ-9 y Rosenberg Self-Esteem con la representación textual, configurando un esquema multimodal texto-tabular.

El entrenamiento emplea validación cruzada estratificada por grupos (5 folds, agrupando por ID de participante para evitar fuga entre gemelos y sujetos relacionados), entrenamiento adversarial FGM y media móvil exponencial (EMA) de pesos para suavizar fronteras de decisión. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO (no aplicable en un clasificador). El ensemble agrega los cinco folds.

## Capacidades

- Clasificación multi-tarea de cinco dimensiones clínicas: ansiedad/miedo/preocupación, afecto negativo (ira/hostilidad), afecto positivo, depresión/desesperanza/tristeza y autoestima.
- Clasificación ternaria (No, Low, High) por dimensión, con umbrales calibrados específicos por tarea.
- Fusión multimodal de texto clínico con puntuaciones psicométricas continuas (PHQ-9 y RSES).
- Soporte multilingüe limitado a turco y persa.
- Predicción con metadatos demográficos (edad, género) como entradas auxiliares.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Salida de clasificación, no generación de texto libre.

## Casos de uso

- Triaje clínico asistido: el sistema puede clasificar narrativas de pacientes en turco o persa en niveles de riesgo por dimensión (por ejemplo, depresión alta) para priorizar la revisión por parte de profesionales, aprovechando la calibración por umbral específico de cada tarea.
- Investigación en psicología transcultural: permite etiquetar corpus de narrativas clínicas en turco y persa con cinco dimensiones estandarizadas, facilitando estudios comparativos entre poblaciones.
- Monitorización longitudinal en estudios de cohorte: al fusionar PHQ-9 y RSES con el texto, puede emplearse para detectar cambios en el afecto positivo o la autoestima entre visitas sucesivas de un mismo participante.
- Preprocesamiento para pipelines de salud mental digital: como etapa de clasificación previa a sistemas de alerta o derivación, filtrando casos de afecto negativo elevado para revisión humana.
- Validación de instrumentos psicométricos: la comparación entre la señal textual y las puntuaciones de cuestionario permite analizar la concordancia entre autoinforme y lenguaje espontáneo.
- Investigación sobre sesgos lingüísticos: al estar entrenado específicamente en turco y persa, sirve como base para estudiar diferencias de expresión emocional entre ambos idiomas en contextos clínicos.

## Benchmarks y rendimiento

Los datos provienen de la model card y corresponden a pacientes reales fuera de fold (out-of-fold), sin fuga de datos.

| Metrica | Valor |
|---|---|
| Macro-F1 ternario estandar | 0,7196 |
| Exactitud binaria bruta | 84,37 % |
| Exactitud "Ultra" calibrada | 85,02 % |
| Baseline `flightmaestro` (binario, 2 clases) | 80,34 % |
| Mejora neta absoluta | +4,68 % |

Desglose por tarea (exactitud calibrada / Macro-F1 ternario / umbral):

| Dimension clinica | Macro-F1 | Exactitud bruta | Exactitud Ultra | Umbral |
|---|---|---|---|---|
| Ansiedad, miedo y preocupacion | 0,7669 | 86,73 % | 86,83 % | 0,500 |
| Afecto negativo (ira/hostilidad) | 0,7268 | 84,46 % | 84,92 % | 0,425 |
| Afecto positivo | 0,6967 | 84,31 % | 84,82 % | 0,545 |
| Depresion, desesperanza y tristeza | 0,6990 | 83,71 % | 84,31 % | 0,560 |
| Autoestima | 0,7085 | 82,65 % | 84,21 % | 0,680 |
| Media del sistema | 0,7196 | 84,37 % | 85,02 % | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no son aplicables a un clasificador clínico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; un backbone `xlm-roberta-base` en FP16 requiere aproximadamente 0,6 GB, pero el ensemble de 5 folds y los adaptadores elevan el consumo (el repo de 5,7 GB sugiere varios GB en memoria si se cargan todos los folds).
- GPU recomendadas: no especificadas. Por tamaño del backbone, una GPU consumer (RTX 3060 12 GB, RTX 4090) sería suficiente para un fold en FP16; para el ensemble completo se recomienda al menos 16-24 GB.
- Cabe en GPU consumer: probablemente sí para un único fold; el ensemble completo requiere verificación empírica (no confirmado).
- Opciones de despliegue: el repositorio incluye `predictor.py` con la clase `MotivBotUltraPredictor`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no es un modelo generativo, por lo que estos motores no aplican directamente).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MotivBot v13 Ultra | No disponible (ensemble sobre ~278M) | No disponible (backbone 512) | Clasificacion clinica multi-tarea tr/fa | MIT | Hugging Face |
| `flightmaestro` (baseline citado) | No disponible | No disponible | Clasificacion binaria de salud mental | No disponible | No disponible |
| `xlm-roberta-base` (backbone) | ~278M | 512 tokens | Representacion multilingue general | MIT | Hugging Face |

No se dispone de información sobre otros clasificadores clínicos comparables en la documentación proporcionada; la comparativa se limita al baseline mencionado por el autor y al backbone subyacente.

## Limitaciones y advertencias

- Modelo de clasificación, no generativo: no puede mantener conversaciones ni generar texto; su uso se restringe a etiquetado.
- Dominio clínico sensible: las predicciones no constituyen diagnóstico médico y requieren supervisión profesional cualificada.
- Cobertura lingüística limitada a turco y persa; el rendimiento en otros idiomas no está validado.
- Riesgo de sesgo demográfico y cultural: el entrenamiento se basa en cohortes clínicas concretas cuya composición no se detalla.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos/negativos en la clasificación, con implicaciones éticas en contextos de triaje.
- Longitud de contexto limitada por el backbone (512 tokens), lo que puede truncar narrativas largas.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa independiente; los benchmarks son autoinformados por el autor.
- La licencia MIT permite uso comercial, pero la naturaleza clínica del modelo exige cumplimiento normativo (RGPD, regulación de dispositivos médicos) que la licencia no cubre.
- No se documentan formatos de pesos ni procesos de cuantización, lo que dificulta la reproducibilidad del despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/amirbhat/motivbot-multilingual-v13-final
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
