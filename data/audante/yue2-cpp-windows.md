# Audante/yue2-cpp-windows

## Resumen

`Audante/yue2-cpp-windows` es un repositorio de distribución que contiene el binario compilado de `yue2.cpp`, un port nativo del modelo de generación musical YuE2 (etiquetas: `yue2`, `music-generation`, `ggml`, `windows`). No es un modelo de pesos, sino un paquete ejecutable de Windows con CUDA: `yue-server.exe`, las herramientas auxiliares (`quantize.exe` y otras) y las DLL de `ggml`, empaquetado como `yue2-cpp-windows.zip`. Lo mantiene el usuario Audante dentro de su catálogo propio, como motor de la variante `yue2-gguf-cuda-windows`.

El repositorio tiene tamaño declarado de 0.0 GB, 0 descargas y 0 likes, y fue creado el 3 de noviembre de 2026 con última actualización el 23 de diciembre de 2026. El pipeline no está declarado. La build se realizó el 23 de diciembre de 2026 a partir del commit `f56f0a9cf` del repositorio `Audante/yue2-cpp-src`, compilando con MSVC + Ninja, CUDA ensamblado desde los archivos redistribuibles de NVIDIA y arquitectura CUDA `86-real` (build machine: Windows 11 con RTX 3070 Ti de 8 GB).

Su relevancia es acotada pero concreta: permite ejecutar inferencia de generación musical con backend `ggml` sobre Windows sin compilar desde fuente, siempre que se aporte el runtime CUDA de NVIDIA (no incluido en el archivo) y los pesos (también fuera del repositorio, con licencia CC BY-NC 4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio contiene el port en ggml de YuE2; no se detalla la arquitectura del modelo en la informacion proporcionada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (inferido de la etiqueta `ggml` y del binario `quantize.exe`; no se listan niveles concretos como Q4_K_M, Q8_0, etc.) |
| Idiomas soportados | No disponible |
| Licencia | MIT para el port y el codigo del repositorio; los pesos son CC BY-NC 4.0 |
| Formato de pesos | GGUF (no incluidos en el repositorio) |
| Plataforma de ejecucion | Windows, CUDA 12 (arquitectura `86-real`) |
| Componentes incluidos | `yue-server.exe`, `quantize.exe`, herramientas auxiliares, DLL de `ggml`, textos de licencia |
| Componentes NO incluidos | `cudart64_12.dll`, `cublas64_12.dll`, `cublasLt64_12.dll` (se obtienen de los redistribuibles de NVIDIA) y los pesos |
| Tamano del repositorio | 0.0 GB (segun metadatos de Hugging Face) |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-11-03 |
| Ultima actualizacion | 2026-12-23 |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo YuE2 ni su proceso de entrenamiento (datos, número de tokens, composición del corpus, ajuste con RLHF o DPO). Lo que sí documenta es la cadena de compilación del port: se parte de los árboles de commits fijados de `yue2.cpp` y de su submódulo `ggml` dentro de `Audante/yue2-cpp-src`, y se construye con el script `scripts/build-yue2-cpp.ps1` usando MSVC con generador Ninja. El toolkit CUDA se ensambla desde los archivos redistribuibles de NVIDIA mediante `scripts/build-yue-cuda-toolkit.ps1`. La máquina de build fue un Windows 11 con RTX 3070 Ti de 8 GB y arquitectura CUDA `86-real`.

La única modificación aplicada sobre el código fuente fijado es un parche de seguridad introducido por el script de compilación: se inserta `engines/yue2-cpp-key.inc` en `tools/yue-server.cpp` antes de la primera ruta. Si la variable de entorno `YUE_API_KEY` está definida, el servidor responde con 401 a cualquier petición que no incluya la cabecera `Authorization: Bearer <key>`; sin esa variable el comportamiento no cambia. El parche de página de códigos UTF-8 en Windows forma parte del commit fijado. No se documenta ninguna innovación de inferencia (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación musical: el propósito declarado del motor es servir inferencia de YuE2 (etiqueta `music-generation`).
- Ejecución local en Windows sobre GPU NVIDIA con CUDA 12, usando el backend `ggml`.
- Servidor HTTP: `yue-server.exe` expone una API de red; con `YUE_API_KEY` activa autenticación por token Bearer con respuesta 401 en caso de ausencia o fallo.
- Cuantización: disponibilidad de la herramienta `quantize.exe` para generar variantes GGUF de los pesos.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingüismo: no disponible (el campo de idiomas no está declarado en el repositorio).
- Capacidades especiales (modo thinking, visión, audio): no disponibles; la única modalidad declarada es generación musical.

## Casos de uso

- Generación musical local en Windows: ejecutar `yue-server.exe` sobre una GPU NVIDIA para producir música a partir de prompts, sin necesidad de montar un entorno Linux ni compilar el port desde fuente.
- Integración en aplicaciones de escritorio: el servidor HTTP permite que un cliente nativo de Windows envíe peticiones de generación y reciba audio, aprovechando la autenticación por `YUE_API_KEY` para restringir el acceso en la red local.
- Automatización de catálogo propio: Audante puede usar este paquete como motor de la variante `yue2-gguf-cuda-windows` de su catálogo, distribuyendo el binario y gestionando aparte los pesos y el runtime CUDA.
- Reducción de huella de memoria mediante cuantización: con `quantize.exe` se pueden generar pesos GGUF de menor precisión para encajar el modelo en las 8 GB de VRAM de la GPU de referencia (RTX 3070 Ti).
- Prototipado de pipelines de audio: un desarrollador puede levantar el servidor en una máquina con CUDA 12 y encadenar llamadas con scripts de PowerShell o Python para experimentar con distintos prompts musicales.
- Reproducibilidad de builds: el repositorio documenta scripts, commit fijado (`f56f0a9cf`), arquitectura CUDA y fecha de compilación, lo que permite trazar exactamente qué binario se ejecuta en un despliegue.
- Escenario de servicio interno con control de acceso: desplegar el servidor en una estación de trabajo y exponerlo solo a clientes que presenten el token Bearer, evitando peticiones no autenticadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de calidad musical, latencia, throughput ni comparativas con otros motores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. La única referencia es la máquina de compilación (RTX 3070 Ti de 8 GB), no necesariamente representativa del requisito de ejecución.
- GPU recomendadas: no disponible; se requiere una GPU NVIDIA con soporte para la arquitectura CUDA compilada (`86-real`, es decir, compute capability 8.6, como la serie RTX 30).
- Cabe en GPU de consumo: no se puede confirmar; el paquete está compilado específicamente para `86-real` y se construyó en una RTX 3070 Ti, pero no se declara la VRAM necesaria para inferir el modelo completo.
- Opciones de despliegue: `yue-server.exe` como servidor HTTP propio; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI. El backend es `ggml` con CUDA.
- Dependencias obligatorias: `cudart64_12.dll`, `cublas64_12.dll` y `cublasLt64_12.dll` deben obtenerse de los redistribuibles de NVIDIA (direcciones y checksums en `redistrib_12.9.1.json` de `Audante/yue2-cpp-src`). Sin ellos, Windows termina el proceso al arrancar con `STATUS_DLL_NOT_FOUND` (`0xC0000135`).
- Los pesos no están en el repositorio; sin ellos el programa no puede realizar inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros motores de generación musical con los que comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es solo el binario y el runtime `ggml`. Los pesos son CC BY-NC 4.0, por lo que el uso comercial del modelo queda restringido por esa licencia, aunque el código del port sea MIT.
- El runtime CUDA de NVIDIA no se incluye; si el receptor no lo descarga, el programa falla al arrancar con `0xC0000135` y sin mensaje de error.
- La compilación está fijada a CUDA `86-real`, de modo que no funcionará en GPU con otra compute capability sin recompilar.
- El binario está construido específicamente para Windows; no hay artefactos para Linux o macOS en este repositorio.
- La autenticación por `YUE_API_KEY` es opcional: si la variable no está definida, el servidor no aplica control de acceso alguno.
- Sin pipeline declarado, sin idiomas declarados, sin descargas y sin likes, la validación comunitaria del paquete es nula (0 descargas, 0 likes); conviene auditar el binario antes de usarlo en producción.
- El tamaño declarado del repositorio es 0.0 GB, lo que no refleja el tamaño real del archivo `yue2-cpp-windows.zip`; no se dispone del tamaño efectivo del artefacto.
- Riesgo de alucinación y sesgos: no disponibles, al no tratarse de un modelo de texto ni documentarse evaluación alguna.
- El parche de seguridad se inserta en tiempo de compilación; cualquier recompilación desde otra fuente debe reproducir ese paso para mantener la autenticación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Audante/yue2-cpp-windows
- Fuente del port y del build (referenciado en la model card): `Audante/yue2-cpp-src` (repositorio de Audante; no se proporciona URL directa en la información disponible)
- Archivo de checksums del runtime CUDA (referenciado): `redistrib_12.9.1.json` dentro de `Audante/yue2-cpp-src`
- Scripts de compilación (referenciados): `scripts/build-yue2-cpp.ps1` y `scripts/build-yue-cuda-toolkit.ps1` en el repositorio de Audante
