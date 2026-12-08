# botnick/gguf-tensor-diff

## Resumen

`botnick/gguf-tensor-diff` no es un modelo de lenguaje, sino una herramienta de verificacion escrita en Python que opera sobre ficheros GGUF (el formato de pesos de llama.cpp). Su funcion es comparar dos ficheros GGUF, calcular el hash SHA-256 de cada tensor y demostrar criptograficamente si un fichero nuevo es realmente una base con solo ciertos tensores modificados, y si esos tensores coinciden byte a byte con una referencia. Resuelve un problema concreto de la cadena de suministro de modelos: verificar que un GGUF parcheado o cuantizado no ha sufrido modificaciones no declaradas.

La implementacion es un unico fichero Python que usa solo la biblioteca estandar, sin llama.cpp, numpy ni GPU. Soporta lectura remota mediante peticiones HTTP range, de modo que puede listar, hashear o extraer un tensor de un GGUF de decenas de GiB leyendo solo los bytes necesarios. El repositorio no contiene pesos de modelo (tamano 0.0 GB) y el campo de parametros totales de safetensors (97.216) corresponde a los tensores de los ficheros de demostracion, no a un modelo entrenado.

Es relevante para desarrolladores que distribuyen o consumen GGUF cuantizados: permite publicar manifiestos de hashes pequenos, auditar parches de tensores y comprobar que dos servidores compatibles con OpenAI devuelven respuestas identicas a temperatura 0. La licencia es Apache 2.0 y los idiomas declarados en la model card son ingles y tailandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (herramienta de linea de comandos; no es un modelo neuronal) |
| Parametros totales | no disponible (el dato 97.216 de safetensors corresponde a los GGUF de demostracion, no a un modelo) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica al modelo; la herramienta lee y compara tensores en cualquier tipo GGUF (los ejemplos muestran Q8_0, Q4_K y F32) |
| Idiomas soportados | documentacion en ingles y tailandes (en, th) |
| Licencia | apache-2.0 |
| Formato de pesos | no aplica (trabaja sobre ficheros GGUF v3; genera manifiestos JSON con hashes SHA-256) |

## Arquitectura y entrenamiento

No hay arquitectura neuronal ni entrenamiento: es una utilidad de verificacion. El diseno se articula en torno a un parser de la cabecera GGUF v3 y a un motor de hashing SHA-256 por tensor, con soporte de lectura por HTTP range para ficheros locales, URLs, manifiestos generados por `hash` y shards separados por comas. Los subcomandos son `ls` (lee solo la cabecera), `hash` (manifiesto de hashes de todos los tensores mas metadatos), `diff` (tensores y claves de metadatos que difieren), `prove` (verificacion con codigo de salida 0 o 1), `graft` (reconstruccion copiando tensores de un origen sobre una base, con renombrado y prefijos de filas), `fetch` (extraccion de los bytes crudos de un tensor) y `same-answers` (compara dos servidores compatibles con OpenAI a temperatura 0).

La innovacion tecnica es la verificacion por rangos HTTP: en el ejemplo de la model card, listar un GGUF de 33,7 GiB requiere una sola lectura de cabecera, y extraer `output_hc_norm.weight` de un fichero de 33,6 GiB leyo 21,3 MiB en 6 peticiones range en unos 6 segundos, casi todo correspondiente a la cabecera con un vocabulario de 248.320 tokens. La suite incluye 20 tests unitarios (unos 5 segundos) y un quickstart que genera seis GGUF falsos de menos de 100 KB y levanta tres servidores locales en 127.0.0.1.

## Capacidades

- Listado de contenido de un GGUF leyendo solo la cabecera: numero de tensores, claves de metadatos, tipo y forma de cada tensor y offsets.
- Hashing SHA-256 por tensor y de metadatos, con manifiestos JSON pequenos y publicables.
- Diferenciacion de dos ficheros GGUF: tensores identicos, cambiados o presentes solo en un lado, y claves de metadatos divergentes.
- Prueba formal (`prove`) de que un fichero nuevo es una base con exactamente N tensores cambiados y que esos tensores son byte-identicos a una referencia, con codigo de salida 0 o 1.
- Reconstruccion (`graft`) de un GGUF copiando tensores de un origen sobre una base, con renombrado de tensores (`--rename`) y prefijos de filas (`--row-prefix`), generando un registro aceptable como `--ref`.
- Extraccion de los bytes crudos de un unico tensor (`fetch`), util para inspeccion o para alimentar otras herramientas.
- Comparacion de respuestas de dos servidores compatibles con OpenAI a temperatura 0 (`same-answers`).
- Lectura remota por HTTP range sobre URLs de model hubs, sin descargar el fichero completo.
- Soporte de shards separados por comas como una sola unidad logica.
- Sin dependencias externas: solo Python 3.9 o superior y biblioteca estandar; ejecutable como `python3 ggdiff.py` o instalable con `pip install .`.

## Casos de uso

- Auditoria de cuantizaciones: un publicador genera el GGUF en F16, lo cuantiza a Q4_K_M y usa `diff` y `hash` para documentar que solo cambian los tensores esperados; los consumidores verifican con `prove` contra el manifiesto publicado.
- Cadena de suministro de modelos: antes de desplegar un GGUF descargado de un hub, se compara contra el manifiesto del autor y se detecta cualquier tensor alterado o clave de metadatos inyectada, sin descargar los 30 GiB completos gracias a las peticiones range.
- Parches quirurgicos de tensores: `graft` permite sustituir tensores concretos (por ejemplo, cabezas de atencion o capas de normalizacion) de un modelo base por los de una version corregida, y `prove` certifica que el resultado contiene exactamente esos cambios.
- Reproducibilidad de releases: publicar el manifiesto JSON de hashes junto a cada release GGUF para que terceros puedan comprobar que el artefacto distribuido coincide con el que se valido.
- Validacion de despliegues: `same-answers` comprueba que dos instancias (por ejemplo, vLLM y llama.cpp) sirven el mismo modelo con respuestas identicas a temperatura 0, util en migraciones de infraestructura.
- Inspeccion selectiva de modelos grandes: `fetch` extrae un tensor concreto de un GGUF remoto de decenas de GiB en segundos, para analisis de pesos, debugging de cuantizacion o comparacion de embeddings entre versiones.
- Integracion en CI: los codigos de salida 0/1 de `prove` permiten bloquear un pipeline si un artefacto GGUF no coincide con la referencia esperada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye medidas operativas puntuales, no comparativas de calidad:

| Medicion | Valor |
|---|---|
| Listado de un GGUF de 33,7 GiB por HTTP range | una lectura de cabecera |
| Extraccion de un tensor de un GGUF de 33,6 GiB | 21,3 MiB leidos en 6 peticiones range, unos 6 segundos (medido el 2026-12-08) |
| Quickstart con seis GGUF de demostracion | unos 4 segundos |
| Suite de tests | 20 tests, unos 5 segundos |

## Requisitos de hardware

- CPU unicamente: no requiere GPU ni VRAM; el consumo de memoria depende del tamano de los tensores procesados, no del modelo completo cuando se usan lecturas range.
- Python 3.9 o superior; sin llama.cpp, numpy ni otras dependencias.
- Cabe en cualquier maquina de desarrollo convencional; los ejemplos de demostracion ocupan menos de 100 KB por fichero.
- Despliegue como script (`python3 ggdiff.py`) o como comando instalado con `pip install .`.
- Latencia dominada por la red en modo remoto: en el ejemplo, 6 segundos para extraer un tensor de un fichero de 33,6 GiB en un hub.
- No se dispone de datos de throughput para hashing completo de modelos grandes en local.

## Comparativa con modelos similares

No disponible. No se han proporcionado alternativas comparables en la informacion disponible; las herramientas habituales de inspeccion de GGUF (por ejemplo, las utilidades de llama.cpp) no se han documentado en esta ficha con datos verificables.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas; cualquier expectativa de inferencia es un error de categoria.
- Solo procesa GGUF v3; otros formatos (safetensors, PyTorch, ONNX) quedan fuera de su alcance.
- La prueba `prove` certifica identidad byte a byte respecto a una referencia y un numero esperado de tensores cambiados; no valida la calidad, seguridad ni correccion funcional del modelo resultante.
- El uso de peticiones HTTP range depende de que el servidor remoto las soporte; sin ese soporte, la herramienta no puede leer parcialmente el fichero.
- La documentacion esta en ingles y tailandes; no hay version en castellano.
- El repositorio no incluye pesos de modelo; el campo de parametros de safetensors (97.216) no debe interpretarse como tamano de un modelo entrenado.
- Licencia Apache 2.0: permite uso comercial y modificacion con las obligaciones habituales de atribucion y aviso de cambios; no se han documentado restricciones adicionales.
- El proyecto muestra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de adopcion ni de auditoria externa del codigo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/botnick/gguf-tensor-diff
- README en tailandes: https://huggingface.co/botnick/gguf-tensor-diff/blob/main/README.th.md
- Modelo de referencia citado en los ejemplos: https://huggingface.co/botnick/Srida-v1-Qwen4-35B-TH-Uncensored
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos distintos de los anteriores.
