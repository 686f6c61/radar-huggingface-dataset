# FranJAndreo/iberia-marea-b-s101

## Resumen

Iberia Marea B s101 es un modelo de lenguaje causal entrenado desde cero por FranJAndreo dentro del proyecto Parámetro Golfo, una iniciativa de código abierto orientada a modelos pequeños y reproducibles en lenguas peninsulares. El modelo se distribuye como cinco cortes de entrenamiento (checkpoints) de una misma ejecución con semilla 101, sobre un dataset propio en español, catalán, gallego y euskera.

Arquitectura Mixture-of-Experts (MoE) de tipo `minigolfo` con 18 capas de ancho 512 y 192 expertos por capa, de los cuales se activan 8 por token. Dispone de una compuerta de memoria entrenada conjuntamente y procesa ventanas de 1.000 tokens. El modelo cuenta con 675.887.581 parámetros aprendidos; el checkpoint en safetensors ocupa 1.346.083.894 elementos al incluir tablas y búferes, y se reportan 61.036.893 parámetros activos por token.

Es relevante como artefacto de investigación: la evaluación se limita a perplejidad en bits por byte (BPB) del examen v1.2 sobre las cuatro lenguas, sin ajuste de instrucciones. No obstante, la trazabilidad completa (semilla, dataset fijado por revisión, código con commit fijado, métricas por corte) y la licencia Apache 2.0 lo convierten en una referencia útil para estudiar scaling, MoE de gran número de expertos y evaluación multilingüe de lenguas minoritarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Mixture-of-Experts (`minigolfo`), 18 capas de ancho 512, 192 expertos por capa con 8 activos por token, compuerta de memoria entrenada conjuntamente |
| Parametros totales | 675.887.581 parámetros aprendidos (1.346.083.894 elementos en safetensors incluyendo tablas y búferes) |
| Parametros activos | 61.036.893 por token |
| Longitud de contexto | 1.000 tokens (ventana de entrenamiento) |
| Tipos de cuantizacion | No disponible (la model card emplea FP32 en evaluación; no se listan formatos cuantizados) |
| Idiomas soportados | Español (es), catalán (ca), gallego (gl), euskera (eu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código de modelado personalizado, `custom_code`) |

## Arquitectura y entrenamiento

El modelo es un transformer causal con arquitectura Mixture-of-Experts denominada `minigolfo`: 18 capas de ancho 512 y 192 expertos por capa, activando 8 expertos por token. Incorpora además una compuerta de memoria entrenada conjuntamente con el resto de los parámetros. Cada corte (checkpoint) mantiene su propio índice de continuaciones, restringido a las filas del dataset ya procesadas en ese punto del entrenamiento. El coste computacional declarado es de 297.431.836.084.585.503 FLOPs totales, de los cuales 2.027.662.743 corresponden a interpolación.

El entrenamiento parte de las 500.000 primeras filas, en orden, de la revisión fijada del dataset `rubenfb23/parametro-golfo-train`, y se repiten desde el principio 265.440 filas adicionales, alcanzando 765.440.000 tokens en el corte final. El modelo procesa ventanas de 1.000 tokens. No se indica uso de RLHF ni DPO; la model card lo describe explícitamente como un modelo de predicción del siguiente token sin ajuste de instrucciones. El corte final combina los parámetros de las dos últimas EMA de la ejecución con pesos fijos de 0,8 para el checkpoint al 100 % y 0,2 para el del 75 %, conservando los búferes del 100 %; los cuatro cortes previos corresponden cada uno a su propia EMA.

## Capacidades

- Generación de texto autoregresiva en español, catalán, gallego y euskera.
- Predicción del siguiente token con ventana de 1.000 tokens.
- Modelado de lenguaje multilingüe centrado en lenguas peninsulares y lenguas minoritarias (catalán, gallego, euskera).
- Enrutamiento condicional por token a 8 de 192 expertos por capa mediante compuerta aprendida.
- Compuerta de memoria entrenada conjuntamente, de solo lectura y sin estado de usuario entre llamadas.
- No dispone de tool calling, function calling, capacidades de agente, modo de razonamiento extendido ni multimodalidad; la model card no las menciona.

## Casos de uso

- Evaluación comparada de perplejidad en lenguas peninsulares: el modelo sirve como referencia reproducible (BPB por lengua con examen v1.2 y pesos 40 % ES / 20 % CA / 20 % GL / 20 % EU) para comparar arquitecturas MoE pequeñas.
- Investigación en scaling de MoE con muchos expertos: con 192 expertos por capa y 8 activos, es un banco de pruebas para analizar el efecto del número de expertos y de las estrategias de enrutamiento a escala de 675 M de parámetros.
- Estudio de interpolación de checkpoints (model merging): los cinco cortes (10 %, 25 %, 50 %, 75 %, 100 %) más la mezcla 0,8/0,2 del corte final permiten reproducir experimentos de EMA y merging documentados en los PR del proyecto.
- Investigación lingüística sobre euskera, gallego y catalán: su composición de dataset multilingüe y la métrica por lengua permiten cuantificar el coste en perplejidad de incluir lenguas de bajos recursos con pesos del 20 %.
- Generación de texto en prototipos de bajo coste: con 61 M de parámetros activos por token, puede ejecutarse en una GPU de consumo (RTX 4070 en la evaluación del autor) para tareas de continuación de texto sin instrucciones en entornos de desarrollo.
- Reproducción completa de experimentos: la semilla fijada (101), el dataset por revisión y el código con commit fijado permiten replicar el entrenamiento de principio a fin en un flujo de investigación abierto.

## Benchmarks y rendimiento

Examen BPB v1.2 completo con lm-eval 0.4.13 y Transformers 4.57.6 en FP32, prefijo 1. Los valores son el menor BPB final publicado por el autor; la verificación de los mantenedores es independiente.

| Corte | Tokens | ES | CA | GL | EU | BPB ponderado |
|---|---:|---:|---:|---:|---:|---:|
| ck_010 | 76.544.000 | 1,051436 | 1,174765 | 1,225343 | 1,337988 | 1,168194 |
| ck_025 | 191.360.000 | 0,945238 | 1,043769 | 1,098095 | 1,193731 | 1,045214 |
| ck_050 | 382.720.000 | 0,895680 | 0,982221 | 1,036748 | 1,120467 | 0,986159 |
| ck_075 | 574.080.000 | 0,871533 | 0,950049 | 1,004446 | 1,081775 | 0,955867 |
| ck_100 | 765.440.000 | 0,857465 | 0,930418 | 0,985667 | 1,059285 | 0,938060 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 675.887.581 parámetros aprendidos en FP32, el peso de los parámetros ronda los 2,7 GB; sumando tablas y búferes del checkpoint (1.346.083.894 elementos) la carga en FP32 se acerca a 5,4 GB. La evaluación del autor se ejecutó en una NVIDIA GeForce RTX 4070, con lote 1.
- GPU recomendadas: cualquier GPU con al menos ~6 GB de VRAM para FP32 en lote 1; se ha validado en RTX 4070. GPU de datacenter (A100, H100) no son necesarias a esta escala.
- Cabe en GPU de consumo: sí, la RTX 4070 se usó para la evaluación completa del examen BPB a lote 1.
- Opciones de despliegue: no disponible en la model card (solo se documenta `transformers` con `trust_remote_code=True` y carga local del checkpoint; no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: la model card solo reporta que lm-eval registró 521 segundos para el corte final en RTX 4070 con lote 1. No se publican medidas de throughput ni latencia por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Iberia Marea B s101 | 675,9 M totales (61,0 M activos por token) | 1.000 tokens | es, ca, gl, eu | Apache 2.0 | BPB ponderado 0,9381 al final del entrenamiento |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables de la misma categoría (MoE multilingüe pequeño para lenguas peninsulares) con métricas homogéneas, por lo que no se establece comparación cuantitativa.

## Limitaciones y advertencias

- No está ajustado para seguir instrucciones: es exclusivamente un modelo de predicción del siguiente token. No debe usarse en chat ni en tareas de pregunta-respuesta sin post-entrenamiento.
- Riesgo de alucinación y reproducción de sesgos, errores y fragmentos literales del corpus de entrenamiento, según la propia model card.
- Contexto limitado a 1.000 tokens de ventana de entrenamiento, insuficiente para muchas aplicaciones de producción.
- Los sufijos largos emplean firmas compactas que admiten colisiones, según advierte la model card.
- La memoria es de solo lectura y no se conserva estado de usuario entre llamadas.
- Requiere `trust_remote_code=True` y revisar el módulo de modelado antes de habilitar la ejecución de código.
- Los documentos y el tokenizador mantienen sus propias condiciones; véanse LICENSE, NOTICE y NOTICE-ns5.
- Las métricas han sido medidas por el autor y su verificación por los mantenedores del concurso es independiente y no consta publicada en la información disponible.
- Aunque la licencia del modelo es Apache 2.0, el dataset y el tokenizador pueden imponer condiciones adicionales para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FranJAndreo/iberia-marea-b-s101
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train/tree/afaac338583a34e7437504a26f2bfb12f7424285
- Proyecto Parámetro Golfo: https://github.com/cervanteslabs/parametro-golfo
- Código fijado y comandos de reproducción: https://github.com/FranciscoAndreo/parametro-golfo/tree/5c8205a3fccaa517f164d0b0c90671260cbb531b/experimentos/iberia_marea
- Pull request de la idea de mezcla de EMA (fj-blanco): https://github.com/cervanteslabs/parametro-golfo/pull/254
- Pull request de la idea de mezcla de EMA (VictorUceda): https://github.com/cervanteslabs/parametro-golfo/pull/274
