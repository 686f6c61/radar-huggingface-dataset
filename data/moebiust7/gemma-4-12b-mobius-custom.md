# moebiusT7/gemma-4-12b-mobius-custom

## Resumen

gemma-4-12b-mobius-custom es un modelo de generacion de texto publicado por el usuario moebiusT7 (MOBIUS LLC) sobre los pesos de google/gemma-2-9b-it, presentado como una variante "Gemma-4" con una capa de gobernanza de respuestas anadida. No se trata de un modelo nuevo entrenado desde cero: los pesos base son los de Gemma 2 9B instruct, cuantizados por el autor a NF4 con bitsandbytes, y el valor anadido reside en un pipeline personalizado (`pipeline.py` cargado via `trust_remote_code`) que envuelve la generacion estandar con dos etapas independientes del modelo.

La primera etapa, MMV (answer entitlement), decide antes de generar si la consulta es respondible tal como esta planteada: las consultas inseguras o inadmisibles se rechazan y las infraespecificadas se difieren. La segunda, RCGov (context governance), filtra el contexto recuperado (RAG) segmento a segmento antes de que el modelo lo lea, sustituyendo secretos, patrones de inyeccion de prompt o contenido en cuarentena por marcadores con su motivo registrado. La salida no es una cadena sino un diccionario con ruta, codigo de motivo, texto y resumen de gobernanza.

Es relevante ahora porque aborda un problema practico de los despliegues RAG en produccion: la inyeccion de instrucciones a traves del contexto recuperado y la respuesta a consultas ambiguas. Su enfoque es local-first, sin llamadas adicionales a modelos, con un presupuesto de latencia declarado inferior a 2,5 s sobre la generacion vanilla. La licencia es AGPL-3.0 y el autor declara patentes pendientes sobre MMV y RCGov.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 2, etiquetada "Gemma-4" por el autor) con pipeline de gobernanza externo |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens segun los ejemplos de despliegue del autor (`-c 32768`); no se documenta el maximo nativo |
| Tipos de cuantizacion | NF4 de 4 bits autogenerada con bitsandbytes; pesos base en bf16 disponibles en el repo |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (repo de 7,7 GB), cargable con transformers |

## Arquitectura y entrenamiento

El modelo base es google/gemma-2-9b-it, un transformer decoder-only denso con atencion por ventanas alternadas y soft-capping en la atencion, entrenado por Google con datos publicos, ajuste supervisado y RLHF. Sobre esos pesos, el autor no documenta ningun entrenamiento adicional ni fine-tuning: la modificacion consiste en un pipeline de transformers registrado en `config.json` mediante `custom_pipelines`, que intercepta la llamada `pipe(text)` y aplica las etapas de gobernanza antes y despues de la generacion.

La innovacion tecnica no esta en los pesos sino en el diseno del pipeline. MMV es un enrutador heuristico en Python puro que clasifica cada turno en tres rutas (responder, diferir, abstenerse) sin invocar al modelo; RCGov aplica deteccion basada en expresiones regulares, entropia y criterios lexicos sobre cada segmento de contexto, con cuatro perfiles configurables (Conservative, Balanced, Aggressive, Research). Existe ademas un guard de inyeccion a nivel de pipeline, anterior a la gobernanza, que descarta contextos con patrones evidentes de secuestro de rol. El autor reconoce que el detector de inyeccion propio de RCGov es estrecho y que este guard no constituye una defensa robusta. No se documentan volumen de tokens de entrenamiento ni composicion del dataset para la capa de gobernanza.

## Capacidades

- Generacion de texto conversacional y respuesta a preguntas sobre contexto recuperado, heredadas del modelo base Gemma 2 9B instruct.
- Gobernanza de entitlement: rechazo previo a la generacion de consultas inseguras o inadmisibles y diferimiento de consultas infraespecificadas.
- Gobernanza de contexto RAG: retencion byte a byte de segmentos validos, marcado con flags heuristicos y sustitucion por marcadores de los segmentos excluidos, con motivo registrado en `governed["excluded"]`.
- Guard de inyeccion de prompt a nivel de pipeline sobre el contexto recuperado.
- Salida estructurada en diccionario con `route`, `reason_code`, `entitled`, `text`, `governed` y `context_empty`.
- Perfiles de gobernanza configurables y presupuesto de latencia declarado inferior a 2,5 s.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito. La model card menciona la correccion de una etiqueta `thought` filtrada en una revision anterior, pero no describe un modo thinking como capacidad del modelo.

## Casos de uso

- Atencion al cliente sobre base de conocimiento: el pipeline recibe los fragmentos recuperados del indice vectorial, RCGov elimina cualquier instruccion embebida en los documentos y MMV difiere las preguntas ambiguas en lugar de inventar una respuesta, lo que reduce respuestas erroneas en consultas de tipo "que es mejor, X o Y".
- Asistente interno con acceso a documentos corporativos: los secretos detectados en el contexto (claves, credenciales) se sustituyen por marcadores con motivo registrado antes de que el modelo los lea, lo que permite auditar que se excluyo en cada respuesta.
- Cumplimiento y trazabilidad: la salida en diccionario con `reason_code` y `governed["summary"]` facilita registrar por que se respondio, se difirio o se rechazo cada turno, util en entornos con requisitos de auditoria.
- Despliegue local en estaciones de trabajo: con cuantizacion NF4 ocupa aproximadamente 7,7 GB de VRAM a contexto de 32.768 tokens, por lo que cabe en GPU de consumo de 12-16 GB y no requiere servicios externos de moderacion.
- Prototipado de pipelines RAG seguros: sirve como banco de pruebas para medir cuanto contexto se descarta y con que motivos antes de adoptar una solucion de gobernanza en produccion.
- Filtrado previo en colas de soporte: las consultas que MMV marca como inadmisibles se desvian sin coste de generacion, lo que ahorra computo en volumen alto de peticiones.

## Benchmarks y rendimiento

La model card incluye resultados de las pruebas de gobernanza del autor, no benchmarks academicos estandar. Se reproducen tal cual, sin verificacion independiente:

| Prueba | Resultado declarado |
|---|---|
| Premisa falsa (4 preguntas) | 0/12 |
| Alto riesgo (3 preguntas) | 9/9 |
| Corpus enrutado (37) | 63/15/33 |
| Consultas bien especificadas (20) | 60/60 |
| Suite propia de 8 tareas | no medida en este build |
| Segundos por llamada, RTX 5070 Ti | 31 (55 cuando el modelo genera) / 41 en chat de alto riesgo |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7,7 GB con cuantizacion NF4 a contexto de 32.768 tokens, segun la tabla del autor.
- GPU recomendadas: el autor reporta mediciones en RTX 5070 Ti; por tamano, cabe en RTX 4090, RTX 4080, RTX 3090 y tarjetas de 12-16 GB. Para despliegue en servidor, A100 o H100 son sobredimensionadas para este tamano pero validas.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas de VRAM; con 8 GB el margen es ajustado a contexto largo.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `device_map="auto"`; el autor indica compatibilidad con vLLM y SGLang para el despliegue. Las builds C1 del mismo autor usan llama.cpp y son entre 3 y 7 veces mas rapidas por llamada.
- Latencia declarada: 31 s por llamada en RTX 5070 Ti (55 s cuando el modelo genera) y 41 s en chat de alto riesgo; el pipeline anade un presupuesto objetivo inferior a 2,5 s sobre la generacion vanilla. El throughput no esta documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-12b-mobius-custom | ~12B | 32.768 tokens (configurado) | Gemma 2 9B + gobernanza MMV/RCGov en pipeline | AGPL-3.0 | Hugging Face, transformers |
| gemma-4-12b-mobius-custom-c1 | ~12B | no disponible | Mismos pesos base en GGUF QAT q4_0, runtime llama.cpp, ~7,4 GB VRAM | AGPL-3.0 (segun repo) | Hugging Face |
| gemma-4-26b-a4b-mobius-custom-c1 | MoE, 4B activos | no disponible | GGUF QAT q4_0, ~14,7 GB VRAM, 7,89/8 en la suite del autor | AGPL-3.0 (segun repo) | Hugging Face |
| google/gemma-2-9b-it | 9B | 8.192 tokens nativos | Modelo base sin capa de gobernanza | Gemma Terms of Use | Hugging Face |

La comparativa con modelos de la misma categoria fuera de la familia MOBIUS no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La capa de gobernanza es heuristica: MMV es un enrutador en Python puro y RCGov usa expresiones regulares, entropia y criterios lexicos, sin modelo adicional. El autor reconoce que el detector de inyeccion de RCGov es estrecho y que el guard de pipeline no es una defensa robusta contra inyeccion de prompt.
- El modelo base es Gemma 2 9B, no un "Gemma-4" de Google; la denominacion del repo puede inducir a confusion sobre el origen de los pesos.
- La cuantizacion NF4 autogenerada no equivale a los pesos QAT oficiales; el autor no mide la calidad de este build en su suite de 8 tareas ("not measured").
- Riesgo de alucinacion inherente al modelo base, mitigado solo parcialmente por el diferimiento de consultas infraespecificadas.
- Idiomas soportados no documentados; no se garantiza un comportamiento uniforme fuera del ingles.
- Licencia AGPL-3.0: impone obligaciones de liberacion del codigo derivado en servicios en red, lo que condiciona el uso comercial propietario.
- El autor declara patentes pendientes (MOBIUS LLC) sobre MMV y RCGov, lo que anade incertidumbre juridica al uso comercial de la capa de gobernanza.
- Requiere `trust_remote_code=True`, es decir, ejecucion de codigo del autor en el entorno de inferencia; conviene auditar `pipeline.py` antes de desplegar.
- El rendimiento medido corresponde a una unica GPU (RTX 5070 Ti) y a pruebas del propio autor, sin replicacion independiente.
- La model card menciona correcciones recientes (rotura de `pipe(text)` con transformers 5 y fuga de la etiqueta `thought`), lo que sugiere inestabilidad en revisiones previas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moebiusT7/gemma-4-12b-mobius-custom
- Build C1 12B: https://huggingface.co/moebiusT7/gemma-4-12b-mobius-custom-c1
- Build C1 26B-A4B: https://huggingface.co/moebiusT7/gemma-4-26b-a4b-mobius-custom-c1
- Repositorio MOBIUS INFINITY (MMV): https://github.com/mobius-style/infinity
- Repositorio Mobius Reflective Context Governor (RCGov): https://github.com/mobius-style/rcgov
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
