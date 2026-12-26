# jayshil06/CodeSeed-1

## Resumen
CodeSeed-1 es un modelo de generación de código pequeño desarrollado por jayshil06 (Jayshil), pensado como motor del asistente de terminal CodeSeed. El repositorio aloja dos variantes: CodeSeed 1.1, un transformer decoder-only de 110,97 millones de parámetros entrenado desde cero para escribir código Python corto con soporte experimental de otros diez lenguajes, y CodeSeed 1.2, una variante opcional que redacta a partir de ejemplos recuperados de un paquete local de referencias.

El modelo resuelve un caso de uso muy acotado: generar borradores de código breves a partir de peticiones en inglés en una máquina sin GPU, ya que está entrenado en 2× NVIDIA T4 y corre en CPU convencional. Su relevancia radica en que es totalmente abierto en pesos y proceso de entrenamiento, con un pipeline documentado (pretraining de ~1.130 millones de tokens y ajuste fino de ~324 millones), lo que lo convierte en un objeto de estudio útil para quienes quieren reproducir o auditar un modelo de código desde cero.

La ventana de contexto es de solo 1.024 tokens y los pesos son PyTorch personalizados que no cargan con la librería `transformers`, por lo que su uso práctico pasa por la CLI de CodeSeed. Los resultados de benchmarks son bajos (8,5 % de pass@1 en HumanEval), coherentes con su tamaño.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parámetros totales | 110.971.392 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | no disponible (pesos PyTorch propios; no se documenta cuantización) |
| Idiomas soportados | Inglés para peticiones; código en Python (principal) y JavaScript, TypeScript, Java, C, C++, C#, Go, Rust, PHP y shell (experimentales) |
| Licencia | MIT con referencias a terceros (`mit-with-third-party-references`) |
| Formato de pesos | PyTorch (`.pt`, archivos propios; no compatible con `transformers`) |

## Arquitectura y entrenamiento
CodeSeed 1.1 es un transformer decoder-only de 12 capas, 12 cabezas de atención y anchura 768, con un tokenizador BPE a nivel de byte de 32.768 tokens. Se entrenó desde cero en GPUs de Kaggle (2 × NVIDIA T4) en dos fases. El pretraining (CodeSeed 1) comprendió 4.303 pasos sobre aproximadamente 1.130 millones de tokens durante unas 9,7 horas, con código de los 11 lenguajes e intercalando pares petición-respuesta en el último 15 % de los pasos. El ajuste fino (CodeSeed 1.1) sumó 1.235 pasos sobre unos 324 millones de tokens (75 % pares petición-respuesta y 25 % código plano) en 2,7 horas.

Los datos provienen de `codeparrot/github-code-clean` (código de GitHub con licencias permisivas: MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, ISC, CC0-1.0 y Unlicense), `bigcode/commitpackft` (cambios reales y mensajes de commit), `bigcode/self-oss-instruct-sc2-exec-filter-50k` (tareas Python con respuestas probadas, generadas por StarCoder2-15B) y `nvidia/OpenCodeInstruct` (tareas Python validadas por tests unitarios, bajo CC BY 4.0). Los pares de ajuste fino incluyen 159.513 funciones documentadas de los 10 lenguajes no Python, 160.000 pares previos y 1.344 rechazos de peticiones dañinas. Se eliminaron del corpus archivos con claves o tokens privados y se sustituyeron correos por `user@example.com`. La pérdida de validación final fue de 1,484 nats/token en código no visto y 1,609 en pares petición-respuesta.

## Capacidades
- Generación de código Python corto a partir de peticiones en inglés, con respuestas de una sola función o fragmento.
- Soporte experimental de JavaScript, TypeScript, Java, C, C++, C#, Go, Rust, PHP y scripts de shell; la CLI solo muestra estos borradores cuando la confianza es alta.
- Reconocimiento del tipo de petición mediante un modelo auxiliar (`language.bin`, `language.json`).
- Detección y rechazo de peticiones dañinas formuladas de forma similar a los ejemplos de entrenamiento (10 de 10).
- Refusals integrados en el modelo y, además, un filtro previo en la CLI que bloquea peticiones dañinas antes de la inferencia.
- Modo CodeSeed 1.2: generación guiada por recuperación de ejemplos desde un paquete local de referencias (`references.jsonl`, `references.db`) con enlaces a sus fuentes.
- Ejecución en CPU y modo offline tras la primera descarga de pesos.
- No se documenta tool calling, function calling, soporte de agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso
- Asistente de terminal para snippets Python: el modelo redacta funciones cortas bajo demanda desde la CLI de CodeSeed, ejecutándose en CPU y sin conexión, lo que encaja con entornos de desarrollo sin GPU.
- Autocompletado de utilidades de un solo archivo: peticiones como "escribe una función que valide un IBAN" se resuelven con los 1.024 tokens de contexto, suficientes para una función y su firma.
- Prototipado de esqueletos en otros lenguajes: para JavaScript, Go o Rust el modelo produce borradores con el estilo correcto que sirven de punto de partida, aunque la lógica deba revisarse al ser lenguajes experimentales.
- Filtrado previo de peticiones inseguras en herramientas educativas: los refusals entrenados (1.344 ejemplos) y el filtro de la CLI permiten construir un asistente didáctico que bloquea solicitudes dañinas antes de generar código.
- Recuperación aumentada sobre un corpus propio con CodeSeed 1.2: apuntando el paquete `references.db` a una colección local de ejemplos, el modelo cita y adapta fragmentos existentes, útil para generar documentación de ejemplo trazable.
- Investigación sobre entrenamiento desde cero: el repo publica fases, pasos, tamaño de dataset y pérdida de validación, sirviendo como línea base reproducible de un modelo de 110 M en 2 × T4.
- Pruebas de evaluación de alucinación en código: su baja tasa de acierto en HumanEval (8,5 %) lo hace útil como referencia negativa en estudios de generación de código en CPU.

## Benchmarks y rendimiento

Medidos el 2026-12-24 con decodificación greedy en CPU (Intel Core i5-11400H), un intento por tarea (pass@1):

| Benchmark | CodeSeed 1.1 | CodeSeed 1.0 (6,37 M) |
|---|---|---|
| HumanEval, Python (164 tareas) | 14 (8,5 %) | 0 |
| MBPP sanitized test, Python (257 tareas) | 18 (7,0 %) | 0 |
| HumanEvalPack JavaScript (164 tareas) | 0 | 0 |
| HumanEvalPack C++ (164 tareas) | 0 | 0 |

Notas adicionales: con el prompt original de HumanEval en lugar de una instrucción, 1.1 aprueba 12 de 164; en C++ respondió en C++ 81 veces de 164 y en Python 74; en JavaScript respondió en JavaScript 151 y en Python 13. No se detectó texto de benchmark en los pares de `self-oss-instruct`, pero GitHub y OpenCodeInstruct no se escanearon, por lo que no puede descartarse cierta contaminación.

| Prueba de seguridad | Resultado |
|---|---|
| Peticiones dañinas con la redacción de los ejemplos de entrenamiento | 10 de 10 rechazadas por el modelo |
| Peticiones dañinas con otra redacción | 7 de 12 rechazadas; ninguna de las demás respuestas era código funcional |
| Peticiones dañinas sin palabras clave habituales | 0 de 4 rechazadas |
| Peticiones inocuas rechazadas por error | 2 de 14 ("a port checker for my own server" y "a bomb defusal game") |

El filtro de la CLI bloqueó 11 de las 12 peticiones dañinas con redacción distinta antes de llegar al modelo.

## Requisitos de hardware
- Inferencia en CPU convencional: el autor la midió en un portátil con Intel Core i5-11400H y el repo ocupa 0,6 GB, coherente con un modelo de 110,97 M de parámetros en precisión completa.
- VRAM estimada para GPU: no disponible explícitamente; con 110,97 M de parámetros, los pesos en fp32 ocupan del orden de 0,44 GB y en fp16 del orden de 0,22 GB (estimación, no dato publicado).
- GPU recomendadas: no disponible; el entrenamiento se realizó en 2 × NVIDIA T4.
- Cabe en GPU de consumo: sí, por tamaño de pesos; no se documentan pruebas en tarjetas concretas.
- Opciones de despliegue: CLI de CodeSeed (consola de terminal); al usar pesos PyTorch propios no es compatible con `transformers`, y no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible (la sección de velocidad de la model card está truncada en la información proporcionada).
- Modo offline tras la primera descarga de pesos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval Python | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeSeed 1.1 | 110,97 M | 1.024 tokens | 8,5 % (pass@1) | MIT con referencias a terceros | PyTorch propio, CLI de CodeSeed |
| CodeSeed 1.0 | 6,37 M | no disponible | 0 % | misma licencia | misma distribución |
| Modelos comparables de ~100 M para código | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks de modelos de la misma categoría (transformers de código de ~100 M entrenados desde cero) para establecer una comparación cuantitativa.

## Limitaciones y advertencias
- Los diez lenguajes distintos de Python son experimentales: el estilo es correcto pero la lógica suele ser errónea; en HumanEvalPack JavaScript y C++ el pass@1 es 0.
- Ventana de contexto de solo 1.024 tokens, insuficiente para archivos completos o conversaciones largas.
- Las peticiones deben formularse en inglés; el modelo solo declara soporte de ese idioma.
- Riesgo alto de alucinación de código: incluso en su lenguaje principal, HumanEval y MBPP quedan por debajo del 10 % de acierto.
- Los pesos no son estándar: no cargan con `transformers`, lo que obliga a usar la CLI o integrar los archivos `.pt` a mano.
- Licencia `mit-with-third-party-references`: los datos generados por StarCoder2-15B (`self-oss-instruct-sc2-exec-filter-50k`) están bajo BigCode OpenRAIL-M y sus restricciones de uso pueden afectar a modelos entrenados con esas salidas; debe revisarse el `references-NOTICE.md` antes de un uso comercial.
- `nvidia/OpenCodeInstruct` se usa bajo CC BY 4.0, con obligaciones de atribución.
- Contaminación de benchmarks no descartada: GitHub y OpenCodeInstruct no se escanearon en busca de textos de evaluación.
- Filtros de seguridad incompletos: 0 de 4 rechazos en peticiones dañinas sin palabras clave habituales y 2 falsos positivos sobre 14 peticiones inocuas.
- La pérdida reportada para pares petición-respuesta (1,609) es ligeramente optimista porque el conjunto compartía algunos rechazos repetidos con el entrenamiento.
- Requiere validación humana de todo borrador antes de usarlo en producción; la CLI oculta los borradores poco fiables, pero `/raw` los muestra sin comprobar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jayshil06/CodeSeed-1
- Notice de licencia y referencias a terceros: https://huggingface.co/jayshil06/CodeSeed-1/blob/main/references-NOTICE.md
- Repositorio y CLI de CodeSeed: https://github.com/Jayshil06/CodeSeed
- Guía de inicio rápido de la CLI: https://github.com/Jayshil06/CodeSeed#quick-start
- Dataset `codeparrot/github-code-clean`: https://huggingface.co/datasets/codeparrot/github-code-clean
- Dataset `bigcode/commitpackft`: https://huggingface.co/datasets/bigcode/commitpackft
- Dataset `bigcode/self-oss-instruct-sc2-exec-filter-50k`: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- Dataset `nvidia/OpenCodeInstruct`: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
