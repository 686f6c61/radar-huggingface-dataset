# intel-ai/Wan2.2-T2V-A14B-Diffusers-NVFP4-E5M3-AutoRound

## Resumen

Wan2.2-T2V-A14B-Diffusers-NVFP4-E5M3-AutoRound es una versión cuantizada del modelo de generación de vídeo a partir de texto Wan-AI/Wan2.2-T2V-A14B-Diffusers, publicada por el equipo de Intel AI. Se trata de un checkpoint de difusión que mantiene la arquitectura original de dos expertos (uno de alto ruido y otro de bajo ruido) pero con los dos transformers de difusión cuantizados a 4 bits mediante la herramienta AutoRound en el esquema NVFP4_E5M3. El objetivo es reducir el coste de memoria y cómputo de un modelo de vídeo de gran tamano sin reentrenar ni calibrar.

El modelo base Wan2.2-T2V-A14B genera vídeo de hasta 1280 × 720 píxeles a partir de prompts textuales, con soporte de prompts negativos, control de semillas y parámetros de muestreo (guidance scale, flow shift, boundary ratio). Esta variante cuantizada conserva la licencia Apache-2.0 y los idiomas de origen (inglés y chino), y está pensada para despliegues en hardware NVIDIA de última generación mediante el stack vLLM-Omni.

La relevancia de esta ficha radica en que documenta una cuantización de tipo "model-free" (sin dataset de calibración ni iteraciones de ajuste) aplicada a un modelo de difusión de vídeo, con una evaluación acotada sobre un subconjunto de VBench a 720P. Es una referencia útil para quienes necesitan desplegar generación de vídeo en producción con requisitos de memoria ajustados, pero conviene interpretar sus métricas con cautela porque no constituyen una puntuación oficial de VBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión con dos transformers expertos (alto ruido y bajo ruido), pipeline `WanPipeline` |
| Parametros totales | no disponible (modelo base A14B; el checkpoint cuantizado ocupa 29,6 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de difusión, no de lenguaje) |
| Tipos de cuantizacion | NVFP4_E5M3 (pesos y activaciones FP4 E2M1 con escalas de bloque E5M3 sin signo, grupo 16/16); `proj_out` excluido y restaurado en FP32 en disco |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (export AutoRound, identificador serializado `nvfp4_v2`) |

## Arquitectura y entrenamiento

El modelo base es un generador texto-a-vídeo de difusión que emplea dos expertos transformer, uno para la fase de alto ruido y otro para la de bajo ruido, combinados en el pipeline `WanPipeline`. Esta variante cuantizada no reentrena el modelo: aplica una cuantización de tipo round-to-nearest (RTN) sin dataset de calibración, sin pasadas forward de calibración y con cero iteraciones de ajuste. Se cuantizan 400 módulos lineales por transformer (800 en total) en ambos expertos, mientras que la proyección de salida `proj_out` queda excluida y se restaura byte a byte desde el checkpoint original, conservando su almacenamiento FP32 en disco y convirtiéndose a BF16 en tiempo de inferencia.

La innovación técnica principal es el esquema NVFP4_E5M3, que combina una GEMM de pesos FP4 Marlin con una QDQ (quantize-dequantize) de activaciones E5M3, en lugar de una GEMM W4A4 NVFP4 nativa. Esto exige un plugin específico de Intel Neural Compressor (`inc_nvfp4_e5m3`) sobre vLLM-Omni en un commit concreto. El text encoder y el VAE no se cuantizan con esta receta. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de vídeo a partir de texto con resolución validada de 1280 × 720, 81 frames y 16 fps.
- Soporte de prompts negativos para guiar la generación y evitar artefactos indeseados.
- Control fino del muestreo: `num-inference-steps`, `guidance-scale`, `guidance-scale-high`, `boundary-ratio`, `flow-shift` y semilla.
- Generación determinista mediante semilla fija (seed 42 en el ejemplo oficial).
- Capacidades multilingües limitadas a inglés y chino.
- Integración con el stack vLLM-Omni para inferencia offline y despliegue en servidor.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión de entrada, audio ni modo de razonamiento.

## Casos de uso

- Generación de clips publicitarios: el modelo produce vídeo a 720P con control de semilla y prompts negativos, lo que permite iterar creatividades de forma reproducible en campañas de marketing.
- Prototipado de storyboards para cine o animación: con 81 frames a 16 fps se obtienen secuencias cortas que sirven para validar encuadres y ritmo antes de producir en alta calidad.
- Creación de contenido para redes sociales: la resolución 1280 × 720 y la duración corta encajan con formatos de vídeo breve, y la cuantización reduce el coste por generación frente al modelo BF16.
- Investigación en difusión de vídeo: el checkpoint permite comparar el efecto de la cuantización NVFP4_E5M3 frente a BF16 y MXFP8 sobre las mismas prompts, usando los parámetros del ejemplo oficial.
- Despliegue en infraestructura con memoria limitada: al reducir el peso del checkpoint a 29,6 GB, es viable servirlo en GPUs de datacenter de última generación con vLLM-Omni, donde la versión BF16 exigiría más recursos.
- Evaluación de pipelines de cuantización: sirve como referencia para validar el plugin `inc_nvfp4_e5m3` y el flujo AutoRound en modelos de difusión de vídeo antes de adoptarlos en producción.
- Generación de material de previsualización en herramientas de edición: clips cortos generados por prompt que el usuario puede insertar como referencia temporal en un editor.

## Benchmarks y rendimiento

Evaluación sobre un subconjunto fijo de 165 prompts a 720P de VBench, comparado con BF16 (diferencias absolutas en puntos porcentuales):

| Dimension | Diferencia vs BF16 |
|---|---|
| Imaging quality | -0,6133 pp |
| Aesthetic quality | -0,8903 pp |
| Motion smoothness | ligero aumento |
| Overall consistency | menos de 0,3 pp de caída |
| Subject consistency | menos de 0,3 pp de caída |

Estas cifras son puntuaciones por dimensión, no una puntuación total oficial de VBench. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, dado que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 29,6 GB, por lo que se requiere una GPU con al menos esa capacidad más el overhead de activaciones y del VAE.
- GPU validada: NVIDIA B200, con resolución 1280 × 720.
- No se documenta compatibilidad con GPUs de consumo (RTX 4090 u otras); el esquema NVFP4_E5M3 depende de FP4 Marlin y del plugin de Intel, lo que en la práctica limita el despliegue a hardware Blackwell o superior.
- Opciones de despliegue: vLLM-Omni en el commit `7465c0f52` con el plugin `inc_nvfp4_e5m3` instalado desde el commit `8221432d` del repositorio de Intel Neural Compressor.
- Backend de atención: `TRTLLM_ATTN` según el ejemplo oficial.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-T2V-A14B-Diffusers-NVFP4-E5M3-AutoRound (este) | A14B (base) | no aplica | NVFP4_E5M3 | Apache-2.0 | Hugging Face, 58 descargas |
| Wan2.2-T2V-A14B-Diffusers (BF16) | A14B | no aplica | BF16 | Apache-2.0 | Hugging Face |
| Wan2.2-T2V-A14B-Diffusers-NVFP4-AutoRound | A14B (base) | no aplica | NVFP4 estándar | Apache-2.0 | Hugging Face |
| Wan2.2-T2V-A14B-Diffusers-MXFP8 (referenciado en la model card) | A14B (base) | no aplica | MXFP8 | Apache-2.0 | Hugging Face |

La comparación se limita a variantes del mismo modelo base, ya que la información proporcionada no incluye otros generadores texto-a-vídeo de referencia con los que contrastar parámetros y rendimiento.

## Limitaciones y advertencias

- La evaluación se limita a un subconjunto de 165 prompts a 720P; los resultados no son extrapolables a otras resoluciones ni configuraciones de generación.
- Las cifras de VBench son puntuaciones por dimensión y no una puntuación total oficial; no deben compararse directamente con rankings de VBench.
- La cuantización introduce una caída medible en calidad de imagen y estética (0,61 y 0,89 pp respectivamente) que puede ser perceptible en producciones de alta exigencia.
- El esquema NVFP4_E5M3 requiere un plugin y un commit concretos de vLLM-Omni; no funciona con un despliegue estándar de vLLM ni con llama.cpp u Ollama.
- El hardware validado es NVIDIA B200; no se documenta funcionamiento en GPUs de consumo ni en otras arquitecturas.
- Riesgo de alucinación visual y artefactos propios de los modelos de difusión, especialmente en escenas complejas o con múltiples sujetos.
- Idiomas limitados a inglés y chino; los prompts en castellano no están soportados de forma oficial.
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene verificar las condiciones del modelo base y de las dependencias (vLLM-Omni, Intel Neural Compressor) antes de desplegar en producción.
- El text encoder y el VAE no están cuantizados, por lo que el ahorro de memoria se concentra en los transformers de difusión.

## Enlaces

- Hugging Face: https://huggingface.co/intel-ai/Wan2.2-T2V-A14B-Diffusers-NVFP4-E5M3-AutoRound
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B-Diffusers
- Variante NVFP4 estándar: https://huggingface.co/intel-ai/Wan2.2-T2V-A14B-Diffusers-NVFP4-AutoRound
- vLLM-Omni (commit validado): https://github.com/vllm-project/vllm-omni/tree/7465c0f52bcb46a55f62c1b8613846cda30d0083
- Plugin Intel Neural Compressor (commit validado): https://github.com/intel/neural-compressor/tree/8221432d6c328fdb39264bf059a02700bb753059/benchmark/vllm-qdq-plugin
