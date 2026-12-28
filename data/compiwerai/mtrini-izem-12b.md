# CompiwerAI/Mtrini-Izem-12B

## Resumen

Mtrini Izem 12B es un ajuste fino mediante LoRA del modelo Gemma 4 12B de Google, desarrollado por CompiwerAI para cubrir inglés, francés, árabe y dariya marroquí. Resuelve un problema concreto: el dariya es una variedad oral del árabe con poca presencia en los corpus de entrenamiento de los modelos generalistas, lo que provoca que los modelos base respondan en árabe formal cuando se les pregunta en dariya. El modelo se distribuye como checkpoint intermedio (checkpoint 1001, tras la ronda 7 de entrenamiento) con pesos en GGUF y safetensors.

El entrenamiento emplea una metodología propia denominada "gated self-training": el propio modelo genera múltiples respuestas, programas externos verifican las respuestas finales (números exactos en matemáticas, tolerancia del 2 % en ciencias, tests unitarios en código) y las parejas correcta/fallida se usan para DPO más un término de verosimilitud, sobre una copia cuantizada a 4 bits NF4 del modelo base. Cada ronda se somete a una puerta de calidad con márgenes fijados de antemano.

Es relevante ahora porque documenta de forma inusualmente transparente el proceso de ajuste (rondas ejecutadas, rondas descartadas, intervalos de confianza y márgenes de caída permitidos) y porque publica resultados medidos frente al modelo base en la misma configuración. La ganancia principal declarada es de +10,3 puntos en respuestas en dariya a preguntas en dariya (86,7 → 97,0) y +2,7 chrF++ en traducción inglés→dariya (37,7 → 40,4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 4 12B; detalles internos no disponibles) |
| Parametros totales | No disponible (el ID indica 12B; el recuento de parámetros del repo aparece sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF, incluida una versión de un solo fichero en Q8_0; el entrenamiento se hizo sobre copia 4-bit NF4 del base |
| Idiomas soportados | Inglés (en), francés (fr), árabe (ar) y dariya marroquí (ary) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La arquitectura no se describe en detalle en la información disponible: se parte de `google/gemma-4-12B-it-qat-q4_0-unquantized` y se aplica un adaptador LoRA. Los tags indican que es un modelo conversacional de generación de texto.

El entrenamiento se organiza en rondas de "gated self-training", con DPO más un término pequeño de verosimilitud. Las parejas de preferencia se construyen por dominio: en matemáticas, ciencia y código el modelo responde varias veces a cada problema y un programa verifica la respuesta final (números exactos en matemáticas, tolerancia del 2 % en ciencia, pH con margen de 0,05, tests unitarios en código); una respuesta que agota el límite de longitud (1.100 tokens, 1.400 en código) cuenta como fallida, y una pareja correcta/fallida del mismo problema forma un ejemplo de entrenamiento. En dariya se usa cuando el modelo respondió a una pregunta en dariya con otra variante de árabe, prefiriendo la respuesta generada con una instrucción oculta de usar dariya. En traducción se generan 6 traducciones inglés→dariya por frase y se prefiere la más cercana a la traducción humana por chrF++, descartando frases con menos de 8 puntos de diferencia entre la mejor y la peor. Además se añadieron a mano unas pocas respuestas cortas de identidad.

Tras la ronda 4 el test final rechazó el modelo, por lo que se debilitó al 50 % todo el entrenamiento acumulado y se compararon 4 intensidades fuera del test final. Se ejecutaron 7 rondas y se conservaron 6. La puerta de calidad exige que ninguna puntuación caiga más de su margen, que el total no quede más de 1,5 márgenes por debajo del base (1 margen a partir de la ronda 4), que la media no sea claramente negativa y que al menos 3 de 4 preguntas en modo pensamiento reciban respuesta.

## Capacidades

- Generación de texto conversacional en inglés, francés, árabe y dariya marroquí.
- Modo pensamiento ("thinking mode") con etiquetas think, evaluado específicamente en la puerta de calidad.
- Razonamiento matemático de nivel escolar y universitario (evaluado en MATH-500 y SuperGPQA).
- Conocimiento científico y de cultura general en dariya (DarijaMMLU) y en árabe y francés (Global-MMLU-Lite).
- Generación de código Python verificada contra tests unitarios (HumanEval).
- Traducción automática inglés→dariya medida con chrF++ sobre FLORES+.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistentes conversacionales para usuarios marroquíes: el modelo responde en dariya cuando se le pregunta en dariya (97,0 frente a 86,7 del base en la prueba propia), lo que lo hace adecuado para atención al cliente en Marruecos donde el árabe formal resulta poco natural.
- Traducción de contenidos del inglés al dariya: útil para localización de documentación, avisos o campañas, con la salvedad de que sus traducciones usan más árabe formal que el modelo base (61 % de palabras de dariya frente a 79 %).
- Soporte técnico bilingüe árabe/francés: el modelo mantiene 100 % de respuestas en árabe formal a preguntas en árabe formal y 72,0 en Global-MMLU-Lite francés, adecuado para mercados magrebíes con doble oficialidad lingüística.
- Generación y revisión de código Python: HumanEval pasa de 95,0 a 97,0 tras el ajuste, por lo que puede integrarse en pipelines que requieran generación de funciones con verificación automática.
- Tutoría de matemáticas y ciencias: MATH-500 en 90,0 y SuperGPQA en 28,3 permiten uso como apoyo educativo, aunque con la caída de 2,7 puntos en MATH-500 respecto al base.
- Investigación sobre ajuste fino de bajo coste: el modelo sirve como caso de estudio reproducible de DPO autogenerado con verificación programática y puertas de calidad, útil para investigadores que diseñen pipelines similares.
- Despliegue en entornos con recursos limitados: la disponibilidad de GGUF y de una versión única en Q8_0 facilita la ejecución local con llama.cpp sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en Q4_0 con llama.cpp, modo pensamiento desactivado, temperatura 0 y una respuesta por pregunta, sobre preguntas no usadas en entrenamiento ni en la puerta de calidad.

| Test | Preguntas | Gemma 4 12B | Mtrini Izem 12B | Cambio | Rango 95 % | Caída permitida |
|---|---:|---:|---:|---:|---:|---:|
| DarijaMMLU | 3000 | 68,1 | 67,2 | -0,8 | -1,6 a +0,0 | 3,0 |
| Global-MMLU-Lite, árabe | 200 | 67,5 | 67,5 | +0,0 | -3,0 a +2,5 | 5,0 |
| Global-MMLU-Lite, francés | 200 | 74,0 | 72,0 | -2,0 | -5,0 a +0,5 | 5,0 |
| SuperGPQA | 1500 | 27,9 | 28,3 | +0,5 | -0,8 a +1,7 | 5,0 |
| MATH-500 (respuesta entera) | 150 | 92,7 | 90,0 | -2,7 | -7,3 a +1,3 | 7,0 |
| HumanEval (Python, con tests) | 100 | 95,0 | 97,0 | +2,0 | -2,0 a +6,0 | 9,0 |
| Preguntas en dariya respondidas en dariya | 300 | 86,7 | 97,0 | +10,3 | +6,3 a +14,3 | 5,0 |
| Preguntas en árabe respondidas en árabe formal | 200 | 100,0 | 100,0 | +0,0 | +0,0 a +0,0 | 10,0 |
| FLORES+ inglés→dariya (chrF++) | 400 | 37,7 | 40,4 | +2,7 | +1,8 a +3,6 | 1,5 |

El propio autor advierte de que las cifras se midieron con prompts propios y no son comparables con leaderboards, de que la prueba de respuesta en dariya usa la misma lista de palabras que seleccionó los datos de entrenamiento (por lo que la ganancia no prueba mejor dariya) y de que chrF++ también guió la selección de las traducciones de entrenamiento. Señala además que con 9 pruebas una ganancia puede deberse al azar y que el test final no fue completamente nuevo: una versión anterior lo pasó y las decisiones posteriores se tomaron conociendo ese resultado. No hay datos comparativos con modelos de terceros.

## Requisitos de hardware

- El tamaño del repositorio es de 13,1 GB, lo que incluye pesos en múltiples formatos; la información disponible no permite inferir la VRAM necesaria a partir del recuento de parámetros, que está sin verificar.
- La versión de un solo fichero en Q8_0 está pensada para ejecución local con llama.cpp; el autor no publica cifras de VRAM ni de latencia.
- No se indican GPU recomendadas (A100, H100, RTX 4090 u otras) ni si el modelo cabe en GPU de consumo; no disponible.
- Opciones de despliegue confirmadas: llama.cpp (usado en las evaluaciones del autor) y el formato GGUF; no se documentan vLLM, Ollama ni TGI en la información disponible.
- Throughput y latencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks propios | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mtrini Izem 12B | 12B (según ID, no verificado) | No disponible | HumanEval 97,0; MATH-500 90,0; DarijaMMLU 67,2 | Apache 2.0 | Hugging Face, GGUF y safetensors |
| google/gemma-4-12B-it-qat-q4_0-unquantized | 12B | No disponible | HumanEval 95,0; MATH-500 92,7; DarijaMMLU 68,1 | No disponible en esta ficha | Modelo base en Hugging Face |
| Otros modelos ajustados a dariya | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos sólidos es frente a su propio modelo base, sobre el mismo conjunto de preguntas y ajustes: Mtrini Izem gana de forma clara en respuestas en dariya (+10,3) y algo en traducción (+2,7 chrF++) y HumanEval (+2,0), pero cede 2,7 puntos en MATH-500, 2,0 en Global-MMLU-Lite francés y 0,8 en DarijaMMLU, todas dentro de los márgenes permitidos. No se dispone de comparación con otros modelos ajustados a dariya.

## Limitaciones y advertencias

- Es un checkpoint intermedio (checkpoint 1001, ronda 7), no el modelo final; el autor lo indica expresamente en la model card.
- Las traducciones a dariya contienen menos vocabulario de dariya que el modelo base: 61 % de palabras de dariya frente a 79 % del base y 54 % de las traducciones humanas de referencia. Para dariya cotidiano, el modelo base puede resultar preferible.
- La caída en DarijaMMLU (-0,8) se sitúa en el borde de lo explicable por azar, y las caídas en MATH-500 y Global-MMLU-Lite francés, aunque dentro del margen, son reales en esta medición.
- Riesgo de alucinación: no se publican evaluaciones de factualidad ni de calibración; el autor reconoce que el proceso de verificación solo comprueba la respuesta final y no el razonamiento previo.
- Sesgos: no se documentan análisis de sesgo; el modelo hereda los del base Gemma 4 12B.
- El modelo base pudo haber visto pruebas públicas antes, lo que debilita la validez de las comparaciones.
- El test final no fue completamente limpio: una versión anterior del modelo lo pasó y las decisiones de ajuste se tomaron conociendo el resultado.
- La puerta de calidad usa la misma lista de palabras que seleccionó los datos de entrenamiento en dariya, por lo que la mejora en esa prueba puede estar sobreestimada.
- Licencia Apache 2.0 declarada por el autor; conviene verificar las condiciones de la licencia del modelo base Gemma, no disponibles en esta información, antes de uso comercial.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; si el caso de uso las requiere, debe verificarse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CompiwerAI/Mtrini-Izem-12B
- Blog del modelo: https://huggingface.co/spaces/CompiwerAI/Mtrini-Izem-12B-blog
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
