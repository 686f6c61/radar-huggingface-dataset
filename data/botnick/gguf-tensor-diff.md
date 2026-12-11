# botnick/gguf-tensor-diff

## Resumen

`botnick/gguf-tensor-diff` no es un modelo de lenguaje, sino una herramienta de verificación de ficheros GGUF publicada como repositorio en Hugging Face. Desarrollada por el autor `botnick` en el ecosistema de Srida.ai, resuelve un problema concreto de la cadena de suministro de modelos cuantizados: demostrar criptográficamente qué tensores de un GGUF publicado difieren del fichero base y que el resto permanece idéntico byte a byte.

La herramienta se distribuye como un único script Python (`ggdiff.py`) que solo depende de la biblioteca estándar: no requiere llama.cpp, ni numpy, ni GPU. Ofrece subcomandos para listar tensores, calcular manifiestos SHA-256, comparar ficheros, probar una modificación declarada, injertar tensores entre ficheros, extraer un tensor suelto y comprobar que dos servidores compatibles con la API de OpenAI devuelven respuestas idénticas a temperatura 0.

Su relevancia actual radica en la trazabilidad de publicaciones GGUF: permite a un tercero verificar que un fichero "parcheado" cambió exactamente los tensores anunciados y ninguno más, e incluso leer solo las cabeceras de ficheros remotos de decenas de GiB mediante peticiones HTTP range. El repositorio es de tamaño 0.0 GB, con 314 descargas y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Herramienta de línea de comandos en Python (no es un modelo neuronal) |
| Parametros totales | 97.216 (dato del campo safetensors del repo; no corresponde a pesos de un modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica como modelo; opera sobre ficheros GGUF con cualquier cuantización (Q4_K_M, F32, etc.) |
| Idiomas soportados | Inglés y tailandés (documentación y mensajes de la herramienta) |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica; consume y produce ficheros GGUF |

## Arquitectura y entrenamiento

No hay entrenamiento ni arquitectura neuronal. `ggdiff` es una utilidad de línea de comandos escrita en Python 3.9+ que parsea la estructura de ficheros GGUF (cabecera, metadatos clave-valor y tabla de tensores) y aplica funciones de hash SHA-256 sobre los bloques de datos de cada tensor. El diseño evita dependencias externas para maximizar la portabilidad en entornos de CI y máquinas sin GPU.

La innovación técnica principal es el uso de peticiones HTTP range para inspeccionar ficheros GGUF remotos sin descargarlos completos: según la model card, listar los tensores de un fichero de 33,7 GiB o extraer un tensor de 32.768 bytes de un GGUF de 33,6 GiB requirió leer 21,3 MiB en 6 peticiones range, en unos 6 segundos (medición del 2026-12-08). El subcomando `prove` combina comprobaciones de igualdad de nombres de tensor, hashes por tensor, número exacto de tensores cambiados, coincidencia byte a byte con un fichero de referencia y metadatos idénticos salvo claves permitidas, devolviendo código de salida 0 o 1.

## Capacidades

- Listado de contenido de un GGUF leyendo solo la cabecera (`ggdiff ls`).
- Cálculo de manifiestos SHA-256 por tensor y de metadatos, exportables como JSON pequeño y publicable (`ggdiff hash`).
- Comparación de tensores y metadatos entre dos ficheros (`ggdiff diff`).
- Prueba formal de que un fichero nuevo es el base con exactamente N tensores cambiados y que esos tensores coinciden byte a byte con una referencia (`ggdiff prove`), con códigos de salida 0/1 aptos para CI.
- Injerto de tensores de un fichero origen sobre un base para generar un nuevo GGUF (`ggdiff graft`).
- Extracción de los datos crudos de un tensor concreto (`ggdiff fetch`).
- Comprobación de equivalencia determinista entre dos servidores compatibles con la API de OpenAI a temperatura 0 (`ggdiff same-answers`).
- Soporte de entrada local, URL HTTP(S), manifiestos y ficheros shard separados por comas.
- Detección de manipulaciones: un solo bit volteado en un tensor distinto del declarado hace fallar la prueba e identifica el tensor afectado.
- Interfaz en inglés y tailandés; sin interfaz gráfica ni API de servicio.

## Casos de uso

- Verificación de publicaciones GGUF en Hugging Face: un publicador puede adjuntar el manifiesto generado con `hash` y un tercero comprobar con `prove` que el fichero descargado solo difiere del base en los tensores anunciados, sin descargar todo el modelo.
- Auditoría de cadena de suministro en CI/CD: integrar `ggdiff prove` como paso de pipeline que falle (exit code 1) si un artefacto GGUF contiene tensores no declarados respecto al base aprobado.
- Detección de corrupción o manipulación en descargas: comparar el hash por tensor de un fichero descargado con el manifiesto oficial para localizar exactamente qué tensor se corrompió, en lugar de rechazar el fichero completo.
- Reproducibilidad de cuantizaciones: usar `diff` para documentar qué tensores cambian entre dos niveles de cuantización o entre dos ejecuciones del mismo conversor.
- Validación de parches y merges de modelos: `graft` permite construir un fichero con tensores sustituidos y `prove` certifica que el resultado contiene solo esos cambios respecto al base.
- Inspección remota de modelos grandes sin descargarlos: `ls` y `fetch` sobre URL permiten revisar la tabla de tensores o extraer un tensor concreto de un GGUF de decenas de GiB con unas pocas peticiones range.
- Control de calidad de despliegues: `same-answers` compara dos endpoints compatibles con OpenAI y confirma que devuelven respuestas idénticas carácter a carácter a temperatura 0, útil para validar réplicas tras un despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una medición operativa concreta: lectura de 21,3 MiB de un fichero de 33,6 GiB en 6 peticiones range y unos 6 segundos para extraer un tensor de 32.768 bytes, y ejecución de 20 tests unitarios en aproximadamente 5 segundos.

## Requisitos de hardware

- No requiere GPU ni VRAM: la herramienta se ejecuta en CPU.
- Requisitos de software: Python 3.9 o superior, solo biblioteca estándar; instalación opcional con `pip install .` para disponer del comando `ggdiff`.
- Memoria RAM: depende del tamaño del tensor procesado; el hashing se realiza por tensor, no sobre el fichero completo en memoria.
- Almacenamiento: el repositorio ocupa 0.0 GB; los ficheros GGUF analizados pueden ir de kilobytes (ejemplos de demostración de menos de 100 KB) a decenas de GiB.
- Despliegue: ejecución directa con `python3 ggdiff.py ...` o como comando instalado; apto para contenedores ligeros y runners de CI.
- Latencia: el quickstart completo tarda unos 4 segundos y la suite de tests unos 5 segundos en CPU; el acceso remoto por range depende de la latencia de red y del soporte del servidor.

## Comparativa con modelos similares

| Herramienta | Función principal | Dependencias | Verificación criptográfica por tensor | Acceso remoto por range | Licencia |
|---|---|---|---|---|---|
| gguf-tensor-diff | Diff y prueba de GGUF | Solo stdlib de Python | Sí (SHA-256 por tensor, exit code) | Sí | Apache-2.0 |
| gguf-tools / visores GGUF | Inspección de metadatos y tensores | Variable | No disponible en la información | No disponible en la información | No disponible en la información |
| Comparación por hash de fichero completo (sha256sum) | Integridad del fichero entero | Coreutils | No (solo fichero completo) | No | GPL |

La información disponible no permite comparar con otras herramientas de verificación por tensor con datos de rendimiento; los datos de la fila de visores GGUF y de `sha256sum` son características generales, no mediciones de este repositorio.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni realiza inferencia; cualquier expectativa de uso como LLM es incorrecta.
- La prueba `prove` certifica identidad byte a byte respecto a un base y una referencia dados; no garantiza que el fichero base o la referencia sean legítimos o seguros.
- El repositorio declara 97.216 parámetros en el campo safetensors, un dato que no corresponde a pesos de un modelo y que puede inducir a error en inventarios automáticos.
- Solo documentación en inglés y tailandés; no hay traducción al castellano.
- El acceso remoto por range depende de que el servidor HTTP soporte peticiones range; servidores que no lo hagan obligarán a descargas completas.
- La comprobación `same-answers` solo es válida a temperatura 0 y requiere que ambos servidores sean deterministas; no cubre diferencias de muestreo.
- Licencia Apache-2.0 permite uso comercial, pero la herramienta no incluye garantías; la corrección de la verificación depende de la implementación del parser GGUF.
- No se han publicado benchmarks ni auditorías de seguridad independientes en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/botnick/gguf-tensor-diff
- README en inglés: https://huggingface.co/botnick/gguf-tensor-diff/blob/main/README.en.md
- Licencia: https://huggingface.co/botnick/gguf-tensor-diff/blob/main/LICENSE
- Modelo de referencia Srida v1: https://huggingface.co/botnick/Srida-v1-Qwen4-35B-TH-Uncensored
- Sitio web del proyecto: https://srida.ai
