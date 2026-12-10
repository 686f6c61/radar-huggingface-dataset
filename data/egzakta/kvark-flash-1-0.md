# Egzakta/Kvark-Flash-1.0

## Resumen

KVARK Flash 1.0 es un "serving recipe" (receta de servicio) publicado por Egzakta AI Lab que se coloca como proxy compatible con la API de OpenAI delante de DeepSeek V4.1-Flash-1017, sin modificar los pesos del modelo base. No es un modelo con pesos propios: el repositorio no contiene checkpoints, sino la configuración y la lógica de enrutado que decide, por petición, cuánto puede "pensar" el modelo y con qué instrucciones arranca. El objetivo es reducir el consumo de tokens de razonamiento entre un 30 % y un 50 % manteniendo la precisión dentro de unos pocos puntos porcentuales.

La propuesta encaja en el nicho del despliegue local y soberano ("on-prem"): el autor valida la receta tanto sobre 4x H100 con SGLang como sobre 2x DGX Spark con el motor TensorFold, usando una cuantización EXL3 de 2,9 bpw elaborada por terceros (Mia-AiLab). La licencia declarada es Apache 2.0, aunque esa licencia cubre la receta, no los pesos subyacentes, que se rigen por la del modelo DeepSeek original.

Su relevancia actual es práctica más que arquitectónica: en lugar de entrenar un modelo nuevo, propone una capa de control de esfuerzo de razonamiento (reasoning effort), un router basado en reglas y varias políticas de parada (budget forcing, stop rule documental, tool-cap guard) que se pueden desplegar sin tocar el motor de inferencia. El repositorio tiene un tamaño declarado de 0,0 GB y, en el momento de la consulta, contaba con 97 descargas y 1 like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proxy/serving recipe sobre DeepSeek V4.1-Flash-1017 (arquitectura del modelo base: no disponible en la informacion proporcionada) |
| Parametros totales | No disponible (la receta no incluye pesos; corresponde al modelo base DeepSeek V4.1-Flash-1017) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma explicita; los benchmarks usan un tope de 65.536 tokens de pensamiento y un budget forcing a 28.672 tokens en el perfil de codigo |
| Tipos de cuantizacion | La receta se ha validado con la cuantizacion EXL3 EAQ de 2,9 bpw de Mia-AiLab (para TensorFold); otras cuantizaciones: no disponible |
| Idiomas soportados | Ingles (segun la model card); otros idiomas: no disponible |
| Licencia | Apache 2.0 (de la receta; los pesos del modelo base tienen su propia licencia) |
| Formato de pesos | No aplica: el repositorio no contiene pesos. El modelo base se distribuye en su formato original; la cuantizacion EXL3 se publica en un repositorio aparte |

## Arquitectura y entrenamiento

KVARK Flash 1.0 no entrena ningun modelo. Es una capa de enrutado y configuracion que intercepta cada peticion dirigida al modelo `kvark-flash-1.0` y aplica una de cuatro politicas predefinidas: `general` (chat, matematicas, ciencia), `code` (herramientas de codigo o peticiones que piden codigo), `docs` (herramientas de recuperacion sin herramientas de codigo) y `plan` (planificacion larga, solo por invocacion explicita). El router es puramente basado en reglas, sin llamada a modelo, y lee la lista de herramientas que envia la aplicacion cliente.

Las tecnicas de control son cuatro: asignacion de esfuerzo de razonamiento por tipo de tarea (0,3 en H100 para general y code, 0,5 para plan, y valores minimal/low en Spark); budget forcing para codigo, que cierra el bloque de pensamiento y fuerza la respuesta al superar los 28.672 tokens; una regla de parada documental que devuelve `NOT IN DOCUMENTS` tras tres busquedas sin pagina de soporte; y un tool-cap guard que elimina texto residual de llamadas a herramientas cuando la aplicacion ya no permite mas y solicita una respuesta final. El parametro `reasoning_effort` enviado por el cliente siempre prevalece sobre el perfil. Cualquier otro nombre de modelo pasa sin modificar a DeepSeek.

## Capacidades

- Generacion de texto y razonamiento general con esfuerzo de razonamiento configurable por perfil.
- Razonamiento matematico y cientifico (perfiles `general` y `plan`).
- Generacion de codigo con tope de pensamiento forzado a 28.672 tokens (perfil `code`).
- Soporte de tool calling: el router inspecciona la lista de herramientas enviada por la aplicacion.
- Soporte de agentes multi-paso con herramientas de recuperacion (perfil `docs`) y regla de parada ante ausencia de evidencia documental.
- Control de llamadas a herramientas agotadas mediante el tool-cap guard.
- Compatibilidad con la API de OpenAI, lo que permite integrarlo en clientes y frameworks existentes.
- Capacidades multilingues: solo se declara ingles; el resto no disponible.
- Capacidades de vision, audio o thinking mode nativo: no disponible en la informacion proporcionada (el razonamiento se gestiona mediante etiquetas think del modelo base).

## Casos de uso

- Despliegue soberano en hardware propio: la receta esta pensada para ejecutarse en 4x H100 con SGLang o en 2x DGX Spark con TensorFold, lo que permite mantener datos y peticiones dentro de la infraestructura de la organizacion sin depender de la API publica de DeepSeek.
- Reduccion de coste de inferencia en produccion: al recortar entre un 30 % y un 50 % los tokens de razonamiento, disminuye el coste por peticion y la latencia en cargas de razonamiento intensivo, manteniendo la precision dentro de 2,5 puntos en H100.
- Asistentes de codigo integrados en pipelines: el perfil `code` aplica budget forcing a 28.672 tokens, lo que evita respuestas interminables en tareas de generacion o edicion de codigo dentro de flujos de CI/CD o IDE.
- Sistemas RAG con control de alucinacion: el perfil `docs` añade una regla de parada que devuelve `NOT IN DOCUMENTS` tras tres busquedas sin pagina de soporte, util en asistentes documentales donde una respuesta inventada es peor que una negativa.
- Agentes con presupuesto limitado de herramientas: el tool-cap guard limpia llamadas residuales y fuerza una respuesta final cuando la aplicacion ya no permite mas invocaciones, evitando bucles y salidas malformadas.
- Chat de atencion al cliente o asistencia interna: el perfil `general` con esfuerzo 0,3 reduce el coste en conversaciones multi-turno donde no se requiere razonamiento profundo.
- Planificacion de tareas largas: el perfil `plan` sube el esfuerzo a 0,5 para casos de descomposicion y planificacion, invocandose por nombre cuando la aplicacion lo necesita.

## Benchmarks y rendimiento

Los resultados publicados comparan KVARK Flash 1.0 frente a DeepSeek V4.1-Flash-1017 con la configuracion por defecto, en 4x H100, con pensamiento activado, tope de 65.536 tokens, temperatura 1,0, top_p 0,95, top_k 20 y min_p 0. Las diferencias son KVARK Flash menos DeepSeek, con intervalos del 95 % por bootstrap emparejado.

| Benchmark | KVARK Flash | DeepSeek | Diferencia | Tokens de razonamiento | Velocidad |
|---|---|---|---|---|---|
| GPQA Diamond | 91,2 | 89,6 | −1,5 [−3,5; +0,4] | −49 % | 1,5x |
| AIME 2026 | 95,8 | 98,3 | +2,5 [0,0; +6,7] | −29 % | 1,6x |
| HMMT | 97,2 | 94,8 | −2,4 [−4,8; −0,4] | −30 % | 1,4x |
| IFEval | 94,8 | 95,0 | +0,2 [−1,7; +2,0] | −35 % | 1,4x |
| LiveCodeBench | 90,7 | 92,0 | +1,3 [−1,3; +4,0] | −41 % | 1,7x |
| MMLU-Pro | 88,3 | 88,3 | 0,0 [−1,2; +1,1] | −34 % | 1,5x |
| FRAMES | 69,5 | 69,1 | −0,5 [−1,9; +1,0] | −38 % | 1,4x |

En 2x DGX Spark la precision se mantiene dentro de 3,5 puntos, con la mayor caida en AIME (−3,3, no significativa). El autor senala que la mayor bajada en H100 es HMMT (−2,4, borderline significativa). Las respuestas completas de ambos setups estan publicadas en el dataset `Egzakta/kvark-flash-1.0-evals`.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; depende del modelo base DeepSeek V4.1-Flash-1017 y de la cuantizacion elegida. La receta se ha validado con una cuantizacion EXL3 de 2,9 bpw en 2x DGX Spark.
- GPU recomendadas: 4x H100 (configuracion de referencia con SGLang) y 2x DGX Spark (configuracion de referencia con TensorFold).
- GPU de consumo: no disponible; no se documenta ejecucion en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: SGLang (H100) y TensorFold (Spark); al ser un proxy compatible con OpenAI, puede integrarse con clientes que hablen ese protocolo. vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: la receta reporta aceleraciones de 1,4x a 1,7x frente a DeepSeek por defecto en los benchmarks medidos; cifras absolutas de latencia y tokens por segundo: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KVARK Flash 1.0 | Serving recipe sobre DeepSeek V4.1-Flash-1017 | No disponible (sin pesos propios) | No disponible; tope de pensamiento de 65.536 tokens en benchmarks | Apache 2.0 (receta) | Hugging Face, 97 descargas |
| DeepSeek V4.1-Flash-1017 | Modelo base | No disponible en la informacion proporcionada | No disponible | La del modelo base | Hugging Face |
| DeepSeek V4.1-Flash-1017 EXL3 EAQ 2.9 bpw | Cuantizacion del modelo base | No disponible | No disponible | La del modelo base | Hugging Face (Mia-AiLab) |

No se dispone de datos de benchmarks de modelos comparables de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio modelo base.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es una receta de servicio, no un modelo descargable y ejecutable por si mismo.
- La licencia Apache 2.0 cubre la receta; el uso comercial de los pesos subyacentes depende de la licencia de DeepSeek V4.1-Flash-1017, que debe verificarse por separado.
- Solo se declara soporte de ingles; el comportamiento en otros idiomas no esta documentado.
- El router se basa en la lista de herramientas enviada por la aplicacion: una app que incluya herramientas de codigo recibira siempre el perfil `code`, aunque la consulta no lo requiera. En agentes mixtos se recomienda invocar el perfil por nombre.
- La regla de parada documental puede producir respuestas `NOT IN DOCUMENTS` aunque la informacion exista pero no se haya recuperado en tres busquedas.
- Riesgo de alucinacion: inherente al modelo base; la receta solo lo mitiga parcialmente en el perfil documental.
- Las diferencias de precision observadas son pequenas pero no nulas: HMMT en H100 (−2,4) se marca como borderline significativa, y en Spark AIME cae 3,3 puntos (no significativa).
- El rendimiento depende del motor y del hardware: los valores de esfuerzo y los perfiles difieren entre SGLang/H100 y TensorFold/Spark.
- No se documentan sesgos conocidos del modelo base en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Egzakta/Kvark-Flash-1.0
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Cuantizacion EXL3 EAQ 2.9 bpw de Mia-AiLab: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1017-EXL3-EAQ-v1-2.9-bpw
- Dataset de evaluaciones: https://huggingface.co/datasets/Egzakta/kvark-flash-1.0-evals
