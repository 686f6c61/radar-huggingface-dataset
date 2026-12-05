# Glimmer-X/TACT-tiny-function-calling-model

## Resumen

TACT (Ternary Action-Calling Transformer) es un modelo de lenguaje extremadamente compacto desarrollado por Glimmer-X, disenado especificamente para la tarea de function calling en el contexto de control de dispositivos. Con solo 7,4 millones de parametros y unos pesos que ocupan 2,39 MB, el modelo lee una peticion en lenguaje natural junto con la lista de funciones que un dispositivo ofrece y devuelve las llamadas a funciones que ejecutan dicha peticion. Su relevancia radica en que, segun el autor, supera en precision a modelos abiertos hasta 700 veces mas grandes en pruebas de control de dispositivos.

La arquitectura es un transformer encoder-decoder con pesos ternarios (2 bits por valor en las capas lineales) y una anchura de 512 con 8 cabezas de atencion. Utiliza un unico bloque encoder aplicado 6 veces y un unico bloque decoder aplicado 4 veces, lo que supone un esquema de comparticion de pesos que reduce drasticamente el tamano del modelo. El vocabulario es de 4096 tokens mediante SentencePiece, con embeddings de 4 bits compartidos con la capa de salida.

El modelo esta pensado exclusivamente para control de dispositivos con peticiones en ingles: no mantiene conversaciones, sino que transforma una instruccion y un catalogo de funciones en una lista estructurada de llamadas JSON. Su licencia MIT y su reducidisimo consumo de recursos lo hacen interesante para despliegues en entornos con restricciones severas de memoria, como microcontroladores o dispositivos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con pesos compartidos (un bloque encoder x6, un bloque decoder x4), anchura 512, 8 cabezas |
| Parametros totales | 7,4 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos lineales ternarios a 2 bits; embeddings a 4 bits; activaciones a 8 bits en la entrada de cada capa lineal |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (tact.safetensors), tokenizer SentencePiece (tokenizer.model), config.json |

## Arquitectura y entrenamiento

TACT emplea un transformer encoder-decoder con un esquema de comparticion de pesos poco habitual: un unico bloque encoder se aplica seis veces y un unico bloque decoder se aplica cuatro veces. Las capas lineales usan pesos ternarios cuantizados a 2 bits, los embeddings se almacenan a 4 bits y las activaciones se cuantizan a 8 bits en la entrada de cada capa lineal. El vocabulario es de 4096 tokens con un tokenizador SentencePiece, y la capa de embedding se comparte con la capa de salida. Esta combinacion de pesos compartidos y cuantizacion agresiva es lo que permite reducir el modelo a 2,39 MB.

El entrenamiento se realiza en dos fases: un preentrenamiento sobre texto general en ingles y un ajuste posterior sobre 373.897 registros de function calling. Estos registros combinan escenarios de control de dispositivos generados con DeepSeek-V4.1-Flash y datos de Glaive Function Calling, el conjunto xLAM function-calling, Home Assistant Requests y Mobile Actions. La lista de funciones se proporciona en tiempo de ejecucion, de modo que un dispositivo nuevo solo necesita aportar su propio catalogo de funciones. No se menciona en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Generacion de llamadas a funciones (function calling / tool calling) a partir de peticiones en lenguaje natural y un catalogo de funciones definido en tiempo de ejecucion.
- Control de dispositivos: luces, termostatos, cerraduras y acciones moviles, entre otros escenarios cubiertos por los datos de entrenamiento.
- Salida estructurada en JSON con nombres de funcion y valores de argumentos, incluyendo multiples llamadas en una sola respuesta.
- Vinculacion dinamica de funciones: el metodo `bind` codifica la lista de funciones una sola vez y permite reutilizarla para multiples peticiones.
- Capacidad multilingue: no disponible (solo ingles).
- Modo de razonamiento o thinking: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Control de domotica local: el modelo se ejecuta en un hub o dispositivo de borde con recursos minimos y traduce ordenes como "apaga la luz del salon" en llamadas a funciones del sistema de domotica, sin necesidad de conexion a la nube.
- Automatizacion de asistentes de voz embebidos: integrado en un asistente con reconocimiento de voz, convierte la transcripcion en llamadas a funciones del dispositivo con un consumo de memoria inferior a 3 MB.
- Microcontroladores y sistemas embebidos: gracias a sus 2,39 MB de pesos, cabe en dispositivos con memoria flash y RAM muy limitadas donde otros modelos no pueden desplegarse.
- Pasarela de intenciones en aplicaciones moviles: interpreta peticiones del usuario y las traduce en acciones sobre APIs internas de la aplicacion (ajustes, notificaciones, navegacion) mediante el catalogo de funciones expuesto.
- Enrutamiento de comandos en sistemas de automatizacion industrial ligera: mapea instrucciones de operarios a funciones de control de actuadores definidas en tiempo de ejecucion.
- Prototipado rapido de integraciones de function calling: al ser un modelo de 2,39 MB con licencia MIT, permite validar pipelines de tool calling en local antes de escalar a modelos mayores.
- Filtrado y preprocesado de ordenes en pipelines mayores: actua como primera etapa que resuelve peticiones simples de control de dispositivos y deriva las complejas a un modelo mayor.

## Benchmarks y rendimiento

Precision en porcentaje sobre cuatro conjuntos de prueba de control de dispositivos. Una peticion se considera correcta cuando las llamadas de salida coinciden con las de referencia en nombres y en todos los valores de argumentos.

| Modelo / configuracion | Held-out | Authored | External-A | External-B | Media |
|---|---|---|---|---|---|
| TACT, media de tres entrenamientos | 76,5 | 82,8 | 83,1 | 78,9 | 80,3 |
| TACT, estos pesos | 75,1 | 83,3 | 85,4 | 78,9 | 80,7 |

El autor afirma que TACT es mas preciso que modelos abiertos hasta 700 veces mas grandes en estas pruebas, pero los numeros concretos de los otros nueve modelos no se incluyen en la informacion disponible; se remite al repositorio de codigo para consultarlos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB para los pesos (2,39 MB) mas activaciones y buffers; en la practica cabe en cualquier GPU, CPU o microcontrolador con unos pocos megabytes de memoria libre.
- GPU recomendadas: no se requiere GPU; el modelo esta pensado para ejecucion en CPU y dispositivos de borde. Cualquier GPU moderna (incluso integradas) puede ejecutarlo.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo e incluso en sistemas sin GPU.
- Opciones de despliegue: el autor proporciona el paquete Python `tact` (instalable desde GitHub) con API `tact.load()` y `model.bind(functions)`. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TACT | 7,4 M | No disponible | Function calling para control de dispositivos, pesos ternarios | MIT | Hugging Face, GitHub, demo en Spaces |
| xLAM (familia) | No disponible en la informacion | No disponible | Function calling general | No disponible | Usado como fuente de datos de entrenamiento |
| Glaive Function Calling (datos) | No aplica (conjunto de datos) | No aplica | Datos de entrenamiento de function calling | No disponible | Usado como fuente de datos |

No se dispone en la informacion proporcionada de datos comparativos detallados (parametros, contexto, rendimiento) de los nueve modelos abiertos de function calling con los que el autor compara a TACT. Para consultarlos, se remite al repositorio de codigo indicado en la model card.

## Limitaciones y advertencias

- El modelo solo soporta ingles; las peticiones en otros idiomas no estan cubiertas.
- No mantiene conversaciones: devuelve llamadas a funciones y no genera respuestas dialogicas.
- Esta especializado en control de dispositivos; su rendimiento en dominios de function calling distintos puede degradarse.
- La longitud de contexto no esta documentada, lo que dificulta planificar el tamano maximo del catalogo de funciones o de la peticion.
- Riesgo de alucinacion en nombres de funciones o valores de argumentos no presentes en el catalogo proporcionado, dado el reducido tamano del modelo.
- La cuantizacion ternaria y de 4 bits puede introducir perdida de precision frente a un modelo equivalente en punto flotante; los resultados reportados ya reflejan esta configuracion.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El modelo tiene muy pocas descargas y likes en Hugging Face en el momento de la consulta, por lo que la validacion por parte de la comunidad es limitada.
- No se han publicado datos de latencia ni throughput, lo que impide estimar costes de despliegue a escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Glimmer-X/TACT-tiny-function-calling-model
- Demo en el navegador: https://huggingface.co/spaces/Glimmer-X/TACT-demo
- Paper (Zenodo): https://doi.org/10.5281/zenodo.24529121
- Codigo en GitHub: https://github.com/Glimmer-X/TACT-tiny-function-calling-model
