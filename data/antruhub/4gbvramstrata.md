# ANTRUhub/4gbVramStrata

## Resumen

4gbVramStrata no es un modelo de lenguaje, sino un motor de inferencia local para modelos GGUF con arquitectura mixture-of-experts (MoE). Lo desarrolla ANTRUhub como un fork de Strata (proyecto de Niko1221) e incorpora mecanismos de PolyStrata y Basalt. Su propuesta central es permitir ejecutar modelos MoE de 35B y 40B parámetros en un portátil con tan solo 4 GB de VRAM, manteniendo la mayor parte de los pesos en RAM del sistema e intercambiando expertos por PCIe según los necesita cada token.

El motor se distribuye con un instalador de un solo comando y un servidor compatible con las APIs de OpenAI y Anthropic, lo que facilita integrarlo en herramientas existentes sin modificar clientes. El repositorio contiene únicamente código fuente: los pesos GGUF se descargan en la primera ejecución desde el repositorio del autor original, con revisión fijada y verificación SHA-256.

La relevancia actual radica en que reduce el umbral de hardware para modelos MoE de gran tamaño, un segmento donde tradicionalmente se requiere una GPU de 24 GB o más. La versión documentada es la v0.1.67, con hardware de referencia RTX 3050 Laptop 4 GB y Ryzen 5 5500U con 32 GB de DDR4-3200. El dato de parámetros totales reportado en safetensors (120.320) corresponde a los metadatos del repositorio y no a un modelo de pesos, dado que este repositorio no almacena ninguno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia para modelos MoE en formato GGUF; no es un modelo con arquitectura propia |
| Parametros totales | No aplica (repositorio de software); el campo safetensors reporta 120.320, correspondiente a metadatos, no a pesos |
| Parametros activos | No aplica; el motor soporta modelos con aproximadamente 3B activos sobre 35B totales |
| Longitud de contexto | No disponible como valor fijo; depende del modelo GGUF cargado (la rama documentada es `feat/qwen4-1m-context`) |
| Tipos de cuantizacion | GGUF (cuantizaciones del propio formato); no se detallan niveles concretos en la informacion disponible |
| Idiomas soportados | No disponible (depende del modelo cargado) |
| Licencia | MIT para el motor, instalador y documentacion; cada modelo conserva su licencia original |
| Formato de pesos | GGUF (lectura in-place); el repositorio no contiene pesos |

## Arquitectura y entrenamiento

El repositorio aloja dos motores: `strata-fourgbvram` (en `src/fourgbvram/`), específico para tarjetas de 4 GB, y `strata` (en `src/` e `include/`), procedente del proyecto Strata y orientado a Qwen3.8-Flash-Next y Qwen4. El motor de 4 GB lee el archivo GGUF in situ y va intercambiando expertos por PCIe mientras se genera la respuesta: mantiene el modelo completo en memoria del sistema, conserva solo la porción más caliente de expertos en la GPU y delega en la CPU lo que no cabe. Esta estrategia de offloading dinámico a nivel de experto es la innovación principal frente a enfoques que requieren residentizar el modelo entero en VRAM.

El proyecto no entrena modelos; no hay datos de preentrenamiento, RLHF ni DPO que reportar. La rama documentada (`feat/qwen4-1m-context`, commit `63028f5d` más cambios sin confirmar: 36 archivos modificados y 12 nuevos) apunta a soporte de contexto de hasta 1M tokens en modelos Qwen4. El motor incluye decodificación especulativa entre sus mecanismos, según las etiquetas del repositorio, y compila backends CUDA (sm_75–sm_120) e HIP para AMD. Las cifras de velocidad se obtienen con un prompt guardado, ocho ejecuciones en máquina silenciosa y registro append-only con el SHA-256 del motor.

## Capacidades

- Ejecución local de modelos MoE de 35B y 40B parámetros con 4 GB de VRAM de referencia.
- Servidor compatible con las APIs de OpenAI y Anthropic, lo que permite sustituir endpoints en clientes existentes.
- Lectura in-place de GGUF y swap de expertos por PCIe durante la generación.
- Decodificación especulativa para acelerar la inferencia.
- Offloading a CPU de los expertos que no caben en la GPU, con lectura directa desde disco si la RAM es insuficiente.
- Backend CUDA para NVIDIA (sm_75–sm_120) y backend HIP experimental para AMD (gfx1030, gfx1100, gfx1101, gfx1200, gfx1201).
- Instalador de un solo comando (`START-HERE.bat` / `./setup.sh`) que configura Python 3.12 en un `.venv` privado si no se encuentra.
- Descarga de modelos con revisión fijada y verificación SHA-256; soporte de espejo (`HF_ENDPOINT`) y de ModelScope.
- Servidor ligado a `127.0.0.1` por defecto, sin API key y sin telemetría.
- Soporte previsto de contexto largo (rama de 1M tokens para Qwen4).

## Casos de uso

- Inferencia local en portátiles modestos: un desarrollador con una RTX 3050 de 4 GB puede ejecutar un MoE de 35B manteniendo el modelo en 32 GB de RAM y dejando en la GPU solo los expertos activos, sin depender de la nube.
- Sustitución de endpoints en herramientas existentes: al exponer APIs compatibles con OpenAI y Anthropic, se puede apuntar un cliente ya configurado (IDE, chatbot o framework de agentes) a `127.0.0.1` cambiando únicamente la URL base.
- Procesamiento de datos sensibles sin salida a internet: el servidor no envía telemetría y escucha en loopback, lo que encaja en entornos donde el contenido no puede abandonar la máquina.
- Pruebas de modelos MoE grandes antes de invertir en hardware: permite evaluar calidad y comportamiento de un 35B/40B con una GPU consumer antes de decidir si se adquiere una A100 o H100.
- Escenarios con memoria RAM abundante y VRAM escasa: equipos con 32 GB de DDR4 y una GPU de 4-8 GB pueden servir cargas de generación de texto de forma continua, aprovechando la lectura desde NVMe cuando la RAM no alcanza.
- Despliegue en CI o entornos automatizados: el instalador no requiere permisos de administrador en Windows, lo que facilita preparar runners reproducibles con descargas verificadas por SHA-256.
- Evaluación de contexto largo: la rama `feat/qwen4-1m-context` permite experimentar con ventanas de hasta 1M tokens en modelos Qwen4 sobre hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona cifras de velocidad medidas con un prompt guardado y ocho ejecuciones, pero no se incluyen valores numéricos en la información proporcionada.

## Requisitos de hardware

- VRAM: 4 GB como referencia; 6 GB usa los mismos ajustes; 8 GB o más funciona pero no está optimizado en este fork.
- GPU NVIDIA: RTX 20 series o superior, compilado para sm_75–sm_120; se requiere driver 580 o superior (CUDA 13). Maxwell y Pascal no están soportados.
- GPU AMD: RX 7900 XT/XTX (gfx1100), RX 7800 XT/7700 XT (gfx1101), RX 9060 XT (gfx1200), RX 9070/9070 XT y Radeon AI PRO R9700 (gfx1201), RX 6800/6900 (gfx1030); backend HIP compilado en CI pero no medido por el fork.
- CPU: x86-64 con AVX2 (Haswell 2013 o Zen 2017 en adelante); AVX-512 aporta una mejora ligera. CPUs solo AVX o SSE4.2 requieren una compilación experimental más lenta.
- RAM: 16 GB para los modelos pequeños; 32 GB para los medidos en la documentación.
- Disco: el archivo del modelo ocupa entre 0,4 y 188 GB según el caso; se recomienda encarecidamente NVMe SSD.
- Sistema operativo: Windows 10/11 x64 y Linux x64 (Ubuntu 22.04/24.04/26.04, Debian 12/13). macOS Metal y Linux aarch64 compilan en CI pero nunca han arrancado un modelo.
- Python 3.10 o superior de 64 bits; el lanzador instala 3.12 si no lo encuentra.
- Despliegue: instalador propio con servidor compatible OpenAI/Anthropic; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles numéricamente en la información proporcionada.

## Comparativa con modelos similares

| Motor | Enfoque | VRAM minima | Modelos soportados | Licencia | Estado |
|---|---|---|---|---|---|
| 4gbVramStrata | Offloading de expertos MoE por PCIe | 4 GB (referencia) | MoE 35B/40B en GGUF | MIT | v0.1.67, fork activo |
| llama.cpp | Inferencia GGUF con offloading por capas | Variable, segun cuantizacion | Amplia familia GGUF | MIT | Proyecto maduro y muy extendido |
| vLLM | Servidor de alto throughput con PagedAttention | 16-24 GB tipico para modelos grandes | Safetensors y GGUF | Apache 2.0 | Orientado a servidor y GPU de datacenter |
| Ollama | Gestor y servidor local de modelos | Variable, segun modelo | Catálogo curado de GGUF | MIT | Enfoque de facilidad de uso |

La comparación con estos motores es orientativa: la información disponible no incluye datos de rendimiento que permitan contrastar throughput o latencia frente a ellos.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos ni puede generar texto por sí mismo; requiere descargar un GGUF de terceros bajo su propia licencia.
- El campo de parámetros totales en safetensors (120.320) es engañoso y no representa un modelo real.
- El backend AMD (HIP) compila en CI pero no se ha medido en este fork; su rendimiento es desconocido.
- macOS con Metal y Linux aarch64 compilan pero nunca han arrancado un modelo; no son plataformas utilizables en la práctica.
- El rendimiento depende críticamente del ancho de banda de PCIe y de la RAM; con menos RAM de la que pide un modelo, se lee desde disco y la velocidad cae.
- Requiere AVX2; CPUs anteriores solo acceden a una compilación experimental lenta.
- El repositorio está en estado temprano (v0.1.67, con cambios sin confirmar en la rama documentada), lo que implica riesgo de inestabilidad en producción.
- La licencia MIT cubre el motor, no los modelos descargados, cuyas condiciones deben revisarse por separado.
- No se dispone de datos de benchmarks, sesgos, tasas de alucinación ni evaluación multilingüe del motor; dependen enteramente del modelo cargado.
- El snapshot incluye 36 archivos modificados y 12 nuevos sin confirmar, por lo que el código publicado puede diferir del estado reproducible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ANTRUhub/4gbVramStrata
- Repositorio upstream: https://github.com/RandoTeam/4gbVramStrata
- Proyecto Strata (origen del motor): https://github.com/Niko1221/Strata
- PolyStrata (línea del motor): https://github.com/VecSzn/PolyStrata
- Basalt (mecanismos): https://github.com/jesdga95/basalt
