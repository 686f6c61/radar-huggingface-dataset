# manateelazycat/LiquidAI-d1-2B-Runtime

## Resumen

Repositorio de archivos de *runtime* (entorno de ejecución) precompilados para desplegar los modelos Liquid AI **d1-2B** y **d1-Omni-2B** en el dispositivo LazyCat AI Pod, basado en placas NVIDIA Jetson. Lo mantiene el usuario `manateelazycat` y no contiene pesos del modelo: distribuye binarios de inferencia CUDA (`pico-d1`) construidos `FROM scratch` junto con paquetes de aplicación verificados. El instalador del AI Pod descarga los pesos oficiales directamente desde `LiquidAI/d1-2B` y `LiquidAI/d1-Omni-2B` con verificación SHA256.

Los modelos subyacentes son multimodales de nueva generación de Liquid AI: **d1-2B** (1.92B parámetros, text/image/video) y **d1-Omni-2B** (2.17B parámetros, text/image/video/audio), ambos ejecutables en precisión BF16 sin pérdida nativa. La relevancia de este repositorio es operativa: ofrece archivos binarios específicos para Jetson AGX Thor (L4T 39.2, CUDA 13.2, `sm_110a`), Jetson AGX Orin JetPack 7 (L4T 39.2.1, CUDA 13.2, `sm_87`) y Jetson AGX Orin JetPack 6 (L4T 36.4.3, CUDA 12.6, `sm_87`), eliminando la compilación en el borde.

El repositorio ocupa 1.4 GB y su pipeline declarado es `image-text-to-text`. La licencia aplicada es `lfm1.0` (Liquid Foundation Models License v1.0). Es un paquete de distribución orientado a despliegue en hardware, no un modelo entrenado o una versión ajustada (fine-tune).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion del repositorio (los modelos d1 subyacentes son multimodales de Liquid AI; arquitectura interna no especificada) |
| Parametros totales | 1.92B (d1-2B) / 2.17B (d1-Omni-2B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 nativo sin pérdida (runtime en BF16); cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (Liquid Foundation Models License v1.0) |
| Formato de pesos | No disponible en este repositorio (pesos oficiales descargados por el instalador desde los repos de LiquidAI) |
| Repositorio | manateelazycat/LiquidAI-d1-2B-Runtime (1.4 GB) |
| Pipeline | image-text-to-text |
| Plataformas de runtime | Jetson AGX Thor (sm_110a, CUDA 13.2, L4T 39.2); Jetson AGX Orin JetPack 7 (sm_87, CUDA 13.2, L4T 39.2.1); Jetson AGX Orin JetPack 6 (sm_87, CUDA 12.6, L4T 36.4.3) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna de los modelos Liquid AI d1-2B ni d1-Omni-2B; solo declara las variantes que soporta y sus modalidades (texto, imagen, vídeo y, en el caso Omni, audio). El componente propietario del repositorio es el runtime **pico-d1**, un entorno de inferencia CUDA precompilado en formato `FROM scratch`, pensado para ejecutarse en Jetson y con soporte específico por familia de GPU (Thor y Orin, con distinto `sm_*` y versión de JetPack/L4T).

No se proporcionan datos sobre el número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF/DPO) ni innovaciones de atención o decodificación. El repositorio declara ejecución en BF16 nativo, sin pérdida, para ambas variantes (d1-2B y d1-Omni-2B), y comparte el mismo archivo de runtime entre ambas.

## Capacidades

- Entrada multimodal de texto e imagen (pipeline `image-text-to-text`).
- Soporte de vídeo en ambas variantes (d1-2B y d1-Omni-2B).
- Soporte de audio únicamente en la variante d1-Omni-2B.
- Ejecución en precisión BF16 nativa en Jetson AGX Thor y Jetson AGX Orin.
- Despliegue empaquetado en el dispositivo LazyCat AI Pod mediante archivos de runtime y aplicación.
- Verificación de pesos oficiales por SHA256 en el proceso de instalación.
- Tool calling, agentes, razonamiento multi-paso o modo *thinking*: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- **Asistente visual en el borde (edge)**: desplegar d1-2B o d1-Omni-2B en un Jetson AGX Orin o Thor para responder preguntas sobre imágenes o vídeos capturados localmente, sin enviar datos a la nube; el repositorio ofrece el runtime CUDA ya compilado para cada plataforma.
- **Procesamiento de vídeo en dispositivo**: usar d1-2B (1.92B parámetros, soporte de vídeo) para resumir o etiquetar secuencias grabadas por cámaras en un equipo portátil equipado con Jetson.
- **Asistentes con audio local**: emplear d1-Omni-2B (2.17B, texto/imagen/vídeo/audio) en escenarios de interacción por voz en el borde, aprovechando la modalidad de audio y la ejecución BF16 sin pérdida.
- **Instalación reproducible en hardware Jetson**: partir de los archivos `runtime-liquid-d1-2b-thor-0.1.0.tar.gz`, `runtime-liquid-d1-2b-orin-jp7-0.1.0.tar.gz` o `runtime-liquid-d1-2b-orin-jp6-0.1.0.tar.gz` como base para despliegues repetibles en parques de dispositivos LazyCat AI Pod.
- **Prototipado multimodal sin compilación**: los que no quieran cruzar la cadena de compilación CUDA en Jetson pueden usar los binarios `FROM scratch` ya generados para la versión exacta de JetPack/L4T.
- **Evaluación comparativa d1-2B frente a d1-Omni-2B**: dado que ambas variantes comparten runtime, se pueden intercambiar pesos oficiales verificados por SHA256 para medir el sobrecoste de la modalidad de audio (1.92B frente a 2.17B).
- **Integración en flujos de captura y consulta**: combinar la captura de imagen o vídeo con la variante d1 a través de la pipeline `image-text-to-text` para generar descripciones, responder preguntas o generar texto asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **GPU objetivo**: Jetson AGX Thor (L4T 39.2, CUDA 13.2, `sm_110a`), Jetson AGX Orin JetPack 7 (L4T 39.2.1, CUDA 13.2, `sm_87`) y Jetson AGX Orin JetPack 6 (L4T 36.4.3, CUDA 12.6, `sm_87`).
- **VRAM estimada**: no disponible de forma explícita en el repositorio; con 1.92B–2.17B parámetros en BF16 (~2 bytes/parámetro), los pesos rondan los 3,8–4,4 GB, a lo que hay que sumar la caché KV y activaciones de las modalidades de imagen, vídeo y audio (cálculo orientativo, no confirmado por el autor).
- **GPU de consumo**: no disponible; el repositorio está orientado específicamente a Jetson AGX Thor y Jetson AGX Orin, no a GPUs consumer de escritorio.
- **Opciones de despliegue**: archivos de runtime específicos para cada plataforma, integrados en el instalador de LazyCat AI Pod; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponible.
- **Precisión de ejecución**: BF16 nativo sin pérdida en ambas variantes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma prevista | Notas |
|---|---|---|---|---|---|
| Liquid AI d1-2B (via este runtime) | 1.92B | No disponible | lfm1.0 | Jetson AGX Thor / Orin | Texto, imagen, vídeo |
| Liquid AI d1-Omni-2B (via este runtime) | 2.17B | No disponible | lfm1.0 | Jetson AGX Thor / Orin | Texto, imagen, vídeo, audio |
| Repositorio LiquidAI/d1-2B | No disponible | No disponible | lfm1.0 | GPU genérica | Pesos oficiales; el runtime de este repositorio los descarga con verificación SHA256 |

No se dispone de datos de benchmarks comparativos publicados en la información proporcionada.

## Limitaciones y advertencias

- El repositorio **no contiene los pesos**; el instalador descarga los modelos oficiales desde `LiquidAI/d1-Omni-2B` y `LiquidAI/d1-2B` con verificación SHA256. Sin acceso a esos repositorios, los archivos de runtime no son suficientes.
- Licencia `lfm1.0` (Liquid Foundation Models License v1.0): hay que revisar el `LICENSE` antes de cualquier uso comercial o redistribución; las condiciones pueden no permitir uso comercial pleno.
- Compatibilidad muy acotada: los binarios están compilados para versiones exactas de L4T/JetPack y arquitectura `sm_*`; usarlos fuera de esas plataformas probablemente no funcione.
- No se declaran idiomas soportados, longitud de contexto ni cuantizaciones alternativas, lo que dificulta evaluar su idoneidad en producción.
- No hay benchmarks ni métricas de calidad publicadas en este repositorio.
- Repositorio con 0 descargas y 0 *likes* en el momento de redactar la ficha: conviene tratarlo como material reciente y poco validado por la comunidad.
- Riesgo de alucinación, sesgos y comportamiento multimodal: no documentados en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/manateelazycat/LiquidAI-d1-2B-Runtime
- Modelo d1-Omni-2B (pesos oficiales, referenciado en la model card): https://huggingface.co/LiquidAI/d1-Omni-2B
- Modelo d1-2B (pesos oficiales, referenciado en la model card): https://huggingface.co/LiquidAI/d1-2B
- Licencia: archivo `LICENSE` del repositorio
