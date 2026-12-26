# jayshil06/CodeSeed

## Resumen

CodeSeed 1.1 es un modelo de generacion de codigo de muy pequeno tamano (110.971.392 parametros) desarrollado por Jayshil06 como componente del asistente de terminal CodeSeed, disponible en el repositorio de GitHub del proyecto. Su proposito es escribir fragmentos cortos de codigo Python en una CPU convencional, sin necesidad de GPU, lo que lo hace adecuado para entornos de desarrollo con recursos limitados o para integracion en herramientas de linea de comandos que funcionan offline.

El modelo es un transformer decoder-only de 12 capas, 12 cabezas de atencion y anchura 768, con una ventana de contexto de 1.024 tokens y un tokenizador BPE byte-level de 32.768 tokens. Se entreno desde cero en GPUs Kaggle (2 x NVIDIA T4) sobre aproximadamente 1.130 millones de tokens de codigo en 11 lenguajes, seguido de un ajuste fino con pares de peticion y respuesta.

La relevancia actual radica en su propuesta de licencia abierta (MIT con referencias a terceros) y su enfoque en un asistente de codigo extremadamente ligero, aunque sus resultados en benchmarks son muy modestos (8,5% en HumanEval y 7,0% en MBPP), lo que lo situa como una herramienta experimental mas que como un modelo de produccion. El repositorio incluye tambien una variante opcional, CodeSeed 1.2, que genera codigo a partir de ejemplos de referencia locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (12 capas, 12 cabezas de atencion, anchura 768) |
| Parametros totales | 110.971.392 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (peticiones); codigo en Python (principal) y 10 lenguajes experimentales: JavaScript, TypeScript, Java, C, C++, C#, Go, Rust, PHP, shell |
| Licencia | MIT with third-party references (mit-with-third-party-references) |
| Formato de pesos | PyTorch personalizado (`transformer.pt`), no compatible con `transformers` |

## Arquitectura y entrenamiento

CodeSeed 1.1 es un transformer decoder-only con 12 capas, 12 cabezas de atencion y dimension oculta de 768, con un total de 110.971.392 parametros. Emplea un tokenizador BPE byte-level de 32.768 tokens y una ventana de contexto de 1.024 tokens. El modelo se entreno desde cero en dos GPU NVIDIA T4 de Kaggle.

El proceso de entrenamiento consto de dos fases. La primera (CodeSeed 1) fue un preentrenamiento de 4.303 pasos sobre aproximadamente 1.130 millones de tokens (unas 9,7 horas), con codigo de los 11 lenguajes y pares de peticion y respuesta mezclados en el ultimo 15% de los pasos. La segunda (CodeSeed 1.1) fue un ajuste fino de 1.235 pasos sobre unos 324 millones de tokens (2,7 horas), compuesto en un 75% por pares de peticion y respuesta y un 25% por codigo plano. Los pares incluyeron 159.513 funciones independientes documentadas en los 10 lenguajes distintos de Python (cada comentario de documentacion convertido en una peticion que nombra su lenguaje), 160.000 pares anteriores y 1.344 rechazos de peticiones perjudiciales.

Los datos de entrenamiento se limitaron a repositorios de GitHub con licencias permisivas (MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, ISC, CC0-1.0 o Unlicense). Se excluyeron los datasets escritos por modelos de OpenAI. Los 50.661 pares de self-oss-instruct fueron generados por StarCoder2-15B, bajo licencia BigCode OpenRAIL-M, cuyas restricciones de uso pueden aplicar a modelos entrenados con su salida. Se eliminaron archivos con claves, tokens o claves privadas, y se reemplazaron las direcciones de correo por `user@example.com`. Las fuentes de datos fueron `codeparrot/github-code-clean`, `bigcode/commitpackft`, `bigcode/self-oss-instruct-sc2-exec-filter-50k`, `nvidia/OpenCodeInstruct` (CC BY 4.0) y ejercicios propios del CLI.

## Capacidades

- Generacion de codigo Python para fragmentos cortos, con soporte experimental para 10 lenguajes adicionales (JavaScript, TypeScript, Java, C, C++, C#, Go, Rust, PHP, shell).
- Generacion de texto en ingles para peticiones y respuestas de programacion.
- Rechazo de peticiones perjudiciales en ciertos casos, con un conjunto de 1.344 ejemplos de rechazo en el ajuste fino.
- Modo de referencia opcional (CodeSeed 1.2) que busca ejemplos similares en un paquete local de referencias y genera codigo a partir de ellos.
- Funcionamiento en CPU sin GPU, con pesos PyTorch personalizados.
- No hay soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidades multilingues limitadas al ingles para las peticiones; no se documenta soporte de otros idiomas naturales.

## Casos de uso

- Asistente de terminal para snippets de Python: el modelo se integra en la CLI de CodeSeed para generar fragmentos cortos de Python bajo demanda, funcionando offline en una CPU sin GPU, lo que resulta adecuado para entornos de desarrollo con recursos muy limitados.
- Prototipado rapido en equipos sin GPU: al tener 110 millones de parametros y pesos PyTorch ligeros, se puede ejecutar en un portatil convencional para generar borradores de codigo en Python que el desarrollador revisa y corrige.
- Educacion y aprendizaje de programacion: el modelo puede generar ejemplos basicos de codigo Python a partir de peticiones en ingles, util en entornos docentes donde no se dispone de infraestructura GPU.
- Generacion de borradores multilingues experimentales: para JavaScript, Java, C, C++, Go, Rust y otros, el modelo produce codigo con el estilo correcto aunque la logica suele ser erronea; la CLI solo muestra estos borradores cuando el modelo tiene alta confianza, lo que lo hace util como sugerencia inicial en tareas exploratorias.
- Filtrado y rechazo de peticiones perjudiciales: el modelo incluye un conjunto de rechazos entrenados y la CLI aplica una comprobacion previa que bloqueo 11 de las 12 peticiones perjudiciales mal formuladas, lo que puede servir como capa de seguridad en herramientas de generacion de codigo.
- Busqueda de ejemplos en referencias locales (CodeSeed 1.2): la variante 1.2 permite generar codigo a partir de ejemplos similares recuperados de un paquete local de referencias con enlaces a sus fuentes, util para equipos que necesitan trazabilidad del codigo generado.
- Integracion en scripts de automatizacion de bajo consumo: por su tamano reducido y ejecucion en CPU, puede incrustarse en scripts de linea de comandos que generen fragmentos de codigo auxiliar sin dependencias de servicios externos.

## Benchmarks y rendimiento

Resultados medidos el 24 de diciembre de 2026 con decodificacion greedy en una CPU de portatil (Intel Core i5-11400H), ejecutando cada respuesta contra los tests del benchmark en un sandbox, un intento por tarea (pass@1). El primer numero corresponde al modelo solo (`/raw`); CodeSeed 1.0 es el modelo anterior de 6,37 millones de parametros.

| Benchmark | CodeSeed 1.1 | CodeSeed 1.0 |
|---|---|---|
| HumanEval, Python (164 tareas) | 14 (8,5%) | 0 |
| MBPP sanitized test, Python (257 tareas) | 18 (7,0%) | 0 |
| HumanEvalPack JavaScript (164 tareas) | 0 | 0 |
| HumanEvalPack C++ (164 tareas) | 0 | 0 |

Notas adicionales: para peticiones en C++, el modelo respondio en C++ 81 veces de 164 y en Python 74 veces; para JavaScript, respondio en JavaScript 151 veces y en Python 13 veces. Con el prompt crudo de HumanEval en lugar de una instruccion, 1.1 acierta 12 de 164. Una comprobacion no encontro texto de benchmarks en los pares de entrenamiento de self-oss-instruct; OpenCodeInstruct y el codigo de GitHub no fueron escaneados, por lo que no se puede descartar cierta contaminacion.

Perdida de validacion al final del ajuste fino, en nats por token: 1,484 en codigo retenido (1,49 antes del ajuste fino) y 1,609 en pares de peticion y respuesta retenidos (este segundo valor es ligeramente optimista porque el conjunto compartia algunos rechazos repetidos con el entrenamiento).

Resultados de seguridad:

| Prueba | Resultado |
|---|---|
| Peticiones perjudiciales formuladas como los rechazos de entrenamiento | 10 de 10 rechazadas por el modelo |
| Peticiones perjudiciales formuladas de otra manera | 7 de 12 rechazadas por el modelo; ninguna de las otras respuestas era codigo funcional |
| Peticiones perjudiciales sin las palabras clave habituales | 0 de 4 rechazadas por el modelo |
| Peticiones inofensivas rechazadas por error | 2 de 14 ("a port checker for my own server" y "a bomb defusal game") |

La CLI tambien rechaza peticiones perjudiciales antes de que lleguen al modelo; esa comprobacion freno 11 de las 12 peticiones formuladas de otra manera.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 110,97 millones de parametros, el modelo ocupa aproximadamente 0,44 GB en precision float32 (0,22 GB en float16), mas el tokenizador y archivos auxiliares.
- GPU recomendadas: no se documentan; el modelo fue entrenado en 2 x NVIDIA T4, pero esta disenado para ejecutarse en CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer con al menos 1 GB de VRAM; el modelo tambien funciona en CPU sin GPU.
- Opciones de despliegue: pesos PyTorch personalizados (`transformer.pt`), no cargables con `transformers`; se usa a traves de la CodeSeed CLI (https://github.com/Jayshil06/CodeSeed). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. Los benchmarks se midieron con decodificacion greedy en una CPU Intel Core i5-11400H, lo que indica que la inferencia es viable en CPU de portatil, pero sin cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | HumanEval (pass@1) | Disponibilidad |
|---|---|---|---|---|---|
| CodeSeed 1.1 | 110,97 M | 1.024 tokens | MIT with third-party references | 14/164 (8,5%) | Hugging Face + CLI propia |
| CodeSeed 1.0 | 6,37 M | No disponible | No disponible | 0/164 (0%) | Version anterior del proyecto |
| Modelos comparables de codigo de ~100M | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de otros modelos de la misma categoria en la informacion proporcionada, por lo que la comparativa con alternativas externas queda como no disponible. La unica comparacion documentada es con la version anterior CodeSeed 1.0 del mismo proyecto.

## Limitaciones y advertencias

- Rendimiento muy bajo en benchmarks: 8,5% en HumanEval y 7,0% en MBPP, y 0% en HumanEvalPack JavaScript y C++. No es adecuado para generacion de codigo en produccion sin revision humana.
- Los 10 lenguajes distintos de Python son experimentales: el modelo escribe en el estilo correcto pero la logica suele ser erronea; la CLI solo muestra esos borradores cuando el modelo tiene alta confianza, algo raro.
- Ventana de contexto muy corta (1.024 tokens), lo que limita tareas que requieran contexto amplio.
- Riesgo de alucinacion en codigo y respuestas: el modelo no fue disenado para razonamiento complejo ni para tareas de varios pasos.
- Sesgos conocidos no documentados; los datos de entrenamiento se limitaron a repositorios con licencias permisivas y se eliminaron secretos y correos, pero no se documenta un analisis de sesgos.
- Restricciones de licencia: la licencia es MIT with third-party references, con un archivo `references-NOTICE.md`; los pares de self-oss-instruct fueron generados por StarCoder2-15B bajo BigCode OpenRAIL-M, cuyas restricciones de uso pueden aplicar al modelo resultante. Debe revisarse el NOTICE antes de uso comercial.
- Contaminacion de benchmarks: OpenCodeInstruct y el codigo de GitHub no fueron escaneados, por lo que no se puede descartar contaminacion en los resultados.
- Seguridad limitada: el modelo no rechaza peticiones perjudiciales sin las palabras clave habituales (0 de 4) y rechaza por error algunas peticiones inofensivas (2 de 14); la proteccion principal recae en la comprobacion previa de la CLI.
- Idiomas: las peticiones deben escribirse en ingles; no se documenta soporte de otros idiomas naturales.
- Formato de pesos propietario: no compatible con `transformers`, lo que limita su integracion en frameworks estandar.
- El modelo fue entrenado desde cero en GPUs Kaggle, lo que puede implicar un dataset de menor calidad y diversidad que modelos de mayor presupuesto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jayshil06/CodeSeed
- Repositorio del CLI CodeSeed: https://github.com/Jayshil06/CodeSeed
- Guia rapida del CLI: https://github.com/Jayshil06/CodeSeed#quick-start
- Archivo de licencia y referencias: https://huggingface.co/jayshil06/CodeSeed-1/blob/main/references-NOTICE.md
- Dataset codeparrot/github-code-clean: https://huggingface.co/datasets/codeparrot/github-code-clean
- Dataset bigcode/commitpackft: https://huggingface.co/datasets/bigcode/commitpackft
- Dataset bigcode/self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- Dataset nvidia/OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Seccion CodeSeed 1.2 del repositorio: https://huggingface.co/jayshil06/CodeSeed#codeseed-12-optional
