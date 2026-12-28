# magnusgille/qwen4-loom-json-tools

## Resumen

`magnusgille/qwen4-loom-json-tools` no es un modelo de pesos, sino un parche experimental de paquete que habilita salida JSON garantizada y llamadas a herramientas forzadas para Qwen 4 sobre AMD Loom. El repositorio no contiene pesos: modifica un único paquete en una revisión concreta (`loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom`, commit `da3648458a5fd85b7e354a98f38bb69aec30bc90`) para que `loom-serve` aplique realmente `response_format` y `tool_choice: "required"`, que el paquete original de Qwen 4 ignoraba devolviendo texto plano con estado 200.

El problema que resuelve es concreto: en el stack de inferencia Loom (versión 0.3.0) sobre GPUs AMD con arquitectura gfx1151 (Strix Halo), las restricciones de formato se delegaban al paquete del modelo y este no las imponía. Este parche compila el esquema JSON en un autómata sobre bytes y enmascara el vocabulario en GPU en cada paso de decodificación, manteniendo activa la decodificación especulativa.

Su relevancia es acotada pero técnica: demuestra que es posible aplicar gramáticas restringidas (constrained decoding) en GPUs AMD consumer con cuantización Q4_K_XL y decodificación especulativa, con una penalización de velocidad del 0,21 % en peticiones ordinarias. Es material experimental para quienes despliegan Qwen 4 en hardware Strix Halo, no un modelo utilizable de forma general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no contiene pesos; el modelo base referenciado es Qwen 4, 35B-A3B según el nombre del paquete) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (la nomenclatura A3B del paquete sugiere 3B activos, dato no confirmado en la documentación) |
| Longitud de contexto | No disponible (el preset usado en las pruebas se llama `vision-mtp-256k`, sin especificación formal) |
| Tipos de cuantizacion | Q4_K_XL (según el identificador del paquete base) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible en este repositorio; los pesos se descargan de sus repositorios originales mediante `loom-fetch` (aproximadamente 40 GB) |

## Arquitectura y entrenamiento

Este repositorio no entrena ni publica un modelo. Lo que contiene es un parche de código (`apply.py`) más un compilador de esquemas JSON sin dependencias (`compiler/`), que modifican el comportamiento de un paquete de modelo ya existente en Loom 0.3.0. El mecanismo de restricción funciona así: el compilador transforma el esquema en una pequeña tabla de autómata sobre bytes con una pila para anidamiento, independiente del tokenizador; en cada posición de decodificación la GPU evalúa el vocabulario contra el autómata y elimina los tokens que romperían el formato.

El autómata también sigue los tokens borrador de la decodificación especulativa, de modo que un borrador que viola el formato se rechaza como cualquier otro borrador incorrecto y la especulación sigue activa. Las reglas se activan después del razonamiento, por lo que el modo de pensamiento (etiquetas think) queda libre. Para llamadas forzadas, la tabla describe el formato de llamada a herramientas nativo de Qwen 4, donde `<tool_call>` y `</tool_call>` son tokens únicos seleccionables solo donde la tabla lo permite.

No se dispone de información sobre datos de entrenamiento, composición del dataset ni técnicas de alineación como RLHF o DPO, porque el repositorio no entrena ningún modelo.

## Capacidades

- Salida JSON garantizada: el paquete hace cumplir `response_format` con esquemas JSON en seis formatos distintos, con y sin modo de pensamiento.
- Llamadas a herramientas forzadas: aplica `tool_choice: "required"` y funciones nombradas en ocho tipos de petición, con y sin modo de pensamiento.
- Compatibilidad con decodificación especulativa: la restricción de gramática no desactiva la especulación; los borradores inválidos se rechazan por el mismo criterio.
- Conviviencia con modo de pensamiento: las reglas de formato se aplican tras el razonamiento, permitiendo razonamiento libre antes de la salida estructurada.
- Compilador de esquemas incluido: herramienta en Node.js (`prepare-request.mjs`) y módulo importable desde JavaScript (`prepareRequest`) para compilar el esquema a la tabla `constraint` que consume el servidor.
- Ejecución en GPU AMD gfx1151 (Strix Halo) mediante `loom-serve` y `hrx-loom` 0.3.0.
- Sin capacidades de visión, audio ni multilingüismo declaradas en el repositorio (los idiomas figuran como no disponibles).

## Casos de uso

- APIs de extracción de datos estructurados: el parche garantiza que la respuesta cumpla un esquema JSON en seis formatos, lo que permite integrar la salida directamente en pipelines sin parseo tolerante a errores ni reintentos por formato inválido.
- Orquestación de agentes con tool calling obligatorio: con `tool_choice: "required"` y funciones nombradas, un agente puede obligar al modelo a invocar una herramienta concreta en lugar de responder en texto libre, lo que es útil en flujos multi-paso donde la siguiente acción debe ser una llamada a API.
- Despliegue local en equipos Strix Halo: las pruebas se hicieron en un Ryzen AI Max+ 395 con 128 GB y 59,0 GiB de VRAM en pico, un entorno de escritorio o estación de trabajo sin GPUs de centro de datos, lo que permite prototipar cargas con salida restringida en hardware AMD consumer.
- Evaluación comparativa de motores de inferencia: el repositorio incluye `BENCHMARKS.md` comparando Loom con llama.cpp sobre Qwen 4, NemoChonk Nano y Muse Glimmer 1.5, útil para decidir el motor de servicio en este hardware.
- Generación de registros o payloads con forma fija: el autómata reserva en cada paso el anidamiento pendiente, lo que evita respuestas que se queden atascadas sin cerrar estructuras, adecuado para formularios, informes o configuraciones generadas por el modelo.
- Investigación en decodificación restringida: el compilador, independiente del tokenizador y sin dependencias, y la integración con especulación son una referencia práctica para implementar enmascarado de vocabulario sobre autómatas en otros motores.

## Benchmarks y rendimiento

Mediciones del autor del 28 de diciembre de 2026 en un Ryzen AI Max+ 395 (Strix Halo, gfx1151), 128 GB, Linux, `hrx-loom` 0.3.0, preset `vision-mtp-256k`:

| Comprobacion | Resultado |
|---|---|
| Respuestas JSON, seis formatos, con y sin pensamiento | 24 de 24 validas |
| Llamadas a herramientas forzadas, ocho tipos de peticion, con y sin pensamiento | 32 de 32 validas |
| Peticiones ordinarias, velocidad de decodificacion frente al paquete original | -0,21 % de media (intervalo del 95 %: -0,57 % a +0,11; 45 ejecuciones emparejadas) |
| Cuatro peticiones ordinarias en paralelo, total | 164 tok/s frente a 166 del paquete original |
| Decodificacion bajo formato JSON | 109 tok/s frente a 121 tok/s en texto libre |
| Decodificacion bajo llamada a herramienta forzada | 113 tok/s frente a 117 tok/s en texto libre |
| Memoria GPU en pico | 59,0 GiB frente a 57,8 GiB del paquete original |

"Valida" significa que la respuesta terminó y cumplió su esquema, o llamó solo a herramientas ofrecidas con argumentos que satisfacen el suyo. La mitad de las respuestas fueron codiciosas y la otra mitad con muestreo (temperatura 1,0, top_p 0,95, top_k 20). El propio autor advierte que son muestras pequeñas y que las pruebas mayores se hicieron en CPU con salida de modelo inventada. No hay datos de MMLU, HumanEval ni GSM8K; `BENCHMARKS.md` compara Loom con llama.cpp en velocidad y comportamiento, no en calidad de modelo.

## Requisitos de hardware

- VRAM estimada: 59,0 GiB de pico medidos con el paquete base cuantizado en Q4_K_XL y el preset `vision-mtp-256k`; `loom-serve` se lanza con `--memory_bytes=60gib`.
- Memoria del sistema: el equipo de prueba tiene 128 GB, coherente con un modelo de 35B parámetros en Q4_K_XL más caché KV.
- GPU recomendadas: rangos de APU AMD Strix Halo con gfx1151 (el autor probó Ryzen AI Max+ 395). No hay datos de rendimiento en A100, H100 ni RTX 4090, y el software está atado a Loom y a la ruta `amdgpu://`.
- Encaje en GPU consumer: no cabe en GPUs consumer típicas de 16-24 GB; requiere un equipo con memoria compartida grande como Strix Halo.
- Opciones de despliegue: `loom-serve` de `hrx-loom` 0.3.0 con `--device=amdgpu://?completion_spin_ns=4294967295`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este parche; llama.cpp aparece solo como comparador en `BENCHMARKS.md`.
- Requisitos de software: Python 3.12 o superior, git, Node.js 20 o superior y unos 40 GB para los pesos que descarga `loom-fetch`.
- Throughput: 164 tok/s agregados con cuatro peticiones en paralelo (166 tok/s sin parche); 109 tok/s decodificando JSON y 113 tok/s con llamada forzada, frente a 121 y 117 tok/s en texto libre. La latencia individual no se publica.

## Comparativa con modelos similares

| Aspecto | Qwen 4 + parche Loom (este repo) | Paquete stock `Qwen4-35B-A3B-UD-Q4_K_XL-loom` | Motor llama.cpp (según `BENCHMARKS.md`) |
|---|---|---|---|
| Tipo | Parche de paquete sobre Qwen 4 | Paquete de modelo para Loom | Motor de inferencia genérico |
| Restricción JSON | Impuesta en GPU (24/24 válidas) | No impuesta; devuelve texto con estado 200 | No detallado en la información disponible |
| Tool calling forzado | Aplicado (32/32 válidas) | No aplicado | No detallado en la información disponible |
| Decodificación especulativa | Activa | Activa | No detallado en la información disponible |
| Velocidad | -0,21 % frente al stock | Referencia | Comparado en `BENCHMARKS.md` con Qwen 4, NemoChonk Nano y Muse Glimmer 1.5 |
| Hardware objetivo | AMD gfx1151 con Loom | AMD gfx1151 con Loom | Genérico |
| Licencia | MIT | No indicada en la información disponible | No indicada en la información disponible |

No se dispone de datos de rendimiento en calidad (benchmarks académicos) para comparar con otros modelos de 35B. El resto de alternativas queda como no disponible.

## Limitaciones y advertencias

- Es experimental y solo para Loom 0.3.0; cualquier otra versión no está cubierta.
- No incluye pesos: hay que descargar la revisión exacta del paquete stock y aplicar el parche; `apply.py` verifica cada fichero antes de cambiarlo.
- Una respuesta que alcanza `max_tokens` se corta y deja de ser JSON válido; hay que comprobar `finish_reason`.
- Válido no equivale a correcto: cuando se fuerza una llamada donde no hacía falta, el modelo inventa argumentos; en una prueba de clima para dos ciudades, dos de cuatro respuestas llamaron a la herramienta para una sola.
- El modelo no ve el esquema: si no se describen los campos en el prompt, la salida puede ser válida pero inútil.
- Esquemas no soportados, que el compilador rechaza en lugar de ignorar: `pattern`, `format`, `minimum` y otros rangos numéricos, `oneOf`, `uniqueItems`, `patternProperties` y `allOf` con varias ramas.
- Las propiedades salen siempre en el orden en que el esquema las declara.
- Herramientas sin `strict: true`: la llamada a una herramienta ofrecida siempre se impone, pero los argumentos que no se pueden imponer o no caben en la tabla quedan a criterio del modelo; con `strict: true` el compilador rechaza.
- Tamaño máximo de tabla: 256 KiB; cabe un objeto con 60 campos de texto obligatorios, pero no uno con 80.
- Un formato JSON y herramientas no se pueden combinar (la documentación queda truncada en ese punto).
- `loom-serve` no tiene autenticación y su puerto HTTP acepta administración del modelo: debe mantenerse en localhost o detrás de un proxy.
- La licencia MIT cubre el parche, pero no se indica la licencia de los pesos del modelo base ni sus restricciones de uso comercial.
- Los resultados son de muestras pequeñas en un único equipo y las pruebas mayores se hicieron en CPU con salida inventada.

## Enlaces

- [Repositorio en Hugging Face: magnusgille/qwen4-loom-json-tools](https://huggingface.co/magnusgille/qwen4-loom-json-tools)
- Paquete base parcheado: [loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom](https://huggingface.co/loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom) (revisión `da3648458a5fd85b7e354a98f38bb69aec30bc90`)
- `BENCHMARKS.md` y `compiler/` (referenciados dentro del propio repositorio; sin URL directa en la información disponible)
