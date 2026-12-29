# kusema/llama-cpp-runtime

## Resumen

`kusema/llama-cpp-runtime` no es un modelo de lenguaje, sino un espejo (mirror) de la distribucion binaria de llama.cpp b13759 para Windows x64 con backend Vulkan, publicado por el autor kusema para la aplicacion de dictado Kusema. El repositorio de Hugging Face tiene un tamano de 0,0 GB en su ficha y solo contiene el archivo comprimido `llama-b13759-bin-win-vulkan-x64.zip` (31.213.082 bytes), que es una copia sin modificar del release oficial de llama.cpp generado desde el commit `fb64e154a6a6a0615c3520a5c24559a80794fd2d`.

El proposito del repositorio es servir de origen de descarga estable para Kusema, que descomprime unicamente `llama-server.exe` y las bibliotecas que carga, lo ejecuta exclusivamente en 127.0.0.1 y verifica el SHA-256 de cada archivo extraido antes de cada arranque. La relevancia practica para desarrolladores es que permite saber exactamente que build de llama.cpp y que backend se estan desplegando en ese contexto, con atribucion y hash explicito.

No contiene pesos de ningun modelo, ni tokenizador, ni configuracion de arquitectura; la model card se limita a documentar origen, licencias, tamano y SHA-256. Los autores de Kusema indican que no estan afiliados ni respaldados por los autores de llama.cpp y recomiendan usar la fuente original salvo que se necesite esta copia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: runtime de inferencia (llama.cpp b13759), no un modelo de red neuronal |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (depende del modelo que se cargue en el runtime) |
| Tipos de cuantizacion | no disponible (el runtime soporta los formatos GGUF que implemente llama.cpp b13759; no se detallan en la model card) |
| Idiomas soportados | no disponibles (dependen del modelo cargado) |
| Licencia | MIT para llama.cpp y el propio repositorio; el zip incluye `libomp.dll` de LLVM con licencia Apache-2.0 con excepciones LLVM (`LICENSE-LLVM-OpenMP`) |
| Formato de pesos | no disponible; el artefacto es un zip binario para Windows x64, no contiene pesos |

## Arquitectura y entrenamiento

No hay arquitectura de modelo ni proceso de entrenamiento que describir: el artefacto es un ejecutable de llama.cpp compilado por el flujo de release oficial para Windows x64 con backend Vulkan, correspondiente al tag b13759 y al commit `fb64e154a6a6a0615c3520a5c24559a80794fd2d`. El zip incluye `llama-server.exe`, las bibliotecas que necesita y la libopenmp de LLVM (`libomp.dll`).

La model card indica que la copia es identica a la del release oficial (mismo tamano y mismo SHA-256) y que Kusema solo extrae `llama-server.exe` y sus dependencias. El SHA-256 declarado del archivo `llama-b13759-bin-win-vulkan-x64.zip` es `fd87831806e9cfb0287c46d0d923fd31fc040abbc57b0e3c72177a800963d8b8`.

## Capacidades

- Servir un endpoint HTTP local (`llama-server.exe`) enlazado solo a 127.0.0.1, apto para integraciones locales en aplicaciones de escritorio.
- Inferencia con backend Vulkan en Windows x64, lo que permite usar GPU de distintas marcas sin CUDA ni ROCm.
- Carga de modelos en formato GGUF, con las capacidades de cuantizacion y context window que soporte la build b13759 y el modelo elegido.
- Verificacion de integridad previa al arranque por SHA-256 de cada archivo extraido, implementada por Kusema.
- Ejecucion como componente de una aplicacion de dictado (Kusema) en lugar de como servicio en red publica.
- No incluye capacidades de multimodalidad, tool calling ni agentes por si mismo: dependen del modelo que se cargue.
- Multilingue: depende del modelo; la model card no declara idiomas.

## Casos de uso

- Dictado local en Windows: Kusema descomprime `llama-server.exe` y sus bibliotecas, lo arranca en 127.0.0.1 y enruta el audio transcrito al servidor local que soporte la build.
- Verificacion de artefactos en despliegues de escritorio: el hash `fd87831806e9cfb0287c46d0d923fd31fc040abbc57b0e3c72177a800963d8b8` permite fijar una comprobacion reproducible en el instalador.
- Distribucion reproducible en entornos con restricciones de red: al ser un mirror con tamano y hash fijos, sirve como origen espejo cuando no se puede acceder a GitHub Releases.
- Pruebas de rendimiento en GPU con Vulkan: permite medir throughput de llama.cpp en equipos Windows sin CUDA empleando la build b13759 como referencia fija.
- Auditoria de licencias en cadenas de suministro: la model card explicita MIT para llama.cpp y Apache-2.0 con excepciones LLVM para `libomp.dll`, lo que simplifica la revision legal de la distribucion.
- Entorno de desarrollo sin conexion a internet: el zip autocontenido permite levantar un servidor de inferencia local en una maquina aislada una vez descargado.
- Integracion en pipelines de CI para aplicaciones de escritorio: permite validar que el binario empaquetado coincide con el release oficial antes de firmar el instalador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere VRAM fija: el consumo depende del modelo GGUF cargado en `llama-server.exe`, no del runtime.
- GPU recomendadas: cualquiera compatible con Vulkan en Windows x64; no se especifican modelos concretos (A100, H100, RTX 4090) en la model card.
- Compatibilidad con GPU de consumo: si, condicionada a soporte Vulkan; no se enumeran modelos concretos.
- Opciones de despliegue: `llama-server.exe` extraido del zip y ejecutado en 127.0.0.1; el resto de modos de llama.cpp (llama-cli, GGUF, Ollama, vLLM, TGI) no se documentan para este artefacto.
- Latencia y throughput estimados: no disponibles; dependen del modelo y de la GPU Vulkan empleada.
- Espacio en disco del artefacto: 31.213.082 bytes comprimidos.

## Comparativa con modelos similares

| Aspecto | kusema/llama-cpp-runtime | Release oficial llama.cpp b13759 | Otros mirrors de llama.cpp |
|---|---|---|---|
| Tipo | Runtime binario (espejo) | Runtime binario (origen) | Runtime binario (espejo) |
| Version | b13759, Windows x64 Vulkan | b13759, Windows x64 Vulkan | no disponible |
| Tamano del zip | 31.213.082 bytes | 31.213.082 bytes (identico) | no disponible |
| SHA-256 | `fd878318...d8b8` | mismo hash | no disponible |
| Licencia | MIT (+ Apache-2.0 con excepciones LLVM para `libomp.dll`) | MIT | no disponible |
| Disponibilidad | Hugging Face, 0 descargas, 0 likes | GitHub Releases de ggml-org | no disponible |
| Modelo incluido | ninguno | ninguno | ninguno |

No hay datos de benchmarks que comparar: ninguno de los elementos comparados es un modelo de lenguaje.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, tokenizador ni configuracion; cualquier evaluacion de calidad debe hacerse sobre el modelo GGUF que se cargue.
- El propio autor recomienda usar el release oficial de llama.cpp salvo que se necesite esta copia; el espejo no esta mantenido por los autores de llama.cpp ni respaldado por ellos.
- Plataforma restringida: solo Windows x64 con Vulkan; no hay builds para Linux, macOS, CUDA ni ROCm en este repositorio.
- Dependencia de terceros en la cadena de suministro: incluye `libomp.dll` con licencia Apache-2.0 con excepciones LLVM, distinta de la MIT del resto.
- Repositorio sin actividad (0 descargas, 0 likes) y creado y actualizado el 2026-12-29, sin historial de mantenimiento verificable.
- El servidor debe ejecutarse solo en 127.0.0.1, como hace Kusema; exponerlo en red anade riesgo sin autenticacion por defecto documentada.
- Riesgo de alucinacion, sesgos y limitaciones de idioma: no disponibles, por depender del modelo cargado.
- La licencia MIT permite uso comercial del runtime, pero el modelo que se cargue puede tener su propia licencia y restricciones.

## Enlaces

- Hugging Face: https://huggingface.co/kusema/llama-cpp-runtime
- Release original de llama.cpp b13759: https://github.com/ggml-org/llama.cpp/releases/tag/b13759
- Commit de la build: https://github.com/ggml-org/llama.cpp/commit/fb64e154a6a6a0615c3520a5c24559a80794fd2d
- Proyecto Kusema: https://github.com/neulinc/kusema
