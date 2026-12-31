# gizai/Qwen3-VL-4B-L35-Gizlang-Q8

## Resumen

Qwen3-VL-4B-L35-Gizlang-Q8 es una cuantización en 8 bits (esquema de codebook `cb8`) derivada de los 35 primeros capas de Qwen/Qwen3-VL-4B-Instruct, publicada por el usuario gizai bajo una variante del layout de pesos Vok. No es un modelo conversacional: se distribuye como codificador de condicionamiento para pipelines de generación y edición de imágenes (FLUX.3 [klein] y Krea 2 Turbo) a través del motor local Vok.

El modelo conserva el torre de visión nativo y el tokenizador original de Qwen3-VL-4B-Instruct, con 3.949.167.360 parámetros en los pesos completos y un repositorio de 5,2 GB. Su relevancia práctica radica en que permite ejecutar la codificación multimodal de prompts y referencias visuales en GPUs de 8 GB de VRAM, en lugar de requerir el modelo original sin cuantizar.

La ficha describe una cuantización de terceros: el formato de pesos es incompatible con `transformers`, `vLLM`, `llama.cpp`, `diffusers` y `ComfyUI`, y solo es cargable mediante el runtime Vok (versión mínima 0.4.6).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3-VL), recorte de las capas 0-34 del modelo base más torre de visión y tokenizador |
| Parametros totales | 3.949.167.360 |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits con codebook (`cb8`) y transformada Hadamard; torre de visión en precisión nativa |
| Idiomas soportados | Inglés (en), chino (zh), coreano (ko), japonés (ja), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors con layout de pesos Vok; rama `cb8` (idéntica a `main`) |
| Pipeline declarado | feature-extraction |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct |
| Tamano del repositorio | 5,2 GB (4,37 GB capas 0-34 + 830,7 MB codificador de visión + 4,77 MB tokenizador y configuración) |
| Runtime mínimo | Vok >= 0.4.6 (`@vok/llm` + `@vok/ai-media`) |
| Fecha de creación | 2026-12-07 |
| Ultima actualizacion | 2026-12-31 |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente el codificador de condicionamiento de Qwen3-VL-4B-Instruct truncado a 35 capas, cuantizado en 8 bits mediante codebook (`cb8`) y transformada Hadamard. Se mantienen la torre de visión nativa y el tokenizador original. El paquete incluye 4,37 GB correspondientes a las capas 0-34, 830,7 MB del codificador de visión y 4,77 MB de tokenizador y configuraciones.

No se ha realizado entrenamiento adicional: se trata de una conversión y cuantización del modelo base. La model card no proporciona datos sobre el procedimiento de cuantización más allá de la mención al esquema codebook y Hadamard, ni información sobre calibración, composición del dataset o técnicas de alineación del modelo original (RLHF/DPO). El modelo actúa como el componente que interpreta el prompt textual y las imágenes de referencia dentro de los pipelines de difusión FLUX.3 [klein] y Krea 2 Turbo.

## Capacidades

- Extracción de características multimodales (texto e imagen) para condicionamiento de modelos de difusión.
- Codificación de prompts textuales en inglés, chino, coreano, japonés y contextos multilingües.
- Procesamiento de imágenes de referencia para edición multi-referencia en FLUX.3 [klein].
- Condicionamiento compartido: una única instancia servida con `vok serve --text` puede alimentar simultáneamente los pipelines `flux3-klein` y `krea2-turbo`.
- Servicio local mediante API HTTP en un puerto configurable (por defecto 8091 en los ejemplos).
- Explicitamente no es un modelo de chat: no genera texto conversacional ni ejecuta razonamiento de múltiples pasos.

## Casos de uso

- Edición de imágenes con referencia visual: en FLUX.3 [klein], el modelo codifica el prompt y una o varias imágenes de referencia para tareas como cambiar el fondo de un retrato a una calle de Tokio nevada, manteniendo la consistencia del sujeto.
- Generación texto-imagen en Krea 2 Turbo: el codificador procesa prompts descriptivos (por ejemplo, retratos de estudio) y suministra las representaciones necesarias al pipeline de difusión.
- Inpainting y outpaint: Krea 2 Turbo consume las características generadas por este codificador para rellenar o extender regiones de una imagen.
- Generación en equipos con 8 GB de VRAM: al ocupar 5,20 GB y transmitir automáticamente los pesos en GPUs de 8 GB, permite ejecutar pipelines de difusión con condicionamiento Qwen3-VL en portátiles y tarjetas de gama media (RTX 4060, RTX 3060, RTX 5060 Ti).
- Despliegue de un servidor de condicionamiento compartido: una sola instancia de Vok atiende tanto FLUX.3 [klein] como Krea 2 Turbo, reduciendo el uso de memoria frente a cargar dos codificadores independientes.
- Flujos de trabajo sin Python en inferencia: el autor reporta una codificación de prompt de 0,04 s frente a los 0,19 s de ComfyUI en una RTX 4080 SUPER, lo que resulta adecuado para aplicaciones interactivas donde la latencia de codificación de prompt es crítica.
- Entornos offline o con requisitos de verificación: las distribuciones de Vok publican archivos SHA-256, permitiendo instalaciones aisladas en infraestructuras con control de integridad.

## Benchmarks y rendimiento

| Pipeline / etapa | Carga | Hardware | Vok (`@vok/ai-media`) | Línea base (misma GPU) | Notas |
|---|---|---|---|---|---|
| FLUX.3 [klein] — codificación de texto | Qwen3-VL-4B `cb8` (este codificador) | RTX 4080 SUPER (16 GB) | 0,04 s | ComfyUI: 0,19 s | 4,75x más rápido en codificación de prompt |
| FLUX.3 [klein] — generación de imagen | 1024x1024, 16 pasos (cache de paso 0.3 / INT4 / full) | RTX 4080 SUPER (16 GB) | 1,95 s / 2,33 s / 3,29 s | ComfyUI: 3,31 s (16 pasos) | 1,70x más rápido con los ajustes indicados |

Nota: VokBench mide modelos de lenguaje y no dispone de página para este codificador. La model card está truncada en la última fila de la tabla de benchmarks; no se dispone de más mediciones.

## Requisitos de hardware

- VRAM mínima: 8 GB. Los pesos (5,20 GB) se transmiten automáticamente junto a los pesos de difusión en GPUs de 8 GB y permanecen residentes en GPUs de 16 GB o superiores.
- GPUs medidas por el autor: RTX 5090, RTX 4090, RTX PRO 6000, H100 y Strix Halo. RTX 4080 SUPER en el benchmark de pipeline.
- Uso diario sin ejecución pública: RTX 3090, RTX 4070 Ti SUPER, RTX 4080.
- Reportadas por usuarios: RTX 5080, GTX 1080 Ti, RX 9070 XT, RX 6800, RTX 5060 Ti, RTX 3080 Ti, RTX 3060, A10, DGX Spark, M4 Pro.
- Sin probar: RTX 5070 y 5070 Ti, RTX 4060 y 4070, RTX 3070 y 3080, serie RTX 20, GTX 16, otras GTX 10, A100, H200, B200, RX 9070, RX 7000 (RX 7900 XTX), otras RX 6000, Instinct MI300X y la mayoría de chips Apple M1 a M5.
- No soportado aún: Intel Arc y Windows on ARM. Alpine Linux y Mac Intel usan solo CPU.
- Sistemas operativos: Linux (x86-64 y ARM64), Windows x64 y macOS (Apple Silicon e Intel). En AMD requiere ROCm en Linux y el HIP SDK en Windows.
- Opciones de despliegue: exclusivamente el runtime Vok (`vok serve --text`), con el plugin `@vok/ai-media`. No es cargable directamente en vLLM, llama.cpp, TGI, transformers, diffusers ni ComfyUI.
- Ajuste de memoria: si hay falta de memoria, reducir `--slots`, `--context` o `--kv`, o añadir `--drafts 0 --no-vision`.
- Latencia conocida: codificación de prompt en 0,04 s sobre RTX 4080 SUPER con Vok. No se dispone de datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el pipeline | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-L35-Gizlang-Q8 (este) | 3.949.167.360 (recorte 35 capas, 8 bits) | No disponible | Codificación 0,04 s; generación 1,95 s (RTX 4080 SUPER) | Apache-2.0 | Hugging Face, solo runtime Vok |
| Qwen/Qwen3-VL-4B-Instruct (base) | ~4B sin cuantizar según ID del modelo | No disponible | No disponible para este pipeline | Apache-2.0 | Hugging Face, múltiples runtimes |
| vok-sh/Qwen3-VL-4B-L35-Vok-Q8 | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face, solo runtime Vok |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat ni de generación de texto: no debe usarse para tareas de razonamiento, código, matemáticas o conversación.
- Formato incompatible: no puede cargarse en `transformers`, `vLLM`, `llama.cpp`, `diffusers` ni `ComfyUI`; depende del runtime Vok >= 0.4.6.
- No incluye pesos de difusión: los pipelines FLUX.3 [klein] y Krea 2 Turbo deben obtenerse por separado bajo sus propias licencias, que pueden incluir modelos con acceso restringido y requisitos de token.
- Ventana de contexto no documentada; no se puede verificar la longitud máxima de prompt soportada.
- Recorte de capas: el modelo usa solo las capas 0-34 del modelo base, por lo que capacidades de razonamiento y generación del original no están disponibles.
- Riesgo de alucinación: no aplica en su rol actual de codificador, pero no se documenta el impacto de la cuantización `cb8` en la calidad de la condicionamiento ni si existe degradación perceptible frente al modelo base sin cuantizar.
- Idiomas: la model card declara en, zh, ko, ja y multilingüe, pero no detalla la cobertura real ni el calidad de la codificación multilingüe en tareas de imagen.
- Sesgos: no se proporciona información sobre sesgos del modelo base ni sobre el efecto de la cuantización en ellos.
- Rendimiento en GPUs antiguas (RTX 20, GTX, RX 6000) se indica como más lento sin cifras concretas.
- Uso comercial: los pesos y las herramientas de Vok se publican bajo Apache-2.0, pero la model card avisa de que los modelos de difusión descendentes tienen sus propias licencias; es necesario revisar los términos de FLUX.3 y Krea 2 Turbo antes de un despliegue comercial.
- La model card está truncada en la sección de benchmarks; faltan mediciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Qwen3-VL-4B-L35-Gizlang-Q8
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio de referencia (Vok): https://github.com/vok-sh/vok
- Documentación del formato de pesos Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Instalación de Vok: https://vok.sh/install
- Paquetes oficiales con SHA-256: https://vok.sh/packages
- VokBench: https://bench.vok.sh/llm
- Releases de Vok: https://github.com/vok-sh/vok/releases/latest
- Issue de Intel Arc: https://github.com/vok-sh/vok/issues/14
- Plantilla de reporte de errores: https://github.com/vok-sh/vok/issues/new?template=bug.yml
