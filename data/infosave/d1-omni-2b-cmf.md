# infosave/d1-Omni-2B-cmf

## Resumen

`d1-Omni-2B-cmf` es una versión cuantizada en formato CMF del modelo omni-modal `LiquidAI/d1-Omni-2B`, publicado por el usuario `infosave`. Se trata de un modelo de decisión de 2,2 mil millones de parámetros construido sobre la arquitectura LFM3-Omni-2B de Liquid AI, diseñado para responder preguntas tipadas sobre un estado dado (texto, JSON, imágenes o audio) mediante un único forward pass, sin generar tokens.

La propuesta diferencial es la inferencia "System One": en lugar de producir texto libre, el modelo devuelve respuestas estructuradas (sí/no, elección múltiple, puntuaciones ordinales, valores numéricos, fechas o texto) acompañadas de probabilidades calibradas. Esto lo hace relevante para pipelines de clasificación, extracción de campos y enrutamiento de decisiones donde la latencia y la determinismo importan más que la generación creativa.

El paquete CMF permite ejecutar el modelo con `cortiq`, un motor de inferencia escrito en Rust sin dependencias de Python ni frameworks de ML, con soporte para GPU NVIDIA (CUDA y Vulkan), AMD e Intel (Vulkan/DX12), Apple Silicon (Metal) y CPU. El repositorio ocupa 4,4 GB e incluye dos variantes de pesos: `q8_2f` (8 bits, 2,63 GB, recomendada por defecto) y `q4tp` (4 bits, 1,80 GB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LFM3-Omni-2B (modelo base de Liquid AI); modelo de decisión omni-modal con encoders de visión y audio |
| Parámetros totales | 2,2 B (según la model card: "omni-modal 2.2B decision model") |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits (`q8_2f`, pesos 8-bit y encoders 16-bit) y 4 bits (`q4tp`, pesos 4-bit y encoders 16-bit) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | CMF (archivos únicos `.cmf` para el motor `cortiq`) |
| Librería | cortiq |
| Pipeline | any-to-any |
| Tamaño del repositorio | 4,4 GB |
| Modelo base | LiquidAI/d1-Omni-2B |
| Relación con el modelo base | quantized |

## Arquitectura y entrenamiento

La model card indica que el modelo se construye sobre LFM3-Omni-2B de Liquid AI y se presenta como un "decision model (System One)": en lugar de generar secuencias de tokens, responde preguntas declarativas sobre un estado multimodal en un único forward pass. Las preguntas se formulan como JSON con tipos (`noul`, `choice`, `score`, `text`, `number`, `date`) y el modelo devuelve valores tipados junto con probabilidades calibradas. La model card menciona que el archivo incluye un `calibration.json` que se aplica a cada respuesta.

El modelo integra encoders de visión y audio: según la documentación, el encoder de visión se ejecuta en GPU y el de audio en CPU en float32. No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. Tampoco se detalla la arquitectura interna más allá de la referencia a LFM3-Omni-2B.

La cuantización CMF es específica del motor `cortiq`. La model card reporta que `q8_2f` reproduce 22 de 22 respuestas del checkpoint bf16 original (con una diferencia máxima de probabilidad de 0,005) y `q4tp` reproduce 21 de 22 (con una diferencia máxima de 0,13; la única discrepancia es un empate cercano en el original: 0,52 frente a 0,46).

## Capacidades

- Decisión y clasificación tipada sobre estados multimodales: preguntas sí/no (`noul`), elección única o múltiple (`choice`), puntuaciones ordinales de 2 a 10 niveles (`score`), y extracción de valores (`text`, `number`, `date`).
- Respuestas con probabilidades calibradas, no texto generado.
- Procesamiento de texto y JSON como estado de entrada.
- Procesamiento de imágenes (preguntas de tipo `choice` y `box`, con conteos y cajas delimitadoras).
- Procesamiento de audio (clips WAV u otros formatos vía `ffmpeg`, con rutas, data URLs o URLs HTTP(S)).
- Soporte multilingüe en 16 idiomas, incluido español.
- Capacidad "omni" (any-to-any) según el pipeline declarado.
- Ejecución mediante un único forward pass, sin decodificación autoregresiva de tokens.
- No se menciona soporte de tool calling, agentes o razonamiento multi-paso en la información disponible.

## Casos de uso

- **Enrutamiento de solicitudes de atención al cliente**: el modelo puede clasificar un ticket o una llamada de audio en categorías predefinidas (`choice`) y extraer campos concretos (`number`, `date`, `text`) en una sola pasada, con probabilidades que permiten derivar a revisión humana los casos de baja confianza.
- **Extracción de campos de facturas y documentos**: usando el tipo `text`, `number` y `date` con preguntas declarativas sobre el estado, se pueden obtener importes, fechas y referencias de forma estructurada sin generar texto libre.
- **Análisis de imágenes con conteo y localización**: las preguntas de tipo `box` y `choice` permiten contar objetos y localizar regiones en una imagen de 640×360 o 640×480, útil en inspección visual o moderación de contenido.
- **Procesamiento de llamadas y audio corto**: la model card muestra el ejemplo de una grabación de 3 segundos ("Please book a table for four people at 7.30 tonight") de la que se extraen intención, número de personas y tipo de petición en 0,30 s en un MacBook Air M4 y 0,47 s en una A40.
- **Validación de registros JSON**: el modelo acepta un estado JSON y responde preguntas sobre él, lo que permite construir validadores semánticos o comprobaciones de coherencia en pipelines de datos.
- **Moderación y scoring ordinal**: con preguntas de tipo `score` (2 a 10 niveles) se pueden asignar niveles de riesgo, calidad o prioridad con una distribución de probabilidad asociada.
- **Inferencia en el borde sin Python**: al ejecutarse con `cortiq` (Rust) sobre Metal, Vulkan, DX12, CUDA o CPU, es adecuado para despliegues en portátiles Apple Silicon o equipos sin stack de ML.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.). Sí publica mediciones de latencia por petición con `cortiq serve`, una petición a la vez, tras calentamiento.

**NVIDIA A100 40 GB, CUDA (cortiq 0.9.41, medianas de 30 ejecuciones):**

| Archivo | 1 pregunta (43 tokens) | 3 preguntas (123 tokens) | 5 preguntas (228 tokens) | Imagen + 4 preguntas (580 tokens) |
|---|---:|---:|---:|---:|
| `q8_2f` | 19 ms | 32 ms | 63 ms | 93 ms |
| `q4tp` | 19 ms | 32 ms | 65 ms | 90 ms |

**NVIDIA A40 48 GB, Vulkan (cortiq 0.8.50):**

| Archivo | 1 pregunta (43 tokens) | 3 preguntas (123 tokens) | 3 preguntas sobre clip de 3,3 s |
|---|---:|---:|---:|
| `q4tp` | 40–50 ms | 64 ms | 0,47 s |
| `q8_2f` | 55–66 ms | 75 ms | 0,67 s |

**Apple Silicon, MacBook Air M4 (GPU de 10 núcleos, sin ventilador), Metal, `q4tp`, cortiq 0.9.41 (medianas de 30):**

| 1 pregunta (43 tokens) | 3 preguntas (123 tokens) | 5 preguntas (228 tokens) | Imagen + 4 preguntas (580 tokens) | 3 preguntas sobre clip de 3,3 s |
|---:|---:|---:|---:|---:|
| 80 ms | 150 ms | 293 ms | 0,87 s | 0,30 s (cortiq 0.8.50) |

**Encoder de visión (parte de una petición con imagen, cortiq 0.9.41):**

| Imagen | A100, CUDA | A100, Vulkan | MacBook Air M4, Metal |
|---|---:|---:|---:|
| 640×360 | 33 ms | 57 ms | 0,15 s |
| 640×480 | 45 ms | 66 ms | 0,21 s |

En A100 con Vulkan, la petición con imagen tarda 148 ms (`q8_2f`) y 151 ms (`q4tp`).

## Requisitos de hardware

- **VRAM estimada**: el archivo `q8_2f` ocupa 2,63 GB y `q4tp` 1,80 GB; el encoder de audio se ejecuta en CPU en float32, por lo que el pico de memoria en GPU es aproximadamente el tamaño de los pesos más el encoder de visión.
- **GPU recomendadas**: NVIDIA A100 40 GB (CUDA y Vulkan), NVIDIA A40 48 GB (Vulkan). La model card cita soporte para GPU NVIDIA (CUDA 12.x y Vulkan/DX12), AMD e Intel (Vulkan/DX12) y Apple Silicon (Metal).
- **GPU de consumo**: cabe en Apple Silicon (MacBook Air M4, 10 núcleos de GPU, sin ventilador, con `q4tp`). No se aportan datos de VRAM ni de rendimiento para GPU de consumo NVIDIA/AMD, por lo que no se puede confirmar.
- **Opciones de despliegue**: `cortiq` (motor Rust), con `cortiq serve` para servidor y `cortiq system-one` para CLI. Instalación vía `cargo install cortiq-cli` (con `--features cuda` para CUDA) o binarios precompilados para Linux, macOS y Windows en la página de releases. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 19 ms por pregunta en A100 con CUDA; 80 ms en MacBook Air M4; 0,87 s para una petición con imagen de 640×360 y cuatro preguntas en M4. No se publican cifras de throughput agregado.

## Comparativa con modelos similares

La información disponible no incluye comparativas con otros modelos de decisión o clasificación multimodales. Los únicos modelos mencionados son el propio modelo base (`LiquidAI/d1-Omni-2B`) y la familia LFM3-Omni-2B de Liquid AI, sin datos comparativos de rendimiento.

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `infosave/d1-Omni-2B-cmf` | 2,2 B | No disponible | lfm1.0 | CMF | Hugging Face (378 descargas) |
| `LiquidAI/d1-Omni-2B` | 2,2 B (base) | No disponible | No disponible | No disponible | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Modelo de decisión, no generativo**: no produce texto libre; solo responde preguntas tipadas con valores y probabilidades. No es apto para tareas de generación abierta.
- **Calibración**: las probabilidades dependen de `calibration.json` incluido en el archivo CMF; no se documenta su metodología ni su generalización fuera de los dominios de prueba.
- **Precisión de la cuantización**: `q4tp` difiere del original en 1 de 22 respuestas de prueba (empate cercano), por lo que en casos límite puede cambiar la decisión.
- **Idiomas**: se declaran 16 idiomas, pero no se publican evaluaciones por idioma ni de cobertura real.
- **Sesgos y alucinación**: no se documentan sesgos conocidos ni tasas de error; al ser un clasificador, el riesgo se traduce en clasificaciones erróneas con confianza alta más que en alucinación textual.
- **Licencia**: `lfm1.0` (etiquetada como `other`), con archivo `LICENSE` en el repositorio; deben revisarse las restricciones de uso comercial antes de producción.
- **Dependencia de `cortiq`**: el formato CMF solo es ejecutable con el motor `cortiq` (versión 0.9.41 o posterior); no hay pesos en safetensors ni GGUF en este repositorio.
- **Audio en CPU**: el encoder de audio se ejecuta en CPU en float32, lo que puede convertirse en cuello de botella en despliegues con audio intensivo.
- **Cobertura de pruebas**: la validación de fidelidad se basa en cinco peticiones de prueba (ticket, factura, registro JSON, imagen con conteos y cajas, y petición hablada), no en un conjunto amplio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/d1-Omni-2B-cmf
- Modelo base: https://huggingface.co/LiquidAI/d1-Omni-2B
- Repositorio CMF en GitHub: https://github.com/infosave2007/cmf
- Página de releases de `cortiq`: https://github.com/infosave2007/cmf/releases
- Crate `cortiq-core` en crates.io: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
