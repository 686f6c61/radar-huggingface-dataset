# Johndo3/inline-calc-gptoss-20b-rft

## Resumen

inline-calc-gptoss-20b-rft es un fine-tune de openai/gpt-oss-20b publicado por Johndo3 como registro de un resultado negativo. El autor lo entrena sobre 388 de las mejores trazas de razonamiento asistido por calculadora generadas por el propio modelo base, con el objetivo de que el modelo aprenda a confiar en los resultados inyectados por una calculadora en línea y deje de re-verificarlos. El resultado, segun el propio autor, es que el fine-tune queda a la par del modelo base en todas las pruebas, sin mejora medible.

El modelo mantiene la arquitectura y el tamano del gpt-oss-20b original (20.914.757.184 parametros totales, repo de 41,9 GB en safetensors) y se distribuye bajo licencia Apache 2.0. La innovacion no esta en los pesos sino en el runtime: una calculadora en Python que se ejecuta durante la generacion y escribe el resultado exacto como siguientes tokens cuando el razonamiento del modelo termina en `expression =`. La calculadora no forma parte de los pesos.

Es relevante ahora como documentacion reproducible de un experimento de rejection sampling y SFT sobre un modelo de razonamiento con tool use, y como caso de estudio de por que un fine-tune sobre trazas propias puede no mover la aguja. El autor recomienda explicitamente usar openai/gpt-oss-20b con la misma calculadora en linea para uso practico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gpt_oss), fine-tune del base openai/gpt-oss-20b |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openai/gpt-oss-20b, un transformer de 20,9 mil millones de parametros, y se obtiene mediante un fine-tune con LoRA y SFT sobre un dataset on-policy de 388 trazas de razonamiento asistido por calculadora generadas por el propio modelo base (dataset Johndo3/inline-calc-sft-gptoss-onpolicy). El pipeline combina rejection sampling para seleccionar las mejores trazas y SFT sobre ellas. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo RLHF o DPO adicionales.

La innovacion tecnica del proyecto no esta en los pesos sino en el runtime de calculadora en linea: codigo Python ordinario que se ejecuta durante la generacion y, cada vez que el razonamiento del modelo termina en `expression =`, escribe el resultado exacto como siguientes tokens en lugar de muestrearlo. El objetivo del entrenamiento era que el modelo dejase de re-verificar esos resultados y respondiese mas corto sin perder precision; segun los resultados publicados, ese objetivo no se alcanzo. El autor etiqueta el trabajo con rejection-sampling, lora, sft y negative-result.

## Capacidades

- Generacion de texto y razonamiento multi-paso con etiquetas think, heredadas del modelo base gpt-oss-20b.
- Razonamiento asistido por calculadora en linea: cuando el razonamiento termina en `expression =`, el runtime escribe el resultado exacto como siguientes tokens.
- Resolucion de problemas de geometria, calculo de dimensiones, stack-up y trigonometria con verificacion aritmetica exacta.
- Razonamiento matematico general, con resultados medidos en GSM8K (94,2% con calculadora, 95,4% sin ella).
- Capacidad de calculo ingenieril y de ingenieria de fabricacion (tags: geometry, engineering).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible de forma explicita; el modelo base esta orientado a razonamiento.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: modo de razonamiento con etiquetas think, calculadora en linea externa al modelo, y comportamiento de re-verificacion (frases como "wait" o "double-check") que el fine-tune no consiguio reducir de forma significativa.

## Casos de uso

- Registro de resultados negativos en investigacion: el modelo sirve como referencia reproducible para estudiar por que un SFT sobre trazas propias de rejection sampling no mejora al modelo base; util para equipos que disenan pipelines de auto-mejora.
- Evaluacion de runtimes de calculadora en linea: permite comparar el comportamiento del modelo con y sin calculadora (59,8% frente a 71,8% en el benchmark de geometria) para validar la infraestructura de ejecucion de codigo durante la generacion.
- Calculo de dimensiones y stack-up en ingenieria: con el runtime de calculadora, el modelo resuelve problemas de cotas y tolerancias escribiendo resultados exactos en lugar de aproximarlos, adecuado para prototipos de asistencia tecnica en fabricacion.
- Trigonometria y geometria aplicada: util en entornos educativos o de validacion donde se necesita que los pasos intermedios aritmeticos sean exactos y auditables, aunque con la advertencia de que el fine-tune rinde a la par o algo peor que el base en trigonometria.
- Investigacion sobre fidelidad a resultados inyectados: el modelo permite estudiar si un LLM confia en valores calculados externamente o los re-verifica, midiendo frases de re-chequeo por respuesta (6,83 de media frente a 7,35 del base).
- Baseline en competiciones de fine-tuning: publicado para la White Circle Halo Competition (track ft-gpt-oss), sirve como punto de comparacion para otros participantes o para validar metodologias de evaluacion con sign test pareado.
- Prototipos de razonamiento matematico con verificacion exacta: para tareas donde el calculo aritmetico debe ser correcto por construccion, el runtime de calculadora aporta mas que los pesos del fine-tune, por lo que el caso de uso real es el sistema completo, no el modelo aislado.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan el fine-tune con el modelo base sin entrenar, ambos con la misma calculadora, salvo donde se indica. La medida de coste es tokens por respuesta correcta.

| Prueba | Base sin entrenar | Este modelo |
|---|---|---|
| Geometria reformulada, correctas (60, 1 semilla) | 51/60 | 48/60 |
| Reformulada, stack-up / trig | 29/30, 22/30 | 30/30, 18/30 |
| Reformulada, tokens por respuesta correcta | 2.970 | 3.144 |
| Reformulada, frases de re-chequeo por respuesta (media, mediana) | 7,35, 6,5 | 6,83, 3 |
| GSM8K, correctas (500, 1 semilla) | 95,2% | 94,2% |
| GSM8K, tokens por respuesta correcta | 279 | 251 |
| Benchmark de geometria, correctas (150, media de 3 semillas) | 69,6% | 71,8% |
| Benchmark de geometria, por semilla | 72,7 / 67,3 / 68,7 | 69,3 / 72,7 / 73,3 |
| Benchmark de geometria, tokens por correcta, por semilla | 3.760 / 4.020 / 3.965 | 3.928 / 3.667 / 3.867 |
| Benchmark de geometria, re-chequeos por respuesta, por semilla | 7,09 / 6,78 / 6,71 | 6,66 / 7,21 / 7,42 |

Ninguna diferencia en los totales es significativa segun el autor: en el conjunto reformulado, 4 problemas solo los resuelve este modelo y 7 solo el base (p = 0,55); en GSM8K, 9 frente a 14 (p = 0,40); en el benchmark de geometria, por semilla 10 frente a 15 (p = 0,42), 18 frente a 10 (p = 0,18) y 22 frente a 15 (p = 0,32), y agrupado 33 frente a 25 (p = 0,36). En los 100 problemas de stack-up y trig, este modelo obtiene 87,0% frente a 91,3% del base, ambos con calculadora; trig cae de 131 a 119 de 150 (p = 0,05) y la validacion lo confirma (34 frente a 45 de 50, p = 0,003).

Con los mismos pesos y calculadora desactivada frente a activada, este modelo pasa de 59,8% a 71,8% en el benchmark de geometria y de 36/60 a 48/60 en el conjunto reformulado; en GSM8K, de 95,4% a 94,2%. Sin calculadora, este modelo tampoco supera al base sin calculadora: 59,8% frente a 62,2% en geometria y 36 frente a 40 en el conjunto reformulado.

En validacion (una semilla, antes de cualquier test): base 67,3% / 74,7% en geometria sin/con calculadora y 93,5% / 94,5% en GSM8K; este modelo 66,0% / 68,0% y 93,0% / 94,0%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, un modelo de 20,9 mil millones de parametros en FP16 requiere aproximadamente 42 GB de VRAM solo para pesos, mas overhead de activaciones y KV cache; en cuantizacion de 8 bits rondaria 21 GB y en 4 bits unos 11-12 GB, aunque el autor no publica cifras oficiales.
- GPU recomendadas: no disponible de forma explicita. Por tamano, cabria en A100 40/80 GB, H100 80 GB y, con cuantizacion agresiva, en RTX 4090 (24 GB) o RTX 3090 (24 GB).
- Cabe en consumer GPU: probablemente si con cuantizacion de 4 u 8 bits en GPUs de 24 GB, aunque no confirmado por el autor.
- Opciones de despliegue: el modelo esta pensado para ejecutarse con el runtime de calculadora en linea del repositorio de codigo (github.com/johndo31/halo, `projects/inline_calc/`). Una llamada estandar a `transformers` o vLLM `generate` ejecuta el modelo sin la calculadora, lo que reduce la precision en geometria a 59,8% en el benchmark y 36/60 en el conjunto reformulado. El tag endpoints_compatible sugiere compatibilidad con endpoints, pero no se detalla la integracion con vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| inline-calc-gptoss-20b-rft | 20,9 mil millones | no disponible | apache-2.0 | Hugging Face (2 descargas) | Fine-tune con resultado negativo; requiere runtime de calculadora externo |
| openai/gpt-oss-20b | 20,9 mil millones | no disponible | apache-2.0 | Hugging Face (modelo base) | Recomendado por el propio autor para uso practico con la misma calculadora |
| Otros fine-tunes de gpt-oss-20b | 20,9 mil millones | no disponible | variable | Hugging Face | No disponible comparativa especifica en la informacion proporcionada |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El propio autor declara que este fine-tune no es mejor que su modelo base y que en todas las pruebas queda a la par, no por delante; para uso practico recomienda openai/gpt-oss-20b con la misma calculadora en linea.
- La calculadora no esta en los pesos: sin el runtime del repositorio, la precision en geometria cae a 59,8% en el benchmark y a 36/60 en el conjunto reformulado.
- El fine-tune no consiguio reducir de forma significativa las frases de re-chequeo por respuesta (6,83 de media frente a 7,35 del base), que era el objetivo principal del entrenamiento.
- En trigonometria el modelo empeora: cae de 131 a 119 de 150 en el benchmark (p = 0,05) y la validacion lo confirma (34 frente a 45 de 50, p = 0,003).
- Parte del aparente aumento en el tier de assembly del benchmark se atribuye a formato de respuesta: el verificador no pudo parsear 27 de las 150 respuestas de assembly del base frente a 8 de este modelo, no a una mejora real de razonamiento.
- Once de los 50 prompts del tier de assembly son casi duplicados de prompts de entrenamiento (similitud Jaccard de trigramas superior a 0,8 en texto normalizado, maximo 0,841), lo que puede inflar los resultados en ese subconjunto.
- Solo se declara soporte de ingles; no se documentan capacidades multilingues.
- Riesgo de alucinacion: no evaluado de forma especifica en la informacion disponible; el modelo hereda los sesgos y riesgos del base gpt-oss-20b, que no se detallan.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende de un runtime de calculadora externo cuyo licenciamiento no se especifica en la informacion disponible.
- El modelo se publica como registro de un resultado negativo y para la White Circle Halo Competition; no esta pensado como modelo de produccion.
- Los resultados se basan en una sola semilla en varios conjuntos y en tres semillas en el benchmark de geometria, con tamanos de muestra moderados (60, 150, 500 problemas), lo que limita la potencia estadistica de las conclusiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Johndo3/inline-calc-gptoss-20b-rft
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/Johndo3/inline-calc-sft-gptoss-onpolicy
- Write-up: https://huggingface.co/spaces/Johndo3/inline-calc-gptoss-writeup
- Codigo: https://github.com/johndo31/halo/tree/ft-gpt-oss
- Paper referenciado (arxiv:2308.01825): https://arxiv.org/abs/2308.01825
