# DALabCommunity/Haidass-Image-Instruct-ZH-Runtime

## Resumen

Haidass-Image-Instruct ZH Runtime (`b12992`) no es un modelo de lenguaje propiamente dicho, sino un conjunto de archivos binarios precompilados del servidor `llama-server` de `llama.cpp` para CPU, empaquetados por DALabCommunity. Su funcion es servir como runtime complementario del modelo DALabCommunity/Haidass-Image-Instruct `v0.2.0`, concretamente para su frontend de traduccion automatica de prompts al chino (`zh_frontend/`). El repositorio tiene un tamano de 0,1 GB y contiene unicamente ejecutables y librerias, no pesos de modelo.

Los binarios se compilan a partir de la revision `b12992` de `llama.cpp` (commit `a274a3948fa5c917d54a3f28fe8af74bca513688`) y cubren cuatro plataformas: Linux x64, Linux aarch64, Windows x64 y Windows ARM64. Incluyen compilaciones con Clang 22.1.8 y LLVM OpenMP, ademas de overlays de runtime VC++ para Windows. Es relevante para desarrolladores que necesiten desplegar el pipeline de traduccion de prompts en entornos CPU sin compilar `llama.cpp` desde cero, especialmente en hosts ARM64 (por ejemplo, Ascend) o Windows nativo.

Al tratarse de un paquete de runtime, no dispone de parametros, contexto, licencia de modelo ni capacidades de inferencia propias: hereda las del modelo Haidass-Image-Instruct al que acompana. Cualquier evaluacion de calidad, sesgos o rendimiento debe hacerse sobre ese modelo base, no sobre este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (paquete de runtime binario de `llama.cpp`; no contiene pesos de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo Haidass-Image-Instruct servido) |
| Tipos de cuantizacion | no disponible (el runtime soporta los formatos GGUF de `llama.cpp`, pero no se especifica ninguno) |
| Idiomas soportados | no disponible (el frontend asociado realiza traduccion automatica de prompts al chino) |
| Licencia | mixta (`other` / `mixed`): `llama.cpp` MIT, LLVM OpenMP Apache-2.0 con excepciones LLVM, runtime VC++ bajo terminos redistribuibles de Microsoft |
| Formato de pesos | no aplica (ZIP con binarios `llama-server`; el modelo servido usaria GGUF) |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado. Contiene artefactos de compilacion de `llama.cpp` en la revision `b12992`, construidos con Clang 22.1.8 y LLVM OpenMP. Los binarios Linux fijan la version maxima de simbolo glibc en 2.27, lo que exige un runtime glibc igual o superior a 2.28. Los paquetes Windows incluyen DLLs del runtime Microsoft Visual C++ v14 especificas por arquitectura, tanto en archivo completo como en overlay app-local.

No hay informacion sobre datos de entrenamiento, tokens, RLHF/DPO ni innovaciones de modelado, porque el objeto del repositorio es el runtime. Los comandos exactos de build, toolchains y checksums SHA-256 estan documentados en `BUILD.md` y `SHA256SUMS` del propio repositorio.

## Capacidades

- Proporciona un servidor `llama-server` precompilado para CPU en Linux x64, Linux aarch64, Windows x64 y Windows ARM64.
- Permite ejecutar el frontend de traduccion automatica de prompts al chino (`zh_frontend/`) del modelo Haidass-Image-Instruct `v0.2.0` sin compilar `llama.cpp`.
- Incluye overlays de runtime VC++ para Windows x64 y ARM64, lo que simplifica el despliegue en maquinas sin Visual C++ Redistributable instalado.
- Soporta hosts ARM64 Linux, incluidos entornos con CPU Ascend.
- No aporta capacidades de generacion, vision, tool calling ni agentes por si mismo: estas dependen del modelo que se sirva con el runtime.
- No se documentan capacidades multilingues, modo thinking ni funciones especiales en este repositorio.

## Casos de uso

- Despliegue del traductor de prompts al chino: usar el binario `linux-x64` o `win-x64` para levantar `llama-server` y conectar el frontend `zh_frontend/` del modelo Haidass-Image-Instruct sin necesidad de toolchain de compilacion.
- Entornos ARM64 sin soporte de compilacion: emplear el paquete `linux-aarch64` en servidores ARM64 o hosts Ascend donde compilar `llama.cpp` localmente resulta costoso o inviable.
- Workstations Windows sin redistribuible VC++: desplegar el overlay `vc-runtime-x64.zip` junto al ZIP oficial de `llama.cpp` para garantizar que las DLLs correctas esten presentes.
- Integracion en pipelines de CI/CD: fijar la revision `b12992` y verificar los checksums de `SHA256SUMS` para reproducibilidad en builds automatizados.
- Distribucion a usuarios finales: empaquetar el runtime junto con el modelo GGUF para ofrecer una experiencia de instalacion sin dependencias de compilacion.
- Aislamiento de versiones: mantener un runtime fijado a `b12992` para evitar regresiones al actualizar `llama.cpp` en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al ser un paquete de runtime, el rendimiento dependera del hardware, de la cuantizacion del modelo servido y de la carga concurrente; no se proporcionan cifras de latencia ni throughput.

## Requisitos de hardware

- VRAM: no aplica al runtime (ejecucion en CPU); la memoria necesaria dependera del modelo GGUF servido.
- GPU: no se mencionan requisitos de GPU; los binarios son compilaciones CPU.
- Consumer GPU: no aplica a este paquete.
- Plataformas soportadas: Linux x64 (glibc ≥ 2.28), Linux aarch64 (glibc ≥ 2.28), Windows x64 y Windows ARM64.
- Despliegue: `llama-server` de `llama.cpp` revision `b12992`; compatible con el ecosistema `llama.cpp`, pero no se documenta integracion con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Alternativa | Tipo | Plataformas | Licencia | Notas |
|---|---|---|---|---|
| Este repositorio (`b12992`) | Runtime CPU precompilado | Linux x64/aarch64, Windows x64/ARM64 | Mixta (MIT, Apache-2.0, MS redistributable) | Revision fijada de `llama.cpp` |
| `llama.cpp` oficial (builds oficiales) | Runtime CPU | Multiples | MIT | Requiere compilar o usar releases oficiales; no incluye overlay VC++ ni builds Ascend |
| vLLM | Servidor de inferencia GPU | Linux | Apache-2.0 | Orientado a GPU, no equivalente para CPU |
| Ollama | Runtime de escritorio | macOS, Linux, Windows | MIT | Enfocado a facilidad de uso, no a builds ARM64 especificos |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: no debe evaluarse por calidad de generacion, sesgos o alucinacion, sino por su idoneidad como runtime.
- La licencia es mixta y remite al README del repositorio; es necesario revisar los terminos de cada componente (MIT para `llama.cpp`, Apache-2.0 con excepciones LLVM para OpenMP, terminos de Microsoft para el runtime VC++) antes de uso comercial.
- Los binarios Linux requieren glibc ≥ 2.28; entornos con glibc inferior no podran ejecutarlos.
- La revision `b12992` esta fijada: actualizaciones de `llama.cpp` no se aplican automaticamente y pueden ser necesarias correcciones de seguridad.
- No se documentan idiomas soportados ni contexto; cualquier limitacion proviene del modelo Haidass-Image-Instruct servido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publica.
- No se ofrecen binarios para macOS ni para GPU; el alcance es exclusivamente CPU en las cuatro plataformas indicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DALabCommunity/Haidass-Image-Instruct-ZH-Runtime
- Modelo asociado: https://huggingface.co/DALabCommunity/Haidass-Image-Instruct
- Licencia del repositorio: https://huggingface.co/DALabCommunity/Haidass-Image-Instruct-ZH-Runtime/blob/main/README.md
- Documentacion de build: `BUILD.md` (en el repositorio)
- Checksums: `SHA256SUMS` (en el repositorio)
- Licencia `llama.cpp`: `LICENSE-llama.cpp.txt` (en el repositorio)
- Licencia LLVM OpenMP: `LICENSE-libomp.txt` (en el repositorio)
- Redistribuible Microsoft: `MICROSOFT-REDISTRIBUTABLE.md` (en el repositorio)
- Repositorio `llama.cpp`: https://github.com/ggml-org/llama.cpp (revision `b12992`, commit `a274a3948fa5c917d54a3f28fe8af74bca513688`)
