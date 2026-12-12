# ANTRUhub/4gbVramStrata

## Resumen

4gbVramStrata es un motor de inferencia local para modelos GGUF, no un modelo en sí mismo. Lo desarrolla ANTRUhub como un fork del proyecto Strata y toma mecanismos de PolyStrata y Basalt. Su propuesta central es ejecutar modelos de mezcla de expertos (MoE) de 35B y 40B parámetros en un portátil con una tarjeta gráfica de 4 GB de VRAM, manteniendo los pesos completos en memoria RAM y trasladando por PCIe solo los expertos que necesita cada token.

El motor expone un servidor compatible con las API de OpenAI y Anthropic, se instala con un único comando y no requiere clave de API ni envía telemetría: escucha en 127.0.0.1 por defecto. Incluye dos motores internos, `strata-fourgbvram` (orientado a tarjetas de 4 GB) y `strata` (para Qwen3.8-Flash-Next y Qwen4), y descarga cada GGUF desde el repositorio de su autor con revisión fijada y verificación SHA-256.

La versión publicada es la v0.1.67, marcada explícitamente como beta. La parte medida en el equipo de referencia (RTX 3050 Laptop de 4 GB, Ryzen 5 5500U y 32 GB de DDR4-3200) cubre los modelos Clover, Gemma 4, Inkling 2 Mini y Flint; el resto de rutas (Qwen4, contexto de 1M tokens, ERNIE 5.5, modelos densos pequeños, GLM-4.x y DeepSeek V3/R1) se añadieron sin compilar ni comparar con llama.cpp. El repositorio no contiene pesos: solo código fuente, instalador y documentación bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia para GGUF con offload de expertos MoE por PCIe; soporta modelos transformer y MoE de terceros |
| Parametros totales | No aplica (el repositorio no contiene pesos). El campo safetensors del repo indica 120.320, dato no representativo de un modelo |
| Parametros activos | Depende del modelo cargado (los MoE de 35B suelen activar unos 3B por token) |
| Longitud de contexto | Depende del modelo; se anuncia soporte experimental de hasta 1M tokens en la rama `feat/qwen4-1m-context` |
| Tipos de cuantizacion | GGUF (los ficheros que descarga cada modelo); no se detallan niveles concretos en la información disponible |
| Idiomas soportados | No disponible (heredados del modelo GGUF que se cargue) |
| Licencia | MIT para el motor, instalador y documentación; cada modelo conserva su propia licencia |
| Formato de pesos | GGUF (descargados en tiempo de ejecución desde el repositorio del autor, con revisión fijada y SHA-256) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de un motor de inferencia. Su diseño separa los pesos del modelo (residentes en RAM) de la porción que se mantiene en VRAM: solo el conjunto de expertos más caliente permanece en la GPU y el resto se computa en CPU o se intercambia por PCIe mientras se genera la respuesta. Esto permite que una tarjeta de 4 GB ejecute modelos MoE de 35B y 40B, ya que nunca necesita contener el modelo completo, solo la fracción que requiere el siguiente token. El motor está construido para `sm_75`–`sm_120` en NVIDIA (drivers 580 o superiores, CUDA 13) y para varias arquitecturas AMD mediante backend HIP (`--backend hip`).

El proyecto parte de Strata (motor base), con linaje de PolyStrata y mecanismos de Basalt. Incluye decodificación especulativa entre las etiquetas del repositorio, aunque la información disponible no detalla su implementación. La metodología de medición es explícita: cada cifra de velocidad procede de un prompt guardado, ocho ejecuciones en una máquina en reposo y una entrada en un log append-only con el SHA-256 del motor. No se documentan datos de entrenamiento, dataset ni fases de RLHF/DPO porque el artefacto es software, no un modelo con pesos propios.

## Capacidades

- Ejecución local de modelos GGUF de terceros, incluidos MoE de 35B y 40B, en hardware de gama baja.
- Servidor compatible con las API de OpenAI y Anthropic, lo que facilita integrarlo en clientes y SDK existentes.
- Instalador de un solo comando que selecciona el tamaño de modelo según la RAM disponible.
- Descarga de pesos con revisión fijada y verificación SHA-256 desde el repositorio del autor.
- Offload dinámico de expertos por PCIe y cómputo en CPU de lo que no cabe en VRAM.
- Decodificación especulativa (según las etiquetas del repositorio).
- Soporte de backend CUDA (NVIDIA) y HIP (AMD), con compilación en CI para macOS Metal y Linux aarch64 (sin arranque de modelo verificado).
- Sin telemetría y con bind local por defecto (127.0.0.1).

## Casos de uso

- Inferencia de modelos MoE grandes en portátiles con GPU de 4 GB: el motor mantiene los pesos en RAM y traslada solo los expertos necesarios, lo que permite probar modelos de 35B–40B sin cloud ni clave de API.
- Sustitución local de la API de OpenAI o Anthropic: al exponer endpoints compatibles, se puede apuntar un SDK existente al servidor local y mantener los datos en la máquina.
- Prototipado y evaluación de modelos GGUF: el instalador elige el tamaño según la RAM y descarga el GGUF verificado, lo que agiliza comparar familias (Clover, Gemma 4, Inkling 2 Mini, Flint) en un mismo equipo.
- Despliegue en entornos con requisitos de privacidad: al no enviar telemetría y escuchar en localhost, encaja en escenarios donde los prompts no pueden salir del dispositivo.
- Investigación sobre offload de expertos y decodificación especulativa: el código fuente y el log de mediciones permiten reproducir y auditar las cifras de velocidad.
- Pruebas de modelos con contexto largo: la rama experimental apunta a contexto de hasta 1M tokens para Qwen4, útil para experimentar con documentos extensos en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las cifras de velocidad proceden de mediciones propias (prompt guardado, ocho ejecuciones, log con SHA-256), pero no se incluyen valores numéricos en la información proporcionada, y las rutas nuevas (Qwen4, contexto de 1M, ERNIE 5.5, GLM-4.x, DeepSeek V3/R1) se describen como no compiladas ni comparadas con llama.cpp.

## Requisitos de hardware

- VRAM: 4 GB es la referencia; 6 GB usa la misma configuración; 8 GB o más funciona pero no está ajustado en este fork.
- GPU NVIDIA: RTX 20 series o superior, compilado para `sm_75`–`sm_120`, con driver 580 o superior (CUDA 13). Maxwell y Pascal no están soportados.
- GPU AMD: Radeon RX 7900 XT/XTX (gfx1100), RX 7800 XT/7700 XT (gfx1101), RX 9060 XT (gfx1200), RX 9070/9070 XT y Radeon AI PRO R9700 (gfx1201), RX 6800/6900 (gfx1030), mediante backend HIP (compila en CI, no medido en este fork).
- CPU: x86-64 con AVX2 (Intel Haswell 2013 o posterior, AMD Zen 2017 o posterior); AVX-512 aporta algo de velocidad. CPUs solo AVX o SSE4.2 requieren una compilación experimental más lenta.
- RAM: 16 GB para modelos pequeños; 32 GB para los medidos en el equipo de referencia.
- Disco: el fichero del modelo (0,4–188 GB según modelo) más espacio para el motor; se recomienda NVMe SSD, ya que con menos RAM el motor lee expertos directamente del fichero.
- SO: Windows 10/11 x64 y Linux x64 (Ubuntu 22.04/24.04/26.04, Debian 12/13); macOS Metal y Linux aarch64 compilan en CI pero no han arrancado un modelo.
- Python 3.10 o superior de 64 bits (el lanzador instala 3.12 si no lo encuentra).
- Despliegue: el propio motor con servidor compatible OpenAI/Anthropic; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Motor | Enfoque | VRAM de referencia | Licencia | Compatibilidad API | Estado |
|---|---|---|---|---|---|
| 4gbVramStrata | Offload de expertos MoE por PCIe para GGUF | 4 GB | MIT (motor); modelos con su propia licencia | OpenAI y Anthropic | Beta (v0.1.67) |
| llama.cpp | Inferencia GGUF con offload de capas a GPU | Variable, desde pocos GB | MIT | Servidor compatible OpenAI | Maduro |
| Ollama | Empaquetado y gestión de modelos GGUF sobre llama.cpp | Variable | MIT | API propia y compatible OpenAI | Maduro |
| vLLM | Servidor de alto throughput con PagedAttention | GPU dedicada (típicamente 16 GB+) | Apache 2.0 | Compatible OpenAI | Maduro |

La comparación con estos motores es cualitativa: la información disponible no incluye cifras de rendimiento comparadas con llama.cpp, y la propia model card reconoce que las rutas nuevas no se han comparado.

## Limitaciones y advertencias

- Estado beta: las rutas Qwen4, contexto de 1M tokens, ERNIE 5.5, modelos densos pequeños, GLM-4.x y DeepSeek V3/R1 se añadieron sin compilar, sin comparar con llama.cpp y sin medir; se esperan fallos.
- El repositorio no contiene pesos: cada GGUF se descarga bajo la licencia de su autor, que puede restringir el uso comercial aunque el motor sea MIT.
- Sin telemetría y con bind a 127.0.0.1 por defecto, pero el usuario debe revisar la configuración si expone el servidor en red.
- Requiere AVX2 en CPU; los equipos más antiguos solo pueden usar una compilación experimental lenta.
- El backend AMD HIP compila en CI pero no se ha medido en este fork; macOS Metal y Linux aarch64 no han arrancado un modelo.
- Con menos RAM de la que pide un modelo, el motor lee expertos del disco, lo que degrada la latencia; se recomienda NVMe.
- No se documentan sesgos, tasas de alucinación ni cobertura idiomática del motor, ya que dependen del modelo GGUF cargado.
- El campo de parámetros totales del repo (120.320) no es representativo de un modelo y no debe interpretarse como tamaño del motor.

## Enlaces

- Hugging Face: https://huggingface.co/ANTRUhub/4gbVramStrata
- Repositorio upstream: https://github.com/RandoTeam/4gbVramStrata
- Proyecto Strata: https://github.com/Niko1221/Strata
- PolyStrata: https://github.com/VecSzn/PolyStrata
- Basalt: https://github.com/jesdga95/basalt
