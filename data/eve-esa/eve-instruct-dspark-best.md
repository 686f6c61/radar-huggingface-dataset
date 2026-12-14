# eve-esa/EVE-Instruct-Dspark-best

## Resumen

EVE-Instruct-Dspark-best es un modelo borrador (*drafter*) para decodificación especulativa, no un modelo de lenguaje autónomo. Lo publica el usuario eve-esa como complemento de su modelo principal EVE-Instruct, y su función es acelerar la inferencia de este último prediciendo varios tokens por paso que luego el modelo objetivo valida. El checkpoint se seleccionó tras 10 épocas de entrenamiento por pérdida de validación, con un tamaño de bloque especulativo de 8 tokens.

Técnicamente se apoya en la librería `speculators` y en la técnica D-Spark, con integración declarada para vLLM. Los pesos suman aproximadamente 2.622 millones de parámetros (2,6 B) y el repositorio ocupa 5,2 GB en formato safetensors con código personalizado. La longitud de contexto efectiva de entrenamiento es de 4096 tokens y las capas objetivo del modelo base sobre las que se engancha el borrador son la 2, la 20 y la 37.

Su relevancia es práctica: un drafter bien ajustado puede recortar la latencia de generación de un LLM sin alterar su distribución de salida, porque la verificación la hace el modelo objetivo. En este caso, la tasa de aceptación en validación es de 0,449 y la longitud media de aceptación de 2,19 tokens, lo que sitúa la aceleración potencial muy por debajo del máximo teórico de 8 tokens por paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificación especulativa (D-Spark) sobre transformer; requiere `custom_code` |
| Parametros totales | 2.622.764.289 (~2,6 B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 4096 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con código personalizado, librería `speculators`) |

## Arquitectura y entrenamiento

El modelo es un borrador especulativo entrenado con la técnica D-Spark, que predice un bloque de tokens candidatos a partir de una posición ancla. La configuración declarada incluye `sample_from_anchor: true`, lo que implica que el borrador muestrea el token ancla y las 8 posiciones enmascaradas (`speculative_tokens: 8`); por eso el valor recomendado de `num_speculative_tokens` es 8 y no 7. El borrador se engancha a tres capas internas del modelo objetivo (2, 20 y 37), de modo que consume estados ocultos intermedios de EVE-Instruct para producir sus predicciones.

El entrenamiento se realizó con secuencias de 4096 tokens durante 10 épocas, seleccionando el checkpoint final por pérdida de validación (0,632488). No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; para un borrador especulativo lo habitual es un ajuste supervisado sobre datos de texto, pero este dato no se confirma. Las métricas de validación publicadas son: precisión completa (*full accuracy*) de 0,486818, longitud media de aceptación de 2,190925 y tasa de aceptación de 0,448981, medidas en la validación de la época 10 y no en un despliegue de servicio independiente.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre EVE-Instruct; no está pensado para usarse como modelo generativo independiente.
- Predicción de bloques de hasta 8 tokens por paso con `sample_from_anchor` activado.
- Integración con vLLM como drafter, según las etiquetas y la model card.
- Aprovechamiento de estados ocultos de las capas 2, 20 y 37 del modelo objetivo.
- No se declaran capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Aceleración de inferencia en producción con vLLM: desplegar EVE-Instruct junto a este drafter y fijar `num_speculative_tokens` a 8 para reducir la latencia por token generado, siempre que la carga de trabajo tolere la verificación del modelo objetivo.
- Servicio de chat de baja latencia: en conversaciones multi-turno con prompts de hasta 4096 tokens, el borrador puede recortar el tiempo hasta el primer bloque de respuesta, aunque la ganancia real dependerá de la tasa de aceptación observada en el dominio.
- Generación de texto por lotes en GPU: útil en pipelines de resumen o redacción donde el coste dominante es la decodificación autorregresiva y se busca aumentar el throughput sin cambiar el modelo de calidad.
- Evaluación comparativa de drafters: sirve como referencia para medir el impacto de distintos borradores sobre el mismo modelo base, usando las métricas de aceptación publicadas como línea base.
- Investigación en decodificación especulativa: el checkpoint permite reproducir experimentos con D-Spark, `sample_from_anchor` y enganche multi-capa, y comparar con variantes de menor o mayor tamaño de bloque.
- Entornos con restricciones de licencia: al ser Apache-2.0, puede incorporarse a productos comerciales que ya usen EVE-Instruct sin cambiar el régimen de licencia del conjunto.
- Pruebas de integración en CI: validar que la versión de vLLM y el código personalizado del repositorio cargan correctamente el drafter antes de desplegarlo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las únicas métricas publicadas son de validación del propio borrador:

| Metrica | Valor |
|---|---|
| Pérdida de validación (época 10) | 0,632488 |
| Full accuracy de validación | 0,486818 |
| Longitud media de aceptación | 2,190925 |
| Tasa de aceptación | 0,448981 |
| Tamaño de bloque especulativo | 8 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 2,6 B de parámetros, en fp16 rondaría los 5,2 GB solo para pesos, a los que hay que sumar el modelo objetivo y las cachés de atención.
- El drafter se ejecuta junto a EVE-Instruct, por lo que la VRAM total debe cubrir ambos modelos y el espacio de activaciones del objetivo.
- GPU recomendadas: no disponibles; por tamaño, el borrador cabría en GPUs de consumo como RTX 4090 o RTX 3090 en fp16, pero el requisito real lo marca el modelo objetivo.
- Despliegue: vLLM es la vía declarada; no se mencionan llama.cpp, Ollama ni TGI, y la presencia de `custom_code` complica su uso fuera de los frameworks soportados.
- Latencia y throughput: no disponibles; la longitud media de aceptación de 2,19 tokens sugiere una aceleración moderada frente a la decodificación estándar, pero no se han publicado mediciones en servicio.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros drafters comparables ni datos de rendimiento de alternativas sobre EVE-Instruct.

## Limitaciones y advertencias

- No es un modelo de propósito general: usarlo sin el modelo objetivo EVE-Instruct no produce respuestas útiles.
- La tasa de aceptación de validación (0,449) y la longitud media de aceptación (2,19) limitan la aceleración real; el máximo teórico de 8 tokens por paso no se alcanza en la práctica.
- Las métricas publicadas proceden de la validación de la época 10 y no de un despliegue real, por lo que pueden no reflejar el comportamiento en producción.
- Requiere `custom_code` y la librería `speculators`, lo que añade riesgo de incompatibilidad con versiones de vLLM y complica la auditoría del código.
- No se detallan idiomas soportados, sesgos, datos de entrenamiento ni evaluación de alucinación; la validación del contenido recae en el modelo objetivo.
- Contexto limitado a 4096 tokens en entrenamiento; no se garantiza un comportamiento correcto con secuencias más largas.
- Licencia Apache-2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base EVE-Instruct y de las dependencias.
- El repositorio tiene pocas descargas (41) y ningún *like*, señal de adopción muy baja y de escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/eve-esa/EVE-Instruct-Dspark-best
- Modelo base: https://huggingface.co/eve-esa/EVE-Instruct
