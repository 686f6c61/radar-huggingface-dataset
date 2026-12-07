# alpha-studio/alphacinema-models

## Resumen

Alpha Motion model pack (publicado hasta el 2026-12-04 bajo el nombre Alpha Cinema) es un paquete de pesos distribuido por alpha-studio para su complemento de Blender homónimo, que genera movimiento corporal a partir de texto y restricciones. No es un modelo único ni un modelo propio: el repositorio empaqueta, en un solo artefacto de 12,7 GB, componentes de terceros bajo licencias distintas (NVIDIA, Meta, Resemble AI, Google) más algunas conversiones de formato realizadas por alpha-studio.

El núcleo generativo es Kimodo-SOMA-RP-v1.1, un modelo de difusión de movimiento de NVIDIA sobre el esqueleto SOMA, que se acompaña de un codificador de texto derivado de Llama 3 8B Instruct mediante adaptadores LLM2Vec. El pack incluye además un módulo de voz (Chatterbox de Resemble AI con su marcador de agua PerTh), Audio2Face-3D v2.3.1 "Claire" de NVIDIA para animación facial desde audio, y los landmarkers de MediaPipe para cara y manos, orientados a captura por webcam.

El dato de 7.546.867.712 parámetros en safetensors corresponde a los pesos del codificador de texto Llama 3 8B en Q8_0, no al conjunto del pack. Es relevante ahora porque ejemplifica un patrón creciente de distribución "todo en uno" para pipelines multimodales de animación, con la particularidad de que la licencia agregada (alphacinema-model-pack) no sustituye a las licencias individuales de cada componente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pack multimodal: difusión de movimiento (Kimodo, esqueleto SOMA) + transformer LLM (Llama 3 8B con adaptadores LLM2Vec) + TTS (Chatterbox) + red Audio2Face-3D + landmarkers MediaPipe |
| Parametros totales | 7.546.867.712 (safetensors del codificador de texto; el pack completo no declara total agregado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (codificador de texto GGUF); BF16 original convertido; float16 a float32 en landmarkers MediaPipe |
| Idiomas soportados | no disponible (el pack incluye Chatterbox multilingual para voz, pero no se declara lista de idiomas) |
| Licencia | alphacinema-model-pack (agregada); componentes bajo NVIDIA Open Model License, Meta Llama 3 Community License, MIT y Apache-2.0 |
| Formato de pesos | GGUF (texto), safetensors (voz, cara, manos), JSON (esqueletos y definiciones de red), NPZ (máscara facial) |

## Arquitectura y entrenamiento

El pack no entrena nada: agrega y, en algunos casos, convierte pesos ya publicados. Kimodo-SOMA-RP-v1.1 es un modelo de difusión de movimiento de NVIDIA que opera sobre el esqueleto SOMA (articulaciones, jerarquía de padres y posiciones de reposo exportadas a JSON desde el código de Kimodo, Apache-2.0). El codificador de texto es Llama 3 8B Instruct con adaptadores LLM2Vec (MIT) de McGill NLP, convertido por alpha-studio a Q8_0 a partir de la versión BF16 de LocalAI-io; el tokenizador se mantiene tal cual.

La parte de voz usa Chatterbox de Resemble AI (MIT): un modelo texto-a-tokens (t3_mtl23ls_v2), un modelo tokens-a-onda (s3gen) y un tokenizador de grafemas, más el marcador de agua PerTh 1.0.1 que estampa toda onda generada. La codificación de voz combina el encoder de voz de Chatterbox con un encoder de hablante CAM++ (3D-Speaker, Apache-2.0) y el tokenizador de habla de CosyVoice. Audio2Face-3D v2.3.1 "Claire" convierte audio en 52 blendshapes ARKit sobre la malla facial canónica de MediaPipe. Los landmarkers de cara (478 puntos) y mano (21 puntos) provienen de MediaPipe, con pesos float16 reempaquetados a float32. No se documentan tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO para ninguno de los componentes en la información disponible.

## Capacidades

- Generación de movimiento corporal a partir de texto y restricciones, sobre el esqueleto SOMA.
- Codificación de prompts de texto mediante Llama 3 8B Instruct con adaptadores LLM2Vec.
- Síntesis de voz multilingüe (Chatterbox) con marcado de agua PerTh en cada onda generada.
- Clonación de voz a partir de una grabación, mediante el encoder de voz y CAM++.
- Animación facial desde audio: 52 blendshapes ARKit (Audio2Face-3D Claire) sobre malla de MediaPipe.
- Captura facial por webcam: 478 puntos y 52 blendshapes.
- Captura de manos por webcam: 21 puntos por mano con detector de palma.
- Integración como complemento de Blender con núcleos C++/CUDA propios que consumen los pesos en GPU NVIDIA.
- Verificación de integridad de cada archivo contra `manifest.json` (tamaño y SHA-256) en la descarga del complemento.
- No se documentan tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Previsualización de animación en Blender: el animador escribe una descripción ("camina y saluda") y el complemento genera movimiento sobre el rig SOMA para iterar blocking antes de la animación final, evitando keyframing manual en fases tempranas.
- Doblaje automatizado de personajes: Audio2Face-3D Claire convierte una pista de voz en blendshapes ARKit y Chatterbox genera la voz, permitiendo producir diálogos animados completos dentro del mismo pipeline.
- Prototipado de videojuegos: generación de clips de locomoción y gestos para NPC mediante prompts de texto, exportables desde Blender a motores como Unity o Unreal.
- Captura de actuación facial y de manos con webcam: los landmarkers de MediaPipe alimentan el rig en tiempo real para animación facial y gestual sin hardware de captura dedicado.
- Creación de voces para personajes: a partir de una grabación autorizada, el pack construye una voz reutilizable con marcado de agua verificable, útil en producciones que exigen trazabilidad del audio sintético.
- Docencia y divulgación de animación: el flujo texto-a-movimiento con restricciones permite demostrar conceptos de animación procedural sin escribir código, al estar encapsulado en un complemento de Blender.
- Investigación en movimiento humano: Kimodo-SOMA-RP-v1.1 puede usarse por separado (bajo NVIDIA Open Model License) para experimentos de difusión de movimiento sobre el esqueleto SOMA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El complemento requiere GPU NVIDIA: ejecuta sus núcleos en C++/CUDA y toma cuBLAS del wheel `nvidia-cublas-cu12` de PyPI.
- VRAM estimada: no disponible de forma oficial. Como referencia de orden de magnitud, el codificador de texto Llama 3 8B en Q8_0 ronda los 8 GB, y el pack completo ocupa 12,7 GB en disco, por lo que se necesita holgura por encima de esa cifra para cargar todos los módulos simultáneamente.
- GPU recomendadas: no disponible. Por el requisito de CUDA y el tamaño del pack, se sitúa en el rango de tarjetas con 12-16 GB o más; no hay confirmación del autor.
- Cabe en GPU de consumo: probablemente sí en modelos con 16 GB o más, pero no está confirmado en la información disponible.
- Opciones de despliegue: el pack está pensado para el complemento Alpha Motion de Blender; el GGUF de texto es compatible con runtimes GGUF (llama.cpp y derivados), aunque su uso previsto es como encoder de Kimodo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alpha Motion model pack | Pack multimodal de animación (movimiento, voz, cara) | 7,5 B (solo encoder de texto) | no disponible | Agregada alphacinema-model-pack; componentes NVIDIA/Meta/MIT/Apache-2.0 | Hugging Face, 313 descargas |
| NVIDIA Kimodo-SOMA-RP-v1.1 | Difusión de movimiento | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (incluido en el pack) |
| Resemble AI Chatterbox | TTS con clonación de voz | no disponible | no disponible | MIT | Hugging Face (incluido en el pack) |
| NVIDIA Audio2Face-3D v2.3.1 | Audio a blendshapes faciales | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (incluido en el pack) |

La comparación con alternativas externas de texto-a-movimiento (por ejemplo, modelos de difusión de movimiento de otros laboratorios) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene modelos propios de alpha-studio: cada archivo mantiene su licencia original y debe revisarse en `LICENSES/` antes de usarlo por separado.
- La licencia agregada alphacinema-model-pack no sustituye a las licencias de NVIDIA, Meta, Resemble AI ni Google; el uso comercial está condicionado por cada una de ellas.
- El codificador de texto está sujeto a la Meta Llama 3 Community License y a la Llama 3 Acceptable Use Policy.
- Toda onda de voz generada lleva el marcado de agua PerTh; es detectable y no debe eliminarse.
- Solo se debe crear una voz a partir de grabaciones sobre las que se tenga derecho de uso; el autor prohíbe explícitamente usarlas para suplantar o engañar sobre la identidad del hablante.
- Requiere GPU NVIDIA con CUDA; no hay soporte documentado para CPU, AMD o Apple Silicon.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingüe completa en la voz ni en los prompts de movimiento.
- No se documentan benchmarks, contexto máximo ni sesgos conocidos; la evaluación de calidad en producción queda a cargo del usuario.
- El pack depende de un `manifest.json` con SHA-256 para integridad; modificaciones locales de los archivos romperán la verificación del complemento.
- alpha-studio declara no estar afiliado ni respaldado por NVIDIA, Meta, McGill NLP ni LocalAI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alpha-studio/alphacinema-models
- Aviso de licencias del pack: https://huggingface.co/alpha-studio/alphacinema-models/blob/main/LICENSES/NOTICE.txt
- NVIDIA Kimodo-SOMA-RP-v1.1: https://huggingface.co/nvidia/Kimodo-SOMA-RP-v1.1
- LocalAI-io Llama-3-Kimodo-GGML: https://huggingface.co/LocalAI-io/Llama-3-Kimodo-GGML
- Resemble AI Chatterbox: https://huggingface.co/ResembleAI/chatterbox
- NVIDIA Audio2Face-3D-v2.3.1-Claire: https://huggingface.co/nvidia/Audio2Face-3D-v2.3.1-Claire
- MediaPipe (Google): https://github.com/google-ai-edge/mediapipe
