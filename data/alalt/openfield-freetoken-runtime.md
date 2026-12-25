# alalt/openfield-freetoken-runtime

## Resumen

OpenField FreeToken runtime (repo `alalt/openfield-freetoken-runtime`) no es un modelo de lenguaje, sino un paquete de entorno de ejecucion precompilado y relocalizable para Python 3.12 que incluye FreeToken 0.2.5 (licencia Apache-2.0) junto con sus dependencias bloqueadas por hash: PyTorch 2.14.1+cu130, FlashInfer y las ruedas del runtime de NVIDIA CUDA 13 publicadas en PyPI. Su proposito es evitar la instalacion de aproximadamente 100 paquetes en una maquina con GPU, de modo que el servidor `ft serve` arranque en segundos tras descomprimir el paquete en `/opt/ofrt`.

El artefacto publicado ocupa 7,8 GB y se distribuye en dos formatos: la version v2 en tres partes (`v2/ofrt-a.tar.zst`, `v2/ofrt-b.tar.zst`, `v2/ofrt-c.tar.zst`) que se pueden descomprimir en paralelo e incluyen los kernels jit-cache precompilados de FlashInfer y `nvcc` 13.0, y la version v1 en un unico flujo (`ofrt.tar.zst.part*`). Se acompaña de un fichero `SHA256SUMS` para verificar la integridad de las partes con `sha256sum -c`.

Es relevante ahora porque simplifica el despliegue reproducible de stacks de inferencia con CUDA 13 y FlashInfer en entornos Linux x86_64, eliminando la variabilidad de resolucion de dependencias en produccion. El repositorio no contiene pesos de red neuronal, ficheros de tokenizer ni configuracion de arquitectura, por lo que no existe pipeline, idioma ni capacidad de inferencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: paquete de entorno de ejecucion (runtime), no es un modelo neuronal |
| Parametros totales | No disponible (no contiene pesos de modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no aplicable) |
| Licencia | other (cada paquete incluido conserva su propia licencia: PyTorch BSD-3, FlashInfer Apache-2.0, FreeToken Apache-2.0, ruedas NVIDIA bajo sus licencias redistribuibles de PyPI) |
| Formato de pesos | No disponible; el artefacto se distribuye como archivos `.tar.zst` (v2 en tres partes, v1 en unico flujo) que se descomprimen en `/opt/ofrt` |

## Arquitectura y entrenamiento

No es un modelo entrenado, por lo que no hay arquitectura de red, dataset ni proceso de RLHF/DPO que describir. Tecnicamente el paquete es un entorno Python 3.12 construido con `uv` a partir del fichero `infrastructure/gpu/freetoken.lock.txt` con dependencias fijadas por hash, lo que permite una reconstruccion determinista. El entorno resultante se despliega en `/opt/ofrt`, con el interprete y los binarios en `/opt/ofrt/env/bin/`, y se invoca mediante `ft serve`.

La innovacion practica del artefacto es el empaquetado relocalizable: la v2 divide el contenido en tres tarballs zstd que permiten descompresion concurrente (`for f in a b c; do (curl -sL $URL/v2/ofrt-$f.tar.zst | zstd -dc | tar -C /opt -xf -) & done; wait`) e incluye el jit-cache precompilado de FlashInfer y `nvcc` 13.0, evitando la compilacion en caliente de kernels en el primer arranque. La v1 ofrece una alternativa de flujo unico concatenando `ofrt.tar.zst.part*` antes de descomprimir.

## Capacidades

- Despliegue de un entorno Python 3.12 con FreeToken 0.2.5 y sus dependencias bloqueadas, listo para lanzar `ft serve`.
- Incluye PyTorch 2.14.1+cu130, FlashInfer y las ruedas del runtime de NVIDIA CUDA 13.
- Precompilacion de kernels de FlashInfer (jit-cache) y `nvcc` 13.0 en la version v2, para reducir el tiempo de compilacion en el primer arranque.
- Descompresion en paralelo de tres partes en la version v2.
- Verificacion de integridad mediante `SHA256SUMS` y `sha256sum -c`.
- Instalacion relocalizable a `/opt/ofrt`, pensada para aprovisionamiento rapido de maquinas con GPU.
- No declara capacidades de generacion de texto, codigo, vision, audio, tool calling ni agentes, al no contener un modelo.

## Casos de uso

- Aprovisionamiento de nodos GPU en produccion: descomprimir el paquete en `/opt/ofrt` durante la preparacion de la imagen o el arranque de la instancia evita instalar y resolver unas 100 dependencias y fija versiones reproducibles.
- Infraestructura como codigo en pipelines CI/CD: el fichero `SHA256SUMS` y la URL de las tres partes permiten crear pasos de descarga y verificacion deterministicos antes de levantar `ft serve`.
- Escalado horizontal de flotas de inferencia: el empaquetado relocalizable facilita distribuir el mismo entorno entre nodos homogeneos con Linux x86_64, glibc >= 2.28 y driver NVIDIA >= 580.
- Servicios de inferencia con baja latencia de arranque: la inclusion del jit-cache de FlashInfer y de `nvcc` 13.0 en la v2 evita la compilacion de kernels en el primer uso, util en autoscaling con arranque frecuente.
- Entornos de desarrollo e investigacion con GPU compartida: un entorno aislado en `/opt/ofrt` con el interprete en `/opt/ofrt/env/bin/ft` permite fijar una version concreta de FreeToken 0.2.5 sin contaminar el Python del sistema.
- Reconstruccion auditable de entornos: el lock hash-pinned `infrastructure/gpu/freetoken.lock.txt` documenta el origen de cada paquete, lo que sirve para trazabilidad y auditoria de licencias de terceros dentro de `*.dist-info/`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El artefacto no contiene un modelo, por lo que no hay metricas de MMLU, HumanEval, GSM8K ni similares. Las unicas cifras publicadas se refieren al propio paquete: 7,8 GB de tamano de repositorio, runtime PyTorch 2.14.1+cu130 y CUDA 13.

## Requisitos de hardware

- VRAM para inferencia: no disponible; depende del modelo que se sirva con `ft serve`, no del entorno.
- Acelerador requerido: GPU NVIDIA con driver >= 580, segun la model card, dada la inclusion de ruedas CUDA 13 y FlashInfer.
- Sistema operativo: Linux x86_64 con glibc >= 2.28.
- Almacenamiento: 7,8 GB de artefacto comprimido, mas el espacio descomprimido del entorno en `/opt/ofrt` mas el espacio temporal empleado durante la descompresion.
- Memoria: no disponible.
- Herramientas necesarias: `zstd` y `tar` para la descompresion, y ocasionalmente `curl` para la descarga.
- Caber en GPU de consumo: no aplica al runtime; depende del modelo que FreeToken sirva tras el despliegue.
- Opciones de despliegue: descompresion del tarball en `/opt/ofrt` y ejecucion de `/opt/ofrt/env/bin/ft serve ...`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; no se publican cifras de arranque ni de inferencia.

## Comparativa con modelos similares

No disponible: no se han encontrado en la informacion proporcionada alternativas comparables de paquetes de runtime precompilados para FreeToken 0.2.5 con CUDA 13.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, tokenizer ni configuracion, por lo que no puede emplearse para tareas de generacion, razonamiento, codigo ni vision.
- Sin benchmarks publicados: no hay datos de rendimiento, calidad ni latencia del runtime ni de los modelos que pueda servir.
- Licencia `other` en el repositorio: cada paquete incluido conserva su propia licencia (PyTorch BSD-3, FlashInfer Apache-2.0, FreeToken Apache-2.0, ruedas NVIDIA cuDNN/NCCL bajo licencias redistribuibles de PyPI). Hay que revisar la licencia efectiva antes de redistribuir el paquete y consultar los `*.dist-info/` internos. La licencia concreta del propio paquete no se detalla mas alla de `other`.
- Restricciones de plataforma: solo Linux x86_64 con glibc >= 2.28 y driver NVIDIA >= 580; no se menciona soporte para ARM, macOS ni Windows.
- Dependencia de hardware NVIDIA: el paquete arrastra CUDA 13 y no ofrece una variante CPU o AMD documentada.
- Cero descargas y cero likes en el momento de la consulta: sin evidencia publica de uso ni de mantenimiento continuado.
- Fecha de creacion muy reciente (2026-12-22) y actualizacion el 2026-12-23: el artefacto puede cambiar sin aviso y no hay historial de versiones establecido.
- Verificar siempre la integridad con `sha256sum -c SHA256SUMS` antes de descomprimir, especialmente al instalar como root en `/opt/ofrt`.
- La descompresion con `tar -C /opt -xf -` sobrescribe el contenido existente en `/opt/ofrt`; hay que controlar el directorio destino en entornos compartidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alalt/openfield-freetoken-runtime
- FreeToken (dependencia, licencia Apache-2.0): no se proporciona URL en la informacion disponible
- PyTorch 2.14.1+cu130: no se proporciona URL en la informacion disponible
- FlashInfer (licencia Apache-2.0): no se proporciona URL en la informacion disponible
- Ruedas NVIDIA CUDA 13 en PyPI: no se proporciona URL directa en la informacion disponible
