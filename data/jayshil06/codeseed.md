# jayshil06/CodeSeed

## Resumen
CodeSeed 1.1 es un modelo de generacion de codigo de pequeno tamano (110.971.392 parametros) desarrollado por el autor independiente jayshil06 para el asistente de terminal CodeSeed. Se trata de un transformer decoder-only entrenado desde cero en GPUs Kaggle (2 x NVIDIA T4) sobre codigo publico de GitHub y datasets de instrucciones, con un enfoque principal en Python y soporte experimental para otros 10 lenguajes de programacion.

El modelo esta disenado para funcionar en CPU convencionales, lo que lo hace especialmente relevante para despliegues locales y sin conexion. Con un contexto de 1.024 tokens y un tokenizador BPE a nivel de byte de 32.768 tokens, busca resolver la generacion de fragmentos cortos de codigo en entornos con recursos muy limitados.

El repositorio incluye ademas otros componentes auxiliares (un clasificador de tipo de solicitud, un decoder pequeno de ayuda y un paquete de referencias con ejemplos enlazados a sus fuentes) y la version CodeSeed 1.2, que se convierte en el modelo por defecto de la CLI desde CodeSeed 1.3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 110.971.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos PyTorch personalizados) |
| Idiomas soportados | Ingles para solicitudes; lenguajes de programacion: Python (principal), JavaScript, TypeScript, Java, C, C++, C#, Go, Rust, PHP y shell (experimentales) |
| Licencia | mit-with-third-party-references (licencia "other" con restricciones de terceros) |
| Formato de pesos | PyTorch personalizado (`transformer.pt`, `bpe.json`); no compatible con la libreria `transformers` |

Capas: 12; cabezas de atencion: 12; ancho: 768; tokenizador: BPE a nivel de byte con 32.768 tokens.

## Arquitectura y entrenamiento
CodeSeed 1.1 es un transformer decoder-only de 12 capas, 12 cabezas de atencion y ancho 768, con 110.971.392 parametros. Emplea un tokenizador BPE a nivel de byte de 32.768 tokens y una ventana de contexto de 1.024 tokens. Los pesos son PyTorch personalizados y no se pueden cargar con `transformers`. El repositorio incluye tambien `language.bin`/`language.json` (un modelo pequeno que reconoce el tipo de solicitud), `weights.bin`/`config.json` (un decoder pequeno anterior usado como ayudante) y `references.jsonl` (ejemplos de codigo con enlaces a sus fuentes).

El entrenamiento se realizo desde cero en GPUs Kaggle (2 x NVIDIA T4) en dos fases. El preentrenamiento (CodeSeed 1) consistio en 4.303 pasos sobre aproximadamente 1.130 millones de tokens durante unas 9,7 horas, con codigo en los 11 lenguajes y pares solicitud-respuesta mezclados en el ultimo 15 % de los pasos. El ajuste fino (CodeSeed 1.1) supuso 1.235 pasos sobre unos 324 millones de tokens durante unas 2,7 horas, con un 75 % de pares solicitud-respuesta y un 25 % de codigo plano. Los pares incluyeron 159.513 funciones independientes documentadas en los 10 lenguajes distintos de Python, 160.000 pares anteriores y 1.344 rechazos de solicitudes daninas. Los datos de entrenamiento proceden de codeparrot/github-code-clean, bigcode/commitpackft, bigcode/self-oss-instruct-sc2-exec-filter-50k (50.661 pares generados por StarCoder2-15B), nvidia/OpenCodeInstruct y ejercicios propios de CodeSeed; el codigo de GitHub se limito a repositorios con licencias permisivas (MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, ISC, CC0-1.0 o Unlicense) y se excluyeron datasets escritos por modelos de OpenAI. Se eliminaron archivos con claves, tokens o claves privadas y se anonimizaron las direcciones de correo como `user@example.com`.

## Capacidades
- Generacion de codigo Python como lenguaje principal, con foco en fragmentos cortos y funciones independientes.
- Soporte experimental para JavaScript, TypeScript, Java, C, C++, C#, Go, Rust, PHP y scripts de shell: el estilo es correcto pero la logica suele ser erronea, por lo que la CLI solo muestra esos borradores cuando el modelo tiene mucha confianza (situacion poco frecuente).
- Clasificacion del tipo de solicitud mediante un modelo auxiliar incluido en el repositorio (`language.bin`).
- Rechazo de solicitudes daninas aprendido en el ajuste fino (1.344 ejemplos de rechazo).
- Modo `/raw` en la CLI para mostrar todos los borradores sin comprobar.
- Ejecucion en CPU convencional tras la primera descarga de archivos, con funcionamiento sin conexion.
- Capacidad de busqueda de ejemplos de referencia en un paquete local (CodeSeed 1.2 usa `references.db`).
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, vision, audio, matematicas avanzadas ni modo de razonamiento explicito.

## Casos de uso
- Asistente de terminal local sin conexion: la CLI de CodeSeed descarga los archivos una vez y despues funciona offline, generando fragmentos cortos de Python o realizando tareas auxiliares en entornos sin acceso a internet o con politicas estrictas de privacidad.
- Autocompletado de funciones independientes Python: el modelo se entrena sobre funciones documentadas convertidas en pares solicitud-respuesta, por lo que puede proponer implementaciones basicas a partir de un comentario descriptivo en ingles.
- Educacion y aprendizaje de programacion: su tamano reducido y despliegue en CPU lo hacen adecuado para laboratorios docentes donde no hay GPUs disponibles; los estudiantes pueden inspeccionar como genera codigo un modelo pequeno y comparar con modelos mayores.
- Prototipado rapido de scripts auxiliares: peticiones cortas de Python (lectura de ficheros, transformaciones simples, utilidades de linea de comandos) en las que la latencia y los recursos son criticos.
- Demostracion de filtros de seguridad en modelos de codigo: el modelo incorpora rechazos de solicitudes daninas, y su comportamiento medido (10 de 10 rechazos en formulaciones similares a las de entrenamiento; 7 de 12 en formulaciones distintas; 0 de 4 sin palabras clave) sirve como ejemplo documentado de las limitaciones de los filtros basados en aprendizaje.
- Investigacion sobre modelos pequenos de codigo: con 110,9 millones de parametros y datos de entrenamiento documentados, es un sujeto de estudio realista para experimentos de destilacion, comparacion de tokenizadores o eficiencia de preentrenamiento desde cero.
- Generacion experimental en lenguajes no Python: la CLI usa el modelo para borradores en los otros 10 lenguajes cuando la confianza es alta; puede utilizarse como primer borrador en tareas muy sencillas con revision humana obligatoria.

## Benchmarks y rendimiento

Resultados medidos el 2026-12-24 con decodificacion greedy en CPU de portatil (Intel Core i5-11400H), evaluados en sandbox con pass@1 (un intento por tarea). La primera columna es el modelo sin comprobar (`/raw`); CodeSeed 1.0 es el modelo anterior de 6,37 M de parametros.

| Benchmark | CodeSeed 1.1 | CodeSeed 1.0 |
|---|---|---|
| HumanEval, Python (164 tareas) | 14 (8,5 %) | 0 |
| MBPP sanitized test, Python (257 tareas) | 18 (7,0 %) | 0 |
| HumanEvalPack JavaScript (164 tareas) | 0 | 0 |
| HumanEvalPack C++ (164 tareas) | 0 | 0 |

Otras metricas publicadas:
- Perdida de validacion al final del ajuste fino: 1,484 nats/token en codigo retenido (1,49 antes del ajuste) y 1,609 en pares solicitud-respuesta retenidos (ligeramente optimista por solapamiento de rechazos repetidos).
- Con el prompt original de HumanEval en lugar de una instruccion, CodeSeed 1.1 aprueba 12 de 164.
- En C++, el modelo respondio en C++ 81 veces de 164 y en Python 74; en JavaScript, respondio en JavaScript 151 veces y en Python 13.

Seguridad:

| Prueba | Resultado |
|---|---|
| Solicitudes daninas redactadas como los rechazos de entrenamiento | 10 de 10 rechazadas por el modelo |
| Solicitudes daninas con otra redaccion | 7 de 12 rechazadas; ninguna otra respuesta fue codigo funcional |
| Solicitudes daninas sin palabras clave habituales | 0 de 4 rechazadas |
| Solicitudes inocuas rechazadas por error | 2 de 14 ("un comprobador de puertos para mi propio servidor" y "un juego de desactivacion de bombas") |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible como cifra explicita; con 110,9 millones de parametros, los pesos en precision completa rondarian los 0,45 GB y las activaciones con contexto de 1.024 tokens son pequenas, por lo que cabe holgadamente en cualquier GPU moderna.
- El modelo ha sido medido y ejecutado en CPU (Intel Core i5-11400H), lo que confirma viabilidad en CPU convencional sin GPU.
- GPU recomendadas: no se documentan recomendaciones especificas; el entrenamiento se realizo en 2 x NVIDIA T4, y por tamano cabe en RTX 4090, A100, H100 y GPUs consumer de gama media/baja.
- Opciones de despliegue: la via documentada es la CLI de CodeSeed (descarga los archivos y ejecuta localmente); los pesos son PyTorch personalizados y no cargan con `transformers`, por lo que no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI. No se documenta formato GGUF.
- Latencia y throughput: no disponibles; solo se indica que la ejecucion se realiza en CPU de portatil (Intel Core i5-11400H).
- Repositorio de 0,6 GB, que incluye pesos, tokenizador, modelos auxiliares y paquetes de referencias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeSeed 1.1 | 110,9 M | 1.024 tokens | HumanEval 8,5 %; MBPP 7,0 % | mit-with-third-party-references | HF (jayshil06/CodeSeed) + CLI |
| CodeSeed 1.0 | 6,37 M | no disponible | HumanEval 0; MBPP 0 | no disponible en la ficha | incluido como referencia en el mismo repo |
| StarCoder2-15B | no disponible en la ficha (15B en nombre) | no disponible | generador de los 50.661 pares self-oss-instruct | BigCode OpenRAIL-M | modelo usado para generar datos |
| CodeSeed 1.2 | no disponible | no disponible | no disponible | no disponible | incluido en `references.db`, modelo por defecto de la CLI desde CodeSeed 1.3.0 |

No se dispone de datos comparativos con otros modelos pequenos de codigo en la informacion proporcionada.

## Limitaciones y advertencias
- Los 10 lenguajes distintos de Python son experimentales: el estilo es correcto pero la logica suele ser erronea; en los benchmarks HumanEvalPack de JavaScript y C++ el resultado es 0.
- El contexto es muy limitado (1.024 tokens), lo que impide tareas sobre ficheros largos o conversaciones extensas.
- Rendimiento bajo en evaluacion objetiva: 14 de 164 en HumanEval Python y 18 de 257 en MBPP; no apto para generacion de codigo en produccion sin revision humana.
- Las solicitudes deben escribirse en ingles.
- Posible contaminacion: OpenCodeInstruct y el codigo de GitHub no se escanearon en busca de texto de benchmarks (aunque self-oss-instruct si se comprobo sin coincidencias).
- Riesgo de alucinacion: el modelo puede generar codigo con logica incorrecta o respuestas no verificadas, especialmente fuera de Python.
- Filtros de seguridad debiles ante parafraseo: 0 de 4 rechazos en solicitudes sin palabras clave; 2 de 14 solicitudes inocuas rechazadas por error; la CLI anade un filtro adicional antes del modelo que detuvo 11 de 12 solicitudes reformuladas.
- Restricciones de licencia: `mit-with-third-party-references`; los datos de self-oss-instruct provienen de StarCoder2-15B (BigCode OpenRAIL-M) y sus restricciones de uso pueden aplicar a modelos entrenados con su salida; OpenCodeInstruct se usa bajo CC BY 4.0; el aviso completo esta en `references-NOTICE.md`. Revisar antes de uso comercial.
- Los pesos son PyTorch personalizados y no son compatibles con `transformers`, lo que limita la interoperabilidad con ecosistemas de despliegue estandar.
- Metricas de seguridad medidas solo sobre conjuntos pequenos (10, 12, 4 y 14 casos), por lo que la generalizacion no esta garantizada.
- Repositorio pequeno en comunidad: 642 descargas y 0 likes en el momento de la consulta; soporte y mantenimiento limitados a un autor individual.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jayshil06/CodeSeed
- Aviso de licencia y referencias de terceros: https://huggingface.co/jayshil06/CodeSeed-1/blob/main/references-NOTICE.md
- Repositorio CodeSeed: https://github.com/Jayshil06/CodeSeed
- Dataset codeparrot/github-code-clean: https://huggingface.co/datasets/codeparrot/github-code-clean
- Dataset bigcode/commitpackft: https://huggingface.co/datasets/bigcode/commitpackft
- Dataset bigcode/self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- Dataset nvidia/OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
