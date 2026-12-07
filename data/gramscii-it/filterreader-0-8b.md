# Gramscii-IT/FilterReader-0.8B

## Resumen

FilterReader-0.8B es un adaptador LoRA de rango 16 sobre Qwen3.5-0.8B, desarrollado por Gramscii-IT, especializado en una tarea muy concreta: extraer los filtros estructurados de una consulta de busqueda en lenguaje natural y mapearlos a los codigos que declara un catalogo (inmobiliario, de subvenciones o de licitaciones publicas). El modelo no genera texto libre, sino una lista en Markdown con una linea por filtro, devolviendo `none` en aquellos que la peticion no solicita. Resuelve el problema clasico de la comprension de consultas en motores de busqueda estructurada, donde un LLM generalista tiende a inventar codigos o a rellenar filtros no pedidos.

El modelo es relevante por su tamano extremadamente reducido: 10,8 millones de parametros totales en el adaptador, sobre una base de 0,8B, lo que permite desplegarlo en CPU o en GPUs de consumo con latencias muy bajas. Esta disenado para integrarse en un pipeline mayor junto a otros adaptadores del mismo autor (reparacion semantica, desempate y traduccion) sobre la misma base Qwen3.5-0.8B cuantizada a Q8_0, con decodificacion greedy y modo thinking desactivado. Su enfoque es claramente de produccion: validacion estricta de la salida por parte del motor que lo invoca, rechazo de codigos no declarados y entrenamiento por destilacion desde un Qwen 27B con filtrado automatico de ejemplos aceptados.

La licencia Apache 2.0 y el formato GGUF del adaptador facilitan su uso comercial y su despliegue con llama.cpp. Los idiomas soportados son italiano e ingles, y los benchmarks publicados se centran en dos dominios: preguntas sobre subvenciones y licitaciones italianas, y busquedas inmobiliarias reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre transformer Qwen3.5-0.8B |
| Parametros totales | 10.822.656 (adaptador); base Qwen3.5-0.8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configuracion recomendada con `-c 16384`) |
| Tipos de cuantizacion | Adaptador en F16 (GGUF); base recomendada en Q8_0 |
| Idiomas soportados | Italiano (it), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA F16, 21.671.008 bytes) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 sobre la base Qwen3.5-0.8B, un transformer denso de 0,8B parametros. El adaptador se distribuye en formato GGUF F16 con un tamano de 21.671.008 bytes y hash sha256 `49bc601833e79b615c390fa4db20e733717aa915f905a5ec7afc843463068f64`. Se ejecuta con llama.cpp cargando la base en Q8_0 y el adaptador con `--lora`, usando plantilla Jinja (`--jinja`) y contexto de 16.384 tokens.

El entrenamiento se realizo por destilacion desde un Qwen 27B que genero 15.605 lecturas de filtros (12.353 en italiano y 3.252 en ingles), con 1.301 adicionales reservadas para validacion. Cada ejemplo se conservo solo si las comprobaciones del motor lo aceptaban: 6.775 preguntas sobre subvenciones y licitaciones (italiano e ingles) y 8.830 busquedas inmobiliarias italianas sobre un catalogo real. La mayoria de las busquedas inmobiliarias se generaron a partir de un guion de filtros y se retuvieron solo si la lectura nombraba exactamente los codigos del guion y la peticion escribia cada lugar e importe. Se entreno una epoca en Leonardo (CINECA) con 1.951 actualizaciones a batch 8. No se menciona RLHF ni DPO.

## Capacidades

- Extraccion de filtros estructurados desde lenguaje natural y mapeo a codigos declarados por un catalogo.
- Emision de salida en formato Markdown con una linea por filtro, devolviendo `none` cuando la peticion no solicita ese filtro.
- Comprension de consultas sobre subvenciones y licitaciones publicas (importes, fechas, estados, tipos).
- Comprension de busquedas inmobiliarias: localidades, pedanias, barrios, posicion en la localidad, tipos de inmueble, habitaciones, precio o superficie entre dos limites, alquiler mensual con gastos, clase energetica, calefaccion, servicios cercanos (colegios, paradas, parques, comercios) y distancia en kilometros desde una direccion.
- Capacidad multilingue limitada a italiano e ingles.
- No soporta tool calling ni function calling de forma nativa; su funcion es precisamente la de un extractor de parametros para un motor externo.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Motor de busqueda de subvenciones publicas: el modelo traduce la consulta del usuario ("ayudas para pymes en Lombardia de hasta 50.000 euros") en una lista de filtros con los codigos del catalogo de convocatorias, que el motor aplica directamente sobre la base de datos.
- Portal inmobiliario: interpreta peticiones tipicas de una agencia ("piso de tres habitaciones en el centro de Bolonia por menos de 1.200 al mes con parking") y las convierte en filtros estructurados sobre el catalogo de inmuebles.
- Asistente de busqueda en atencion al cliente: al devolver `none` en los filtros no solicitados, evita resultados vacios por filtros espurios, un fallo frecuente en LLMs generalistas.
- Preprocesamiento en pipelines RAG o de busqueda hibrida: actua como primera etapa que normaliza la consulta antes de recuperar documentos o registros.
- Despliegue en edge o CPU: con 0,8B de base en Q8_0 y un adaptador de 21 MB, puede ejecutarse en servidores modestos o incluso en portatiles con llama.cpp, sirviendo a un motor de busqueda interno sin costes de GPU.
- Extraccion de parametros para APIs de terceros: convierte lenguaje natural en parametros validables para una API de busqueda o de catalogos, rechazando codigos no declarados en el motor.
- Procesamiento por lotes de consultas historicas: permite reetiquetar grandes volumenes de busquedas registradas para analitica o mejora del catalogo.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| 100 preguntas sobre subvenciones y licitaciones italianas (italiano e ingles) | Preguntas con todos los filtros correctos (%) | 81,0 |
| 247 busquedas inmobiliarias italianas | Peticiones con todos los filtros correctos | 221 (89,5 %) |

Desglose de las 247 busquedas inmobiliarias: de las 47 que piden servicios cercanos, posicion en la localidad o distancia desde una direccion, 44 se leen correctamente; de las otras 200, 177 son correctas.

## Requisitos de hardware

- VRAM estimada para inferencia: la base Qwen3.5-0.8B en Q8_0 ocupa aproximadamente 0,8-1 GB, mas el adaptador F16 de 21 MB y el contexto. Con 16K de contexto, el consumo total ronda 2-3 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090, A100, H100). Tambien funciona en CPU.
- Cabe holgadamente en GPUs de consumo y en equipos sin GPU dedicada.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora` y `--jinja`), y cualquier runtime compatible con GGUF y adaptadores LoRA. No se documenta soporte para vLLM ni TGI en la informacion disponible.
- Latencia y throughput: el autor reporta 41 segundos para el benchmark de 100 preguntas sobre subvenciones (aproximadamente 0,41 s por consulta en su configuracion). No se detalla el hardware empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| FilterReader-0.8B | 10,8 M (adaptador) sobre 0,8B | 16.384 | Extraccion de filtros estructurados | Apache 2.0 |
| Qwen3.5-0.8B (base) | 0,8B | no disponible en la informacion | Generacion de texto general | no disponible |
| LLM generalista de mayor tamano (p. ej. Qwen 27B) | 27B | no disponible | Generacion general, usado como destilador | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Una distancia escrita en metros no se interpreta como distancia.
- Una localidad escrita dentro de la direccion desde la que se mide una distancia a veces se lee tambien como filtro de localidad.
- Dos numeros de habitaciones unidos por "o", y habitaciones pedidas como dormitorios, suelen leerse como un unico numero de habitaciones.
- Un barrio escrito sin su localidad a veces se lee con una localidad que la peticion no menciona.
- Una pregunta dirigida a la agencia que nombra una localidad a veces se interpreta como una busqueda en esa localidad.
- Lo que la peticion declara no necesitar ("no hace falta garaje") a veces se lee como solicitado.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente.
- Cobertura linguistica limitada a italiano e ingles; no se garantiza comportamiento en castellano.
- El modelo esta disenado para un dominio concreto (catalogos de subvenciones y de inmuebles); fuera de ese esquema su utilidad es limitada.
- Requiere que el motor externo valide la salida y rechace codigos no declarados; no debe usarse como generador de texto libre en produccion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de la base Qwen3.5-0.8B y de los datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Gramscii-IT/FilterReader-0.8B
- Base del adaptador (SemanticRepair-0.8B): https://huggingface.co/Gramscii-IT/SemanticRepair-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
