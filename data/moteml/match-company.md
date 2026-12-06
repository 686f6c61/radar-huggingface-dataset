# moteml/match-company

## Resumen

MoteML match-company 0.4.0 es una herramienta de resolución de entidades (entity resolution) especializada en agrupar las distintas grafías de una misma empresa dentro de listas de proveedores, exportaciones de cuentas a pagar o catálogos de software. La desarrolla MoteML, una colección de utilidades para las fases de lectura, emparejamiento y etiquetado de pipelines de datos. El problema que resuelve es concreto: en un vendor master o en un listado de proveedores, variantes como "IBM Corp.", "I.B.M. Corporation" e "International Business Machines Corp" fragmentan el gasto, ocultan totales y provocan pagos duplicados.

La particularidad del proyecto es que no es un modelo entrenado y no publica pesos. Antes de construir nada, el equipo midió qué rendimiento ofrecían ya los métodos gratuitos: sobre 600 pares difíciles de nombres de proveedores federales de EE. UU., el emparejamiento difuso de palabras con limpieza de nombres y una regla de acrónimos igualó la precisión de un modelo de lenguaje de 27 mil millones de parámetros (83,7 % frente a 83,2 %). Al no haber nada que un modelo pequeño pudiera aprender que el método gratuito no hiciera ya, el repositorio empaqueta el método y distribuye únicamente su configuración (`settings.json`) y esta tarjeta.

El resultado es una herramienta determinista, ligera y ejecutable en CPU, orientada a nombres de empresa de estilo anglosajón y con licencia Apache 2.0. Es relevante ahora porque demuestra que, para ciertas tareas de normalización de datos, una heurística bien calibrada puede competir con LLM de gran tamaño a una fracción del coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; pipeline heuristico (limpieza de nombres + rapidfuzz WRatio + regla de acronimos + agrupacion por nombre lider) |
| Parametros totales | 0 (sin pesos; solo `settings.json`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (procesa nombres individuales, no secuencias) |
| Tipos de cuantizacion | no aplica (sin pesos) |
| Idiomas soportados | Ingles (nombres de empresa de estilo anglosajon); no probado en otros alfabetos |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible / no aplica (no distribuye pesos; incluye `settings.json`) |

## Arquitectura y entrenamiento

No hay entrenamiento ni red neuronal. El metodo consta de tres pasos. Primero, limpia ambos nombres: pasa a minusculas, elimina puntuacion, convierte "&" en "and", retira sufijos societarios (Inc, LLC, Corp...), y une letras sueltas para que "I.B.M." se convierta en "ibm". Segundo, declara que dos nombres son la misma empresa cuando la similitud rapidfuzz WRatio (biblioteca MIT de Max Bachmann) de los nombres limpios es de 0,86 o superior, o cuando uno de los nombres es el acronimo del otro. Tercero, agrupa una lista alrededor de un nombre lider por grupo, de modo que los grupos no puedan crecer mediante cadenas de coincidencias parciales.

La innovacion no esta en la arquitectura sino en la calibracion empirica: el umbral de similitud y la regla de corte se eligieron observando los 600 pares de nombres federales de prueba. Esto implica que la cifra reportada es una comprobacion in-sample, no un test limpio. El repositorio incluye el script que recalcula los numeros y el dataset asociado.

## Capacidades

- Emparejamiento por pares: dada una pareja de nombres, devuelve si son la misma empresa, una puntuacion y una explicacion (`why`).
- Agrupacion de listas: asigna a cada nombre de una lista un numero de grupo, de modo que los duplicados puedan revisarse y fusionarse.
- Limpieza normalizada de nombres: minusculas, eliminacion de puntuacion, expansion de "&", retirada de sufijos societarios y union de iniciales.
- Deteccion de acronimos: reconoce cuando un nombre es la forma abreviada del otro.
- Ejecucion en CPU: no requiere GPU ni infraestructura de inferencia neuronal.
- Integracion por CLI y por API de Python (`moteml.match_company`, `moteml.group_companies`).
- Soporte de listas de alias para los proveedores que importan (mencionado como mitigacion en la tarjeta).

## Casos de uso

- Deduplicacion de vendor master: procesar un CSV de proveedores con `moteml match company vendors.csv --column vendor_name --out grouped.csv` para obtener un numero de grupo por nombre, revisar los grupos y fusionar registros duplicados antes de consolidar el maestro.
- Consolidacion de gasto en cuentas a pagar: agrupar las variantes de un mismo proveedor en un export de AP para que los totales por proveedor no queden fragmentados entre "IBM Corp." e "I.B.M. Corporation".
- Limpieza de catalogos de software: normalizar listas de editores y publicadores de software donde aparecen formas abreviadas y completas de la misma empresa.
- Prevencion de pagos duplicados: detectar pares sospechosos antes de emitir pagos, usando la salida por pares con explicacion para justificar cada decision ante auditoria.
- Enriquecimiento de pipelines de datos: como paso previo a la fusion de registros en un pipeline mayor, agrupando nombres para luego resolver manualmente los casos dudosos.
- Revision asistida con alias: para proveedores estrategicos donde las marcas comerciales o los cambios de nombre no son visibles en las palabras ("FedEx" frente a "Federal Express Corporation"), complementar la herramienta con una lista de alias mantenida por el equipo.
- Validacion de datos maestros en integraciones: comprobar si dos sistemas con nombres de proveedor distintos se refieren a la misma entidad antes de mapear registros entre ellos.

## Benchmarks y rendimiento

Sobre 600 pares dificiles de nombres de proveedores federales de EE. UU. (los mismos pares para todos los metodos):

| Metodo | Aciertos |
|---|---|
| moteml match company | 83,7 % |
| qwen3.8:27b (modelo de lenguaje de 27 mil millones de parametros) | 83,2 % |
| rapidfuzz WRatio solo, sobre nombres limpios | 77,8 % |
| embeddings all-MiniLM-L6-v2 | 72,8 % |

Advertencia del autor: el matcher y el umbral de corte se eligieron observando estos nombres federales, por lo que la fila de moteml es una comprobacion, no un test limpio. Los pares de prueba, ejemplos y el script de recalculo estan en el dataset `moteml/match-company-bench`.

## Requisitos de hardware

- VRAM estimada: 0; la herramienta se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier maquina: portatil, contenedor o funcion serverless, al no cargar pesos neuronales.
- Opciones de despliegue: paquete Python `moteml[match]`, CLI `moteml match company` y API `moteml.match_company` / `moteml.group_companies`.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser procesamiento de cadenas con rapidfuzz, se espera un coste muy bajo por nombre, aunque no se publican cifras.

## Comparativa con modelos similares

| Herramienta | Tipo | Parametros | Contexto | Licencia | Prestacion en el benchmark |
|---|---|---|---|---|---|
| moteml match-company | Heuristica determinista | 0 | no aplica | Apache 2.0 | 83,7 % |
| qwen3.8:27b | LLM | 27 mil millones | no disponible | no disponible | 83,2 % |
| rapidfuzz WRatio (solo) | Libreria de similitud | 0 | no aplica | MIT | 77,8 % |
| all-MiniLM-L6-v2 | Modelo de embeddings | no disponible | no disponible | no disponible | 72,8 % |

## Limitaciones y advertencias

- Marcas comerciales y cambios de nombre son invisibles en las palabras: "FedEx" frente a "Federal Express Corporation", o "Harris Corp" frente a "L3Harris". Se recomienda mantener una lista de alias para los proveedores relevantes.
- Nombres que comparten solo parte de sus palabras se detectan aproximadamente 6 de cada 10 veces.
- Aproximadamente 1 de cada 11 empresas distintas que comparten una palabra distintiva se fusionan indebidamente ("Golden Brothers" y "Golden Technologies" se mantienen separadas, pero no todos los pares similares). Los grupos tienden ademas a agrupar familias corporativas ("Boeing" y "Boeing Distribution Services"). Revisar los grupos antes de fusionar registros.
- Solo procesa nombres: no usa direcciones ni identificadores fiscales, que resolverian muchos casos.
- Orientado a nombres de empresa de estilo anglosajon; no probado en otros alfabetos o idiomas.
- La cifra de precision es in-sample respecto al conjunto de calibracion; no debe tomarse como estimacion limpia de rendimiento en produccion.
- No hay pesos ni modelo entrenado que ajustar; el comportamiento depende por completo de la heuristica y de su configuracion.
- Licencia Apache 2.0, permisiva para uso comercial, sin restricciones adicionales indicadas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/moteml/match-company
- Dataset de benchmark: https://huggingface.co/datasets/moteml/match-company-bench
- Organizacion MoteML: https://huggingface.co/moteml
- rapidfuzz (biblioteca de similitud, MIT): https://github.com/rapidfuzz/RapidFuzz
- Contacto del autor: support@vigilguard.com
