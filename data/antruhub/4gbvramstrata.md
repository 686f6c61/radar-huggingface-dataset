# ANTRUhub/4gbVramStrata

## Resumen

4gbVramStrata es un motor de inferencia local, no un modelo de pesos. Lo desarrolla ANTRUhub como fork del proyecto Strata (con linaje de PolyStrata y mecanismos de Basalt) y su objetivo es ejecutar modelos de mezcla de expertos (MoE) de 35B y 40B parámetros en un portátil con una tarjeta gráfica de 4 GB de VRAM. La técnica consiste en mantener el modelo completo en la memoria del sistema, retener solo la porción más caliente de expertos en la GPU y calcular en CPU lo que no cabe. La versión publicada es una instantánea beta (v0.1.67) del 18 de diciembre de 2026.

El repositorio no contiene pesos: cada GGUF se descarga en la primera ejecución desde el repositorio de su autor, a una revisión fijada y verificada por SHA-256, bajo la licencia de ese autor. El motor, el instalador y la documentación se distribuyen con licencia MIT. Incluye un servidor compatible con las API de OpenAI y Anthropic, y se apoya en decodificación especulativa para acelerar la generación.

Los metadatos del Hub indican 120.320 parámetros de pesos completos, un tamaño de repositorio de 0,0 GB y 88 descargas. El modelo de referencia para las mediciones es un RTX 3050 Laptop de 4 GB (`sm_86`) con un Ryzen 5 5500U y 32 GB de DDR4-3200.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Motor de inferencia para modelos MoE en GGUF (no es un modelo en sí) |
| Parámetros totales | 120.320 (metadatos del Hub); el motor está diseñado para MoE de 35B y 40B |
| Parámetros activos | No disponible (depende del modelo GGUF cargado; el ejemplo citado es ~3B activos de 35B) |
| Longitud de contexto | No disponible (se menciona soporte experimental de 1M tokens para Qwen4) |
| Tipos de cuantización | No disponible (consume GGUF; no se detallan tipos concretos) |
| Idiomas soportados | No disponible |
| Licencia | MIT (motor, instalador y documentación); cada modelo mantiene su propia licencia |
| Formato de pesos | GGUF (descargados en la primera ejecución, con revisión fijada y verificación SHA-256) |

## Arquitectura y entrenamiento

4gbVramStrata no es un modelo entrenado, sino un motor de inferencia escrito en C/C++ con dos componentes: `strata-fourgbvram` (en `src/fourgbvram/`), específico para tarjetas de 4 GB, que lee un GGUF in situ e intercambia expertos por PCIe mientras se genera la respuesta; y `strata` (en `src/` e `include/`), heredado del proyecto Strata, que ejecuta Qwen3.8-Flash-Next y Qwen4. El diseño explota la dispersión de los modelos MoE: un modelo de 35B usa solo unos 3B parámetros por token, de modo que la GPU únicamente necesita alojar los expertos que demanda el siguiente token y la CPU calcula el resto.

El motor incluye decodificación especulativa, backend CUDA para `sm_75`–`sm_120` (driver 580 o superior, CUDA 13) y un backend HIP experimental para AMD que compila en CI pero que el fork no ha medido. El instalador elige el tamaño de modelo según la RAM disponible. Las cifras de velocidad proceden de un prompt guardado, ocho ejecuciones en una máquina en silencio y un registro append-only con el SHA-256 del motor.

## Capacidades

- Generación de texto local con modelos GGUF de familias MoE y densas.
- Servidor compatible con las API de OpenAI y Anthropic, enlazado a `127.0.0.1` por defecto, sin clave de API y sin telemetría.
- Ejecución de modelos MoE de 35B y 40B en GPU de 4 GB mediante intercambio de expertos por PCIe.
- Decodificación especulativa para reducir la latencia por token.
- Soporte declarado (beta, sin medir) para Qwen4, ERNIE 5.5, GLM-4.x, DeepSeek V3/R1, Kimi K2.x, gpt-oss, MiniMax, Inkling e Inkling-Small.
- Contexto experimental de hasta 1M tokens en la rama `feat/qwen4-1m-context` (Qwen4).
- Instalación en un solo comando y soporte de Ubuntu 22.04/24.04 headless.
- No se documentan capacidades de visión, audio ni tool calling propias del motor.

## Casos de uso

- Inferencia local en portátiles con GPU modesta: un desarrollador con un RTX 3050 de 4 GB puede ejecutar un MoE de 35B manteniendo el modelo en 32 GB de RAM y delegando en CPU los expertos que no caben en VRAM.
- Sustitución de API en la nube para prototipos: el servidor compatible con OpenAI y Anthropic permite apuntar clientes existentes a `127.0.0.1` sin cambiar el código ni gestionar claves.
- Procesamiento de datos sensibles sin salida a red: al no enviar telemetría y enlazar solo en local, encaja en entornos donde los datos no pueden abandonar la máquina.
- Evaluación comparativa de modelos GGUF: el registro append-only con SHA-256 del motor y ocho ejecuciones por medición sirve para reproducir cifras de velocidad entre versiones.
- Despliegue en estaciones de trabajo con AMD: el backend HIP cubre RX 7900 XT/XTX, RX 7800/7700 XT, RX 9060 XT, RX 9070/9070 XT, Radeon AI PRO R9700 y RX 6800/6900, aunque sin mediciones publicadas.
- Experimentación con contexto largo: la rama de Qwen4 con 1M tokens permite probar cargas de documentos extensos, con la advertencia de que es experimental y no está compilada ni medida.
- Integración en pipelines de CI: el instalador de un comando y el soporte headless de Ubuntu facilitan levantar el servidor en máquinas de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona mediciones de velocidad (ocho ejecuciones por prompt, registro con SHA-256) para los modelos Clover, Gemma 4, Inkling 2 Mini y Flint en el portátil de referencia, pero no incluye las cifras en la información proporcionada.

## Requisitos de hardware

- VRAM: 4 GB es la referencia; 6 GB usa la misma configuración; 8 GB o más funciona pero no está ajustado en este fork.
- GPU NVIDIA: RTX 20 series o superior, compilada para `sm_75`–`sm_120`, con driver 580 o superior (CUDA 13). Turing (`sm_75`) es la tarjeta más antigua soportada; Maxwell y Pascal no se admiten.
- GPU AMD: backend HIP (`--backend hip`) para gfx1100, gfx1101, gfx1200, gfx1201 y gfx1030; compila en CI pero no se ha medido.
- CPU: x86-64 con AVX2 (Intel Haswell 2013, AMD Zen 2017 o posterior). AVX-512 (Ryzen 7000/9000) es algo más rápido. CPUs solo con AVX o SSE4.2 requieren una compilación experimental más lenta.
- RAM: 16 GB para los modelos pequeños; 32 GB para los medidos en la referencia. El instalador elige el tamaño según la RAM.
- Disco: el archivo del modelo ocupa entre 0,4 y 188 GB según el modelo; se recomienda NVMe SSD porque, con menos RAM de la necesaria, el motor lee expertos directamente del archivo.
- Sistemas operativos: Windows 10/11 x64 y Linux x64 (Ubuntu 22.04/24.04 headless).
- Despliegue: instalador propio de un comando con dos motores (`strata-fourgbvram` y `strata`) y servidor compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Motor | Enfoque | VRAM mínima | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| 4gbVramStrata | Inferencia MoE con intercambio de expertos por PCIe | 4 GB (referencia) | Hasta 1M experimental en Qwen4 | MIT (motor) | Beta v0.1.67 |
| llama.cpp | Inferencia GGUF generalista | Variable según modelo y cuantización | Depende del modelo | MIT | Estable |
| vLLM | Servidor de alta concurrencia | GPU de datacenter | Depende del modelo | Apache 2.0 | Estable |
| Ollama | Gestor y servidor local de GGUF | Variable según modelo | Depende del modelo | MIT | Estable |

La model card indica explícitamente que las rutas nuevas (Qwen4, ERNIE 5.5, GLM-4.x, DeepSeek V3/R1, Kimi K2.x, gpt-oss, MiniMax, Inkling) no se han comparado con llama.cpp ni se han medido.

## Limitaciones y advertencias

- Es software en estado beta: las rutas marcadas como nuevas o experimentales no están compiladas, comparadas con llama.cpp ni medidas, y el autor pide que se reporten errores.
- El repositorio no contiene pesos; la disponibilidad y la licencia de cada modelo dependen de su autor original.
- Los modelos medidos se limitan a Clover, Gemma 4, Inkling 2 Mini y Flint en el portátil de referencia; el resto de familias carece de validación.
- El backend AMD HIP no se ha probado en hardware real por parte del fork.
- Las GPUs Maxwell y Pascal no están soportadas; las CPUs sin AVX2 usan una compilación experimental lenta.
- La ventana de 1M tokens de Qwen4 es experimental y vive en una rama con cambios sin confirmar.
- No hay datos de sesgos, alucinación ni cobertura de idiomas en la información disponible.
- El uso comercial del motor está permitido por MIT, pero cada modelo descargado impone su propia licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ANTRUhub/4gbVramStrata
- Repositorio upstream: https://github.com/RandoTeam/4gbVramStrata
- Proyecto Strata: https://github.com/Niko1221/Strata
- Proyecto PolyStrata: https://github.com/VecSzn/PolyStrata
- Proyecto Basalt: https://github.com/jesdga95/basalt
