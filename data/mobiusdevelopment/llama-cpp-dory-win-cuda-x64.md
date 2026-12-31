# MobiusDevelopment/llama.cpp-dory-win-cuda-x64

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino una compilación (build) binaria de `llama-server` para Windows x64 con soporte CUDA, generada a partir de una rama de llama.cpp que incorpora la arquitectura `dory2`. La publica el usuario MobiusDevelopment (0 descargas, 0 likes, 0,4 GB de tamaño de repositorio) y su propósito es habilitar la ejecución de los modelos Dory 2.0 de NVIDIA, que requieren ese soporte de arquitectura.

El motivo por el que existe este artefacto es que el código de `dory2` vive en un pull request abierto (ggml-org/llama.cpp#32766) que todavía no se ha integrado en ninguna release oficial de llama.cpp. Por eso la herramienta Daedalus descarga esta build cuando el usuario selecciona un modelo Dory, mientras que el resto de modelos siguen ejecutándose con la release oficial.

La fuente es la rama `nemotron-academia` de shan18/llama.cpp en el commit 98738892f86939ae07284cf42bee617f5e3fa748, compilada con Visual Studio 2022, CUDA 13.2 y CMake (Ninja Multi-Config, `-DGGML_CUDA=ON -DLLAMA_CURL=OFF`, target `llama-server`, configuración Release). El autor declara que no se ha modificado nada del código fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Tipo de artefacto | Compilación binaria de `llama-server` (no es un modelo de lenguaje) |
| Arquitectura soportada | `dory2` (arquitectura de los modelos Dory 2.0 de NVIDIA) |
| Parametros totales | no disponible (depende del modelo GGUF cargado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo cargado) |
| Tipos de cuantizacion | no disponible (soporta GGUF; probado con Q4_K_M) |
| Idiomas soportados | no disponibles |
| Licencia | MIT (llama.cpp); los archivos de CUDA son de NVIDIA bajo el CUDA Toolkit EULA |
| Formato de pesos | GGUF (inferido de la extensión `.gguf` del ejemplo de uso) |
| Plataforma | Windows x64 |
| Requisitos de GPU | NVIDIA con driver actual; incluye runtime CUDA 13.2 |
| Binario principal | `llama-server.exe` |
| Archivo distribuido | `llama-server-dory-win-cuda-x64.zip` |
| SHA-256 dereferencia | `0b825a13363fc8149841654c156fedc29291579fff8c87d462f3c4d7acf36370` |
| Commit de origen | `98738892f86939ae07284cf42bee617f5e3fa748` (rama `nemotron-academia`, shan18/llama.cpp) |
| Dependencias incluidas | `cudart64_13.dll`, `cublas64_13.dll`, `cublasLt64_13.dll` (sin modificar) |
| Tamaño del repositorio | 0,4 GB |
| Fecha de creación | 2026-12-31 |
| Fecha de actualización | 2026-12-31 |

## Arquitectura y entrenamiento

El repositorio no incluye pesos ni proceso de entrenamiento: es una build de software. La arquitectura relevante es `dory2`, que en el código de llama.cpp se selecciona mediante overrides de clave-valor (`-override-kv "dory2.num_loops=int:2,dory2.recurrent_kv_cache_mode=str:per_loop"`). Esos parámetros indican que la arquitectura tiene capacidad de ejecutar bucles recurrentes sobre el estado y de configurar la caché KV recurrente por bucle, si bien la descripción disponible no detalla más internals.

La compilación se ha realizado con CUDA 13.2 activado (`GGML_CUDA=ON`) y CURL desactivado (`LLAMA_CURL=OFF`), con el fin de producir `llama-server` en modo Release. No hay datos sobre dataset, número de tokens, RLHF/DPO ni innovaciones de entrenamiento, porque este repositorio no es un modelo entrenado.

## Capacidades

- Ejecución de modelos en formato GGUF con la arquitectura `dory2`.
- Sirve `llama-server`, que expone una API HTTP compatible con el protocolo de llama.cpp.
- Soporte de tool calling declarado por el autor: la build "loads, answers and makes tool calls".
- Soporte de plantillas de chat mediante `--jinja`.
- Control de parámetros de muestreo con la línea de comandos (`--temp`, `--top-p`, `--top-k`, `--min-p`, `--repeat-penalty`).
- Configuración de la arquitectura Dory mediante `--override-kv` (`dory2.num_loops`, `dory2.recurrent_kv_cache_mode`).
- Generación de texto y razonamiento: atribuibles al modelo GGUF cargado, no a este binario.
- Capacidades de visión, audio o multilingües: no disponibles.

## Casos de uso

- Ejecutar modelos Dory 2.0 en Windows: es el uso principal documentado. Se lanza `llama-server` con el GGUF de Dory y los overrides de arquitectura para que el modelo cargue y responda.
- Integración con Daedalus: la herramienta descarga automáticamente esta build cuando se selecciona un modelo Dory, manteniendo el resto de modelos en la release oficial de llama.cpp.
- Pruebas de tool calling en local: el autor valida la carga, las respuestas y las llamadas a herramientas con `Dory2.0-4B-Uncensored-Q4_K_M`.
- Servidor HTTP local para aplicaciones de escritorio: `llama-server` expone endpoints sobre una GPU NVIDIA en una máquina Windows x64.
- Experimentación con la arquitectura `dory2` sin compilar: evita tener que clonar la rama `nemotron-academia` y compilar con Visual Studio 2022 y CUDA 13.2.
- Reproducibilidad de compilaciones: el ZIP incluye un SHA-256 público y el commit exacto de origen, lo que permite verificar qué código se ha ejecutado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El repositorio no incluye datos de latencia, throughput ni comparativas numéricas de la arquitectura `dory2`; la única evidencia de funcionamiento es la declaración del autor de que la build carga, responde y realiza llamadas a herramientas con `Dory2.0-4B-Uncensored-Q4_K_M`.

## Requisitos de hardware

- Sistema operativo: Windows x64.
- GPU: NVIDIA con un driver actual. Se requiere una GPU CUDA-capable para usar el binario tal como se distribuye (compilado con `GGML_CUDA=ON`).
- Runtime: los DLL de CUDA 13.2 (`cudart64_13.dll`, `cublas64_13.dll`, `cublasLt64_13.dll`) se incluyen en el ZIP; no hace falta instalar el toolkit completo, pero sí un driver compatible con CUDA 13.2.
- VRAM estimada: no disponible; depende del modelo GGUF cargado. En el ejemplo de uso el modelo es un 4B cuantizado a Q4_K_M, del orden de unos pocos GB, pero el repositorio no publica cifras de VRAM.
- Capacidad en GPU de consumo: no disponible de forma explícita; el autor no indica modelos de GPU concretos.
- Opciones de despliegue: este binario cubre exclusivamente `llama-server` en Windows x64 con CUDA. Para otros sistemas o backends (vLLM, Ollama, TGI, llama.cpp oficial) no aplica hasta que el soporte de Dory se integre en una release.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Plataforma | Soporte `dory2` | Licencia | Estado |
|---|---|---|---|---|
| MobiusDevelopment/llama.cpp-dory-win-cuda-x64 | Windows x64, CUDA 13.2 | Sí (vía PR abierto) | MIT (binarios CUDA de NVIDIA bajo CUDA EULA) | Build pre-release, 0 descargas |
| Release oficial de llama.cpp | Multiplataforma | No, a fecha de la info disponible | MIT | Estable |
| Builds autoalojadas desde shan18/llama.cpp (`nemotron-academia`) | Según compilación local | Sí | MIT | Requiere compilar |

No se dispone de comparativas con otros repositorios de binarios precompilados para Dory; no disponibles.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene pesos, contexto ni parámetros propios. Cualquier medida de calidad depende del GGUF que se le pase.
- Soporte para una única arquitectura adicional: `dory2`. El resto de modelos deben seguir usando la release oficial de llama.cpp.
- Dependencia de un pull request no integrado (ggml-org/llama.cpp#32766); la API y los nombres de clave de `--override-kv` pueden cambiar.
- El autor indica que esta build será retirada cuando llama.cpp incorpore el soporte de Dory, por lo que no conviene fijarla en producción a largo plazo.
- Solo Windows x64 y CUDA; no hay binarios para Linux, macOS, ARM ni CPU.
- Requiere driver de NVIDIA compatible con CUDA 13.2.
- Redistribución de archivos de NVIDIA: los DLL de CUDA se incluyen bajo el CUDA Toolkit End User License Agreement, con términos distintos de la licencia MIT de llama.cpp.
- Repositorio sin tracción (0 descargas, 0 likes) y sin datos de benchmarks; el uso en producción exige validación propia.
- El modelo de ejemplo probado por el autor es "Uncensored"; el binario no aplica filtros de contenido, así que la responsabilidad del uso recae en quien lo despliega.
- No hay información sobre sesgos ni alucinación propia del binario; no disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MobiusDevelopment/llama.cpp-dory-win-cuda-x64
- Pull request con el soporte de `dory2`: https://github.com/ggml-org/llama.cpp/pull/32766
- Rama de origen (shan18/llama.cpp, rama `nemotron-academia`): https://github.com/shan18/llama.cpp
- Modelo de prueba: https://huggingface.co/MobiusDevelopment/Dory2.0-4B-Uncensored-Q4_K_M
