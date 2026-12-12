# kylinfires/minimax-h3-rdna2-windows

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un conjunto de herramientas de despliegue, scripts de PowerShell y documentación técnica para ejecutar **MiniMax-H3**, un transformer de difusión ómnibus (vídeo y audio) de 33 000 millones de parámetros, sobre una única GPU AMD de la familia RDNA2 (gfx1030, en concreto una RX 6900 XT de 16 GB) bajo Windows. Lo publica el usuario kylinfires bajo licencia MIT, pero esa licencia cubre únicamente los scripts y la documentación: los pesos del modelo no se distribuyen aquí y están sujetos a la MiniMax H3 Community License Agreement, que excluye expresamente Estados Unidos, Unión Europea, Reino Unido y Corea del Sur como territorios sin licencia adicional.

El interés del proyecto es de ingeniería de rendimiento: documenta cómo reducir el tiempo de generación de un clip de 480p y 2,3 segundos de 3707 s a 183 s (una mejora de 20,3×) mediante ajustes de presupuesto de VRAM, cuantización del codificador de texto y corrección de rutas lentas en los kernels de atención. Incluye análisis a nivel de operador del backend ROCm/HIP y de las limitaciones de RDNA2, con mediciones reproducibles mediante los scripts incluidos.

Es relevante ahora porque el ecosistema de inferencia local para vídeo generativo en GPUs AMD bajo Windows está poco explorado, y este repositorio aporta datos concretos sobre cuellos de botella específicos de esa plataforma (gestión de memoria WDDM, precisión de atención en Vulkan, configuración de tiles Q4_K en gfx1030) que no suelen aparecer en la documentación oficial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión ómnibus (vídeo + audio), modelo MiniMax-H3; el repositorio aporta scripts de despliegue con stable-diffusion.cpp sobre ROCm/HIP |
| Parámetros totales | 33 000 millones (modelo MiniMax-H3 referenciado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (modelo de difusión, no de texto) |
| Tipos de cuantizacion | Q4_K en pesos del transformer; codificador de texto Qwen3-VL en Q2_K_M (12,5 GB) frente a la variante de 17 GB |
| Idiomas soportados | en, zh |
| Licencia | MIT para el repositorio (scripts y documentación); pesos bajo MiniMax H3 Community License Agreement con territorios excluidos |
| Formato de pesos | no especificado en la información disponible (descarga vía ModelScope / Hugging Face mediante scripts) |

## Arquitectura y entrenamiento

MiniMax-H3 es un transformer de difusión que genera vídeo y audio de forma conjunta, con 33 000 millones de parámetros y un codificador de texto basado en Qwen3-VL (17 GB en su variante completa, 12,5 GB en Q2_K_M). El repositorio no documenta el proceso de entrenamiento del modelo (número de tokens, composición del dataset, RLHF/DPO), por lo que esos datos no están disponibles.

La contribución técnica del repositorio se centra en el perfilado y la optimización de la inferencia en RDNA2. Destacan cuatro hallazgos medidos: primero, en Windows el gestor WDDM degrada silenciosamente asignaciones grandes a memoria compartida cuando los pesos residentes superan los 11,4 GB, lo que hunde las operaciones elementales de 240 GB/s a 5-12 GB/s; se corrige limitando la VRAM de pesos con `--max-vram ROCm0=11`, con un límite superior medido (13 GB provoca un salto a 400 s). Segundo, el codificador de texto consumía 18 s fijos por ejecución, reducidos a 6,4 s con la cuantización Q2_K_M. Tercero, en el backend Vulkan la precisión forzada `GGML_PREC_F32` desactiva la ruta rápida de atención, dejando el GEMM en 0,8 TFLOPS (1,7 % del pico); activar flash attention reduce de 94,1 a 38,9 s por paso. Cuarto, la configuración de tiles Q4_K para RDNA2 limita J a 64 cuando el kernel admite 128, lo que mejora entre un 5,6 % y un 9,7 % el rendimiento de las proyecciones FFN y QKV.

## Capacidades

- Generación de vídeo con audio sincronizado a partir de prompts de texto (mínimo recomendado de 25 palabras para mayor detalle).
- Resoluciones y duraciones configurables mediante presets: 512×288 y 864×480, con 22 o 56 fotogramas (0,9 s o 2,3 s de clip).
- Control del número de pasos de muestreo (8 o 20 según preset), con compromiso explícito entre calidad y latencia.
- Ejecución local en una única GPU AMD de consumo (RX 6900 XT, 16 GB) bajo Windows 10/11.
- Servidor web local (`sd-server` en 127.0.0.1:1234) para interacción mediante interfaz.
- Soporte de dos idiomas en los prompts: inglés y chino.
- No se documentan tool calling, function calling, razonamiento multi-paso ni modo thinking; es un modelo generativo de medios, no un LLM conversacional.

## Casos de uso

- Generación de clips cortos para redes sociales: con el preset `fast` (864×480, 22 fotogramas, 8 pasos) se obtiene un clip de 0,9 s en 67,2 s, adecuado para prototipado rápido de contenido visual en un equipo de sobremesa con GPU AMD.
- Previsualización de storyboards: el preset `draft` (512×288, 56 fotogramas) genera 2,3 s de vídeo en 72,2 s, lo que permite iterar sobre ideas de guion sin recurrir a renderizado de alta calidad.
- Producción de material final de baja duración: el preset `quality` (864×480, 20 pasos) tarda 138,5 s y sirve para piezas cortas donde prima la fidelidad sobre la velocidad.
- Clips largos en HD: el preset `longhd` combina 56 fotogramas con 864×480 en 183 s, útil para animaciones de 2,3 s con detalle suficiente para inserción en ediciones mayores.
- Investigación en optimización de kernels: los scripts `bench.ps1` y `kernels/gemm_bench.cpp` permiten reproducir las mediciones de TFLOPS por forma matricial y validar cambios en la configuración de tiles o en las rutas de atención sobre gfx1030.
- Despliegue de un servicio local de generación de vídeo: `serve.ps1` levanta una UI web en localhost, lo que facilita integrar la generación en flujos de trabajo internos sin depender de APIs en la nube.
- Estudio de portabilidad ROCm/HIP en Windows: la documentación de `PITFALLS.md` (más de 40 trampas documentadas) y `FRAME56-CLIFF.md` sirven como referencia para otros proyectos que desplieguen modelos grandes en GPUs AMD bajo WDDM.

## Benchmarks y rendimiento

Rendimiento end-to-end medido en RX 6900 XT (gfx1030, 16 GB) bajo Windows:

| Preset | Resolución | Fotogramas | Pasos | Tiempo medido |
|---|---|---|---|---|
| `fast` | 864×480 | 22 (0,9 s) | 8 | 67,2 s |
| `draft` | 512×288 | 56 (2,3 s) | 8 | 72,2 s |
| `quality` | 864×480 | 22 (0,9 s) | 20 | 138,5 s |
| `longhd` | 864×480 | 56 (2,3 s) | 8 | 183,0 s |

Mejora global documentada: de 3707 s a 183 s para un clip de 480p y 2,3 s (20,3×).

Rendimiento del kernel GEMM con la configuración de tiles ampliada a J=128:

| Forma | Stock (TFLOPS) | Con J=128 (TFLOPS) | Ganancia |
|---|---|---|---|
| fc1 22f (5376×28672×2835) | 25,88 | 27,92 | +7,9 % |
| fc1 56f (5376×28672×6885) | 26,05 | 28,59 | +9,7 % |
| fc2 22f (28672×5376×2835) | 24,24 | 25,59 | +5,6 % |
| qkv 22f (5376×21504×2835) | 26,00 | 27,88 | +7,2 % |

Rendimiento agregado del bucle de muestreo a 22 fotogramas, 8 pasos y 864×480: 14,1 TFLOPS end-to-end (incluyendo codificador de texto y VAE), un 30,6 % del pico de 46,08 TFLOPS. El kernel de atención HIP independiente alcanza 8,76 TFLOPS en gfx1030 (18-19 % del pico).

## Requisitos de hardware

- Sistema operativo: Windows 10/11.
- GPU: AMD con soporte ROCm/HIP; probado en RX 6900 XT (gfx1030, 16 GB de VRAM).
- Memoria del sistema: 64 GB de RAM recomendados (mmap y offload mantienen el RSS en torno a 23-28 GB).
- Disco: aproximadamente 31 GB para los pesos del modelo.
- Presupuesto de VRAM: limitar los pesos a unos 11 GB (`--max-vram ROCm0=11`) para dejar 4-5 GB a las activaciones; en otras tarjetas, la regla aproximada es VRAM total menos 5 GB. Superar los 13 GB provoca una caída de rendimiento severa (400 s medidos).
- Despliegue: stable-diffusion.cpp con backend ROCm/HIP (compilación vía `build_hip.bat` con MSVC y clang del SDK de ROCm) y backend Vulkan como alternativa (con flash attention activado para evitar la ruta lenta de atención).
- Extracción del runtime ROCm sin privilegios de administrador mediante `extract_rocm.ps1` a partir del instalador del HIP SDK de AMD.
- Latencia y throughput: ver tabla de benchmarks; el cuello de botella restante está documentado en `KERNEL-ANALYSIS.md`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de MiniMax-H3 frente a otros modelos de generación de vídeo en la información proporcionada, por lo que la comparativa de rendimiento no está disponible. A continuación se comparan las características del repositorio frente a alternativas de despliegue:

| Aspecto | Este repositorio (MiniMax-H3 en RDNA2) | stable-diffusion.cpp genérico | Frameworks de difusión en CUDA (p. ej. ComfyUI) |
|---|---|---|---|
| Hardware objetivo | AMD RDNA2 (gfx1030) en Windows | Multiplataforma (CPU, CUDA, Vulkan, ROCm) | GPU NVIDIA principalmente |
| Modelo | MiniMax-H3, 33 000 M, vídeo + audio | Variable según modelo cargado | Variable según modelo cargado |
| Optimizaciones específicas | Presupuesto de VRAM WDDM, tiles Q4_K J=128, cuantización del codificador de texto | Genéricas | Kernels CUDA propietarios |
| Licencia del código | MIT | MIT | Variable |
| Licencia de los pesos | MiniMax H3 Community License (territorios excluidos) | Según el modelo | Según el modelo |
| Documentación de perfilado | Extensa (análisis de kernels, pitfalls, cliffs de memoria) | Limitada | Variable |

## Limitaciones y advertencias

- El repositorio no distribuye pesos del modelo; solo scripts y documentación. La licencia MIT no se aplica a MiniMax-H3.
- La MiniMax H3 Community License Agreement excluye Estados Unidos, Unión Europea, Reino Unido y Corea del Sur como territorios que requieren licencia separada; el uso desde esos territorios exige revisión legal previa.
- Las mediciones provienen de una única máquina (RX 6900 XT, 16 GB, Windows 10/11); los resultados pueden no transferirse a otras GPUs RDNA2 o a otras versiones de drivers y del HIP SDK.
- El comportamiento de WDDM puede degradar el rendimiento de forma silenciosa sin mensajes en los logs; es necesario monitorizar el presupuesto de VRAM y no confiar únicamente en la telemetría de ggml.
- Los clips generados son muy cortos (0,9-2,3 s) y de resolución moderada (hasta 864×480); no está documentada la escalabilidad a duraciones o resoluciones mayores.
- No hay datos publicados sobre sesgos, tasas de alucinación visual o fidelidad prompt-vídeo en la información disponible.
- El soporte de idiomas se limita a inglés y chino según los metadatos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validación de la comunidad.
- El proyecto se declara no oficial y no afiliado a MiniMax.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kylinfires/minimax-h3-rdna2-windows
- Mirror en ModelScope: https://modelscope.cn/models/kylinfires/minimax-h3-rdna2-windows
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- Licencia de MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Modelo MiniMax-H3 en Hugging Face: https://huggingface.co/MiniMaxAI/MiniMax-H3
