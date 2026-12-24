# Apheironn/Certiflight-1.7B-code

## Resumen

Certiflight-1.7B-code es un ajuste fino del modelo Qwen/Qwen3-1.7B desarrollado por Apheironn, orientado a resolver calculos de ingenieria aeroespacial mediante la generacion de pequenos programas Python. El modelo cubre areas como atmosfera ISA, aerodinamica, actuaciones de aeronaves, estructuras y propulsion por cohete, tanto en unidades del SI como imperiales. En lugar de calcular en texto, produce un plan breve y un programa que, al ejecutarse, imprime el resultado con el formato `ANSWER: <valor> <unidad>`.

Se trata de la version 2 de la linea Certiflight; la version 1 calculaba directamente en texto. El modelo se entreno en dos fases sobre Qwen3-1.7B: destilacion de programas Python verificados y GRPO con recompensa basada en un verificador. Aunque mejora notablemente a la base en problemas sinteticos del mismo dominio (98,1 % en los 25 tipos entrenados frente a 16,3 % del modelo base), rinde peor que su base en preguntas reales de examen (15,0 % frente a 20,5 %), por lo que debe considerarse estrictamente un modelo de investigacion.

La relevancia radica en su enfoque: usar generacion de codigo ejecutable y verificacion automatica como mecanismo de razonamiento numerico en un dominio tecnico acotado, con un coste de entrenamiento muy bajo (unas 6 GPU-horas de un RTX 5080 tras 8 horas adicionales del modelo intermedio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 (1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `--max-model-len 4096`) |
| Tipos de cuantizacion | No cuantizado oficialmente; pesos en bf16. El autor indica que la version 1 perdio 3-5 puntos con FP8 y GPTQ de 4 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-1.7B |
| Tamano del repo | 3,5 GB |
| Libreria / pipeline | transformers / text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso de 1,7 mil millones de parametros, y se somete a post-entrenamiento especifico de dominio con dos fases. La primera es destilacion sobre programas: 8.030 problemas de entrenamiento cuyas soluciones habian sido aceptadas por el verificador, reescritos como programas Python por Qwen3-8B-FP8 y ejecutados y comprobados de nuevo. Las soluciones provienen del modelo de 8B y de un modelo intermedio en texto del propio proyecto. Se aplica LoRA con rango 32 durante 2 epocas.

La segunda fase emplea GRPO sobre 7.200 problemas adicionales, la mitad de un solo tipo y la mitad combinando dos formulas (14 pares), con 8 programas por problema, 450 pasos y LoRA de rango 32. La recompensa vale 1 si la respuesta impresa supera el verificador, con pequenas penalizaciones por respuestas ilegibles o por falta de unidad. El entrenamiento total requirio unas 6 GPU-horas sobre una RTX 5080 de 16 GB, ademas de unas 8 horas previas para el modelo intermedio. Los pesos publicados son el modelo fusionado en bf16. Ni los problemas de test ni las preguntas de examen se usaron en el entrenamiento, y el autor afirma haber buscado reward hacking en las respuestas de entrenamiento y en los programas de test sin encontrarlo.

La innovacion tecnica principal es el formato de salida: un plan corto mas un programa Python que, al ejecutarse en un entorno aislado, imprime el resultado. Esto traslada el calculo numerico del espacio de probabilidades del modelo a un interprete determinista, lo que explica la mejora frente a la generacion directa en texto.

## Capacidades

- Generacion de codigo Python especializado en calculos de ingenieria aeroespacial.
- Resolucion de problemas de atmosfera ISA, aerodinamica, actuaciones de aeronaves, estructuras y propulsion por cohete.
- Manejo de unidades del SI y del sistema imperial en los enunciados y en la salida.
- Razonamiento corto en texto (plan previo) seguido de la generacion del programa.
- Modo de pensamiento desactivable mediante la etiqueta `enable_thinking`; el autor recomienda desactivarlo por completo.
- Respuestas en formato `ANSWER: <valor> <unidad>` tras ejecutar el programa.
- Integracion con un servidor MCP que muestrea 8 programas y reporta cuantos coinciden.
- Conversacional segun los tags del Hub, con requisito de usar el system prompt exacto de entrenamiento.

## Casos de uso

- Verificacion automatica de calculos de actuaciones en pipelines de ingenieria: el modelo genera un programa con las formulas y el verificador comprueba que el resultado impreso cae dentro del 1-2 % del valor de referencia, lo que lo hace util para ensembles de comprobacion sobre los 25 tipos entrenados.
- Prototipado rapido de utilidades de calculo aeroespacial: generar scripts reutilizables para atmosfera ISA, polares de arrastre o calculo de velocidad de perdida, siempre con revision humana del codigo antes de reutilizarlo.
- Generacion de bancos de problemas de evaluacion: el modelo y su verificador permiten producir problemas con solucion conocida para testear otros LLM en dominios tecnicos.
- Sistemas con verificacion por consenso: el servidor MCP muestrea 8 programas y reporta el acuerdo; en tipos entrenados, el 8/8 de acuerdo implica un 99 % de acierto (933 de 938), lo que permite una senal de confianza util dentro de ese rango.
- Experimento de investigacion sobre recompensa verificable: sirve como referencia para estudiar GRPO con recompensa programatica en dominios fisicos acotados, dado que el codigo, el generador de datos y el verificador son publicos.
- Educacion y formacion en unidades: al exigir valores con unidades y pedir explicitamente la unidad de salida, el modelo produce trazabilidad del calculo en problemas cortos del mismo tipo.
- Integracion via API compatible con OpenAI (vLLM) en aplicaciones internas de ingenieria, con la advertencia de ejecutar el codigo generado en aislamiento sin red ni acceso a ficheros.

## Benchmarks y rendimiento

Precision en porcentaje, 1.000 problemas generados por fila, decodificacion greedy, modo sin thinking. El modelo es correcto si el valor y la unidad estan dentro del 1 % de la referencia (2 % en problemas combinados y en algunos de atmosfera). Entre parentesis, intervalo de confianza al 95 %.

| Problemas | Qwen3-1.7B, texto | Certiflight-1.7B, texto | Certiflight-1.7B-code | Qwen3-8B-FP8, codigo |
|---|---|---|---|---|
| 25 tipos entrenados, numeros nuevos | 16,3 | 74,4 | 98,1 (97,2-98,9) | 54,1 |
| 7 pares de formulas, nunca entrenados | 0,9 | 34,3 | 67,2 (64,3-70,1) | 24,8 |
| Cadenas de 3 o 4 formulas, nunca entrenadas | 0,3 | 23,8 | 84,6 (82,3-86,8) | 25,8 |
| 4 tipos reservados | 0,7 | 6,4 | 34,3 (31,4-37,3) | 20,0 |

En las filas de pares y cadenas, el 8B se evaluo sobre los primeros 500 problemas.

| 133 preguntas reales de examen (GATE), media de 8 muestras | Precision |
|---|---|
| Qwen3-1.7B, texto | 20,5 (15,2-26,0) |
| Certiflight-1.7B, texto | 21,8 (16,4-27,5) |
| Certiflight-1.7B-code | 15,0 (9,9-20,4) |
| Qwen3-8B-FP8, texto | 48,1 (41,2-55,3) |

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 3,5 GB de pesos mas memoria de activaciones y KV cache; con `--max-model-len 4096` cabe holgadamente en GPU de 16 GB. En cuantizacion de 4 bits, no probada oficialmente, la huella de pesos rondaria 1 GB.
- GPU recomendadas: el propio autor entreno en una RTX 5080 de 16 GB. Cualquier GPU consumer con 8 GB o mas (RTX 4070, 4080, 4090) es suficiente para inferencia en bf16. Para despliegues de mayor concurrencia, A100, H100 o L40S.
- Cabe en GPU consumer: si, desde 8 GB en bf16.
- Opciones de despliegue: vLLM (ejemplo oficial con `--served-model-name certiflight --max-model-len 4096 --generation-config vllm`), API compatible con OpenAI de vLLM, transformers en local. No se mencionan Ollama, llama.cpp ni TGI, aunque el tag `text-generation-inference` aparece en el Hub; el autor indica que no lo ha probado en otros formatos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque de salida | Precision en 25 tipos entrenados | Precision en GATE | Licencia | Estado |
|---|---|---|---|---|---|---|
| Qwen3-1.7B (base) | 1,7B | Texto | 16,3 % | 20,5 % | Apache 2.0 | Publico |
| Certiflight-1.7B (v1) | 1,7B | Texto | 74,4 % | 21,8 % | Apache 2.0 | Publico |
| Certiflight-1.7B-code (v2) | 1,7B | Programa Python | 98,1 % | 15,0 % | Apache 2.0 | Publico |
| Qwen3-8B-FP8 | 8B | Codigo o texto | 54,1 % (codigo) | 48,1 % (texto) | Apache 2.0 | Publico |

La comparativa se limita a los modelos incluidos en la evaluacion del autor. No se han publicado comparaciones con otros modelos especializados en ingenieria aeroespacial en la informacion disponible.

## Limitaciones y advertencias

- Las respuestas no estan verificadas y no deben usarse para diseno, certificacion, planificacion de vuelo ni operacion. Es un modelo de investigacion.
- En preguntas reales de examen (GATE), el 85 % de las respuestas son incorrectas, y tanto la version 1 como el modelo base sin entrenar obtienen mejores resultados.
- Las formulas fuera de los 25 tipos entrenados faltan en su mayoria; el modelo no lo advierte y genera un programa con la formula equivocada.
- Puede ser unanime y estar equivocado: con 8 de 8 muestras coincidiendo, el acierto es del 99 % en tipos entrenados y del 96 % en pares nuevos, pero en tres tipos reservados solo en 12 de 315 casos. El consenso no detecta problemas fuera del rango entrenado.
- Las combinaciones de formulas varian mucho: los pares nuevos oscilan entre el 1 % (alcance de helice a partir de una polar de arrastre) y el 100 % (velocidad de giro a partir del numero de Mach). En los cuatro tipos reservados, el 86 % procede de un solo tipo y algunas tasas son practicamente aleatorias.
- Nunca indica que falta un dato: ante una pregunta incompleta inventa un valor u omite el termino.
- Solo probado en ingles, con pocas formas de planteamiento por tipo y todos los valores proporcionados. Otras capacidades del modelo base pueden haberse degradado.
- No cuantizado ni probado en otros formatos; la version 1 perdio de 3 a 5 puntos con FP8 y GPTQ de 4 bits.
- El programa generado es una salida del modelo: debe ejecutarse aislado, sin red y sin acceso a ficheros. El entorno debe definir las constantes prometidas por el prompt (`g0`, `R`, `gamma`, `T0`, `p0`) y las funciones de `math`, o muchos programas fallaran.
- Es necesario usar el system prompt exacto de entrenamiento y desactivar el modo de pensamiento.
- Licencia Apache 2.0, la misma que el modelo base; no consta ninguna restriccion comercial adicional, pero la ausencia de verificacion de las respuestas hace inviable su uso en produccion sin revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Apheironn/Certiflight-1.7B-code
- Version 1 en Hugging Face: https://huggingface.co/Apheironn/Certiflight-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de codigo, generador de datos y verificador: https://github.com/Apheironn/certiflight
- Datasets en el Hub: https://huggingface.co/datasets/Apheironn/certiflight-v0 y https://huggingface.co/datasets/Apheironn/certiflight-composed
- Paper: no disponible en la informacion proporcionada.
- Demo: no disponible en la informacion proporcionada.
