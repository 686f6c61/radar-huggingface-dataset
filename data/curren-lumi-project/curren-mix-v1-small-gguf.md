# Curren-Lumi-Project/curren-mix-v1-small-gguf

## Resumen

Curren mix v1 small es un modelo de conversion kana-kanji para el metodo de entrada japones Mozlumi (en su version movil, "Mozlumi mobile"), desarrollado por Curren Lumi Project como un ajuste fino de Miwa-Keita/zenz-v3.2-small. Su proposito concreto es corregir errores de mecanografiado tipicos de la entrada por flick (teclado 12 teclas) y por romaji, tareas que en un IME japones real degradan la precision de la conversion si el modelo base no esta adaptado a ese ruido de entrada.

El modelo tiene 95.058.432 parametros (aproximadamente 95 millones) y se distribuye como un unico fichero GGUF cuantizado a Q5_K_M pensado para llama.cpp, con un tamano de repositorio de 0,1 GB. Solo cubre el idioma japones y reutiliza el formato de prompt del modelo base de la familia zenz v3, por lo que no introduce cambios en la interfaz de inferencia respecto a sus predecesores.

Su relevancia practica es acotada pero clara: permite ejecutar en un telefono Android un modelo de conversion de al menos decenas de millones de parametros sin depender de un servidor, lo cual es inusual en IMEs japoneses de codigo abierto y lo hace interesante para quien necesite un sistema de entrada privado y offline. La licencia CC BY-SA 4.0, heredada del modelo base, condiciona su reutilizacion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia zenz v3; arquitectura no detallada en la informacion disponible) |
| Parametros totales | 95.058.432 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (unico fichero publicado: `curren-mix-v1-small-Q5_K_M.gguf`) |
| Idiomas soportados | japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo: se indica unicamente que deriva de Miwa-Keita/zenz-v3.2-small, un modelo de conversion kana-kanji, y que mantiene el mismo formato de prompt que la familia zenz v3. El numero de parametros (95.058.432, del orden de 95 millones) situa al modelo en la gama de modelos pequenos ejecutables en dispositivos moviles o en CPU.

El entrenamiento consistio en un ajuste fino supervisado realizado por Curren Lumi Project sobre el modelo base, orientado especificamente a la correccion de erratas en entrada flick y romaji. Los datos provienen de una parte procesada de Miwa-Keita/zenz-v2.5-dataset; el autor indica que la porcion procedente de Wikipedia esta bajo CC BY-SA 4.0 y la procedente de llm-jp-corpus-v3 bajo ODC-BY y las condiciones de uso de Common Crawl. Ademas, se usaron datos derivados de Mozc (licencia BSD 3-Clause) para preparar el entrenamiento. No se informa del numero de tokens de entrenamiento, de la composicion exacta del dataset ni de si se aplico RLHF o DPO.

## Capacidades

- Conversion kana-kanji para japonés: transforma lecturas en hiragana/katakana en texto con kanji, sobre el formato de prompt heredado de zenz v3.
- Correccion de erratas de entrada: ajuste especifico para corregir errores de tecleo en modalidad flick (12 teclas) y en romaji.
- Integracion en metodo de entrada (IME): pensado para su uso dentro del cliente Mozlumi en Android.
- Ejecucion local y offline mediante llama.cpp en formato GGUF.
- Uso como modelo compatible con endpoints: el repositorio esta marcado como `endpoints_compatible`.
- Capacidades de razonamiento general, codigo, matematicas, vision, tool calling y agentes: no disponibles; el modelo esta restringido a la tarea de conversion de entrada.

## Casos de uso

- Metodo de entrada japones en Android: el modelo se integra en Mozlumi mobile para convertir lecturas en kanji mientras el usuario escribe con flick o romaji; su tamano (95 millones de parametros y Q5_K_M de ~0,1 GB en el repositorio) permite inferencia en el propio dispositivo sin conexion a la red.
- Correccion de erratas en tiempo real: al estar entrenado para reparar errores de tecleo, puede procesarse la cadena escrita antes de la conversion, de modo que "きょうわはれ" se convierta en "今日は晴れ" sin que el usuario reescriba la palabra.
- Ampliacion a teclados alternativos: el formato de prompt compatible con zenz v3 permite sustituir el modelo en cualquier IME japones ya compatible con zenz, ganando correccion de erratas sin cambiar la capa de integracion.
- Sistemas de entrada para dispositivos con recursos limitados: el modelo cabe en un repositorio de 0,1 GB y en cuantizacion Q5_K_M, lo que permite desplegarlo en terminales de baja memoria o en ordenadores sin GPU dedicada usando llama.cpp.
- Entornos con requisitos de privacidad: al ejecutarse en local, las cadenas de texto introducidas por el usuario no salen del dispositivo, adecuado para entornos corporativos o personales con restricciones de envio de datos a terceros.
- Evaluacion comparativa de IMEs de codigo abierto: sirve como referencia para comparar el efecto del ajuste por correccion de erratas frente al modelo base zenz-v3.2-small en metricas de precision de conversion sobre entradas ruidosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero Q5_K_M publicado ocupa dentro de un repositorio de 0,1 GB, y con 95 millones de parametros en 5 bits la carga en memoria es del orden de decenas de megabytes, muy por debajo de 1 GB.
- GPU recomendadas: no disponible; por tamano, no requiere GPU dedicada y caberia en cualquier GPU consumer, aunque no se han publicado pruebas concretas.
- Cabe en consumer GPU: si, por tamano del fichero cuantizado (del orden de decenas o cientos de MB en todo el repositorio), aunque no hay datos especificos por modelo de tarjeta.
- Caben alternativas en CPU y moviles: el autor indica que el modelo se usa en la version Android de Mozlumi, por lo que es viable en CPU de telefono.
- Opciones de despliegue: llama.cpp es el formato objetivo (GGUF Q5_K_M); el autor no menciona vLLM, Ollama ni TGI. El repositorio esta marcado como `endpoints_compatible`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Curren mix v1 small (GGUF) | 95.058.432 | no disponible | Conversion kana-kanji con correccion de erratas | CC BY-SA 4.0 | GGUF en Hugging Face, 127 descargas |
| Miwa-Keita/zenz-v3.2-small | no disponible en la informacion | no disponible | Conversion kana-kanji (modelo base) | CC BY-SA 4.0 | Hugging Face (referenciado como base) |
| Otros modelos de conversion kana-kanji equivalentes | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El ajuste por correccion de erratas puede sustituir palabras raras o jerga por palabras mas frecuentes; el autor lo advierte explicitamente.
- Hereda los sesgos y errores del modelo base zenz-v3.2-small y de los datos de entrenamiento, incluidos los de Wikipedia, llm-jp-corpus-v3 y Mozc.
- Cobertura linguistica limitada al japones; no es un modelo generalista y no debe usarse para generacion de texto libre, codigo o tareas fuera de la conversion de entrada.
- No se dispone de datos sobre longitud de contexto, promt exacto ni tolerancia a entradas largas; cualquier integracion debe validarse empiricamente.
- Licencia CC BY-SA 4.0: obliga al reconocimiento de autor, permite uso comercial, pero impone que las obras derivadas se distribuyan bajo la misma licencia; ademas, el modelo base es tambien CC BY-SA 4.0, por lo que las condiciones se arrastran.
- Los datos de entrenamiento combinan licencias distintas (CC BY-SA 4.0, ODC-BY, condiciones de Common Crawl y BSD 3-Clause de Mozc); quien lo reutilice debe verificar el cumplimiento de todas ellas.
- Modelo con muy poca traccion (127 descargas, 0 likes en el momento de la consulta): no hay evidencia publica de calidad en produccion, ni benchmarks ni evaluaciones por terceros.
- El repo se actualizo por ultima vez el 29 de diciembre de 2026, dos dias despues de su creacion; conviene verificar la estabilidad del fichero y su SHA-256 publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Curren-Lumi-Project/curren-mix-v1-small-gguf
- Modelo base: https://huggingface.co/Miwa-Keita/zenz-v3.2-small
- Dataset de entrenamiento: https://huggingface.co/datasets/Miwa-Keita/zenz-v2.5-dataset
- Mozlumi (version movil): https://github.com/Curren-Lumi-Project/mozlumi-mobile
- Mozlumi (version PC): https://github.com/Curren-Lumi-Project/mozlumi
- Busqueda web: los resultados devueltos corresponden a marcas de relojes ("Curren Watches"), sin relacion alguna con este modelo; no se ha encontrado documentacion adicional.
