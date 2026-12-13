# aaronfeller/StabilityArc

## Resumen

StabilityArc es un decodificador de efectos de mutación sobre proteínas desarrollado por Aaron L. Feller (con Andrew D. Ellington y Claus O. Wilke como coautores) que predice el efecto de sustituciones de un solo aminoácido sobre la estabilidad de una proteína. El modelo no es un transformer entrenado desde cero: congela el codificador de proteínas ESMC-600M de Biohub y entrena un decodificador ligero sobre sus embeddings de secuencia, de modo que el repositorio solo distribuye el checkpoint del decodificador (`checkpoints/stabilityarc.pt`), no los pesos del codificador.

La relevancia práctica es que ofrece una vía de inferencia reproducible para priorizar mutaciones en ingeniería de proteínas (por ejemplo, cribado de variantes de estabilidad) sin necesidad de reentrenar un modelo de lenguaje de proteínas. El checkpoint publicado se ha entrenado con ensayos de estabilidad de 66 proteínas de ProteinGym y está pensado para inferencia sobre proteínas externas.

El modelo tiene un alcance limitado y bien definido: predice únicamente sustituciones puntuales (19 sustituciones no nativas por posición) y devuelve una puntuación de estabilidad y un ddG derivado que el autor advierte explícitamente que no es una medida experimental calibrada en kcal/mol. No es un modelo de generación de texto ni un modelo conversacional; su uso es como componente bioinformático dentro de pipelines de diseño de proteínas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador sobre embeddings congelados de ESMC-600M (codificador de proteínas) |
| Parametros totales | no disponible (el decodificador es un componente ligero; ESMC-600M se descarga aparte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la longitud de secuencia admitida por ESMC-600M) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de proteínas; no procesa lenguaje natural) |
| Licencia | MIT (ESMC-600M tiene términos upstream separados) |
| Formato de pesos | PyTorch (`.pt`) para el decodificador; ESMC-600M en su formato upstream |
| Modelo base | biohub/ESMC-600M |
| Dataset de entrenamiento | OATML-Markslab/ProteinGym_v1 (ensayos de estabilidad de 66 proteínas) |
| Tamaño del repositorio | 0.0 GB (solo código y checkpoint del decodificador) |
| Librería | pytorch |

## Arquitectura y entrenamiento

StabilityArc sigue un esquema de dos etapas. Primero, un codificador de proteínas preentrenado, ESMC-600M de Biohub, procesa la secuencia y produce embeddings por posición; estos pesos permanecen congelados y no se incluyen en el repositorio. Segundo, un decodificador entrenado específicamente para la tarea toma esos embeddings y genera, para cada posición de la secuencia, predicciones de las 19 sustituciones no nativas posibles. El checkpoint distribuido contiene el decodificador entrenado junto con los identificadores de las 66 proteínas de entrenamiento.

El entrenamiento se realizó sobre ensayos de estabilidad de ProteinGym (versión v1), un benchmark estándar de efectos de mutación. La model card no detalla el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO (no aplicables en este dominio). Una advertencia metodológica importante: los resultados de ProteinGym con proteínas retenidas que aparecen en el manuscrito se obtuvieron con checkpoints separados y no pueden reproducirse con este checkpoint entrenado con las 66 proteínas, que está pensado para inferencia sobre proteínas externas.

## Capacidades

- Predicción de efectos de sustitución de un solo aminoácido sobre la estabilidad de proteínas.
- Generación de las 19 sustituciones no nativas para cada posición 1-based de una secuencia de entrada.
- Salida de dos valores por mutación: `stabilityarc_stability_score` (mayor valor indica mayor estabilidad predicha) y `stabilityarc_predicted_ddG` (negativo de la puntuación anterior).
- Interfaz de inferencia en Python (`StabilityArcPredictor`) con selección automática de dispositivo CUDA o CPU.
- Descarga automática de los pesos de ESMC-600M en la primera predicción (requiere acceso a red).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo especializado en proteínas, no un LLM.
- No incluye visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Cribado de variantes en ingeniería de proteínas: dada la secuencia de una enzima o proteína terapéutica, generar las 19 sustituciones por posición y ordenarlas por `stabilityarc_stability_score` para priorizar candidatos estables antes de ensayos experimentales.
- Priorización de mutaciones en proyectos de estabilidad térmica: usar el ranking de ddG predicho para seleccionar un subconjunto reducido de variantes que validar mediante ensayos de desnaturalización, reduciendo coste experimental.
- Análisis de variantes de proteínas externas al conjunto de entrenamiento: el checkpoint all-66 está diseñado explícitamente para inferencia sobre proteínas no vistas, lo que lo hace adecuado como filtro inicial en pipelines de descubrimiento.
- Enriquecimiento de bases de datos de variantes: procesar secuencias de forma masiva con la API de inferencia para anotar variantes con puntuaciones de estabilidad y alimentar bases de datos internas o visualizaciones.
- Comparación con predictores de efectos de mutación: usar las puntuaciones como señal adicional frente a otros métodos (por ejemplo, predictores basados en estructura o en modelos de lenguaje de proteínas) en estudios de consenso.
- Docencia e investigación metodológica: al ser un decodificador ligero sobre embeddings congelados, sirve como ejemplo reproducible de cómo adaptar ESMC-600M a una tarea downstream sin reentrenar el codificador.
- Integración en pipelines bioinformáticos: la instalación vía `pyproject.toml` y la API en Python permiten encapsular la predicción como paso de un flujo de trabajo (Snakemake, Nextflow) con salida tabular por mutación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados de ProteinGym con proteínas retenidas del manuscrito se obtuvieron con checkpoints separados y no son reproducibles con este checkpoint all-66, por lo que no se presentan cifras comparativas.

## Requisitos de hardware

- El decodificador es un componente ligero; el coste computacional dominante es la inferencia del codificador ESMC-600M (600M parámetros).
- VRAM estimada: no disponible de forma oficial; para un modelo de 600M en precisión completa se requiere en torno a unos pocos GB de VRAM, y la model card recomienda CUDA para ESMC-600M.
- GPU recomendadas: no especificadas por el autor; por tamaño del codificador, GPU de consumo con suficiente VRAM (por ejemplo, RTX 3090/4090) o GPU de datacenter (A100, H100) son opciones razonables, aunque no hay cifras oficiales.
- Funciona en CPU (el código selecciona `cpu` si no hay CUDA), con latencia mayor no cuantificada.
- Opciones de despliegue: la API propia `StabilityArcPredictor` del repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StabilityArc | Decodificador sobre ESMC-600M congelado | Decodificador ligero + ESMC-600M (600M) | no disponible | MIT (ESMC-600M con términos aparte) | Hugging Face |
| ESMC-600M (base) | Codificador de proteínas | 600M | no disponible | términos upstream propios | Hugging Face (biohub) |
| Otros predictores de efectos de mutación | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- `stabilityarc_predicted_ddG` es el negativo de la puntuación de estabilidad y no una medida experimental calibrada en kcal/mol; no debe interpretarse como un valor termodinámico absoluto.
- Solo modela sustituciones de un solo aminoácido; no cubre inserciones, deleciones, mutaciones múltiples ni cambios estructurales.
- La entrada debe contener únicamente los 20 aminoácidos estándar; secuencias con caracteres no estándar no son válidas.
- El checkpoint all-66 se entrenó con las 66 proteínas de estabilidad de ProteinGym, por lo que no reproduce los resultados de proteínas retenidas del manuscrito.
- No se documentan sesgos específicos, pero al entrenarse solo con ensayos de estabilidad de ProteinGym, su generalización a familias de proteínas poco representadas o a condiciones experimentales distintas es incierta.
- Riesgo de alucinación en el sentido de predicciones confiadas pero incorrectas fuera de la distribución de entrenamiento; se recomienda validación experimental.
- Licencia MIT para el decodificador, pero ESMC-600M tiene términos upstream separados que deben revisarse para uso comercial.
- El repositorio no incluye datos de benchmark, checkpoints por fold, el manuscrito ni un Space alojado, lo que limita la reproducibilidad directa.
- La primera predicción requiere acceso a red para descargar ESMC-600M.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aaronfeller/StabilityArc
- Modelo base ESMC-600M: https://huggingface.co/biohub/esmc-600m-2024-12
- Manuscrito en arXiv: https://arxiv.org/abs/2610.00742
- Dataset ProteinGym v1: https://huggingface.co/datasets/OATML-Markslab/ProteinGym_v1
