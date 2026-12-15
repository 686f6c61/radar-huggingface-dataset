# mixture88/DeepSeek-V4.1-Flash-1214-Basalt-Ada-Benchmarks

## Resumen

Repositorio de benchmarks y mediciones de ingenieria locales publicado por el usuario mixture88 bajo el identificador `mixture88/DeepSeek-V4.1-Flash-1214-Basalt-Ada-Benchmarks`. No contiene pesos de modelo: es un conjunto de resultados experimentales sobre el despliegue de una variante denominada DeepSeek V4.1 Flash 1214 con adaptadores Basalt-Ada, ejecutada en dos GPU RTX 4090. El material documenta tiempos de resolución verificada, latencias de primer token, velocidades de decodificación y una comprobación de enrutamiento de expertos en modo respuesta.

El contenido es relevante para quien evalúe despliegues locales de modelos de mezcla de expertos (MoE) en hardware de consumo: aporta metodologia reproducible (tres rondas con orden rotado, contadores de cache fria y caliente, intervalos de confianza por remuestreo pareado) y advierte explicitamente de que las diferencias pequenas no constituyen evidencia fuerte ni un ranking general. La informacion disponible no incluye arquitectura, numero de parametros, contexto, licencia ni idiomas del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con enrutamiento de expertos (deducido de las referencias a "routed experts" y "expert gate tables"); detalles de la arquitectura del modelo base no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona precision de pesos variable entre despliegues y un banco "IQ") |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene tablas de compuertas de expertos calibradas y listas de permutacion binarias, no pesos) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base ni su proceso de entrenamiento. El material se centra en el despliegue: un modelo MoE de la familia DeepSeek V4.1 Flash (version 1214) con adaptadores Basalt-Ada, ejecutado sobre dos RTX 4090 con perfiles de mezcla de adaptadores denominados AdaMix 2.5 Mean2, AdaMix 2.23 Mean2 y AdaMix 2.23 Sprint. Los perfiles rapidos pueden sustituir algunas contribuciones de expertos no residentes de bajo peso por medias ajustadas, lo que puede alterar las salidas.

La innovacion tecnica documentada es DSpark probabilistico, una forma de decodificacion especulativa con ventanas de hasta seis tokens y una lista corta de borradores compartida. Se incluyen ficheros binarios opcionales con una permutacion completa de 128 expertos por etapa y su inversa. Las tablas de compuertas de expertos calibradas se distribuyen por separado de los pesos del modelo.

## Capacidades

- Generacion de codigo en JavaScript: las tareas del bloque Desktop SDK cubren historial de navegador, seleccion de teclado con elementos deshabilitados y mapeo de puntero en un viewport escalado.
- Uso de herramientas: el bloque Tool suite Max emplea herramientas restringidas y 8.192 tokens generados por proyecto.
- Flujos de agente con multiples turnos: los tiempos de finalizacion incluyen inferencia, turnos de herramienta y validacion.
- Razonamiento sobre dominios diversos en la comprobacion de enrutamiento: Ruby, Rails, Rust, Three.js, WebGPU, arte y flujos de trabajo con herramientas.
- Decodificacion acelerada mediante DSpark probabilistico.
- Capacidades multilingues, vision, audio o modo de pensamiento: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de despliegues locales en hardware de consumo: el repositorio permite comparar tres perfiles de adaptador sobre dos RTX 4090 con la misma suite de tareas, midiendo segundos por solucion verificada (28,00 s para Sprint frente a 39,48 s para Mean2 en Desktop SDK High).
- Reparacion automatizada de codigo JavaScript: las tres tareas del bloque Desktop SDK (historial de navegador, seleccion de teclado, mapeo de puntero) sirven como banco de pruebas para pipelines de reparacion con validacion contra tests publicos e independientes.
- Integracion en pipelines de CI/CD con herramientas restringidas: el bloque Tool suite Max, con 8.192 tokens generados por proyecto y herramientas limitadas, modela un entorno de ejecucion acotado y auditable.
- Planificacion de infraestructura de inferencia: las mediciones de primer token en frio (7,58-8,40 s) y en caliente (1,61-1,76 s) permiten dimensionar caches de prompt y politicas de sesion.
- Seleccion de perfil de adaptador segun objetivo: Sprint reduce el tiempo total en SDK (336,04 s frente a 473,81 s) mientras Mean2 obtiene mejor resultado en Max frente a Sprint (171,02 s frente a 222,93 s), lo que orienta la eleccion segun la carga.
- Validacion de tecnicas de decodificacion especulativa: la comparacion de NLL entre ruta completa y ruta acelerada (0,30338 frente a 0,30219 en AdaMix 2.5 Mean2) sirve para medir el coste de aproximar la residencia de expertos.
- Analisis de enrutamiento de expertos: los ficheros de permutacion de 128 expertos por etapa permiten reproducir y auditar las listas de residentes por capa.

## Benchmarks y rendimiento

Resultados de tiempo hasta solucion verificada (tres rondas con orden rotado, DSpark probabilistico, dos RTX 4090, adaptadores desactivados):

| Estudio | Perfil | Aprobadas | Total s | s por exito | Mediana exito s | Mediana decodificacion tok/s |
|---|---|---:|---:|---:|---:|---:|
| Desktop SDK High | ada25_mean2 | 12/12 | 473,81 | 39,48 | 27,65 | 101,79 |
| Desktop SDK High | ada223_mean2 | 12/12 | 500,07 | 41,67 | 25,61 | 110,26 |
| Desktop SDK High | ada223_sprint | 12/12 | 336,04 | 28,00 | 22,38 | 112,87 |
| Tool suite Max | ada25_mean2 | 9/9 | 171,02 | 19,00 | 20,33 | 105,63 |
| Tool suite Max | ada223_mean2 | 9/9 | 236,58 | 26,29 | 18,40 | 108,79 |
| Tool suite Max | ada223_sprint | 9/9 | 222,93 | 24,77 | 25,60 | 108,38 |

Latencias de primer token en Desktop SDK:

| Perfil | Transiciones frio/caliente verificadas | Mediana frio s | Mediana caliente s | Errores de driver |
|---|---:|---:|---:|---:|
| ada25_mean2 | 3/3 | 8,40 | 1,76 | 0 |
| ada223_mean2 | 3/3 | 7,58 | 1,68 | 0 |
| ada223_sprint | 3/3 | 7,75 | 1,61 | 0 |

Diferencias pareadas de duracion (se resta el segundo perfil al primero; negativo indica menos tiempo para el primero):

| Estudio | Comparacion | Primero mas rapido | Muro | Tokens | Tiempo por token | Otro |
|---|---|---:|---:|---:|---:|---:|
| SDK | ada223_mean2 menos ada25_mean2 | 8/12 | +26,26 | +58,49 | -26,95 | -5,28 |
| SDK | ada223_sprint menos ada223_mean2 | 6/12 | -164,03 | -155,79 | +2,37 | -10,61 |
| SDK | ada223_sprint menos ada25_mean2 | 8/12 | -137,77 | -101,61 | -20,28 | -15,88 |
| MAX | ada223_mean2 menos ada25_mean2 | 4/9 | +65,56 | +73,99 | -7,07 | -1,36 |
| MAX | ada223_sprint menos ada223_mean2 | 3/9 | -13,66 | -10,76 | -2,25 | -0,65 |
| MAX | ada223_sprint menos ada25_mean2 | 3/9 | +51,91 | +63,00 | -9,09 | -2,01 |

Comprobacion de enrutamiento de expertos en modo respuesta (110 de 252 respuestas retenidas, 38.049 tokens puntuados, seis expertos enrutados):

| Perfil | Expertos residentes | NLL completa | NLL rapida | Diferencia e intervalo 95% pareado | Tokens top-1 correctos completo / rapido |
|---|---:|---:|---:|---:|---:|
| AdaMix 2.5 Mean2 | 78 | 0,30338 | 0,30219 | -0,00119 [-0,00229, -0,00015] | 34.956 / 34.977 |
| AdaMix 2.23 Sprint | 87 | 0,30472 | 0,30271 | -0,00201 [-0,00361, -0,00047] | 34.942 / 34.976 |

## Requisitos de hardware

- VRAM estimada: no disponible; el despliegue de referencia usa dos RTX 4090 (24 GB cada una, 48 GB en total).
- GPU recomendadas: dos RTX 4090 segun las mediciones publicadas; no se documentan otras configuraciones.
- Cabe en GPU de consumo: si, en la configuracion de dos RTX 4090 24 GB descrita.
- Opciones de despliegue: no se especifican frameworks de inferencia; se mencionan un servidor local con tiempos de servidor, un cliente de tareas, un "Harness" local y un SDK de escritorio.
- Latencia y throughput: mediana de decodificacion entre 101,79 y 112,87 tok/s; primer token en frio de 7,58 a 8,40 s y en caliente de 1,61 a 1,76 s; medianas de exito entre 18,40 y 27,65 s segun estudio y perfil.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables; la propia model card advierte de que las mediciones no establecen un ranking general y que los despliegues pueden diferir en precision de pesos, colocacion de expertos, build del runtime, adaptador, estado de cache y longitud generada.

## Limitaciones y advertencias

- Las mediciones son de un despliegue concreto y no constituyen un ranking general del modelo.
- Un tiempo total bajo puede deberse a una salida temprana por llamada a herramienta invalida; los intentos fallidos se contabilizan en los totales.
- Los perfiles rapidos pueden sustituir contribuciones de expertos no residentes de bajo peso por medias ajustadas, lo que puede producir salidas distintas.
- La comprobacion de enrutamiento usa continuaciones forzadas y residencia estatica, por lo que no mide generacion libre, cache dinamica ni probabilidad de resolver una tarea.
- El estudio repetido contiene solo tres rondas de despliegue; diferencias pequenas son evidencia debil.
- La comparacion de NLL es descriptiva y no establece causalidad.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni restricciones de licencia para uso comercial.
- El numero de descargas y likes es cero, y el repositorio no incluye pesos del modelo, solo resultados y ficheros auxiliares.

## Enlaces

- Repositorio de benchmarks: https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-Basalt-Ada-Benchmarks
- Tablas de compuertas de expertos calibradas: https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-Basalt-Ada-Gates/tree/a09caec2c21f6d331fc42ea7fe49fc750a82fe43
