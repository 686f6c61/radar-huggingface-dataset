# husnainbinmunawar/temporalfm-cross-series-margin-policy-experimental

## Resumen

TemporalFM cross-series margin policy es un modelo experimental de previsión de series temporales publicado por el usuario husnainbinmunawar. Se trata de una GRU compartida (series-conditioned GRU) entrenada sobre la serie cronológica real ETTh1 y combinada con una política de calibración que aplica un margen relativo de MAE del 10 %: el modelo solo se usa cuando la evidencia de calibración supera a la persistencia por ese margen; en caso contrario, se recurre al pronóstico por persistencia (repetir el último valor observado). El repositorio es de carácter investigador y muy reducido: 4.545 parámetros totales y un tamaño de repo de 0,0 GB.

El modelo no es un transformer de propósito general ni un modelo de lenguaje: es un artefacto de previsión univariante/multivariante ligero, empaquetado en PyTorch y safetensors, con pipeline `time-series-forecasting`. Su relevancia es metodológica más que de escala: demuestra un patrón de despliegue conservador en el que un modelo neuronal se activa solo si mejora a un baseline trivial (persistencia) con un margen explícito, lo que reduce el riesgo de regresión en producción.

La licencia es CC-BY-4.0 y el modelo está pensado como evidencia acotada de investigación, no como garantía universal de pronóstico, tal y como advierte el propio autor en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU compartida condicionada por serie (series-conditioned GRU) con política de calibración de margen |
| Parametros totales | 4.545 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de series temporales) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es una GRU compartida entre series, condicionada por la identidad de la serie, entrenada sobre la serie cronológica real ETTh1. El nombre técnico registrado en los tags es `temporalfm_series_conditioned_gru_with_calibration_margin_policy`, lo que indica que el artefacto incluye tanto los pesos de la red como la lógica de política de decisión. El modelo aprende pesos compartidos entre distintas series, de modo que la representación se reutiliza en lugar de entrenar un modelo independiente por serie.

El componente diferencial no es la red sino la política de margen: se fija un margen relativo de MAE del 10 % calculado exclusivamente sobre el conjunto de calibración. En inferencia, la política compara la evidencia de calibración del modelo con el baseline de persistencia; solo si el modelo supera a persistencia por ese margen de 10 % se usa la predicción neuronal, y en caso contrario se emite el pronóstico por persistencia. El autor reporta un MAE macro de política de 1,087303 frente a 1,635446 de persistencia sobre el test congelado y sin tocar, con resultado PASS en no regresión para todas las series y horizontes. No se dispone de información sobre volumen de tokens, composición del dataset ni uso de RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Previsión de series temporales sobre la serie ETTh1 y series compatibles con el esquema de condicionamiento.
- Selección automática entre predicción neuronal y persistencia mediante política de margen calibrada.
- Control de no regresión: la política evita usar el modelo cuando no supera a persistencia por el margen fijado.
- Pesos compartidos entre series (cross-series), lo que permite reutilizar la GRU con condicionamiento por serie.
- Calibración explícita y auditable del umbral de decisión.
- No soporta tool calling, function calling, agentes, visión, audio ni generación de texto.
- Capacidades multilingües: no aplica.

## Casos de uso

- Pronóstico de demanda con salvaguarda: desplegar la GRU condicionada por serie y dejar que la política de margen decida cuándo confiar en el modelo y cuándo caer a persistencia, evitando picos de error en series con baja señal.
- Monitorización de métricas operativas: usar el modelo para prever la evolución de KPIs (carga, latencia, consumo) y activar alertas solo cuando la predicción supera el baseline por el margen calibrado.
- Baseline de referencia en investigación: emplear el artefacto como suelo metodológico contra el que comparar modelos de forecasting mayores, dado su MAE macro reportado de 1,087303.
- Prototipado rápido en entornos con recursos mínimos: con 4.545 parámetros y formato safetensors, cabe en cualquier CPU y no requiere GPU.
- Evaluación de políticas de despliegue conservadoras: estudiar el patrón "modelo o persistencia con margen" como plantilla para producción en dominios donde un falso positivo es costoso.
- Docencia y experimentación reproducible: el repositorio es pequeño y la política es explícita, lo que facilita reproducir el experimento sobre ETTh1 y variantes.

## Benchmarks y rendimiento

Datos reportados por el autor sobre el test congelado y sin tocar:

| Metrica | Valor |
|---|---|
| MAE macro de la politica (modelo + persistencia) | 1,087303 |
| MAE macro de persistencia | 1,635446 |
| No regresion en todas las series y horizontes | PASS |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (4.545 parámetros en safetensors); ejecutable en CPU sin GPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU de consumo, incluida una RTX 4090, y también en entornos sin GPU.
- Opciones de despliegue: PyTorch nativo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponibles; por el tamaño del modelo se espera latencia despreciable, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TemporalFM cross-series margin policy | 4.545 | no disponible | GRU condicionada + política de margen | CC-BY-4.0 | Hugging Face |
| Persistencia (baseline) | 0 | no aplica | Repetir último valor | no aplica | Implementación trivial |
| Modelos de forecasting de mayor escala (p. ej. familias Transformer para series) | no disponible | no disponible | Transformer para series temporales | variable | Hugging Face / papers |

No se dispone de datos comparativos de rendimiento frente a alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Evidencia acotada de investigación: el propio autor advierte que no es una garantía universal de pronóstico.
- Entrenado sobre ETTh1; la generalización a otras series o dominios no está demostrada.
- La política de margen del 10 % está calibrada sobre un conjunto concreto; un cambio de distribución puede invalidar el umbral.
- Riesgo de que la política caiga sistemáticamente a persistencia si el modelo no supera el margen, lo que limita el valor añadido en series difíciles.
- Sin información sobre sesgos, contexto máximo ni composición del dataset de entrenamiento.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar los términos completos antes de producción.
- No apto para tareas de lenguaje, visión, agentes ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/husnainbinmunawar/temporalfm-cross-series-margin-policy-experimental
- Demo en Spaces: https://huggingface.co/spaces/husnainbinmunawar/temporalfm-cross-series-margin-policy-demo
- Research & Experimentation Lab: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab
