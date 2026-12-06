# ivanfioravanti/d1-2B-gestures-CoreAI

## Resumen

d1-2B-gestures-CoreAI es una conversión del modelo de decisión LiquidAI/d1-2B de Liquid AI al formato Core AI de Apple, realizada por Ivan Fioravanti para el demo de gestos por webcam "d1 gestures". El modelo recibe un fotograma de vídeo y devuelve, en un único paso forward, el gesto de la mano, la expresión facial, la caja de la mano y la caja de la cara, ejecutándose tanto en la GPU como en el Neural Engine de los chips Apple Silicon (macOS 27, iOS/iPadOS 27).

Se trata de un modelo de 2B parámetros con arquitectura de decisión propia de la familia LFM3 de Liquid AI, adaptada aquí a un grafo de forma fija de 3,1 GB en fp16. La innovación principal de esta conversión es que las preguntas (el prompt) son entradas del grafo y no parte del mismo: se pasan como embeddings de tokens, máscara de atención, posiciones de respuesta y filas de lectura, lo que permite cambiar de pregunta sin reexportar el modelo siempre que quepa en 640 tokens con la imagen, 16 posiciones de respuesta y 1.152 tokens de respuesta.

Su relevancia actual reside en que demuestra la viabilidad de ejecutar modelos multimodales de 2B en el Neural Engine de Apple con un consumo energético muy bajo (3,2 J por decisión frente a 8,4 J con MLX 8-bit), lo que abre la puerta a inferencia local eficiente en dispositivos de bolsillo como iPhone y iPad, donde el compilador del Neural Engine obliga a dividir el modelo en cuatro piezas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de decisión Liquid AI (familia LFM3), reimplementado como función PyTorch de forma fija para Core AI |
| Parámetros totales | 2B (heredados de LiquidAI/d1-2B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 640 tokens con la imagen; 16 posiciones de respuesta; 1.152 tokens de respuesta |
| Tipos de cuantización | fp16 (GPU y Neural Engine); referencia MLX 8-bit para paridad |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0) |
| Formato de pesos | `.aimodel` (Core AI), `embed_tokens_fp16.npy`, `calibration.json` |

## Arquitectura y entrenamiento

El modelo base LiquidAI/d1-2B pertenece a la familia de modelos de decisión de Liquid AI, con arquitectura Liquid (no un transformer estándar) orientada a tareas de decisión multimodal. En esta conversión, el paso de decisión de d1 se ha reimplementado como una función PyTorch de forma fija que recibe la imagen (float32 [1, 3, 352, 640]), los embeddings del prompt (fp16 [420, 2048]), la máscara de atención de decisión (fp16 [640, 640]), los slots one-hot de lectura (fp16 [16, 640]) y las filas de embedding de los tokens de respuesta (fp16 [1152, 2048]), devolviendo logits [16, 1152].

La conversión conserva la calibración original de Liquid AI (`calibration.json`) y el proceso de lectura propio de d1 (softmax sobre los tokens de cada opción y medianas de las cajas). Para iOS, el compilador del Neural Engine falla con la función completa de 3,1 GB, por lo que el modelo se divide en cuatro piezas (capas 0-6 con la torre de visión, 7-12, 13-19 y 20-23 con la lectura) que se ejecutan en orden pasando el flujo del LM entre ellas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Decisión multimodal de un solo paso: una imagen de entrada produce gesto de mano, expresión facial, caja de la mano y caja de la cara en un único forward pass.
- Preguntas parametrizables como entradas del grafo (embeddings, máscara de atención, posiciones de respuesta y filas de lectura), sin necesidad de reexportar el modelo.
- Ejecución en GPU y en Neural Engine de Apple Silicon, con planes compilados marcados como `mps.fullyPlacedOnANE` y `mps.noGPUActivity`.
- Soporte de hasta 640 tokens con la imagen, 16 posiciones de respuesta y 1.152 tokens de respuesta por consulta.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo está especializado en decisión de un solo paso).

## Casos de uso

- Demo de gestos por webcam: el modelo recibe un fotograma de 640x360 y devuelve gesto, expresión, caja de mano y caja de cara en una sola pasada, adecuado para aplicaciones interactivas en tiempo real en macOS.
- Control por gestos en aplicaciones de escritorio: con ~50 ms por decisión en GPU, se puede integrar en herramientas de accesibilidad o presentaciones que reaccionen a gestos de la mano capturados por la cámara.
- Detección de expresiones faciales en el dispositivo: al ejecutarse en el Neural Engine con 3,2 J por decisión, es apto para apps de bienestar o análisis de atención que funcionen durante horas sin agotar la batería.
- Aplicaciones iOS/iPadOS de visión en tiempo real: la versión dividida en cuatro piezas permite desplegar el modelo en iPhone y iPad, habilitando demos de gestos y expresiones en movilidad.
- Prototipado de modelos de decisión multimodales: el código de exportación (`d1_torch.py`, `d1_ane.py`, `export_*.py`) y las comprobaciones de paridad y velocidad sirven como referencia para convertir otros modelos Liquid a Core AI.
- Investigación en eficiencia energética: los datos medidos (3,2 J frente a 8,4 J por decisión) permiten comparar estrategias de despliegue (MLX 8-bit, GPU Core AI, Neural Engine Core AI) en un caso real de 2B parámetros.
- Automatización de lectura de lenguaje de signos o gestos en entornos controlados: la salida estructurada (cajas y etiquetas) facilita su integración en pipelines de análisis de vídeo.

## Benchmarks y rendimiento

Paridad con la referencia MLX (`LiquidAI/d1-2B-MLX-8bit`, `system_one`) sobre 9 fotogramas; un fotograma se considera correcto si coincide la primera opción para mano y cara, la probabilidad de esa opción está dentro de 0,05 y cada borde de caja está dentro del 3% del fotograma:

| | GPU fp16 | Neural Engine fp16 | Neural Engine, 4 piezas |
|---|---|---|---|
| Fotogramas correctos | 9 / 9 | 8 / 9 | 8 / 9 |

El único fallo del Neural Engine es un fotograma sintético de gris medio uniforme (mismas respuestas, probabilidad desviada ~0,05); todos los fotogramas reales pasan.

Velocidad y energía por decisión (preprocesado + modelo + lectura), medidos en MacBook Pro M5 Max con macOS 27.3:

| | MLX 8-bit | Core AI GPU | Core AI Neural Engine |
|---|---|---|---|
| Por decisión | 59 ms | 55 ms | 182 ms |
| Primera carga (especialización, una vez) | | 12 s | 56 s |
| Carga en caché | | 0,6 s | 0,3 s |
| Potencia del Mac sobre reposo | 131 W | 98 W | 17 W |
| Energía por decisión | 8,4 J | 6,0 J | 3,2 J |

## Requisitos de hardware

- VRAM/almacenamiento: función de 3,1 GB en fp16 (GPU y Neural Engine); tabla de embeddings `embed_tokens_fp16.npy` de 500 MB; repositorio completo de 20,4 GB.
- GPU recomendadas: Apple Silicon con Core AI (macOS 27); medido en MacBook Pro M5 Max. No se dispone de datos para A100, H100 o RTX 4090.
- Neural Engine: requiere chips Apple Silicon compatibles; en iOS/iPadOS es obligatorio usar la versión dividida en cuatro piezas (`d1_ane_prompt_split_fp16`).
- ¿Cabe en GPU de consumo? No aplica a GPU NVIDIA/AMD; el despliegue es específico de Apple Silicon.
- Opciones de despliegue: Core AI (`coreai.runtime` desde Python, o el worker Swift `d1worker`), MLX 8-bit como referencia de paridad, mlx-vlm para la lectura.
- Latencia y throughput: ~50 ms por decisión en GPU, ~180 ms en Neural Engine; primera especialización de 12 s (GPU) y 56 s (Neural Engine); carga en caché de 0,6 s y 0,3 s respectivamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| d1-2B-gestures-CoreAI | 2B | 640 tokens con imagen, 16 posiciones de respuesta | LFM Open License v1.0 | Hugging Face (Core AI) | Conversión para Apple Silicon; 55 ms/decisión en GPU, 3,2 J en Neural Engine |
| LiquidAI/d1-2B | 2B | no disponible | LFM Open License v1.0 | Hugging Face | Modelo base original de Liquid AI |
| LiquidAI/d1-2B-MLX-8bit | 2B | no disponible | LFM Open License v1.0 | Hugging Face | Referencia MLX 8-bit; 59 ms/decisión, 8,4 J |

## Limitaciones y advertencias

- Especialización: el modelo está entrenado y exportado para el demo de gestos; no es un modelo de propósito general ni admite preguntas fuera del formato de decisión previsto.
- Restricción de forma fija: el prompt debe caber en 640 tokens con la imagen, 16 posiciones de respuesta y 1.152 tokens de respuesta; preguntas más largas requieren reexportar.
- Fallo conocido en el Neural Engine: un fotograma sintético de gris medio uniforme produce una probabilidad desviada ~0,05 respecto a la referencia (las respuestas coinciden).
- Dependencia de plataforma: requiere Core AI y macOS 27 / iOS / iPadOS 27; en iOS el compilador del Neural Engine falla con la función completa y obliga a usar la versión en cuatro piezas.
- Licencia LFM Open License v1.0: revisar las condiciones para uso comercial, especialmente la sección 4(b) sobre avisos de modificación.
- Idiomas soportados no disponibles; no se han publicado datos de sesgos ni de tasa de alucinación en la información proporcionada.
- Sin datos de benchmarks estándar (MMLU, HumanEval, GSM8K): las únicas métricas publicadas son de paridad y velocidad del demo de gestos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ivanfioravanti/d1-2B-gestures-CoreAI
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Referencia MLX 8-bit: https://huggingface.co/LiquidAI/d1-2B-MLX-8bit
- Calibración original: https://huggingface.co/LiquidAI/d1-2B/blob/main/calibration.json
- Demo de gestos: https://github.com/ivanfioravanti/mlx-d1-gestures
- Liquid AI: https://www.liquid.ai
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
