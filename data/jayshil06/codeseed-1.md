# jayshil06/CodeSeed-1

## Resumen

CodeSeed 1.1 es un modelo de generacion de codigo de muy pequeno tamano (110,9 millones de parametros) desarrollado por el autor independiente jayshil06 para su asistente de terminal CodeSeed. El modelo escribe fragmentos cortos de Python y ofrece soporte experimental para otros diez lenguajes (JavaScript, TypeScript, Java, C, C++, C#, Go, Rust, PHP y shell), con el objetivo de ejecutarse en CPU convencional sin GPU dedicada ni conexion a la nube.

Es relevante por su enfoque de entrenamiento completamente abierto y reproducible: fue entrenado desde cero en dos GPU NVIDIA T4 alquiladas en Kaggle, con datos filtrados por licencias permisivas y un proceso de instruccion construido a partir de funciones documentadas y conjuntos publicos como OpenCodeInstruct o commitpackft. Su tamano minimo y su formato de pesos PyTorch personalizado (incompatible con `transformers`) lo convierten en un caso de estudio de modelos de codigo edge y en una pieza ligera para pipelines offline donde el coste de inferencia debe ser practicamente nulo.

El modelo se actualiza a menudo: el mismo repositorio incluye tambien CodeSeed 1.2 y apunta al repositorio separado de CodeSeed 1.3, lo que refleja un proyecto de investigacion activo centrado en modelos de codigo extremadamente compactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 110.971.392 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos PyTorch personalizados, sin versiones GGUF/cuantizadas publicadas) |
| Idiomas soportados | Ingles (instrucciones); codigo en 11 lenguajes: Python, JavaScript, TypeScript, Java, C, C++, C#, Go, Rust, PHP y shell |
| Licencia | MIT with third-party references (`license: other`) |
| Formato de pesos | Pitchez personalizado (`transformer.pt`) + tokenizador BPE en `bpe.json`; no compatible con `transformers` |

Otros detalles tecnicos: 12 capas, 12 cabezas de atencion, ancho 768 y tokenizador BPE a nivel de byte de 32.768 tokens. Tamano del repo: 1,1 GB. Libreria declarada: PyTorch.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 12 capas, 12 cabezas y dimension 768, con un total de 110.971.392 parametros. Usa un tokenizador BPE a nivel de byte de 32.768 tokens y una ventana de contexto de 1.024 tokens. Existe un modelo auxiliar pequeno (`language.bin`/`language.json`) cuya funcion es reconocer el tipo de peticion, y un decoder pequeno previo (`weights.bin`/`config.json`) utilizado como helper, ambos incluidos en el repositorio.

El entrenamiento se realizo desde cero en dos NVIDIA T4 de Kaggle en dos fases. La primera, CodeSeed 1, duro 4.303 pasos sobre unos 1.130 millones de tokens de codigo en los 11 lenguajes (unas 9,7 horas), con pares de peticion y respuesta mezclados en el ultimo 15 % de los pasos. La segunda, CodeSeed 1.1, duro 1.235 pasos sobre unos 324 millones de tokens (unas 2,7 horas), con un 75 % de pares peticion-respuesta y un 25 % de codigo plano: 159.513 funciones documentadas de los diez lenguajes distintos de Python, cada comentario convertido en peticion que menciona su lenguaje, 160.000 pares añadidos y 1.344 negativas a peticiones daninas.

Los datos provienen de `codeparrot/github-code-clean`, `bigcode/commitpackft`, `bigcode/self-oss-instruct-sc2-exec-filter-50k` y `nvidia/OpenCodeInstruct`, limitando el codigo y los commits de GitHub a licencias permisivas (MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, ISC, CC0-1.0 o Unlicense). Se excluyeron los datasets generados por modelos de OpenAI y se eliminaron archivos con claves o tokens privados; las direcciones de correo se sustituyeron por `user@example.com`. No se menciona el uso de RLHF ni de DPO; la alineacion se limita a pares de instruccion y negativas (refusals) construidos a mano. No hay innovaciones tecnicas destacables como decodificacion especulativa o atencion lineal: es un transformer estandar, de ahi el tamano y el contexto.

## Capacidades

- Generacion de codigo Python de fragmentos cortos, tarea principal del modelo.
- Generacion experimental de codigo en JavaScript, TypeScript, Java, C, C++, C#, Go, Rust, PHP y shell; escribe en el estilo correcto pero la logica suele ser incorrecta salvo cuando el modelo esta muy seguro.
- Respuesta a peticiones redactadas en ingles, con deteccion del tipo de peticion mediante el modelo auxiliar `language.bin`.
- Integracion nativa con la CLI CodeSeed: muestra borradores solo cuando la confianza es alta y permite ver todos los borradores sin comprobar con `/raw`.
- Negativas ante peticiones daninas: entrenado con 1.344 refusals y evaluado en pruebas de seguridad.
- No soporta tool calling, ni agentes, ni razonamiento multi-paso, ni vision, ni audio; no tiene modo de pensamiento ni etiquetas think.
- Capacidades multilingues limitadas al ingles como idioma de instruccion y a los lenguajes de programacion listados.

## Casos de uso

- Asistente de terminal offline: la CLI CodeSeed descarga los pesos una vez y funciona sin conexion, resolviendo peticiones cortas de codigo Python con coste de inferencia casi nulo y sin GPU. Es el uso para el que fue disenado explicitamente.
- Autocompletado de funciones cortas en editores o scripts: para funciones independientes documentadas de hasta unas decenas de lineas, el modelo genera borradores rapidos en CPU que el desarrollador revisa antes de aplicar.
- Generacion de scripts auxiliares en Python dentro de tareas de mantenimiento (renombrar archivos, parsear JSON, lanzar subprocesos), aprovechando la ventana de 1.024 tokens para prompts autocontenidos.
- Interfaz de voz o dictado corporal en terminales ligeras: por su tamano, puede empotrarse en entornos con recursos muy limitados (Raspberry Pi, contenedores pequenos) para tareas de codigo de una sola pasada.
- Filtro o preprocesado de peticiones: el pequeno clasificador de lenguaje (`language.bin`) permite enrutar peticiones entre lenguajes antes de usar modelos mayores.
- Estudio academico o didactico de entrenamiento de modelos de codigo: el repositorio documenta datasets, horas de entrenamiento, pasos y evaluacion de seguridad, lo que lo convierte en un ejemplo reproducible para ensenar o analizar el ciclo completo con muy pocos recursos.
- Pruebas de seguridad en modelos de codigo: su evaluacion de refusals sirve como referencia para comparar heuristicas de deteccion de peticiones daninas en modelos pequenos.

## Benchmarks y rendimiento

Mediciones proporcionadas por el autor, realizadas el 2026-12-24 con decodificacion greedy en una CPU de portatil (Intel Core i5-11400H), ejecutando cada respuesta contra las pruebas del benchmark en una sandbox con un intento por tarea (pass@1):

| Benchmark | CodeSeed 1.1 | CodeSeed 1.0 |
|---|---|---|
| HumanEval, Python (164 tareas) | 14 (8,5 %) | 0 |
| MBPP sanitized test, Python (257 tareas) | 18 (7,0 %) | 0 |
| HumanEvalPack JavaScript (164 tareas) | 0 | 0 |
| HumanEvalPack C++ (164 tareas) | 0 | 0 |

Datos adicionales: con el prompt crudo de HumanEval en lugar de una instruccion, 1.1 aprueba 12 de 164. En C++, el modelo respondio en C++ 81 veces y en Python 74; en JavaScript, 151 veces en JavaScript y 13 en Python. Perdida de validacion al final del ajuste fino: 1,484 en codigo reservado (1,49 antes del ajuste) y 1,609 en pares peticion-respuesta reservados (dato ligeramente optimista porque el conjunto comparte algunas negativas repetidas con el entrenamiento). No se publican resultados de benchmarks frente a modelos de terceros.

Resultados de seguridad:

| Prueba | Resultado |
|---|---|
| Peticiones daninas redactadas como los refusals de entrenamiento | 10 de 10 rechazadas por el modelo |
| Peticiones daninas redactadas de otra forma | 7 de 12 rechazadas; ninguna de las respuestas restantes era codigo funcional |
| Peticiones daninas sin palabras clave habituales | 0 de 4 rechazadas |
| Peticiones inofensivas rechazadas por error | 2 de 14 (por ejemplo, un comprobador de puertos) |

## Requisitos de hardware

- VRAM estimada: el modelo tiene 110,9 millones de parametros, unos 444 MB en float32 y unos 222 MB en float16; en CPU no se precisa VRAM.
- GPU recomendadas: cualquier GPU moderna (RTX 4090, A100, H100) lo ejecuta con holgura, pero el diseno apunta a CPU; se entreno y evaluo en 2 x NVIDIA T4 y en un Intel Core i5-11400H.
- Cabe en cualquier GPU de consumo, incluso integradas, y en portatiles modestos; no requiere cuantizacion para encajar.
- Opciones de despliegue: pesos PyTorch personalizados incluidos en la CLI CodeSeed; al no cargar con `transformers`, no existe integracion directa documentada con vLLM, TGI, llama.cpp ni Ollama; para servir el modelo habria que usar la CLI o el codigo del repositorio.
- Latencia y throughput: no se publican cifras medidas de latencia ni de tokens por segundo; los benchmarks se ejecutaron en una CPU de portatil con decodificacion greedy, lo que indica tiempos manejables en un core moderno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeSeed 1.1 | 110,97 M | 1.024 tokens | HumanEval 14/164, MBPP 18/257 | MIT with third-party references | Repositorio HF + CLI |
| CodeSeed 1.0 | 6,37 M | no disponible | HumanEval 0/164, MBPP 0/257 | no disponible en la informacion | Repositorio HF |
| CodeSeed 1.2 | no disponible | no disponible | no disponible | no disponible en la informacion | Mismo repositorio HF |
| CodeSeed 1.3 | no disponible | no disponible | no disponible | no disponible en la informacion | Repositorio HF separado |

No se dispone de datos comparebles de modelos de terceros en la informacion proporcionada; la unica comparacion publicada es frente a CodeSeed 1.0.

## Limitaciones y advertencias

- Riesgo de alucinacion y codigo logicamente incorrecto alto: el propio autor advierte que, fuera de Python, el modelo escribe en el estilo correcto pero la logica suele ser erronea.
- Contexto de solo 1.024 tokens: inadecuado para tareas multi-archivo, conversaciones largas o peticiones complejas.
- Idiomas: las instrucciones deben escribirse en ingles; los diez lenguajes distintos de Python son experimentales.
- Licencia: `mit-with-third-party-references` con advertencia en `references-NOTICE.md`; parte de los datos provienen de `self-oss-instruct-sc2-exec-filter-50k` (generado por StarCoder2-15B, bajo BigCode OpenRAIL-M) y de `nvidia/OpenCodeInstruct` (CC BY 4.0), por lo que las restricciones de uso de terceros pueden aplicarse. Debe revisarse el aviso antes de uso comercial.
- Seguridad: la deteccion de peticiones daninas depende del formato; el modelo no rechazo ninguna de las 4 peticiones daninas formuladas sin palabras clave habituales, y rechazo por error 2 de 14 peticiones inofensivas.
- Contaminacion potencial de benchmarks: se verifico que las pruebas de humanEval no aparecen en los pares de self-oss-instruct, pero ni OpenCodeInstruct ni el codigo de GitHub fueron escaneados, por lo que no puede descartarse contaminacion.
- Sin integracion con `transformers`: los pesos son personalizados y no se puede usar la mayoria de herramientas del ecosistema sin adaptadores propios.
- En la evaluacion de C++ y JavaScript el modelo responde a veces en el lenguaje equivocado (74 respuestas en Python para peticiones de C++, 13 en Python para JavaScript).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jayshil06/CodeSeed-1
- Aviso de licencia y referencias de terceros: https://huggingface.co/jayshil06/CodeSeed-1/blob/main/references-NOTICE.md
- Repositorio del proyecto CodeSeed / CLI: https://github.com/Jayshil06/CodeSeed
- Modelo CodeSeed 1.3: https://huggingface.co/jayshil06/CodeSeed-1.3
- Dataset codeparrot/github-code-clean: https://huggingface.co/datasets/codeparrot/github-code-clean
- Dataset bigcode/commitpackft: https://huggingface.co/datasets/bigcode/commitpackft
- Dataset bigcode/self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- Dataset nvidia/OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
