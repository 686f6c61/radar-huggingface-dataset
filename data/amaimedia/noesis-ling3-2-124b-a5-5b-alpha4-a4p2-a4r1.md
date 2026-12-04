# AMAImedia/NOESIS-Ling3.2-124B-A5.5B-ALPHA4-A4P2-A4R1

## Resumen

NOESIS-Ling3.2-124B-A5.5B-ALPHA4-A4P2-A4R1 es un artefacto de investigación publicado por AMAImedia que contiene una representación compacta del modelo Ling3.2-124B-A5.5B, empaquetada en un único fichero portable de 53,47 GB orientado a inferencia en CPU. Según la model card, no se trata de un modelo conversacional terminado ni de un formato estándar: no es GGUF, no es safetensors y `from_pretrained` no puede leerlo, por lo que no es un reemplazo directo de ningún runtime local convencional.

El nombre sugiere un modelo de mezcla de expertos (MoE) con 124 mil millones de parámetros totales y 5,5 mil millones de parámetros activos, aunque la model card no documenta la arquitectura interna, los datos de entrenamiento ni los resultados de evaluación. El artefacto se distribuye junto con un lanzador portable en Python, un runtime de Python 3.12 embebido, fuentes y binarios de un motor en C, un adaptador HTTP opcional compatible con la API de OpenAI y una interfaz de chat multiplataforma.

La relevancia del release es fundamentalmente metodológica: el autor organiza la publicación en torno a un artefacto medido y un punto de entrada documentado, con los límites y las no-afirmaciones explicitadas en lugar de inferidas a partir de una tabla de benchmarks. No se concede licencia ni permiso de publicación, y el repositorio no incluye código de entrenamiento como entregable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere MoE con 124B totales y 5,5B activos; no documentado en la model card) |
| Parametros totales | 124B (según el identificador del modelo; no verificado en la model card) |
| Parametros activos | 5,5B (según el identificador del modelo; no verificado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el artefacto es una representación compacta propietaria de 53,47 GB; no es GGUF ni safetensors) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card indica explícitamente que no se concede licencia ni permiso de publicación) |
| Formato de pesos | Artefacto propietario `NOESIS-Ling3.2-124B-A5.5B-ALPHA4-A4P2-A4R1-fixed-v2.alpha4` (53 474 530 227 B, SHA-256 `d31df6ce6957b82d1ffe5658c77a63fe4581d4c6c61099d6addf7bd3969ab6f1`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Ling3.2-124B-A5.5B ni detalla los datos de entrenamiento, el número de tokens procesados, la composición del corpus o si se aplicaron técnicas de alineación como RLHF o DPO. El identificador sugiere una mezcla de expertos con 124B parámetros totales y 5,5B activos, pero esta información no se confirma en la documentación disponible.

El release se centra en el empaquetado y la portabilidad más que en la arquitectura: incluye un motor en C compilado con `-mavx2 -mavxvnni -mf16c -mfma`, un decodificador AVX2 para la ruta Python portable, un runtime de Python 3.12.14 embebido y NumPy 2.5.3 en un venv local. El lanzador `scripts/run_model_portable.sh` desactiva CUDA (`CUDA_VISIBLE_DEVICES=''`, `GGML_CUDA=0`), fija `OMP_NUM_THREADS=6` y `MKL_NUM_THREADS=6`, y aplica `taskset 0-7` y `nice 19` cuando están disponibles. Los backends MLX y CUDA se declaran pero no se compilan.

## Capacidades

- No se documentan capacidades funcionales del modelo (generación de texto, razonamiento, código, matemáticas o visión) en la información disponible.
- La model card indica explícitamente que el artefacto no es un asistente conversacional terminado ni un modelo de propósito general.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documentan capacidades multilingües; el release incluye un README en inglés y otro en ruso, pero no se especifican los idiomas del modelo.
- El repositorio incluye un adaptador HTTP opcional compatible con la API de OpenAI y una interfaz de chat/servidor multiplataforma, que constituyen la capa de interacción disponible.

## Casos de uso

- Investigación de formatos portables de pesos: el artefacto sirve para estudiar empaquetados autocontenidos de modelos grandes orientados a CPU, con verificación objetiva mediante informes JSON y suma SHA-256 documentada.
- Inferencia en CPU sin GPU: el lanzador desactiva CUDA de forma explícita y está pensado para entornos x86-64 con AVX2, lo que permite ejecutar el modelo en servidores sin acelerador gráfico.
- Despliegue en entornos aislados o air-gapped: al incluir Python 3.12.14, la biblioteca estándar completa y NumPy 2.5.3 empaquetados, no requiere instalar un intérprete del sistema ni dependencias de red.
- Integración mediante API compatible con OpenAI: el adaptador HTTP opcional permite conectar el modelo a clientes existentes que hablen el protocolo de OpenAI, útil para prototipos de integración.
- Interfaz de chat multiplataforma: el servidor de chat en `chat_crossplatform_20261204/` funciona en Windows y macOS (solo UI), lo que facilita demostraciones en equipos de sobremesa.
- Auditoría de portabilidad de binarios: los scripts `audit_elf_portability_20261203.sh` y `run_engine_local_20261203.sh` permiten verificar la resolución de dependencias ELF y lanzar el motor con `reloc_libs/` en `LD_LIBRARY_PATH`.
- Estudio de reproducibilidad de releases: los informes JSON de verificación y las puertas de tamaño formal (≤ 55 000 000 000 B) sirven como plantilla para publicaciones reproducibles de artefactos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- CPU: x86-64 con AVX2; el motor en C se compila con `-mavx2 -mavxvnni -mf16c -mfma` y la ruta Python usa un decodificador AVX2.
- GPU: ninguna necesaria; el lanzador fuerza `CUDA_VISIBLE_DEVICES=''` y `GGML_CUDA=0`. Los backends MLX y CUDA se declaran pero no se compilan.
- RAM: aproximadamente 62 GiB para mantener el contenedor respaldado por fichero y las cachés. La ruta Python documentada alcanzó un pico cercano a 1,9 GiB de RSS; la ruta de caché nativa necesita unos 28-30 GiB más un fichero arena de 52 GiB.
- Disco: unos 54 GB para el artefacto de 53,47 GB; la puerta de tamaño formal es ≤ 55 000 000 000 B. `PORTABILITY.md` cita unos 46 GB libres para el artefacto, y hay que reservar unos 52 GiB adicionales solo si se reconstruye la caché nativa.
- Sistema operativo: Linux x86-64 con glibc y el enlazador dinámico `/lib64/ld-linux-x86-64.so.2` es la plataforma probada. Windows y macOS solo están soportados para la interfaz de chat, a través del servidor de chat en `chat_crossplatform_20261204/`.
- Bibliotecas del sistema requeridas: `libc.so.6`, `libm.so.6`, `libpthread.so.0`, `libdl.so.2`, `libutil.so.1`, `librt.so.1` y `libgomp.so.1` (OpenMP, solo para el motor).
- Opciones de despliegue: lanzador portable `scripts/run_model_portable.sh`, motor en C nativo, adaptador HTTP compatible con OpenAI y servidor de chat multiplataforma. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no identifica modelos comparables y el artefacto no es directamente equiparable a releases estándar en safetensors o GGUF, ya que no se puede cargar con `from_pretrained` ni con runtimes locales convencionales.

## Limitaciones y advertencias

- El artefacto no es GGUF ni safetensors y `from_pretrained` no puede leerlo; no es un reemplazo directo de ningún runtime local convencional.
- No es un asistente conversacional terminado ni un modelo de propósito general.
- La model card indica explícitamente que no se concede licencia ni permiso de publicación, lo que impide el uso comercial sin autorización expresa del autor.
- No se documentan sesgos conocidos, riesgo de alucinación, limitaciones de contexto o de idioma, ni caveats de producción del modelo base.
- El motor en C y `run_model_portable.sh` son artefactos exclusivos de Linux/x86-64; Windows y macOS solo están soportados para la interfaz de chat.
- La ruta de caché nativa requiere unos 28-30 GiB de RAM más un fichero arena de 52 GiB, lo que limita el despliegue a máquinas con recursos abundantes.
- El repositorio está pensado como artefacto de investigación y no incluye código de entrenamiento como entregable.
- Las dependencias del sistema (glibc, OpenMP) deben estar presentes en el host; el bundle no las incluye.

## Enlaces

- Hugging Face: https://huggingface.co/AMAImedia/NOESIS-Ling3.2-124B-A5.5B-ALPHA4-A4P2-A4R1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
