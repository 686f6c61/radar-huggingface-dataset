# MRiabov/longcadqa-p1-v29-d1-2b-lora-r64

## Resumen

LongCAD-QA d1-2B LoRA r64 es un adaptador LoRA de rango 64 sobre el modelo base LiquidAI/d1-2B, publicado por MRiabov como parte de un estudio de ablación de capacidad en la tarea LongCAD-QA. El adaptador se entrena para un modelo de decisión sobre preguntas de CAD con nueve significados (identidad, área, recuento, longitud, pertenencia, volumen, posición, rango y otros), con un dominio de recuento de 1 a 8. El repositorio contiene únicamente los pesos del adaptador (0,3 GB), no el modelo base.

La relevancia de esta ficha es metodológica: el autor publica un resultado negativo reproducible. Cuadruplicar el rango LoRA (de r=16 a r=64, con 61,5 millones de parámetros entrenables, el 3,11 % de los 1,98 mil millones del modelo base) no mejora la precisión: la validación en la primera época baja de 43,66 % a 39,29 % y la precisión final en test baja de 45,38 % a 44,67 % (diferencia emparejada de -0,71 puntos, p=0,72). El autor recomienda usar el adaptador r=16 para inferencia real y este repositorio solo para reproducir la ablación.

El modelo base es LiquidAI/d1-2B, un modelo de 1,98 mil millones de parámetros con ventana de contexto de 4.096 tokens durante el entrenamiento del adaptador, bajo licencia LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre LiquidAI/d1-2B (transformer; arquitectura exacta del base no disponible) |
| Parametros totales | 1,98 mil millones (modelo base); 61.538.304 entrenables en el adaptador (3,11 %) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en el entrenamiento del adaptador) |
| Tipos de cuantizacion | no disponible (entrenado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | other (LFM Open License v1.0, heredada del modelo base) |
| Formato de pesos | safetensors (adapter_model.safetensors) con PEFT; incluye adapter_config.json, tokenizer y chat template |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 con alpha=128 y dropout 0,05, aplicado sobre los mismos 8 tipos de módulos objetivo que el adaptador r=16. El modelo base LiquidAI/d1-2B tiene 1,98 mil millones de parámetros y se fijó en la revisión `8d1a2371d74692795ed438fef5c425f2978c80f0`. El adaptador añade 61.538.304 parámetros entrenables, aproximadamente cuatro veces los del r=16.

El entrenamiento usó la release local p1 v29 balanced de LongCAD-QA (SHA-256 `64a8b564…`), con el renderizado `longcadqa-decision-v3` y dominio de recuento 1..8. Los splits fueron 2.353 de entrenamiento, 733 de validación y 703 de test. La optimización fue de 2 épocas, 148 pasos, batch efectivo 32, learning rate 2e-4 con decaimiento coseno, 5 % de warmup, precisión BF16, longitud máxima 4.096 y semilla 42. La selección se hizo por exact-match en validación, eligiendo el paso final 148 (323/733 = 44,07 %).

La innovación principal no es arquitectónica sino experimental: el autor mantiene idénticos dataset, renderizado, checkpoint base, semilla, calendario de batch, épocas, learning rate y pipeline de evaluación respecto al adaptador r=16, de modo que la única variable es el rango LoRA. El resultado muestra que el rango no era el cuello de botella en esta tarea de nueve significados; el autor apunta al subentrenamiento o a la cobertura de datos en los significados débiles como dirección más plausible.

## Capacidades

- Modelo de decisión para preguntas de CAD (LongCAD-QA) con nueve significados: identidad, área, recuento, longitud, pertenencia, volumen, posición, rango y un noveno no detallado en la información disponible.
- Dominio de recuento limitado al rango 1..8.
- Clasificación/decisión exact-match sobre preguntas de CAD, no generación libre de texto.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documenta modo thinking, visión ni audio.
- El adaptador se integra mediante PEFT y `merge_and_unload()` sobre el modelo base.

## Casos de uso

- Investigación de ablaciones de LoRA: reproducir el experimento de capacidad comparando r=64 frente a r=16 con la misma semilla y pipeline, para verificar que el rango no explica la brecha de rendimiento en tareas CAD de nueve significados.
- Análisis de desplazamiento por significado: usar los resultados por categoría (identidad 85 vs 80, área 19 vs 15, recuento 16 vs 15, longitud 40 vs 38, pertenencia 31 vs 30, volumen 5 vs 14, posición 105 vs 113, rango 12/75) para identificar qué significados se degradan al aumentar el rango.
- Referencia metodológica en publicaciones: citar este resultado negativo como ejemplo de que aumentar parámetros entrenables no garantiza mejor precisión en adaptadores LoRA.
- Diagnóstico de convergencia: comparar la curva de validación por paso (37, 74, 111, 148) frente al r=16 para estudiar si el adaptador grande converge más despacio.
- Validación de pipelines de evaluación: reutilizar el split de test de 703 ejemplos y la métrica exact-match para comprobar la reproducibilidad de resultados con McNemar y bootstrap.
- Punto de partida para experimentos de cobertura de datos: dado que el autor sugiere que el problema es de datos y no de rango, este adaptador sirve como línea base al probar aumentos de datos en los significados débiles (volumen, posición, rango).

## Benchmarks y rendimiento

| Paso | Validación r=16 | Validación r=64 |
|---:|---:|---:|
| 37 | 251/733 = 34,24 % | 244/733 = 33,29 % |
| 74 (primera época) | 320/733 = 43,66 % | 288/733 = 39,29 % |
| 111 | 317/733 = 43,25 % | 320/733 = 43,66 % |
| 148 | 321/733 = 43,79 % | 323/733 = 44,07 % |
| Test fusionado (703) | 319/703 = 45,38 % | 314/703 = 44,67 % |

Delta emparejado r=64 − r=16 en test: -0,71 puntos (IC bootstrap 95 % de -3,84 a +2,42; McNemar p=0,72). Desglose: ambos correctos 253, solo r=64 correcto 61, solo r=16 correcto 66, ambos incorrectos 323.

Rendimiento por significado (r=64 frente a r=16): identidad 85 vs 80, área 19 vs 15, recuento 16 vs 15, longitud 40 vs 38, pertenencia 31 vs 30, volumen 5 vs 14, posición 105 vs 113, rango 12/75 en ambos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base tiene 1,98 mil millones de parámetros y el adaptador pesa 0,3 GB en safetensors.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado en la información disponible; por tamaño del base (1,98B) es plausible en GPUs de consumo con cuantización, pero no se documenta.
- Opciones de despliegue: PEFT con `transformers` y `merge_and_unload()`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Test exact-match | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LongCAD-QA d1-2B LoRA r64 (este) | 61,5M entrenables sobre base 1,98B | 4.096 | 44,67 % | other (LFM Open License v1.0) | Hugging Face, 24 descargas |
| LongCAD-QA d1-2B LoRA r16 (hermano recomendado) | ~15M entrenables sobre base 1,98B | 4.096 | 45,38 % | other (LFM Open License v1.0) | Hugging Face |
| LiquidAI/d1-2B (base) | 1,98B | no disponible | no disponible | LFM Open License v1.0 | Hugging Face |

El adaptador r=16 es la alternativa directa y recomendada por el autor para uso real. No se dispone de comparativas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Resultado negativo: el adaptador r=64 no mejora al r=16 y el autor recomienda explícitamente usar el r=16 para inferencia.
- Precisión absoluta baja: 44,67 % de exact-match en test sobre 703 ejemplos, insuficiente para producción sin mejoras de datos o entrenamiento.
- Significados débiles: volumen (5 vs 14) y posición (105 vs 113) empeoran respecto al r=16; rango queda en 12/75 en ambos.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no documentado; al ser un modelo de decisión sobre preguntas CAD, el riesgo se manifiesta como respuestas incorrectas, no como texto inventado.
- Limitaciones de idioma: no disponibles.
- Restricción de licencia: LFM Open License v1.0 (etiquetada como "other"); revisar términos antes de uso comercial.
- Caveat de producción: el repositorio contiene solo el adaptador; requiere descargar LiquidAI/d1-2B en la revisión fijada y aplicar `merge_and_unload()`.
- Longitud máxima de entrenamiento de 4.096 tokens; comportamiento con contextos mayores no documentado.

## Enlaces

- Hugging Face: https://huggingface.co/MRiabov/longcadqa-p1-v29-d1-2b-lora-r64
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Adaptador r=16 recomendado: https://huggingface.co/MRiabov/longcadqa-p1-v29-d1-2b-lora-r16
