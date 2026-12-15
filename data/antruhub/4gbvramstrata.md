# ANTRUhub/4gbVramStrata

## Resumen

4gbVramStrata no es un modelo de lenguaje, sino un motor de inferencia local en fase beta distribuido a través de Hugging Face bajo el identificador `ANTRUhub/4gbVramStrata`. Su propuesta consiste en ejecutar modelos de mezcla de expertos (MoE) de entre 35B y 40B parámetros en equipos con tan solo 4 GB de VRAM, manteniendo la totalidad de los pesos en la memoria RAM del sistema y trasladando únicamente los expertos «calientes» a la GPU mediante PCIe mientras se genera la respuesta.

El repositorio incluye el código fuente del motor (`strata-fourgbvram`), un instalador de un solo comando y un servidor compatible con las APIs de OpenAI y Anthropic para modelos en formato GGUF. La versión documentada es la `v0.1.67`, un snapshot beta del 14 de diciembre de 2026 que sustituye al del 11 de diciembre. El motor es un fork de Strata, con linaje de PolyStrata y mecanismos heredados de Basalt.

La relevancia actual reside en que permite desplegar modelos MoE de gran tamaño en portátiles con GPU consumer de gama baja (la referencia es una RTX 3050 Laptop de 4 GB), sin depender de la nube ni de claves de API. No obstante, el propio autor advierte de que se trata de software en estado beta, sin binarios precompilados ni pesos incluidos, y que varias familias de modelos anunciadas no han sido compiladas ni medidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia para modelos MoE en GGUF (no es un modelo) |
| Parametros totales | No aplica (el repositorio declara 120.320 parametros de metadatos, sin pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | Hasta 1M tokens anunciados como experimentales (Qwen4); no medido |
| Tipos de cuantizacion | GGUF (cuantizaciones del ecosistema GGUF, segun el modelo descargado) |
| Idiomas soportados | No disponible |
| Licencia | MIT (motor, instalador y documentacion); cada modelo conserva su propia licencia |
| Formato de pesos | GGUF (descargados en tiempo de ejecucion desde el repositorio del autor original, con revision fijada y verificacion SHA-256) |

## Arquitectura y entrenamiento

El proyecto no entrena modelos: es un motor de inferencia escrito en C/C++ con backend CUDA (y HIP experimental para AMD). Su mecanismo central consiste en leer un archivo GGUF en su lugar, mantener el conjunto completo de pesos MoE en RAM del sistema y transferir dinamicamente por PCIe solo el subconjunto de expertos necesarios para cada token, delegando en la CPU el calculo de lo que no cabe en la GPU. Incorpora decodificacion especulativa y dos motores coexistentes: `strata-fourgbvram` (en `src/fourgbvram/`) para tarjetas de 4 GB, y `strata` (en `src/` e `include/`) para Qwen3.8-Flash-Next y Qwen4.

El snapshot documentado corresponde a la rama `feat/qwen4-1m-context` en el commit `63028f5d`, con 40 archivos modificados y 23 nuevos sin confirmar. El hardware de referencia es una RTX 3050 Laptop de 4 GB (`sm_86`), un Ryzen 5 5500U (6 nucleos / 12 hilos) y 32 GB de DDR4-3200. El servidor escucha por defecto en `127.0.0.1`, no exige clave de API y no envia telemetria. Los datos de velocidad se registran en un log append-only con el SHA-256 del motor, y las afirmaciones que no se reproducen se marcan junto al numero que las sustituye.

## Capacidades

- Generacion de texto mediante modelos GGUF de terceros (el motor no incluye pesos).
- Ejecucion de modelos MoE de 35B y 40B en GPU de 4 GB mediante intercambio de expertos por PCIe.
- Decodificacion especulativa para acelerar la generacion.
- Servidor compatible con las APIs de OpenAI y Anthropic.
- Backend CUDA (NVIDIA, `sm_75` a `sm_120`) y backend HIP experimental para AMD (gfx1030, gfx1100, gfx1101, gfx1200, gfx1201).
- Soporte anunciado, no medido, para Qwen4 con contexto de 1M tokens, ERNIE 5.5, modelos densos pequenos, GLM-4.x, DeepSeek V3/R1, Kimi K2.x, gpt-oss y MiniMax.
- Instalador de un solo comando con seleccion automatica del tamano de modelo segun la RAM disponible.
- Verificacion de integridad SHA-256 y fijado de revision al descargar modelos.

## Casos de uso

- Prototipado local de asistentes conversacionales: el servidor compatible con OpenAI y Anthropic permite conectar clientes existentes (SDKs, interfaces tipo chat) sin modificar el codigo, manteniendo los datos en la maquina.
- Evaluacion de modelos MoE grandes en portatiles: investigadores que quieran probar modelos de 35B-40B en una RTX 3050 de 4 GB pueden hacerlo sin alquilar GPU en la nube, a costa de latencia mayor.
- Despliegue en entornos con requisitos de privacidad: al no enviar telemetria y escuchar solo en `127.0.0.1`, encaja en escenarios donde los prompts no pueden salir del equipo.
- Integracion en pipelines de desarrollo con APIs OpenAI/Anthropic: al exponer endpoints compatibles, puede sustituir a un proveedor remoto en pruebas de integracion o CI sin coste de API.
- Experimentacion con decodificacion especulativa: el motor la incorpora de serie, lo que permite medir su efecto en hardware consumer.
- Ejecucion de modelos GGUF de distinto tamano (0,4 a 188 GB) segun la RAM y el disco disponibles, con lectura directa de expertos desde el archivo cuando falta RAM.
- Uso en Linux x64 (Ubuntu 22.04/24.04/26.04, Debian 12/13) y Windows 10/11 x64 como plataformas soportadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona cifras de velocidad medidas en un portatil de referencia, pero no se incluyen valores numericos concretos en la informacion proporcionada.

## Requisitos de hardware

- VRAM: 4 GB es la referencia (RTX 3050 Laptop, `sm_86`); 6 GB usa la misma configuracion; 8 GB o mas funciona pero no esta ajustado.
- GPU NVIDIA: RTX 20 series o superior, compilado para `sm_75`–`sm_120`; se requiere driver 580 o superior (CUDA 13). No se soportan Maxwell ni Pascal.
- GPU AMD: RX 7900 XT/XTX (gfx1100), RX 7800 XT/7700 XT (gfx1101), RX 9060 XT (gfx1200), RX 9070/9070 XT y Radeon AI PRO R9700 (gfx1201), RX 6800/6900 (gfx1030). Compila en CI, pero el fork no ha medido ninguna tarjeta AMD.
- CPU: x86-64 con AVX2 (Intel Haswell 2013, AMD Zen 2017 o posterior). AVX-512 (Ryzen 7000/9000) es algo mas rapido. CPUs solo AVX o SSE4.2 usan una compilacion experimental lenta.
- RAM: 16 GB para modelos pequenos; 32 GB para los medidos en la referencia.
- Disco: el archivo del modelo (0,4–188 GB segun modelo) mas espacio para el motor; se recomienda encarecidamente SSD NVMe.
- Sistemas operativos: Windows 10/11 x64 y Linux x64 (Ubuntu 22.04/24.04/26.04, Debian 12/13). macOS (Metal) y Linux aarch64 compilan en CI pero nunca han arrancado un modelo.
- Despliegue: instalador propio con servidor compatible con OpenAI y Anthropic; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (la model card indica que las cifras se registran en un log, pero no se incluyen valores en la informacion proporcionada).

## Comparativa con modelos similares

| Motor | Enfoque | VRAM minima | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| 4gbVramStrata | Motor de inferencia MoE con intercambio de expertos por PCIe | 4 GB (referencia) | Hasta 1M tokens (experimental, no medido) | MIT (motor); modelos aparte | Beta, codigo fuente |
| llama.cpp | Motor GGUF generalista con offload parcial a GPU | Variable segun modelo | Depende del modelo | MIT | Estable, ampliamente usado |
| Ollama | Envoltorio sobre llama.cpp con gestion de modelos | Variable segun modelo | Depende del modelo | MIT | Estable |
| vLLM | Servidor de inferencia de alto rendimiento | Alta (tipicamente A100/H100 para MoE grandes) | Depende del modelo | Apache 2.0 | Estable |

La model card senala explicitamente que las rutas nuevas no se han comparado con llama.cpp ni se han medido. No se dispone de datos comparativos de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Es software en estado beta: el propio autor advierte de que las rutas marcadas como nuevas o experimentales (Qwen4, contexto de 1M tokens, ERNIE 5.5, modelos densos pequenos, GLM-4.x, DeepSeek V3/R1, Kimi K2.x, gpt-oss, MiniMax) no se han compilado, no se han comparado con llama.cpp y no se han medido; cabe esperar errores.
- No incluye pesos de modelos: cada GGUF se descarga del repositorio de su autor bajo su propia licencia, lo que puede imponer restricciones comerciales distintas de la MIT del motor.
- No hay binarios precompilados: el snapshot es solo codigo fuente.
- El backend AMD (HIP) compila en CI pero no se ha medido en ninguna tarjeta AMD.
- macOS (Metal) y Linux aarch64 compilan pero nunca han arrancado un modelo.
- Requiere driver NVIDIA 580 o superior (CUDA 13); no soporta Maxwell ni Pascal.
- La CPU debe tener AVX2 para la compilacion lista para usar; sin AVX2 el rendimiento cae drasticamente.
- Riesgo de alucinacion: no disponible (depende del modelo GGUF que se ejecute, no del motor).
- Sesgos conocidos: no disponibles (dependen del modelo subyacente).
- Idiomas soportados: no disponibles.
- El snapshot documentado incluye cambios sin confirmar en la rama `feat/qwen4-1m-context`, lo que anade inestabilidad respecto a una version etiquetada.
- El repositorio tiene 0,0 GB de tamano y solo 64 descargas y 1 like, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ANTRUhub/4gbVramStrata
- Repositorio upstream: https://github.com/RandoTeam/4gbVramStrata
- Proyecto Strata: https://github.com/Niko1221/Strata
- Proyecto PolyStrata: https://github.com/VecSzn/PolyStrata
- Proyecto Basalt: https://github.com/jesdga95/basalt
