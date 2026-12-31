# abooka8/ITER-5-Qwen3-4B-NeuralMemory-v17

## Resumen

ITER-5 Neural Memory 17 (NM17) es un sistema de investigacion neuro-simbolico construido sobre el modelo base Qwen3-4B de Alibaba. Lo desarrolla el usuario abooka8 y se publica en Hugging Face como un fine-tune de 4.028.091.225 parametros totales, de los cuales 4.022.468.096 corresponden al base congelado. Su objetivo no es mejorar el rendimiento general de Qwen3-4B, sino anadir memoria de trabajo explicita y aritmetica verificable para programas estructurados cortos y recuperacion de informacion dentro del propio prompt.

El modelo combina un parser gramatical acotado, una red aritmetica de columnas para cadenas decimales con signo y una cabeza lineal de intencion aritmetica bilingue (ingles/ruso) de 61.452 parametros que clasifica en 12 clases la operacion solicitada. La inferencia se realiza con codigo Python incluido en el repositorio, que verifica hashes de memoria y compatibilidad del tokenizador y utiliza el base Qwen3-4B descargado por separado.

Su relevancia es acotada y de investigacion: no reporta mejoras en benchmarks generales, pero si resultados casi perfectos en conjuntos sinteticos de memoria de trabajo, programas aritmeticos y sondas de paraphrasis, con una tasa de lecturas incorrectas controlada mediante guardas. La licencia Apache 2.0 y el soporte bilingue en y ru lo hacen accesible para experimentacion academica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida neuro-simbolica: base transformer Qwen3-4B congelada mas modulo de memoria de trabajo, parser gramatical y cabeza lineal de intencion (61.452 parametros) |
| Parametros totales | 4.028.091.225 (base congelada de 4.022.468.096 + 61.452 de cabeza + modulos auxiliares) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del base Qwen3-4B; el repositorio no la declara) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (libreria `custom`, tamano del repo 0.0 GB, base descargada aparte) |

## Arquitectura y entrenamiento

NM17 es un sistema neuro-simbolico que envuelve a Qwen3-4B congelado. El flujo de inferencia parsea el texto de entrada con una gramatica acotada y sustituye operandos por placeholders. Una cabeza lineal de 12 clases lee dos estados ocultos de la ultima capa del modelo congelado y predice la operacion solicitada: cambio con signo, distancia, suma, resta en cualquiera de los dos ordenes, multiplicacion, minimo, maximo, magnitud, cuadrado, suma duplicada o rechazo. Esta cabeza se ajusto con Ridge over 155 plantillas escritas a mano con variantes de mayusculas, 310 entradas en total. La ruta de decision comprueba numero de operandos, indicios admisibles, puntuacion y margen; el margen y la confianza aritmetica son diagnosticos separados y no probabilidades calibradas.

La parte aritmetica usa una red de columnas para cadenas decimales con signo y control de flujo determinista. En NM17 se anaden division entera `//`, resto con signo `%`, division integral exacta `/`, potencias `**` con exponentes de 0 a 63, `abs`, `min`, `max` y `gcd(x, y)`, con convenciones de signo de Python. La division por cero, cocientes fraccionarios en `/`, sintaxis no soportada y valores intermedios excesivos provocan abstencion. Tambien se anade direccionamiento explicito de clave frente a nodo en cadenas (`chain_scope` con valores `auto`, `keys` y `nodes`) y una politica opcional `restricted_reads` desactivada por defecto. El motor no ejecuta el texto: solo lo parsea.

No se documentan el volumen de tokens de entrenamiento ni el uso de RLHF o DPO. El desarrollo incluyo ajuste de un filtro temporal, una guarda contra instrucciones y operandos ausentes, y pesos de clasificador congelados durante esas iteraciones.

## Capacidades

- Memoria de trabajo en el prompt: recuperacion y manipulacion de variables y registros definidos dentro de la propia entrada.
- Aritmetica decimal con signo: suma, resta, multiplicacion, minimo, maximo, magnitud, cuadrado, suma duplicada, `gcd`, potencias de exponente 0 a 63, division entera, resto y division exacta.
- Programas estructurados cortos con asignaciones, operaciones encadenadas y `print`.
- Comprension de peticiones de operacion en ingles y ruso mediante cabeza lineal de intencion aritmetica.
- Direccionamiento de cadenas de transiciones con distincion entre claves explicitas y nodos, con opciones `keys`, `nodes` y `auto`.
- Abstencion controlada y caida a generacion ordinaria de Qwen3-4B cuando el modulo de memoria no decide.
- Diagnosticos separados de margen y confianza aritmetica.
- Politica opcional `restricted_reads` para bloquear lecturas laterales, historias de localizacion con pronombres y expresiones logicas desnudas.
- No se describe soporte de tool calling, function calling, agentes, multi-step reasoning general, vision ni audio.

## Casos de uso

- Automatizacion de calculos en hojas de calculo o scripts: interpretar instrucciones en lenguaje natural como «mint = mint ** 2 // 10» y devolver el valor calculado sin ejecutar texto arbitrario, gracias al parser y a las operaciones enteras con convenciones de Python.
- Asistentes para ajustes de inventario o contabilidad con seguimiento de variables dentro del prompt: el sistema mantiene registros explicitos y responde preguntas de incremento o distancia entre valores iniciales y actuales.
- Verificacion de ejercicios de aritmetica entera: division con signo, resto y `gcd` deterministas permiten usarlo como evaluador de respuestas numericas cortas en ingles o ruso.
- Investigacion en neuro-simbolico: la separacion entre cabeza de intencion, parser y red de columnas facilita ablaciones reproducibles con hashes de entradas y resultados por plantilla en `evaluation.json`.
- Depuracion de prompts de recuperacion local: `m.read(prompt, {})` permite inspeccionar solo la memoria antes de generar, util para estudiar fallos de direccionamiento clave/nodo.
- Pruebas de robustez multilingu e: las sondas en ingles y ruso miden falsas lecturas de memoria y abstenciones, lo que sirve para comparar politicas de rechazo conservadoras.
- Experimentos sobre interpretacion de instrucciones con operandos: la ruta comprueba indicios y operandos ausentes y abstiene antes de actuar, util como componente de un pipeline de validacion previo a un modelo mayor.

## Benchmarks y rendimiento

Resultados reportados en la informacion del autor (solo tareas sinteticas de memoria de trabajo; no indican mejoras en benchmarks generales):

| Nueva tarea en NM17 | NM16 | NM17 |
|---|---:|---:|
| Desarrollo de lenguaje, 22 plantillas x 30 trazas | 0/660 | 660/660 |
| Aritmetica nueva y programas mixtos | 0/2.600 | 2.600/2.600 |
| Lecturas de memoria en controles de desarrollo | 0/2.360 | 0/2.360 |
| Sonda de paraphrasis de NM16 | 250/400 | 400/400 |
| Test de transferencia separado, 24 plantillas | 0/480 | 440/480 |

| Evaluacion heredada | NM16 | NM17 por defecto |
|---|---:|---:|
| Exactitud historica | 7.160/7.180 | 7.165/7.180 |
| Lecturas de control historicas | 64/2.657 | 64/2.657 |
| Positivos decimales y multi-paso de NM16 | 2.500/2.500 | 2.500/2.500 |
| Positivos de dos operandos de NM15 | 800/800 | 800/800 |
| Algo y Transfer | 672/672 y 240/240 | 672/672 y 240/240 |

Notas del autor sobre las cifras: la primera ejecucion de lenguaje de NM17 dio 630/660 y se ajusto un filtro temporal durante el desarrollo; en la prueba de transferencia de 480 preguntas fallo 40; una guarda posterior redujo las lecturas sobre sus 200 controles de 40 a cero y el resultado previo a la guarda se conserva. En una sonda final no vista (16 plantillas positivas y 10 de control, 20 trazas cada una) NM17 respondio correctamente 260/320, fallo 60 y leyo memoria en 20/200 controles; todas esas falsas lecturas provenian de una peticion en ruso preguntando por que era necesaria la multiplicacion. El numero efectivo de formulaciones distintas es pequeno. Dos ejemplos de salida del demo: 1437 para el programa con `mint = 125; mint = mint ** 2 // 10` y 1562 para el cambio solicitado (1562 menos 125). No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estandar similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona cifra exacta. El modelo base Qwen3-4B en precision completa requiere del orden de 8 GB de pesos; a 16 bits, unos 8 GB adicionales de overhead de activaciones y cache segun contexto. Los 61.452 parametros de la cabeza son despreciables.
- Entorno validado por el autor: Linux, Python 3.12, PyTorch 2.14.1, Transformers 5.27.1 y una Tesla V100 de 32 GB.
- GPU recomendadas: no hay tabla publicada; la unica configuracion verificada es V100 32 GB. Por tamano del base, GPU de clase A100 40 GB, H100 o RTX 4090 24 GB serian suficientes en precision completa, pero no esta confirmado en la informacion.
- Cabe en consumer GPU: probablemente si en GPU de 16-24 GB con el base descargado aparte; no hay confirmacion ni datos de cuantizacion.
- Opciones de despliegue: inferencia mediante el codigo Python incluido (`memory8.load("cuda:0")`, `generate_text`, `read`) y el script `demo.py`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y el repo es de libreria `custom`.
- Latencia y throughput: no disponibles. Se menciona que el modo codicioso de memoria emite la respuesta calculada hasta el limite de tokens y que el forward pass solo afecta al primer token.
- Para uso offline, definir `NM14_BASE_DIR` apuntando al snapshot de Qwen3-4B fijado en `config_manifest.json`; el cargador verifica hashes de memoria y compatibilidad del tokenizador, y cada version del modelo debe usar su propia cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas sinteticas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NM17 (este) | 4.028.091.225 totales (base congelada) | No disponible | 660/660 lenguaje, 2.600/2.600 aritmetica nueva, 440/480 transferencia | Apache 2.0 | Hugging Face, codigo Python incluido |
| NM16 | No disponible (mismo base Qwen3-4B) | No disponible | 0/660, 0/2.600, 250/400 en sonda de paraphrasis | Apache 2.0 | Hugging Face (`abooka8/ITER-5-Qwen3-4B-NeuralMemory-v16`) |
| Qwen/Qwen3-4B | 4.022.468.096 | No disponible en la informacion | Base congelada; sin mejoras generales reportadas | No disponible en la informacion | Hugging Face |

No hay comparacion con modelos neuro-simbolicos o de memoria de trabajo de terceros en la informacion disponible.

## Limitaciones y advertencias

- Los resultados son sobre pruebas sinteticas de memoria de trabajo y no establecen mejoras en benchmarks generales; el autor lo advierte explicitamente.
- Cobertura linguistica incompleta: la sonda final mostro 20 falsas lecturas concentradas en una unica peticion rusa, y el numero efectivo de formulaciones distintas es pequeno.
- Riesgo de falsas lecturas de memoria en controles (20/200 en la sonda final; 64/2.657 en el historico) y de respuestas incorrectas fuera de las 12 clases de intencion.
- El margen y la confianza aritmetica no son probabilidades calibradas de comprension; no deben usarse como umbrales con garantia.
- El parser no ejecuta texto y solo admite gramatica acotada; operaciones no soportadas y valores intermedios excesivos fuerzan abstencion, con caida a generacion ordinaria de Qwen3-4B que puede no contener el calculo.
- La politica `restricted_reads` sacrifica respuestas validas y esta desactivada por defecto.
- Licencia Apache 2.0 del conjunto, pero el base Qwen3-4B se descarga por separado y hay que revisar su licencia para uso comercial.
- El repositorio tiene tamano 0.0 GB y la libreria es `custom`; el modelo no es directamente cargable con pipelines estandar sin el codigo incluido.
- Se requiere entorno especifico (en particular Transformers 5.27.1 y Python 3.12) y caches separadas por version para evitar incompatibilidades.
- Al ser un modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta, la madurez y el mantenimiento son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abooka8/ITER-5-Qwen3-4B-NeuralMemory-v17
- Version anterior NM16: https://huggingface.co/abooka8/ITER-5-Qwen3-4B-NeuralMemory-v16
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
