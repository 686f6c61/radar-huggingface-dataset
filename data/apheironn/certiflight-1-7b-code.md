# Apheironn/Certiflight-1.7B-code

## Resumen

Certiflight-1.7B-code es un ajuste fino de Qwen/Qwen3-1.7B desarrollado por Apheironn, orientado a resolver calculos cortos de ingenieria aeroespacial escribiendolos como un programa en Python. Cubre atmosfera ISA, aerodinamica, actuaciones de aeronave, estructuras y propulsion por cohete, con unidades del sistema internacional y del sistema imperial. El modelo devuelve un plan breve y un unico programa; al ejecutarlo se imprime la respuesta con el formato `ANSWER: 12.4 kN`.

Se trata de la version 2 de la serie Certiflight, con 1.720.574.976 parametros y una longitud de contexto recomendada de 4096 tokens en el ejemplo de despliegue con vLLM. Su relevancia radica en el planteamiento: en lugar de calcular en texto, delega el calculo en codigo ejecutable, lo que permite verificar la respuesta ejecutando el programa. El entrenamiento combino destilacion de programas generados por Qwen3-8B-FP8 y GRPO sobre problemas con verifier automatico.

Es un modelo de investigacion. El propio autor advierte que sus respuestas no estan verificadas y no deben usarse para diseno, certificacion, planificacion de vuelo ni operacion. En 133 preguntas reales de examen (GATE) la precision es del 15,0 %, inferior a la del modelo base en modo texto (20,5 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B) con ajuste LoRA r=32 |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens en el ejemplo de despliegue con vLLM; no se especifica el maximo nativo |
| Tipos de cuantizacion | No disponible (el autor indica que no esta cuantizado ni probado en otros formatos) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only denso de 1,72 mil millones de parametros. El post-entrenamiento se realizo en dos fases con LoRA de rango 32. La primera fase consistio en destilacion sobre programas: 8.030 problemas de entrenamiento cuyas soluciones habia aceptado el verifier, reescritos como programas Python por Qwen3-8B-FP8 y ejecutados y comprobados de nuevo. Las soluciones provenian del modelo de 8B y de un modelo intermedio en texto del mismo proyecto. Se entrenaron 2 epochs desde Qwen3-1.7B.

La segunda fase aplico GRPO sobre 7.200 problemas adicionales, la mitad de una sola formula y la mitad combinando dos formulas (14 pares), con 8 programas por problema y 450 pasos, manteniendo LoRA r=32. La recompensa es 1 si la respuesta impresa pasa el verifier, con pequenas penalizaciones por salida ilegible. El modelo se entreno ademas para operar en modo no-thinking con un system prompt especifico (`code_si`), y el repositorio incluye un MCP server que muestrea 8 programas e informa de cuantos coinciden.

## Capacidades

- Resolucion de calculos de ingenieria aeroespacial en 25 tipos de problema entrenados: atmosfera ISA, aerodinamica, actuaciones, estructuras y propulsion.
- Generacion de un plan breve y un unico programa Python que, al ejecutarse, imprime la respuesta con formato `ANSWER: ...`.
- Manejo de unidades SI e imperiales, siempre que el usuario indique valores con unidades y la unidad de salida deseada.
- Modo no-thinking obligatorio en el uso recomendado (`enable_thinking: False` en el chat template).
- Combinacion de dos formulas (14 pares entrenados), con precision del 84,6 % en cadenas de 3 o 4 formulas nunca vistas.
- La model card no documenta tool calling nativo, agentes generales, vision ni audio.

## Casos de uso

- Comprobacion automatizada de calculos de actuaciones: el modelo escribe un programa que calcula, por ejemplo, velocidad de perdida o alcance a partir de una polar de arrastre; el programa se ejecuta en sandbox y la respuesta queda trazada con su codigo fuente.
- Generacion de scripts de calculo para pipelines internos de ingenieria: integrable via endpoint compatible con OpenAI (vLLM) para convertir enunciados en scripts ejecutables con unidades verificadas.
- Formacion y evaluacion de estudiantes de ingenieria aeroespacial: el modelo produce un plan y un programa que el alumno puede leer, ejecutar y corregir, dado que el razonamiento queda expuesto en codigo.
- Validacion por consenso en el MCP server: muestrear 8 programas y contar coincidencias; en tipos entrenados la unanimidad 8/8 acierta en el 99 % de los casos.
- Prototipado de calculadoras sectoriales: generar funciones Python reproducibles para atmosfera ISA, delta-v de maniobras, velocidad de giro o alcance Breguet, que luego se revisan manualmente.
- Pruebas de investigacion sobre distillation y GRPO con verifier: el modelo, su generador de datos y el verifier son publicos en el repositorio de GitHub del autor.

## Benchmarks y rendimiento

Precision en %, 1.000 problemas generados por fila, decodificacion greedy, modo no-thinking. Una respuesta es correcta si valor y unidad estan dentro del 1 % de la referencia (2 % en combinados y algunos problemas de atmosfera). Entre parentesis, intervalo de confianza al 95 %.

| Problemas | Qwen3-1.7B, texto | Certiflight-1.7B, texto | Este modelo | Qwen3-8B-FP8, codigo |
|---|---|---|---|---|
| 25 tipos entrenados, numeros nuevos | 16,3 | 74,4 | 98,1 (97,2–98,9) | 54,1 |
| 7 pares de formulas nunca entrenados | 0,9 | 34,3 | 67,2 (64,3–70,1) | 24,8 |
| Cadenas de 3 o 4 formulas nunca entrenadas | 0,3 | 23,8 | 84,6 (82,3–86,8) | 25,8 |
| 4 tipos retenidos | 0,7 | 6,4 | 34,3 (31,4–37,3) | 20,0 |

Los 25 tipos entrenados en otras formas (500 problemas por fila):

| Formulacion | Certiflight-1.7B, texto | Este modelo | Qwen3-8B-FP8, codigo |
|---|---|---|---|
| Formulados como en entrenamiento | 73,4 | 98,4 | 53,4 |
| Con valores irrelevantes anadidos | 67,2 | 91,8 | 50,4 |
| Reformulados | 64,8 | 76,4 | 50,4 |
| Invertidos: se da el resultado y se pide una entrada | 56,4 | 62,4 | 48,2 |

133 preguntas reales de examen (GATE), media de 8 muestras:

| Modelo | Precision |
|---|---|
| Qwen3-1.7B, texto | 20,5 (15,2–26,0) |
| Certiflight-1.7B, texto | 21,8 (16,4–27,5) |
| Este modelo | 15,0 (9,9–20,4) |
| Qwen3-8B-FP8, texto | 48,1 (41,2–55,3) |

## Requisitos de hardware

- El checkpoint en safetensors ocupa 3,5 GB; en fp16/bfloat16 se necesita aproximadamente esa cifra de VRAM mas overhead de activaciones y KV cache, que con contexto de 4096 es reducido al tratarse de un modelo de 1,7B.
- Cabe en GPU de consumo: RTX 4090, RTX 4080/4070 y tarjetas con 8 GB o mas en fp16; con cuantizacion a 4 bits cabria en 6 GB, aunque el autor no ha probado formatos cuantizados y advierte de que la version 1 perdio de 3 a 5 puntos con FP8 y GPTQ 4-bit.
- GPU de centro de datos recomendadas: A100, H100, L40S o L4; tambien funciona en ellas con la configuracion de vLLM indicada.
- Despliegue: vLLM con `--max-model-len 4096 --generation-config vllm`, endpoint compatible con OpenAI, y libreria `transformers`. La model card no menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en tipos entrenados | Enfoque | Licencia |
|---|---|---|---|---|---|
| Certiflight-1.7B-code (este) | 1,72B | 4096 (ejemplo vLLM) | 98,1 % (numeros nuevos) | Programa Python ejecutable | Apache 2.0 |
| Certiflight-1.7B (v1) | 1,72B | No disponible | 74,4 % | Calculo en texto | Apache 2.0 |
| Qwen3-1.7B (base) | 1,72B | No disponible | 16,3 % | Generacion de texto general | Apache 2.0 |
| Qwen3-8B-FP8 (modo codigo) | 8B | No disponible | 54,1 % | Programa Python, mas generalista | Apache 2.0 (segun modelo base) |

En las 133 preguntas reales de examen GATE, Qwen3-8B-FP8 en texto (48,1 %) supera ampliamente a este modelo (15,0 %), lo que ilustra el sacrificio de generalidad a cambio de especializacion.

## Limitaciones y advertencias

- Las respuestas no estan verificadas y el autor prohibe explicitamente su uso para diseno, certificacion, planificacion de vuelo u operacion.
- Precision del 85 % de respuestas incorrectas en preguntas reales de examen; el modelo base sin entrenar obtiene mejor resultado ahi.
- La habilidad depende en parte de la redaccion: al reformular las preguntas la precision baja del 98 % al 76 %, y al invertirlas al 62 %; el caso "altitud a partir de una densidad del aire dada" obtiene 0 de 20.
- Fuera de los 25 tipos entrenados el modelo no avisa: escribe un programa con una formula incorrecta en lugar de declarar que no sabe.
- Puede ser unanime y estar equivocado: 8 de 8 muestras coincidentes aciertan en el 99 % de los casos en tipos entrenados y en el 96 % en pares nuevos, pero solo en 12 de 315 en tres tipos retenidos.
- Numerosos pares nuevos tienen precision entre el 1 % y el 7 %; el grueso del 34,3 % en tipos retenidos proviene de un unico caso (Breguet a Mach dado, 86 %).
- Nunca indica que falta un dato: ante una pregunta incompleta, inventa un valor o lo omite.
- Solo probado en ingles; otras capacidades del modelo base pueden haberse degradado.
- El programa generado es salida del modelo: debe ejecutarse siempre en aislamiento sin red ni acceso a ficheros. Las utilidades `run_code` del proyecto definen las constantes (`g0`, `R`, `gamma`, `T0`, `p0`) que el prompt promete.
- Requiere el system prompt exacto de entrenamiento y el modo thinking desactivado; usarlo de otra forma degrada resultados.
- No hay cuantizaciones probadas ni resultados con FP8 o 4-bit en este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Apheironn/Certiflight-1.7B-code
- Version 1: https://huggingface.co/Apheironn/Certiflight-1.7B
- Repositorio GitHub (codigo, generador de datos, verifier, informes): https://github.com/Apheironn/certiflight
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento v0: https://huggingface.co/datasets/Apheironn/certiflight-v0
- Dataset compuesto: https://huggingface.co/datasets/Apheironn/certiflight-composed
