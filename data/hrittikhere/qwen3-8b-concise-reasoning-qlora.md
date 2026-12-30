# hrittikhere/qwen3-8b-concise-reasoning-qlora

## Resumen

`hrittikhere/qwen3-8b-concise-reasoning-qlora` es un adaptador LoRA entrenado con QLoRA sobre el modelo base `Qwen/Qwen3-8B`, publicado por el usuario hrittikhere. Su objetivo concreto es reducir el numero de tokens generados al resolver problemas de matematicas verificables sin perder precision en la respuesta final. El adaptador se entrena sobre trayectorias de razonamiento que son la mas corta verificada como correcta por Math-Verify para cada uno de 2.000 problemas del dataset `open-r1/OpenR1-Math-220k`.

El resultado principal, medido en MATH-500 con un limite de 8.192 tokens de salida, es una reduccion del 37,7 % en tokens generados por intento frente al modelo base con prompt estandar (intervalo del 95 %: 35,3 a 40,1), con una precision no inferior a 3 puntos (+8,5 puntos, intervalo +6,0 a +11,1). Esa ventaja de precision proviene en gran parte del limite de tokens: el modelo base agoto el presupuesto en el 17,5 % de los intentos frente al 6,7 % del adaptador. Cuando ambos modelos terminan, la precision es practicamente identica.

Es relevante ahora porque cuantifica de forma rigurosa el compromiso entre coste de inferencia (tokens generados) y precision en tareas de razonamiento matematico, un eje critico para desplegar modelos con modo de razonamiento extendido en produccion. El adaptador ocupa solo 0,2 GB y se aplica sobre el base en 4 bits NF4, por lo que es facil de evaluar y comparar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3-8B; LoRA de rango 16, alpha 32, dropout 0,05, en todas las capas lineales, sin bias |
| Parametros totales | 43.646.976 parametros entrenables en el adaptador; parametros del modelo base no disponibles en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | QLoRA con base en 4 bits NF4, doble cuantizacion y computo en BF16; el adaptador se aplica sobre esa base cuantizada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), libreria peft; tamano del repo 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre `Qwen/Qwen3-8B` en la revision `b968826d9c46dd6066d109eabc6255188de91218`. La base se carga en 4 bits NF4 con doble cuantizacion y computo en BF16, con los pesos base congelados. La configuracion LoRA usa rango 16, alpha 32, dropout 0,05 y se aplica a todas las capas lineales sin bias, lo que da 43.646.976 parametros entrenables.

Los datos de entrenamiento son 2.000 problemas de `open-r1/OpenR1-Math-220k`. Para cada problema, el objetivo es la trayectoria de razonamiento mas corta que Math-Verify confirma como correcta, de modo que el modelo aprende a llegar a la respuesta verificable con menos pasos intermedios. No se indica en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El estudio reporta un unico entrenamiento y no mide la variacion entre semillas.

## Capacidades

- Generacion de texto con modo de razonamiento extendido (etiquetas think), heredado de Qwen3-8B y activado en la evaluacion con `enable_thinking=True`.
- Resolucion de problemas de matematicas de competicion con respuesta final verificable en formato `\boxed{}`.
- Razonamiento paso a paso conciso: el adaptador reduce la longitud de la cadena de razonamiento manteniendo la precision.
- Instrucciones de un unico turno de usuario con el formato: texto del problema, linea en blanco y la instruccion "Please reason step by step, and put your final answer within `\boxed{}`".
- Generacion de texto general y capacidades del modelo base Qwen3-8B (no evaluadas de forma especifica en este adaptador).
- Soporte de tool calling, agentes y multi-step reasoning: no disponible como capacidad verificada en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado; no se evaluan otros idiomas.
- Capacidades especiales: no se reportan vision, audio ni otras modalidades.

## Casos de uso

- Evaluacion de eficiencia en inferencia de razonamiento: el adaptador sirve para comparar coste en tokens frente a precision en pipelines de investigacion sobre modelos con modo de pensamiento, usando MATH-500 y Math-Verify como banco controlado.
- Generacion de soluciones matematicas con presupuesto de tokens limitado: en escenarios donde la salida esta acotada (por ejemplo, 8.192 tokens), el adaptador reduce los intentos que agotan el limite del 17,5 % al 6,7 %.
- Tutoria matematica automatizada: el adaptador produce explicaciones paso a paso mas breves, lo que reduce la latencia percibida y el coste por consulta en un asistente educativo de problemas de competicion.
- Reduccion de coste en APIs de razonamiento: con una reduccion del 37,7 % de tokens por intento, se puede bajar el gasto de inferencia en tareas de matematicas verificables sin perder el objetivo de no inferioridad a 3 puntos.
- Generacion de datos sinteticos de razonamiento corto: el adaptador puede usarse para producir trayectorias concisas etiquetadas mediante Math-Verify, utiles como dataset de destilacion para modelos mas pequenos.
- Prototipado y pruebas de integracion con PEFT: al ser un adaptador de 0,2 GB sobre una base cuantizada en 4 bits, permite experimentar con QLoRA y el formato safetensors en entornos de investigacion con recursos limitados.
- Verificacion en CI de cambios de prompt o de adaptador: el protocolo de evaluacion (dos semillas por problema, temperatura 0,6, top-k 20, top-p 0,95, maximo 8.192 tokens nuevos) es reproducible y encaja en un pipeline de validacion automatica.

## Benchmarks y rendimiento

Evaluacion en MATH-500 con 500 problemas, dos semillas por problema (1.000 intentos por brazo), modo de pensamiento activado, temperatura 0,6, top-k 20, top-p 0,95 y maximo 8.192 tokens nuevos. Se cuentan todos los tokens generados, incluido el bloque de pensamiento; un intento que agota el limite o no produce respuesta verificable cuenta como incorrecto.

| Brazo | Precision (intervalo 95 %) | Tokens de salida medios | Mediana | Tokens por respuesta correcta | Agoto el limite | Termino con respuesta incorrecta |
|---|---|---|---|---|---|---|
| A: modelo base, prompt estandar | 82,2 % (79,0 a 85,3) | 4.362 | 3.610 | 5.306 | 17,5 % | 0,3 % |
| B: modelo base, prompt conciso | 87,9 % (85,3 a 90,4) | 3.265 | 2.217 | 3.715 | 11,2 % | 0,9 % |
| C: adaptador entrenado sobre trayectoria correcta aleatoria | 89,1 % (86,6 a 91,5) | 2.997 | 2.057 | 3.364 | 9,0 % | 1,9 % |
| D: este adaptador | 90,7 % (88,5 a 92,8) | 2.717 | 1.845 | 2.996 | 6,7 % | 2,6 % |

Comparaciones reportadas en el analisis congelado (`results/test/report.json`):

| Comparacion | Diferencia de precision (IC 95 %) | Reduccion de tokens (IC 95 %) |
|---|---|---|
| D frente a A | +8,5 puntos (+6,0 a +11,1), no inferior a 3 puntos | 37,7 % (35,3 a 40,1) |
| D frente a B | +2,8 puntos (+0,8 a +4,9), no inferior a 3 puntos | 16,8 % (14,1 a 19,3) |
| D frente a C | +1,6 puntos (-0,1 a +3,4), no inferior a 3 puntos | 9,3 % (6,8 a 11,8) |

En los 813 intentos en que ninguno de los dos modelos se corto, el modelo base fue correcto en 810 y el adaptador en 805, con un 44,4 % menos de tokens por parte del adaptador (conteo posterior al test, fuera del analisis congelado).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El modelo base se carga en 4 bits NF4 con doble cuantizacion; el adaptador ocupa 0,2 GB y los parametros entrenables son 43,6 millones.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no verificada en la informacion proporcionada. El uso de base en 4 bits NF4 y `device_map="auto"` sugiere que puede ejecutarse en GPU con memoria suficiente para un modelo de 8.000 millones de parametros cuantizado en 4 bits.
- Opciones de despliegue: la liberia declarada es `peft` con `transformers` y `BitsAndBytesConfig`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en tokens por segundo. La evaluacion reporta tokens de salida medios (2.717 por intento con el adaptador frente a 4.362 del base con prompt estandar), mediana de 1.845 frente a 3.610 y tokens por respuesta correcta de 2.996 frente a 5.306.
- Flujo de carga documentado: base en 4 bits NF4 con `load_in_4bit=True`, `bnb_4bit_quant_type="nf4"`, `bnb_4bit_use_double_quant=True`, `bnb_4bit_compute_dtype=torch.bfloat16`, `device_map="auto"`, y encima `PeftModel.from_pretrained`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Precision MATH-500 (limite 8.192) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este adaptador + Qwen3-8B | LoRA QLoRA 4 bits sobre base de 8B | 43,6 M entrenables; base no disponible | No disponible | 90,7 % en MATH-500 (86,6 a 91,5 para la variante C) | Apache 2.0 | Hugging Face, repo de 0,2 GB |
| Qwen/Qwen3-8B (base, prompt estandar) | Transformer 8B | No disponible en la informacion | No disponible | 82,2 % en MATH-500 (79,0 a 85,3) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B con prompt conciso | Transformer 8B | No disponible en la informacion | No disponible | 87,9 % en MATH-500 (85,3 a 90,4) | Apache 2.0 | Hugging Face |
| Adaptador C (trayectoria correcta aleatoria) | LoRA QLoRA sobre Qwen3-8B | No disponible | No disponible | 89,1 % en MATH-500 (86,6 a 91,5) | No disponible | No disponible como modelo independiente |

Comparativa en tokens: el adaptador genera 2.717 tokens de salida medios frente a 4.362 del base con prompt estandar y 3.265 con prompt conciso. En tokens por respuesta correcta: 2.996 frente a 5.306 y 3.715 respectivamente. No se dispone de comparativas con otros modelos de razonamiento de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La ganancia de precision solo es valida con un presupuesto de salida de 8.192 tokens. Con un limite mayor no se probo, y el modelo base terminaria mas problemas, por lo que la ventaja de precision del adaptador se reduciria o invertiria.
- Donde ambos modelos terminan, la precision es practicamente igual: en los 813 intentos sin corte, el base fue correcto en 810 y el adaptador en 805.
- El adaptador termina con respuesta incorrecta con mas frecuencia: 2,6 % de los intentos frente al 0,3 % del modelo base.
- Gran parte de la mejora la consigue ya un prompt conciso: pedir razonamiento corto al modelo base reduce un 25,1 % los tokens sin entrenamiento; frente a ese prompt, el adaptador ahorra un 16,8 % adicional.
- Entrenamiento unico: no se midio la variacion entre semillas de entrenamiento.
- Solo matematicas: no se midio nada fuera de problemas de competicion con respuesta final verificable.
- Idioma: solo ingles declarado; el comportamiento en castellano u otros idiomas no esta verificado.
- Formato de uso fijado a un turno de usuario con instruccion concreta y respuesta final en `\boxed{}`; desviaciones en el formato de prompt no se evaluaron.
- La libreria y el flujo de carga requieren `peft`, `transformers` y `bitsandbytes`; el snippet documentado no fue el exacto usado en el estudio, que empleo su propio bucle de decodificacion en `src/generate.py`.
- No se documentan sesgos conocidos, comportamiento con tool calling ni rendimiento fuera de tareas matematicas.
- Licencia Apache 2.0 declarada en la model card y en los metadatos de la ficha de Hugging Face; no consta ninguna restriccion adicional para uso comercial en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hrittikhere/qwen3-8b-concise-reasoning-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B (revision `b968826d9c46dd6066d109eabc6255188de91218`)
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Paper o blog del modelo: no disponible en la informacion proporcionada
- Repositorio de codigo del estudio: no disponible como URL en la informacion proporcionada (se menciona internamente `src/generate.py` y `results/test/report.json`)
- Demos: no disponible en la informacion proporcionada
