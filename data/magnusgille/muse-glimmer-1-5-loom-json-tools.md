# magnusgille/muse-glimmer-1.5-loom-json-tools

## Resumen

`muse-glimmer-1.5-loom-json-tools` es un parche experimental publicado por el usuario magnusgille que añade cumplimiento forzado de JSON Schema y de llamadas a herramientas (`tool_choice: "required"`) al motor de inferencia Loom aplicado al modelo Muse Glimmer 1.5 30B de meta-models. No contiene pesos del modelo: modifica un único paquete ya existente (`loom-fun/Muse-Glimmer-1.5-30B-UD-Q4_K_XL-loom`, revisión `f9c2605dc4ebf74df66d73342575b9e2718769b8`) para que las restricciones sintácticas se ejecuten en la GPU manteniendo activa la decodificación especulativa.

El problema que resuelve es concreto: el paquete estándar de Loom para Muse Glimmer 1.5 no hace cumplir `response_format` ni `tool_choice: "required"`. Este parche introduce un compilador de esquemas JSON a autómatas sobre bytes, con pila para anidamiento, que elimina en GPU cualquier token que rompa el formato solicitado. Está restringido a Loom 0.3.0 sobre Strix Halo (gfx1151) y al archivo de pesos cuantizado `UD-Q4_K_XL` de Unsloth.

El interés inmediato es de nicho pero técnico: demuestra que es posible imponer salidas estructuradas garantizadas en inferencia local sobre aceleradores AMD integrados sin renunciar a la decodificación especulativa, un requisito habitual en pipelines de agentes y function calling en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heredada del modelo base `meta-models/Muse-Glimmer-1.5-30B`; el repositorio solo contiene parches y compilador |
| Parametros totales | 30B (según el nombre del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 131.072 tokens en la configuración medida (preset `chat-64k` con el contexto elevado) |
| Tipos de cuantizacion | Pesos compatibles: 418 tensores en Q4_K y 313 en F32 (`UD-Q4_K_XL` de Unsloth) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No aplica al repositorio (no contiene pesos); el paquete compatible descarga pesos cuantizados mediante `loom-fetch` |

## Arquitectura y entrenamiento

Este repositorio no entrena ni publica un modelo: distribuye un parche (`apply.py`), un compilador de esquemas JSON a autómatas sobre bytes (`compiler/`) y utilidades de preparación de peticiones (`prepare-request.mjs`, `prepareRequest` en JS). El modelo subyacente tiene 30B parámetros, arquitectura no detallada en la información disponible, y se sirve con `hrx-loom[hf]==0.3.0` sobre el paquete `UD-Q4_K_XL` de Unsloth.

El mecanismo de control de formato funciona así: el compilador convierte el `json_schema` en un autómata con pila para estructuras anidadas; en cada paso de decodificación la GPU consulta el estado del autómata y descarta los tokens que lo invalidarían. El autómata también valida los tokens propuestos por la decodificación especulativa, de modo que los borradores inválidos se rechazan como cualquier otro borrador incorrecto y la decodificación especulativa permanece activa. Las reglas comienzan tras el razonamiento, con una excepción: durante el razonamiento previo a una respuesta restringida el modelo no puede emitir el prefijo `<|`, para evitar que una cita de ese patrón rompa el estado del autómata. El servidor detecta el fin del razonamiento en el texto generado. No se especifica en la información disponible si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto con salida JSON garantizada frente a un `json_schema` en seis formatos de prueba (30/30 respuestas válidas medidas).
- Llamadas a herramientas forzadas (`tool_choice: "required"` y función con nombre) en ocho tipos de petición (40/40 válidas medidas).
- Llamadas a funciones en formato nativo de Glimmer (el compilador propio es necesario; las tablas del parche de Qwen 4 no son compatibles).
- Razonamiento configurable mediante `reasoning_effort` con niveles `low` y `high`.
- Decodificación especulativa compatible con las restricciones de formato.
- Servicio multitarea: se midieron 2 y 4 peticiones en paralelo.
- No se documentan capacidades de visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- Agentes con llamadas a herramientas obligatorias: con `tool_choice: "required"`, cada turno garantiza que el modelo emita una llamada de función conforme a su esquema, útil en orquestadores que validan argumentos antes de ejecutar.
- Extracción de datos estructurados: el compilador convierte un `json_schema` en un autómata y evita tokens inválidos, de modo que la salida se puede parsear sin reintentos en pipelines de ETL.
- APIs locales de chat con formato fijo: con `response_format` de tipo `json_schema` se elimina la necesidad de postprocesado o reparación de JSON en servidores propios sobre Strix Halo.
- Inferencia privada en hardware AMD integrado: la configuración medida ocupa 22,9 GiB de memoria GPU en un Ryzen AI Max+ 395 con 128 GB, lo que permite desplegar el modelo de 30B en un equipo sin GPU discreta.
- Razonamiento con presupuesto de tokens: `reasoning_effort` `low` y `high` permiten ajustar la profundidad de razonamiento; las pruebas midieron salidas válidas en ambos niveles.
- Servicio multiusuario modesto: con 2 y 4 peticiones concurrentes se midieron 38,5 y 51,3 tok/s totales, adecuado para un entorno de desarrollo compartido o una API interna de bajo tráfico.
- Evaluación de formatos sin reintentos: al validarse el formato en el propio decodificador, sirve como banco de pruebas para comparar variantes del modelo base (por ejemplo, variantes con menos razonamiento).

## Benchmarks y rendimiento

Mediciones del autor el 2027-01-01 en un Ryzen AI Max+ 395 (Strix Halo), 128 GB, Linux, preset `chat-64k` con contexto ampliado a 131.072 tokens. Las muestras son pequeñas: unas dos respuestas de distinta longitud por cifra, mediana de dos peticiones.

| Prueba | Ordinary | Thinkingless |
|---|---|---|
| Respuestas JSON válidas, seis formatos | 30 de 30 | 30 de 30 |
| Llamadas a herramientas forzadas, ocho tipos | 40 de 40 | 40 de 40 |
| Decodificación, código, tras 3.400 / 16.000 tokens | 51,7 / 59,3 tok/s | 55,6 / 58,1 tok/s |
| Decodificación, prosa, tras 3.400 / 16.000 tokens | 25,7 / 24,3 tok/s | 23,2 / 22,3 tok/s |
| Decodificación con formato JSON / texto libre | 34,5 / 47,8 tok/s | 41,3 / 44,5 tok/s |
| 2 / 4 peticiones en paralelo, total | 38,5 / 51,3 tok/s | 36,3 / 50,2 tok/s |
| Memoria GPU máxima | 22,9 GiB | 22,8 GiB |

El coste del formato JSON fue de un 28 % en una ejecución y un 7 % en la otra; el autor indica que no conoce el coste real. "Válida" significa que la respuesta terminó satisfaciendo su esquema, o que invocó solo herramientas ofrecidas con argumentos conformes a sus esquemas. Aproximadamente la mitad de las respuestas fueron codiciosas y la mitad muestreadas. No se han publicado resultados de benchmarks de referencia (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 22,9 GiB de memoria GPU máxima medida con el configurado `--memory_bytes=44gib` y pesos `UD-Q4_K_XL`.
- GPU recomendadas: Strix Halo (gfx1151), es decir, Ryzen AI Max+ 395; el parche es experimental y está soportado solo en Loom 0.3.0 sobre esa arquitectura.
- No cabe en GPU de consumo convencional (RTX 4090 o similar) según la información disponible; el objetivo es un acelerador integrado AMD con memoria unificada.
- Opciones de despliegue: `loom-serve` 0.3.0 (`hrx-loom[hf]==0.3.0`), con descarga de pesos vía `loom-fetch`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de entorno: Python 3.12 o superior, git, Node.js 20 o superior y unos 18 GB para los pesos.
- Latencia y throughput: cifras de la tabla de benchmarks (decodificación de 22 a 59 tok/s; formato JSON entre un 7 % y un 28 % más lento).
- El autor advierte de que las mediciones se hicieron con `loom-serve` 0.3.0 más tres correcciones posteriores de AMD, no con la instalación descrita, y que esa combinación no se ha probado en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `magnusgille/muse-glimmer-1.5-loom-json-tools` | 30B (base) | 131.072 tokens en la configuración medida | 30/30 JSON válidos, 40/40 tool calls válidas (pruebas internas) | MIT | Repositorio de parche; sin pesos |
| `loom-fun/Muse-Glimmer-1.5-30B-UD-Q4_K_XL-loom` | 30B | Preset `chat-64k` de base | No disponible | No disponible | Paquete de pesos/programa revisado |
| `Ash-Eriga/Muse-Glimmer-1.5-30B-Thinkingless` | 30B | No disponible | 30/30 y 40/40 válidas en las mismas pruebas | No disponible | Pesos `Q4_K_M` no compatibles con este paquete |
| `magnusgille/qwen4-loom-json-tools` | No disponible | No disponible | No disponible | No disponible | Parche hermano para Qwen 4 |

Las tablas del compilador del parche de Qwen 4 no son compatibles con este repositorio, porque Glimmer emite las llamadas a herramientas con otra sintaxis.

## Limitaciones y advertencias

- Experimental y restringido: solo Loom 0.3.0 sobre Strix Halo (gfx1151). No hay garantía de funcionamiento en otra GPU o versión.
- Repositorio sin pesos: requiere descargar el paquete base en la revisión exacta `f9c2605dc4ebf74df66d73342575b9e2718769b8` y aplicar el parche con `apply.py`.
- Incompatibilidad de pesos: solo son válidos los archivos con los mismos tipos de tensor que `UD-Q4_K_XL` (418 tensores Q4_K y 313 F32). Con el `Q4_K_M` de Thinkingless el servidor arranca pero la salida es inútil.
- El modelo no ve el esquema: las peticiones pasan por un compilador que produce una tabla en el campo `constraint`; el autor recomienda describir los campos en el prompt o se pueden obtener respuestas válidas pero inútiles.
- Riesgo de alucinación: no se documenta evaluación de fidelidad del contenido, solo de conformidad sintáctica con el esquema.
- Razonamiento previo: en respuestas restringidas el modelo no puede emitir el prefijo `<|` durante el razonamiento; las reglas comienzan tras la detección del fin del razonamiento.
- Muestras pequeñas: los porcentajes de validez y las cifras de velocidad provienen de dos respuestas por medición y de la mediana de dos peticiones.
- Coste de rendimiento del formato JSON: entre un 7 % y un 28 % más lento según la ejecución.
- Seguridad del servidor: `loom-serve` no tiene autenticación y su puerto HTTP acepta administración del modelo; debe mantenerse en localhost o detrás de un proxy.
- Sesgos e idiomas: no disponible en la información proporcionada.
- Licencia MIT declarada por el autor; conviene verificar las condiciones del modelo base y del paquete de pesos antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/magnusgille/muse-glimmer-1.5-loom-json-tools
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Paquete Loom de referencia (Unsloth): https://huggingface.co/loom-fun/Muse-Glimmer-1.5-30B-UD-Q4_K_XL-loom
- Variante Thinkingless: https://huggingface.co/Ash-Eriga/Muse-Glimmer-1.5-30B-Thinkingless
- Parche hermano para Qwen 4: https://huggingface.co/magnusgille/qwen4-loom-json-tools
- Detalles de los benchmarks: `BENCHMARKS.md` dentro del repositorio
- Compilador de esquemas: directorio `compiler/` del repositorio
