# ambitionmagician/drbrentallenjensen-champion-base-tool-use-360m

## Resumen

Champion Tool Use 360M es un modelo pequeño de uso general orientado a tool calling, publicado por ambitionmagician (Dr. Brent Allen Jensen, investigador independiente, Radical Blueprinting Research) y derivado de HuggingFaceTB/SmolLM2-360M. Su funcion es leer una peticion del usuario, emitir una llamada a herramienta como JSON dentro de etiquetas `tool_call` y responder a partir del resultado devuelto por la herramienta. El modelo se distribuye como un unico archivo GGUF cuantizado en Q4_K_M de 270,6 MB, pensado para ejecutarse completamente en local con Ollama o cualquier runner compatible con llama.cpp.

Con 361.821.120 parametros (etiqueta de metadatos del Hub) y una licencia Apache-2.0, el atractivo del modelo es la relacion entre huella de memoria (menos de 0,3 GB en disco) y la capacidad de generar llamadas a herramientas con sintaxis JSON valida de forma consistente. El autor reporta una mejora en un examen held-out de 0,1375 a 0,51875 (delta de +0,38125, n=160, tasa de JSON valido de 1,0) respecto al modelo base.

Es relevante en el contexto actual porque la mayoria de soluciones de agentes y function calling requieren modelos de varios miles de millones de parametros o servicios en la nube; una variante de 360M permite desplegar flujos de tool use en dispositivos, entornos sin red o pipelines de bajisima latencia. Hay que tener presente que el repositorio es muy reciente (creado el 24 de diciembre de 2026, actualizado el 30 de diciembre de 2026) y tiene una adopcion todavia marginal (247 descargas, 0 likes), por lo que la validacion independiente es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo decoder-only (hereda la de SmolLM2-360M); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 361.821.120 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo publicado, 270,6 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria gguf; compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo es un ajuste de HuggingFaceTB/SmolLM2-360M, un transformer denso de 360M de parametros con tokenizador y arquitectura heredados del modelo base. La intervencion del autor sobre ese modelo base se orienta al formateo y emision de llamadas a herramientas: el prompt de sistema incluido en el Modelfile de Ollama instruye al modelo a emitir llamadas en JSON exacto dentro de etiquetas `tool_call`, no inventar resultados de herramientas, no ejecutar acciones destructivas y fundamentar la respuesta final estrictamente en los datos devueltos por la herramienta. El flujo esperado es de tres turnos (peticion del usuario, llamada del asistente, respuesta de la herramienta) y cierra con una respuesta en lenguaje natural.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la tecnica exacta de ajuste (SFT, DPO, RLHF u otra) ni hiperparametros. Lo unico que el autor reporta es una evaluacion held-out de 160 ejemplos en la que la puntuacion pasa de 0,1375 en el modelo base a 0,51875 en el modelo ajustado, con una tasa de JSON valido de 1,0 en ambos casos; el autor califica el resultado como PASS. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, mezcla de expertos, etc.).

## Capacidades

- Generacion de texto en ingles y razonamiento basico limitado por el tamano del modelo.
- Emision de llamadas a herramientas en formato JSON dentro de etiquetas `tool_call`, con claves `name` y `arguments` como en el ejemplo de la model card.
- Encadenamiento de un paso de tool call seguido de una respuesta final fundamentada en el resultado devuelto por la herramienta.
- Integracion mediante un formato de prompt con marcadores de sistema, usuario y asistente (`system`, `user`, `assistant`).
- Ejecucion completamente offline con llama.cpp u Ollama.
- Soporte de tool calling y function calling a nivel de sintaxis de salida, no de ejecucion: el modelo solo emite la llamada, la ejecucion la decide el codigo anfitrion.
- Capacidades multilingues no acreditadas: el modelo esta etiquetado exclusivamente como ingles y no hay datos de rendimiento en otros idiomas.
- No se documentan capacidades de vision, audio, modo de razonamiento explicito ni soporte de agentes de varios pasos mas alla del ciclo simple peticion -> llamada -> respuesta.

## Casos de uso

- Asistentes locales empaquetados en aplicaciones de escritorio o moviles: el modelo cabe en 270,6 MB en disco y puede cargarse en Ollama o llama.cpp sin conexion, de modo que un asistente de escritorio puede emitir llamadas a herramientas locales (calendario, ficheros, portapapeles) sin enviar datos a la nube.
- Automatizacion de consultas a APIs ligeras en entornos aislados: en una red industrial o un entorno air-gapped, el modelo traduce una peticion en lenguaje natural a una llamada JSON a un servicio interno, con un codigo anfitrion que valida la llamada contra una lista blanca antes de ejecutarla.
- Enrutamiento de intenciones y seleccion de herramienta en pipelines de agentes: por su bajo coste, puede actuar como primer clasificador que decide que herramienta invocar y con que argumentos, delegando el razonamiento complejo en un modelo mayor solo cuando el resultado no basta.
- Prototipado rapido de interfaces de function calling: el autor reporta una tasa de JSON valido de 1,0 en 160 ejemplos, lo que facilita iterar sobre esquemas de herramientas y validadores sin consumir presupuesto de inferencia en la nube.
- Educacion y demostraciones de agentes: su tamano permite mostrar el ciclo completo de tool calling en un portatil o incluso en una Raspberry Pi, sin GPU dedicada, para explicar como un modelo emite una llamada y como el host la ejecuta.
- Preprocesado de peticiones en dispositivos de borde: en escenarios de domotica o IoT con recursos muy limitados, el modelo puede convertir una frase del usuario en una llamada estructurada a un actuador, siempre que las acciones destructivas queden detras de una confirmacion humana o de una lista blanca.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BFCL, etc.) en la informacion disponible. El unico dato de evaluacion es el examen held-out interno reportado por el autor:

| Evaluacion | Modelo base | Modelo ajustado | Delta | Tamano de muestra | Tasa de JSON valido |
|---|---|---|---|---|---|
| Examen held-out del autor | 0,1375 | 0,51875 | +0,38125 | n=160 | 1,0 |

No se especifica la metrica exacta (exactitud, coincidencia parcial, etc.), la composicion del examen ni el procedimiento de evaluacion, por lo que el dato debe tratarse como una referencia interna del autor y no como un benchmark independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB con la cuantizacion Q4_K_M publicada (270,6 MB de pesos mas estado de contexto y buffers de llama.cpp), dependiendo de la longitud de contexto configurada y del backend.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; no se requiere A100, H100 ni RTX 4090. El modelo esta disenado para ejecutarse en CPU o en GPU de gama baja.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna e incluso en GPU integradas, y tambien en CPU sin GPU dedicada.
- Opciones de despliegue: Ollama (el autor publica el modelo alli con el Modelfile y el formato de prompt ya configurados), llama.cpp y cualquier runner compatible con GGUF. No se menciona soporte de vLLM ni TGI para esta variante cuantizada.
- Latencia y throughput estimados: no disponibles. Dado el tamano, cabria esperar latencias muy bajas en CPU, pero no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad | Datos de rendimiento |
|---|---|---|---|---|---|---|
| Champion Tool Use 360M (ambitionmagician) | 361.821.120 | No disponible | Tool use / function calling en GGUF Q4_K_M | Apache-2.0 | Hugging Face y Ollama | Examen held-out del autor: 0,51875 (base 0,1375), n=160 |
| SmolLM2-360M (HuggingFaceTB) | 360M | No disponible en la informacion proporcionada | Modelo de proposito general en ingles | Apache-2.0 (segun la licencia declarada del modelo base) | Hugging Face | 0,1375 en el examen held-out del autor de este modelo |
| Otros modelos de tool calling de 360M | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para construir una comparativa con alternativas de la misma categoria mas alla del propio modelo base. Faltan cifras de contexto, benchmarks publicos y comparaciones con modelos de function calling de tamano similar.

## Limitaciones y advertencias

- Modelo muy pequeno: el propio autor advierte de que "puede equivocarse"; la puntuacion de 0,51875 en su examen held-out indica que acierta aproximadamente la mitad de las veces en esa prueba.
- Solo ingles: etiquetado como `en`; no hay evidencia de rendimiento en castellano u otros idiomas.
- No se documenta la longitud de contexto; las peticiones y los resultados de herramientas deben mantenerse compactos, segun el autor.
- El modelo solo emite llamadas; no ejecuta nada. El codigo anfitrion decide que se ejecuta y debe validar el nombre de la herramienta y los argumentos, especialmente en acciones destructivas, que deben quedar detras de una aprobacion humana o de una lista blanca estricta.
- Riesgo de alucinacion en argumentos y en la respuesta final: el prompt de sistema pide no inventar resultados de herramientas y fundamentar la respuesta en los datos devueltos, pero no hay garantia mecanica de que se cumpla; la model card recomienda verificar cualquier informacion critica.
- Adopcion muy baja (247 descargas, 0 likes en la fecha de consulta) y evaluacion unicamente interna del autor, sin replicacion independiente.
- Licencia Apache-2.0: permisiva para uso comercial, pero conviene verificar las condiciones del modelo base SmolLM2-360M en la fuente original, dado que esta ficha solo dispone de la licencia declarada en la model card del modelo derivado.
- El repositorio incluye enlaces promocionales al autor (tienda Gumroad) y referencias a "Pro kits"; no forman parte del modelo ni de sus pesos, pero conviene separar el artefacto tecnico del material comercial.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-champion-base-tool-use-360m
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-champion-base-tool-use-360m
- Modelo base en Hugging Face: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Repositorio del autor (enlazado en la model card, material comercial): https://drbrentallenjensen.gumroad.com
