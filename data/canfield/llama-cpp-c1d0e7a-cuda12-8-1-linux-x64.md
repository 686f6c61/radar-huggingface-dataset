# Canfield/llama.cpp-c1d0e7a-cuda12.8.1-linux-x64

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un artefacto de software: una compilación binaria de llama.cpp para Linux x86-64 con soporte CUDA 12.8.1, publicada por el usuario Canfield. Corresponde al commit `c1d0e7a004015f23bc0233470b747b596f29b264` (release `b10621`) del proyecto llama.cpp, que el propio proyecto no distribuye como archivo precompilado para Linux con CUDA en esa revisión. El paquete pesa 0,4 GB e incluye el binario `llama-server` junto con sus bibliotecas.

El valor del artefacto reside en su reproducibilidad: la receta de compilación está incluida en el repositorio, el build se ejecuta en una imagen fija `nvidia/cuda:12.8.1-devel-ubuntu22.04` con paquetes de un snapshot de Ubuntu congelado, y se verificó que dos compilaciones independientes producen bytes idénticos. Está pensado para desarrolladores que necesitan desplegar inferencia local con llama.cpp en servidores Linux con GPU NVIDIA sin tener que compilar desde fuente.

La licencia es MIT, tanto para llama.cpp como para la receta de construcción. No incluye las bibliotecas propietarias de NVIDIA (CUDA runtime y cuBLAS), que deben descargarse por separado desde los servidores de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (artefacto de software: binario de llama.cpp, no un modelo neuronal) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica al artefacto; depende del modelo cargado (probado con 32.768 tokens) |
| Tipos de cuantizacion | No aplica al artefacto; llama.cpp soporta GGUF (Q4_K_M, entre otros) |
| Idiomas soportados | No disponible (depende del modelo cargado) |
| Licencia | MIT |
| Formato de pesos | No aplica; el artefacto es un archivo `.tar.gz` con binarios y bibliotecas |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, por lo que no hay arquitectura neuronal ni proceso de entrenamiento que describir. El artefacto es una compilación de llama.cpp, el motor de inferencia en C/C++ del ecosistema GGML, orientado a la ejecución eficiente de modelos cuantizados en formato GGUF sobre CPU y GPU.

Técnicamente, el build compila `llama-server` con sus bibliotecas para las arquitecturas CUDA 50, 52, 60, 61, 70, 75, 80, 86, 89, 90, 100 y 120, con la interfaz web desactivada. El proceso de construcción usa un compilador con aleatorización de direcciones desactivada, un PID fijo y marcas de tiempo fijas en todos los archivos fuente; el perfil seccomp de Docker por defecto se amplía con una regla `personality`. Antes de empaquetar se valida la caché de CMake contra la configuración esperada, y el script `check_runtime_reproducible.sh` exige que dos builds independientes generen el mismo archivo. El archivo `BUILD-INFO.txt` registra el commit fuente, el digest de la imagen de build, el compilador, el snapshot de Ubuntu, las versiones de paquetes y el SHA-256 de cada archivo de la receta.

## Capacidades

- Servidor de inferencia HTTP (`llama-server`) para modelos en formato GGUF.
- Soporte de aceleración por GPU NVIDIA mediante CUDA 12.8.1 y cuBLAS (bibliotecas que el usuario debe aportar).
- Compatibilidad con arquitecturas GPU desde Maxwell (50) hasta Blackwell (120), lo que cubre desde GTX 900 hasta RTX 50xx y GPUs de centro de datos.
- Inferencia con cuantización GGUF (en la prueba de calificación se usó Q4_K_M).
- Soporte de flash attention y modo de razonamiento desactivable (etiquetas think), según la prueba de calificación.
- Ejecución reproducible: el mismo binario y los mismos pesos producen salidas idénticas entre ejecuciones, verificado en 33 de 33 documentos.
- No incluye interfaz web (desactivada en la compilación).
- No incluye tool calling, visión, audio ni capacidades de agente propias: estas dependen del modelo cargado y de la versión de llama.cpp.

## Casos de uso

- Despliegue de inferencia local en servidores Linux con GPU NVIDIA: el binario `llama-server` se ejecuta directamente tras copiar las bibliotecas CUDA runtime y cuBLAS, sin necesidad de compilar llama.cpp desde fuente ni de gestionar dependencias de compilación.
- Procesamiento por lotes de documentos estructurados: la prueba de calificación con 33 facturas etiquetadas a 32.768 tokens de contexto, con un tiempo medio de 13,1-13,4 segundos por documento y un máximo de 41,1 segundos, demuestra su idoneidad para pipelines de extracción de datos en producción.
- Entornos con requisitos de reproducibilidad y auditoría: al estar fijados el commit, la imagen de build, el snapshot de Ubuntu y los hashes SHA-256 de todos los archivos, el artefacto es adecuado para despliegues regulados donde se exige trazabilidad del binario.
- Integración en contenedores y CI/CD: el archivo `.tar.gz` con hash conocido permite fijar una URL y su suma de verificación en Dockerfiles o scripts de aprovisionamiento, garantizando que el binario no cambia entre despliegues.
- Servicios de inferencia en GPUs de gama alta y centro de datos: las arquitecturas compiladas (hasta sm_120) permiten usar el mismo binario en A100, H100, L40S, RTX 4090 y RTX 50xx sin recompilar.
- Pruebas de regresión de modelos: la reproducibilidad bit a bit de las salidas permite comparar el comportamiento de un modelo GGUF entre versiones del motor, como se hizo comparando este build con el anterior (33 de 33 respuestas idénticas).
- Investigación en eficiencia de inferencia: al incluir flash attention y soporte de contexto largo (32.768 tokens en la prueba), sirve como base para experimentos de rendimiento y memoria en GPUs de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos en la información disponible. Los únicos datos de rendimiento corresponden a la calificación del binario con Qwen3.5-9B Q4_K_M en una NVIDIA RTX 3090:

| Metrica | Resultado |
|---|---|
| Documentos completados | 33 de 33 en cada una de dos ejecuciones |
| Tiempo medio por documento | 13,1 s y 13,4 s |
| Documento más lento | 41,1 s |
| Line items exactos | 271 de 273 en cada ejecución |
| Consistencia entre ejecuciones | 33 de 33 respuestas idénticas |
| Consistencia con el build anterior | 33 de 33 respuestas idénticas |
| Memoria gráfica pico del servidor | 6.393 MiB |
| Contexto usado | 32.768 tokens, flash attention activado, razonamiento desactivado |

## Requisitos de hardware

- VRAM estimada: no disponible como dato general; en la prueba de calificación con Qwen3.5-9B Q4_K_M a 32.768 tokens el servidor consumió 6.393 MiB de memoria gráfica en pico.
- GPUs compatibles: cualquier GPU NVIDIA con arquitectura entre sm_50 (Maxwell) y sm_120 (Blackwell), es decir, desde GTX 900 hasta RTX 50xx, además de A100 (sm_80), H100 (sm_90) y L40S (sm_89).
- GPU de consumo: sí, cabe en GPUs de consumo; la calificación se realizó en una RTX 3090 (24 GB).
- Controlador: el driver de GPU lo aporta el sistema operativo; no está incluido en el paquete.
- Dependencias externas: CUDA runtime 12.8.90 y cuBLAS 12.8.4.1, descargadas de `developer.download.nvidia.com`; hay que copiar `libcudart.so*`, `libcublas.so*` y `libcublasLt.so*` junto a `llama-server`.
- Opciones de despliegue: el artefacto es específicamente `llama-server` de llama.cpp; no incluye vLLM, TGI ni Ollama.
- Latencia y throughput: 13,1-13,4 segundos por documento de factura en la prueba citada, con pico de 41,1 segundos; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo de lenguaje, por lo que no hay modelos comparables en la misma categoría. Como referencia de software, la alternativa directa es compilar llama.cpp desde fuente en el commit `c1d0e7a` con CUDA 12.8.1, opción que este repositorio evita al ofrecer un binario reproducible con hashes verificados.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos ni puede generar texto por sí solo; requiere cargar un modelo GGUF externo.
- No incluye las bibliotecas de NVIDIA (CUDA runtime y cuBLAS); sin ellas el servidor no arranca. Deben descargarse por separado y verificarse sus SHA-256.
- La interfaz web está desactivada en esta compilación.
- El driver de GPU no está incluido y debe provenir del sistema operativo.
- Solo está compilado para Linux x86-64; no hay builds para Windows, macOS ni ARM.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay validación comunitaria amplia más allá de la calificación del autor.
- La calificación se hizo con un único modelo (Qwen3.5-9B Q4_K_M) y un único conjunto de prueba (33 facturas); el rendimiento con otros modelos o contextos no está verificado.
- Licencia MIT: permite uso comercial sin restricciones, pero las bibliotecas de NVIDIA tienen sus propias licencias, que el usuario debe cumplir.
- Los archivos no se sobrescriben: un build nuevo recibe un nombre nuevo, por lo que hay que fijar la URL y el hash concretos que se vayan a usar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Canfield/llama.cpp-c1d0e7a-cuda12.8.1-linux-x64
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit fuente: `c1d0e7a004015f23bc0233470b747b596f29b264` (release `b10621`)
- Descarga de bibliotecas CUDA de NVIDIA: https://developer.download.nvidia.com/compute/cuda/redist/
