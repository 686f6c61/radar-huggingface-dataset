# CC0527/DRIFT-TSLM

## Resumen

DRIFT-TSLM v2.1 (MarketFlow) es un adaptador LoRA y un conjunto de proyectores de modalidad entrenados sobre el modelo base Qwen/Qwen3.5-4B para tareas de series temporales financieras. Lo publica el usuario CC0527 en Hugging Face con licencia MIT y un tamaño de repositorio de 0,1 GB, lo que refleja que solo se distribuyen los pesos entrenables (36,2 millones de parámetros en float32), no el modelo base completo.

El sistema combina un backbone congelado de flujo dirigido transversal (DRIFT, semilla 0, sobre datos `alpha158us_sp500_pit`) con Qwen3.5-4B mediante 6 proyectores de modalidad y LoRA de rango 16 en 32 capas. El checkpoint `best_valid.pt` (138,27 MB) se seleccionó sobre validación de 2023 en el paso 5000 de la etapa 2, y se evalúa en tareas de atribución, contrafactuales de aristas enmascaradas, rol y régimen, y pronóstico por pares.

Es relevante porque muestra un patrón de adaptación multimodal para finanzas: tokens observados generados por un backbone especializado que se inyectan en un LLM congelado mediante proyectores y LoRA, sin reentrenar el modelo base. La model card no documenta la arquitectura interna del backbone DRIFT ni los detalles de entrenamiento más allá de la receta `v2.1-weighted-answer`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, 32 capas) + 6 proyectores de modalidad sobre Qwen/Qwen3.5-4B congelado, acoplado a backbone DRIFT congelado |
| Parametros totales | 36.222.958 parámetros entrenables (float32) en 298 tensores; el modelo base Qwen3.5-4B no se incluye |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best_valid.pt`, `drift_backbone/seed-0.pt`) |

## Arquitectura y entrenamiento

El modelo empareja un backbone DRIFT congelado de flujo dirigido transversal (semilla 0, dataset `alpha158us_sp500_pit`) con Qwen/Qwen3.5-4B congelado (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`). La conexión entre ambos se realiza mediante 6 proyectores de modalidad y LoRA de rango 16 aplicado en 32 capas. El backbone DRIFT produce los tokens observados que se inyectan en el LLM.

El checkpoint `best_valid.pt` contiene 298 tensores con 36,2 millones de parámetros en float32 y metadatos de la ejecución; se seleccionó sobre validación de 2023 en la etapa 2, paso 5000, bajo la receta `v2.1-weighted-answer` y la variante `drift`. El backbone congelado se distribuye aparte en `drift_backbone/seed-0.0.pt` (476 KB). No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Razonamiento sobre series temporales financieras mediante cadenas de pensamiento (tareas `*_COT`).
- Atribución (`ATTRIBUTION_COT`): identificar la causa o fuente de un movimiento observado.
- Contrafactuales de aristas enmascaradas (`COUNTERFACTUAL_COT`): evaluar el efecto de eliminar o enmascarar una relación dirigida.
- Clasificación de rol y régimen (`REGIME_ROLE_COT`): determinar el papel de un nodo y el régimen de mercado.
- Pronóstico por pares (`PAIRWISE_FORECAST_COT`): comparar la evolución esperada entre dos activos.
- Integración con un LLM generalista (Qwen3.5-4B) que aporta generación de texto y razonamiento en lenguaje natural sobre los tokens financieros.
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Análisis de atribución de movimientos de mercado: el modelo puede recibir los tokens DRIFT de un periodo y generar una explicación en lenguaje natural de qué activos o relaciones dirigidas explican el movimiento observado, usando la tarea `ATTRIBUTION_COT`.
- Simulación de contrafactuales de red: para evaluar el impacto de eliminar una relación entre dos activos, se enmascara la arista y se consulta el modelo con la tarea `COUNTERFACTUAL_COT`, que alcanza un 84,5 % de exactitud en la evaluación retenida.
- Clasificación de régimen de mercado y rol de activos: útil en pipelines de asignación de cartera para etiquetar el régimen vigente y el papel de cada activo antes de aplicar reglas de exposición.
- Comparación de pronósticos por pares: en un motor de selección de activos, el modelo puede ordenar pares según su previsión relativa, aunque con la precisión limitada del 45,5 % en `PAIRWISE_FORECAST_COT`.
- Investigación académica sobre adaptación de LLM a series temporales: el repositorio sirve como referencia reproducible de un patrón LoRA + proyectores sobre un backbone financiero congelado.
- Prototipado de asistentes financieros especializados: al apoyarse en Qwen3.5-4B, el sistema puede generar respuestas en lenguaje natural sobre los tokens DRIFT, siempre que se añada el modelo base por separado.

## Benchmarks y rendimiento

Evaluación retenida 2024-2025, 1.000 preguntas por tarea:

| Tarea | Exact accuracy |
|---|---:|
| Attribution (`ATTRIBUTION_COT`) | 45,9 % |
| Masked Edge Counterfactual (`COUNTERFACTUAL_COT`) | 84,5 % |
| Role & Regime (`REGIME_ROLE_COT`) | 85,1 % |
| Pairwise Forecast (`PAIRWISE_FORECAST_COT`) | 45,5 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen3.5-4B (no incluido) más los 36,2 millones de parámetros del adaptador y proyectores.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el adaptador es pequeño, pero el requisito real lo marca Qwen3.5-4B.
- Opciones de despliegue: carga manual con PyTorch (`torch.load` de `best_valid.pt` y la clase `DriftTSLM` de `code/TSLM_training/v2_drift_tslm.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el adaptador se apoya en Qwen/Qwen3.5-4B, pero no se aportan datos de parámetros, contexto, rendimiento ni licencia de ese modelo base en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DRIFT-TSLM v2.1 | 36,2 M entrenables + base Qwen3.5-4B | no disponible | Ver tabla de benchmarks | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no incluye los pesos de Qwen/Qwen3.5-4B; es imprescindible descargar el modelo base por separado con la revisión indicada.
- El backbone DRIFT congelado (`drift_backbone/seed-0.pt`) es necesario para generar los tokens observados; sin él el adaptador no es utilizable.
- Las tareas de atribución y pronóstico por pares tienen exactitud cercana al 45 %, lo que limita su uso en producción sin validación adicional.
- La evaluación se realiza sobre datos financieros de 2024-2025; el rendimiento fuera de ese periodo o en otros mercados no está documentado.
- No se documentan sesgos conocidos, riesgo de alucinación, idiomas soportados ni restricciones de uso comercial más allá de la licencia MIT.
- El modelo está orientado a investigación en series temporales financieras; no debe interpretarse como asesoramiento financiero.
- No se documentan detalles de entrenamiento (tokens, composición del dataset, RLHF/DPO), lo que dificulta evaluar su reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/CC0527/DRIFT-TSLM
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
