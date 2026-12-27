# mangaba-ai/Mangaba-Previsao

## Resumen

Mangaba-Previsao es un modelo de previsión de series temporales publicado por Mangaba AI sobre los pesos de amazon/chronos-bolt-small (Apache-2.0). El autor declara que los pesos se distribuyen sin modificación y que el valor añadido está en la evaluación sobre datos brasileños, concretamente la carga horaria de los cuatro subsistemas del Sistema Interligado Nacional (SIN) publicada por el ONS.

El modelo tiene 47.718.016 parámetros (unos 48 M), admite hasta 512 puntos de histórico como contexto de entrada y genera previsiones de hasta 64 pasos con cuantiles (10 % a 90 %). Su relevancia es práctica: ofrece una alternativa ligera y ejecutable en CPU a los métodos clásicos de repetición estacional para pronosticar demanda eléctrica, con un error medio (MAPE) del 2,33 % frente al 4,76 % de repetir la semana anterior en 1.460 previsiones de prueba.

La ficha se basa en los metadatos del Hub y en la model card. El repositorio ocupa 0,2 GB, está etiquetado en portugués (pt) y registra 77 descargas y 0 likes en la fecha de actualización (26 de diciembre de 2026).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; etiquetada como t5 y heredada de amazon/chronos-bolt-small (familia Chronos) |
| Parámetros totales | 47.718.016 (unos 47,7 M) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | Hasta 512 pasos de histórico de entrada (según el ejemplo de uso); horizonte nativo de hasta 64 pasos |
| Tipos de cuantización | No disponible (los pesos se publican en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Portugués (etiqueta pt); el modelo opera sobre valores numéricos, no sobre texto |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card indica que estos son los pesos de amazon/chronos-bolt-small (Apache-2.0) «sin alteración», evaluados por Mangaba AI en datos brasileños. Por tanto, no se documenta un proceso de ajuste propio ni datos de entrenamiento adicionales: el autor describe la publicación como una evaluación de la familia Chronos en el dominio de la energía brasileña. Los tags del Hub incluyen t5, time-series y forecasting, en línea con la arquitectura encoder-decoder de la familia Chronos-Bolt, pero no se ofrecen detalles de capas, atención ni datos de preentrenamiento.

Tampoco se indican detalles sobre número de tokens, composición del dataset, RLHF o DPO. La única información experimental es la evaluación descrita: previsión de las 24 horas siguientes de carga horaria de los cuatro subsistemas del SIN a partir de las tres semanas anteriores, con 1.460 previsiones (una por día de 2025 en cada subsistema) sobre datos abiertos del ONS.

## Capacidades

- Previsión de series temporales en cero disparos («sem treino»): recibe el histórico y devuelve la previsión sin ajuste adicional.
- Salida probabilística: genera cuantiles de 0,1 a 0,9 y una media mediante `predict_quantiles` de `chronos-forecasting`.
- Horizontes de hasta 64 pasos y ventanas de entrada de hasta 512 puntos.
- Ejecución en CPU: las 1.460 previsiones de la evaluación se completaron en 41 segundos en CPU.
- Previsión de carga eléctrica horaria por subsistema (Norte, Noreste, Sur, Sudeste/Centro-Oeste) en el dominio del SIN/ONS.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, audio, tool calling ni agentes; el pipeline es exclusivamente `time-series-forecasting`.

## Casos de uso

- Programación de despacho eléctrico: previsión horaria de la carga de cada subsistema del SIN a 24 horas para alimentar la planificación diaria de generación y reservas; el MAPE del 2,33 % es directamente utilizable como señal de entrada en ese bucle.
- Sustitución del método de repetición semanal en modelos de previsión: el autor compara frente a repetir la semana anterior (MAPE 4,76 % frente a 2,33 %), de modo que es un reemplazo inmediato en sistemas ya basados en persistencia estacional.
- Presupuestos de demanda por región: los errores por subsistema (Norte 1,75 %, Noreste 2,14 %, Sur 3,40 %, Sudeste/Centro-Oeste 2,03 %) permiten estimar la fiabilidad esperada en cada mercado regional.
- Integración en pipelines Python sin GPU: con `chronos-forecasting` y `BaseChronosPipeline.from_pretrained(..., device_map="cpu")`, se puede desplegar en entornos con recursos limitados y procesar series en lotes.
- Analítica de demanda para otras series horarias brasileñas: cualquier serie con histórico suficiente (hasta 512 puntos) puede pasar por el modelo en modo cero disparos, siempre que se acepte su naturaleza univariada.
- Cuantificación de incertidumbre en decisiones operativas: los cuantiles 10/50/90 permiten construir intervalos para escenarios optimista, central y pesimista en informes de previsión.
- Prototipado e investigación: el peso reducido (0,2 GB en safetensors) y la licencia Apache-2.0 facilitan la reproducción de la evaluación y la comparación con baselines en trabajos académicos o internos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, correspondientes a la previsión de las 24 horas siguientes de carga horaria de los cuatro subsistemas del SIN (1.460 previsiones, una por día de 2025 en cada subsistema, datos abiertos del ONS):

| Método | MAPE | MASE | Tiempo (CPU) |
|---|---|---|---|
| Repetir la semana anterior | 4,76 % | 1,118 | No disponible |
| Mangaba-Previsao | 2,33 % | 0,564 | 41 s para 1.460 previsiones |

Diferencia de −2,43 puntos porcentuales (intervalo de confianza del 95 %: −2,60 a −2,26). Desglose por subsistema del modelo: Norte 1,75 %, Noreste 2,14 %, Sur 3,40 %, Sudeste/Centro-Oeste 2,03 %.

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de texto; cualquier cifra de ese tipo sería no aplicable. No se dispone de comparación directa con otros modelos de previsión en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra explícita; con 47,7 M de parámetros en safetensors y carga en CPU (`device_map="cpu"`), la memoria necesaria es muy reducida. El repo completo ocupa 0,2 GB.
- GPU recomendadas: no se especifican; la evaluación se hizo en CPU, por lo que no se requiere GPU.
- Compatible con GPU de consumo: sí, por tamaño de pesos (no se documenta una configuración mínima concreta).
- Despliegue: mediante la librería `chronos-forecasting` (`pip install chronos-forecasting`) y `BaseChronosPipeline`, cargando el ID `mangaba-ai/Mangaba-Previsao`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 41 segundos en CPU para 1.460 previsiones de 24 pasos, lo que equivale a aproximadamente 35,6 previsiones por segundo en esa prueba; no se informa del hardware de CPU utilizado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Evaluación publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Previsao | 47,7 M | Entrada hasta 512 pasos; horizonte hasta 64 | MAPE 2,33 % en carga horaria ONS (1.460 previsiones) | Apache-2.0 | Hugging Face (mangaba-ai/Mangaba-Previsao) |
| amazon/chronos-bolt-small | 47,7 M (pesos de origen) | Igual que el modelo base (según el autor, pesos sin alteración) | No disponible en la información proporcionada | Apache-2.0 | Hugging Face |
| amazon/chronos-bolt-base y chronos-bolt-large (misma familia) | Mayores que small (cifras no disponibles en esta información) | No disponible | No disponible | Apache-2.0 | Hugging Face |

La comparativa directa de rendimiento entre alternativas no está disponible en la información proporcionada; el único punto de referencia publicado es el baseline de repetición semanal incluido en la model card.

## Limitaciones y advertencias

- Incertidumbre sobre la autoría técnica: el propio autor afirma que los pesos son los de amazon/chronos-bolt-small sin modificación. Se trata de una evaluación y redistribución, no de un modelo ajustado; la «propiedad intelectual» declarada por Mangaba AI sobre «el ajuste» no está respaldada por cambios verificables en los pesos según la model card.
- Solo usa el histórico de la propia serie: no incorpora feriados, temperatura ni eventos, que el autor señala como el punto más débil.
- Horizonte nativo máximo de 64 pasos; para previsiones más largas habrá que iterar y arrastrar error.
- Enfoque univariado: no se documenta capacidad de usar variables exógenas.
- Evaluación limitada al dominio ONS/SIN en 2025 y en portugués; no hay resultados publicados en otros dominios, países o frecuencias.
- Riesgo de alucinación numérica en el sentido de producción de patrones plausibles pero no observados en series con cambios de régimen no presentes en el histórico; no se documentan medidas de calibración más allá de los cuantiles.
- Licencia Apache-2.0 permisiva para uso comercial con atribución; conviene revisar los términos del modelo base amazon/chronos-bolt-small (también Apache-2.0) antes de redistribuir.
- Solo 77 descargas y 0 likes en el Hub; el modelo no ha sido validado de forma independiente y debe tratarse como experimental en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Previsao
- Modelo base amazon/chronos-bolt-small: https://huggingface.co/amazon/chronos-bolt-small
- Colección de modelos de tarea de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-de-tarefa-6b0c19c9f9d501e3a87187e4
- Todos los modelos de Mangaba AI: https://huggingface.co/mangaba-ai
- Sitio web Mangaba AI: https://www.mangaba.ia.br
- Artículo con el informe de la evaluación (carga de energía ONS): https://www.mangaba.ia.br/artigos/previsao-carga-energia-ons
- Librería de inferencia `chronos-forecasting` (pip): no se proporciona URL en la información disponible
