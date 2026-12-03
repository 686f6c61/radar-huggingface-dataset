# mangaba-ai/Mangaba-Previsao

## Resumen

Mangaba-Previsao es un modelo de previsión de series temporales publicado por Mangaba AI (Brasil) sobre la base de amazon/chronos-bolt-small. Con 47,7 millones de parámetros, la model card indica explícitamente que se distribuyen los pesos de Chronos-Bolt-small sin alteración, y que el trabajo del autor consiste en la evaluación sobre datos brasileños del Operador Nacional do Sistema Elétrico (ONS). Es, por tanto, un artefacto de referencia y validación más que un ajuste fino con pesos modificados.

El caso de uso documentado es la previsión de las próximas 24 horas de carga eléctrica horaria en los cuatro subsistemas del Sistema Interligado Nacional (SIN) brasileño, partiendo de las tres semanas previas de histórico. Sobre 1.460 previsiones (una por día de 2025 y por subsistema) reporta un MAPE medio del 2,33 % frente al 4,76 % de la línea base de repetir la semana anterior, con un MASE de 0,564 y 41 segundos de cómputo total en CPU.

Su relevancia es doble: por un lado ofrece una referencia reproducible de calidad para forecasting energético en portugués y con datos abiertos del ONS; por otro, sirve como ejemplo de empaquetado de un modelo fundacional de series temporales (Chronos) para un dominio concreto, con métricas de error y comparación estadística explícita. La licencia Apache-2.0 y la ejecución en CPU sin GPU lo hacen accesible para prototipado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 encoder-decoder (Chronos-Bolt), tokenización de series temporales |
| Parametros totales | 47.718.016 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 pasos de histórico de entrada; horizonte nativo de hasta 64 pasos |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; ejecutable en CPU) |
| Idiomas soportados | pt (portugués; el modelo opera sobre series numéricas, no texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de amazon/chronos-bolt-small, un transformer de tipo T5 encoder-decoder adaptado a series temporales: la serie se tokeniza en valores discretizados y el decoder genera directamente cuantiles de la distribución predictiva, lo que evita el muestreo autoregresivo de la primera generación de Chronos y reduce el coste de inferencia. La model card no aporta detalles adicionales sobre el preentrenamiento de la base (número de tokens, composición del corpus, uso de RLHF o DPO); esa información corresponde a la model card original de Amazon.

Según la model card, Mangaba AI no ha modificado los pesos: el repositorio contiene los pesos de Chronos-Bolt-small "sem alteração", evaluados sobre datos brasileños. No se documenta ningún proceso de ajuste fino, destilación ni calibración de cuantiles. La innovación declarada es metodológica: la evaluación sobre 1.460 previsiones con datos abiertos del ONS, con intervalo de confianza del 95 % para la diferencia de MAPE y desglose por subsistema.

## Capacidades

- Previsión de series temporales univariadas con salida de cuantiles (niveles del 10 % al 90 %) y media.
- Previsión zero-shot: no requiere entrenamiento ni ajuste sobre la serie objetivo.
- Horizonte nativo de hasta 64 pasos; en el caso documentado, 24 pasos horarios.
- Entrada de hasta 512 pasos de histórico (tres semanas de datos horarios en el ejemplo de la model card).
- Ejecución en CPU sin GPU, con 41 s para 1.460 previsiones en el benchmark del autor.
- Capacidad multilingüe: no aplica; el modelo consume valores numéricos, no texto.
- Tool calling, function calling, agentes y razonamiento multi-paso: no soportados (fuera del alcance de la arquitectura).
- Visión, audio y modo de razonamiento explícito: no disponibles.

## Casos de uso

- Previsión de carga eléctrica horaria en el SIN: el modelo recibe las tres semanas previas de carga por subsistema y devuelve 24 horas con cuantiles, lo que permite planificación de despacho con bandas de incertidumbre. Es el escenario validado en la model card, con MAPE del 2,33 %.
- Programación de generación y reservas: los cuantiles 10/50/90 alimentan decisiones de reserva operativa; el percentil 90 sirve como escenario conservador de demanda punta.
- Detección de anomalías en consumo: comparar la previsión con la carga observada y marcar desviaciones fuera de la banda del 10-90 % como eventos atípicos.
- Previsión de demanda en distribuidoras regionales: reentrenar o reutilizar el modelo sobre series de concesionarias con el mismo pipeline de Chronos, dado el bajo coste de inferencia en CPU.
- Prototipado rápido de forecasting energético: al ejecutarse en CPU y pesar 0,2 GB, permite desplegar un servicio de previsión en un contenedor ligero sin GPU.
- Benchmark interno de modelos de series temporales: sirve como referencia reproducible (MAPE 2,33 %, MASE 0,564) frente a líneas base naive y a otros modelos fundacionales en datos del ONS.
- Integración en cuadros de mando de operación: actualización diaria de previsiones a 24 h por subsistema con latencia de milisegundos por serie.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre carga horaria de los cuatro subsistemas del SIN (1.460 previsiones, una por día de 2025 y por subsistema, datos abiertos del ONS):

| Modelo | MAPE medio | MASE | Tiempo (1.460 previsiones, CPU) |
|---|---|---|---|
| Repetir la semana anterior (naive) | 4,76 % | 1,118 | — |
| Mangaba-Previsao | 2,33 % | 0,564 | 41 s |

Diferencia de MAPE: −2,43 puntos (IC 95 %: −2,60 a −2,26). Desglose por subsistema: Norte 1,75 %, Nordeste 2,14 %, Sudeste/Centro-Oeste 2,03 %, Sul 3,40 %.

No se han publicado en la información disponible resultados de benchmarks estándar de series temporales (ETTh, M4, GIFT-Eval) ni comparaciones con otros modelos fundacionales.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; con 47,7 M de parámetros en fp32 el modelo ocupa aproximadamente 190 MB de pesos, ejecutable íntegramente en CPU.
- GPU recomendadas: no necesarias; cualquier GPU con suficiente memoria (incluso integradas) puede ejecutarlo, pero el caso documentado es CPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; el límite práctico es la RAM del sistema (unos pocos cientos de MB).
- Opciones de despliegue: librería chronos-forecasting (`pip install chronos-forecasting`) con `BaseChronosPipeline.from_pretrained(..., device_map="cpu")`; integrable en servicios Python/FastAPI o batch.
- Latencia y throughput: 41 s para 1.460 previsiones de 24 pasos en CPU según el autor, es decir, del orden de decenas de milisegundos por serie.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Previsao | 47,7 M | 512 pasos de entrada / 64 de salida | Chronos-Bolt sin modificar, evaluado en ONS | Apache-2.0 | Hugging Face |
| amazon/chronos-bolt-small | 47,7 M | 512 / 64 | Modelo base fundacional de series temporales | Apache-2.0 | Hugging Face |
| Línea base naive (semana anterior) | 0 | 24 pasos | Repetición estacional | no aplica | referencia del propio informe |

No se dispone en la información proporcionada de comparaciones con otros modelos fundacionales de forecasting (TimesFM, Moirai, Lag-Llama), por lo que no se incluyen cifras de esos sistemas.

## Limitaciones y advertencias

- Los pesos son idénticos a amazon/chronos-bolt-small: el valor añadido es la evaluación, no un ajuste específico para el dominio energético brasileño.
- Solo utiliza el histórico de la propia serie: no incorpora feriados, temperatura ni eventos externos, que el autor señala como el punto más débil.
- Horizonte nativo limitado a 64 pasos; previsiones más largas requieren estrategias de recursión o ventanas deslizantes no documentadas.
- Evaluación restringida a un único dominio (carga eléctrica del SIN) y a un único año (2025); la generalización a otras series o regiones no está validada.
- Riesgo de degradación ante cambios estructurales de la serie (crisis, cambios regulatorios, eventos extremos) no representados en el histórico.
- Sesgos conocidos del modelo base no documentados en esta model card; conviene consultar la de Amazon.
- Licencia Apache-2.0 permite uso comercial, pero la model card reserva la titularidad del "ajuste, pesos resultantes y card" a Mangaba AI, con una situación societaria en constitución (titularidad registrada a nombre de Dheiver Santos); conviene aclarar la cadena de titularidad antes de un uso comercial.
- Solo 42 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Previsao
- Modelo base: https://huggingface.co/amazon/chronos-bolt-small
- Informe del autor: https://www.mangaba.ia.br/artigos/previsao-carga-energia-ons
- Sitio de Mangaba AI: https://mangaba.ia.br
- Librería chronos-forecasting: https://github.com/amazon-science/chronos-forecasting
