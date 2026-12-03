# areevai/tranche-terms-0.15b

## Resumen

Tranche-Terms-0.15B es un modelo encoder especializado en la predicción de términos de préstamos de crédito privado (private credit). Lo desarrolla areevai y se basa en ModernBERT, con 149 millones de parámetros y preentrenamiento de dominio sobre el modelo modernbert-base-bdc-pretrained. Su tarea no es generar texto, sino estimar tres magnitudes concretas de una nueva operación: el diferencial (spread) sobre el tipo de referencia, el plazo hasta vencimiento y la probabilidad de que el préstamo incluya interés pagadero en especie (PIK). Cada magnitud se devuelve como una distribución cuantílica (10%, 50% y 90%), lo que permite cuantificar la incertidumbre de la predicción.

El modelo se ha ajustado sobre LenderBench, un conjunto de datos derivado de los informes de las business development companies (BDC) estadounidenses, que cubren una parte del mercado de crédito privado. La relevancia actual reside en que ofrece una alternativa compacta y desplegable en local frente a soluciones basadas en modelos de lenguaje de gran tamaño: con solo 150 millones de parámetros y licencia Apache 2.0, puede ejecutarse en infraestructura modesta y producir estimaciones calibradas de términos de préstamo a partir de metadatos de la operación.

Es importante señalar que, según la propia model card, este checkpoint no es el modelo más preciso del artículo: un modelo de gradient boosting (Tranche-Terms-GBM), publicado solo como código, obtiene mejores resultados de spread. Tranche-Terms-0.15B se posiciona como una alternativa de pesos abiertos, rápida y de bajo coste, razonablemente competitiva con modelos zero-shot de gran tamaño, pero con limitaciones claras en la predicción de PIK y en la cobertura de sus intervalos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT) con cabeza de decisión |
| Parametros totales | 149.014.272 (0.15B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, head.safetensors) |

## Arquitectura y entrenamiento

El modelo combina un encoder ModernBERT de 150 millones de parámetros, preentrenado en el dominio de BDC (modernbert-base-bdc-pretrained), con una cabeza de decisión separada que produce siete salidas: tres cuantiles de spread (10%, 50%, 90%), tres cuantiles de plazo hasta vencimiento y un logit de probabilidad de PIK. La cabeza se distribuye en un fichero aparte (head.safetensors) y la configuración de escalado de objetivos e inputs se guarda en tranche_config.json. La entrada combina metadatos estructurados de la operación (prestatario, prestamista, seniority, tipo de facilidad, trimestre, industria, tipo de referencia, principal y nivel de mercado del trimestre anterior) con la codificación textual correspondiente.

El ajuste se realiza sobre LenderBench, un dataset construido a partir de informes de BDC. El entrenamiento cubre datos hasta finales de 2024, la validación usa 2025 y el test se compone de préstamos reportados por primera vez en 2026 (2.237 préstamos con spread). El modelo predice el diferencial respecto al nivel de mercado del trimestre anterior, por lo que market_spread_prev es un input crítico. No se menciona en la información disponible el uso de RLHF o DPO; se trata de un ajuste supervisado sobre objetivos cuantílicos (pinball loss).

## Capacidades

- Predicción del spread sobre el tipo de referencia como rango cuantílico (10%, 50%, 90%) en puntos básicos.
- Predicción del plazo hasta vencimiento como rango cuantílico en años.
- Estimación de la probabilidad de interés PIK mediante un logit.
- Codificación de metadatos estructurados de operaciones de crédito privado: seniority, tipo de facilidad, trimestre, industria, tipo de referencia y principal.
- Extracción de representaciones (feature-extraction) reutilizables para tareas financieras relacionadas.
- Compatible con Text Embeddings Inference y endpoints de Hugging Face.
- No soporta tool calling, agentes, visión, audio ni generación de texto libre: es un modelo de extracción y predicción estructurada.

## Casos de uso

- Valoración preliminar de operaciones en originación: un equipo de crédito privado puede introducir los metadatos de una operación candidata y obtener un rango de spread y plazo esperado, útil como referencia antes de la negociación.
- Análisis de cartera y benchmarking: comparar los términos reales de préstamos existentes con la predicción del modelo para detectar desviaciones respecto al mercado del trimestre.
- Modelización de riesgo y escenarios: usar los cuantiles de spread y plazo como entradas en modelos de pérdida esperada o de sensibilidad a tipos de interés.
- Investigación académica sobre crédito privado: reproducir y extender los resultados de LenderBench con pesos abiertos y licencia permisiva.
- Filtrado y priorización de oportunidades: dado el bajo coste computacional, procesar lotes grandes de operaciones y ordenarlas por atractivo relativo del spread estimado.
- Prototipado rápido en entornos con recursos limitados: desplegar el modelo en una CPU o GPU consumer para validar una idea de producto sin depender de APIs de modelos grandes.
- Enriquecimiento de bases de datos de préstamos: completar campos faltantes de spread o plazo con estimaciones cuantificadas y su incertidumbre.

## Benchmarks y rendimiento

Test sobre préstamos reportados por primera vez en 2026. Pinball loss en puntos básicos (menor es mejor); muestra de 1.000 préstamos (945 con spread) para las comparaciones con Claude.

| Modelo | Error de spread (pb) | Pinball loss de spread | AUROC PIK |
|---|---|---|---|
| Este checkpoint (seed 0), test completo, 2.237 préstamos | No disponible | 32,28 | No disponible |
| Tranche-Terms-0.15B (media de 3 seeds, muestra) | 96,7 | 31,68 ± 0,54 | 0,68 |
| LightGBM (mismas filas) | 86,9 | 30,76 | 0,60 |
| Claude Opus 5.5 zero-shot | 90,2 | 33,16 | 0,73 |
| Claude Opus 5.5 con 8 ejemplos recuperados | 82,9 | 29,75 | 0,79 |
| Claude Opus 5.5 con ejemplos rodantes y préstamos existentes | 67,4 | 23,42 | 0,83 |
| Tranche-Terms-GBM (solo código, reajuste trimestral) | 62,9 | 21,07 | 0,86 |
| Nivel de mercado del trimestre anterior | 102,2 | 34,90 | 0,55 |

Lectura de los resultados: el modelo es 1,49 pb mejor que Claude Opus zero-shot (intervalo −4,15 a 1,19) y 1,93 pb peor que Claude Opus con ejemplos (intervalo −0,50 a 4,28); ninguna diferencia es significativa. En el test completo queda 1,05 pb por detrás de LightGBM (p ajustada = 0,34, no significativa). La cobertura del rango del 80% es del 75%, por lo que los intervalos son demasiado estrechos; ampliarlos con una constante ajustada en validación lleva la cobertura al 80%. El error de plazo es de aproximadamente 1,2 a 1,3 años para los métodos limitados a datos de 2024 (1,0 para Tranche-Terms-GBM), y el plazo solo está registrado en el 39% de las posiciones. La predicción de PIK no es fiable en ningún método.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,6 GB en fp16 y 1,2 GB en fp32 para los pesos del encoder; la cabeza añade unos pocos megabytes.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes.
- GPU recomendadas para producción: T4, L4, A10G o A100 para alto throughput; no requiere H100.
- Despliegue: transformers con AutoModel y el cargador tranche.py; Text Embeddings Inference (TEI) para servir el encoder; endpoints de Hugging Face compatibles.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (150M) se espera latencia de milisegundos por operación en GPU moderna, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pinball loss spread (pb) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tranche-Terms-0.15B | 149M | No disponible | 31,68 (media 3 seeds) | Apache 2.0 | Pesos abiertos |
| Tranche-Terms-GBM | No aplica (GBM) | No aplica | 21,07 | Código en repositorio | Solo código, sin pesos |
| Claude Opus 5.5 con ejemplos | No disponible | No disponible | 29,75 | Propietaria | API |
| LightGBM | No aplica | No aplica | 30,76 | No disponible | Código en repositorio |

Frente a Tranche-Terms-GBM, el modelo de pesos abiertos es menos preciso pero desplegable sin reajuste ni ingeniería de features. Frente a Claude Opus con ejemplos, queda ligeramente por detrás en pinball loss pero sin diferencia significativa, con la ventaja de ser local, barato y determinista.

## Limitaciones y advertencias

- Entrenado solo con informes de BDC, que cubren una parte del crédito privado; no observa a los prestamistas que rechazaron o perdieron una operación.
- La predicción de PIK no es fiable: los préstamos PIK son aproximadamente el 3% de las nuevas operaciones y la muestra de test contiene solo 36, por lo que los AUROC son demasiado inciertos para ordenar métodos.
- Los intervalos de spread son demasiado estrechos: el rango del 80% cubre solo el 75% de los préstamos de test; requiere recalibración con una constante ajustada en validación.
- El plazo solo está registrado en el 39% de las posiciones y el error es de 1,2 a 1,3 años.
- Aproximadamente el 10% de los nombres de prestatario están truncados por el parser de los informes.
- El comportamiento de los prestamistas cambia con el tiempo; debe reajustarse con informes recientes antes de confiar en él en producción.
- Solo inglés; no soporta otros idiomas ni generación de texto.
- La licencia Apache 2.0 permite uso comercial, pero la precisión limitada y la falta de calibración exigen supervisión humana en decisiones de crédito.
- Este checkpoint no es el modelo de matching de prestamistas (Tranche-GBM) ni Tranche-0.15B/Tranche-2B de matching; cubre únicamente términos de préstamo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/areevai/tranche-terms-0.15b
- Modelo base: https://huggingface.co/areevai/modernbert-base-bdc-pretrained
- Dataset LenderBench: https://huggingface.co/datasets/areevai/lenderbench
- Repositorio de código: https://github.com/AreevAI/lenderbench
- Paper: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
