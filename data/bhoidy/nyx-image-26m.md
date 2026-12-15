# Bhoidy/nyx-image-26m

## Resumen

Nyx Image 26M (`NyxImage26M`) es un modelo de difusión discreta enmascarada (discrete masked diffusion, MDLM) para generación de pixel art a partir de texto, desarrollado por Sednium Technologies y publicado bajo el identificador `Bhoidy/nyx-image-26m`. Con 26.335.232 parámetros, sintetiza sprites retro de 16x16 píxeles directamente desde prompts textuales, sin emplear autoencoders VAE continuos: predice tokens discretos de paleta con bordes de transparencia alfa y sombreado fino en 16 a 24 pasos paralelos.

El modelo es la evolución de `NyxImage23M` y amplía la arquitectura a un hourglass con patch merging de configuración 2+8+2 bloques (12 bloques en total), un régimen de optimización híbrido Muon + AdamW con planificación Warmup-Stable-Decay (WSD) y anclaje de color perceptual en OKLab con 512 tokens. Está orientado a edge AI y despliegue en CPU gracias a sus formatos exportados (ONNX Opset 17, safetensors y PyTorch FP16), con un tamaño de repositorio de 0,6 GB.

Su relevancia radica en demostrar que un modelo sub-40M puede generar pixel art coherente con el prompt en hardware muy limitado, con un CLIP Alignment Score de 0,2611 y una precisión de token enmascarado del 77,86 % sobre el dataset `Angais/pixel-art-atlas-1.4m`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión discreta enmascarada (MDLM) con hourglass 2+8+2 y patch merging 2x2 |
| Parametros totales | 26.335.232 (26,34 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (condicionamiento con 24 tokens CLIP + 4 registros prefijo multimodales) |
| Tipos de cuantizacion | No disponible (exportado en FP16 y ONNX) |
| Idiomas soportados | No disponible (condicionamiento textual vía CLIP) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (Opset 17), PyTorch FP16 |
| Resolucion de salida | 16x16 píxeles (256 tokens espaciales) |
| Pasos de inferencia | 16 a 24 pasos paralelos |
| Hardware de entrenamiento | AWS EC2 Spot `g6.2xlarge` (NVIDIA L4 24 GB) |
| Dataset de entrenamiento | `Angais/pixel-art-atlas-1.4m` |
| Espacio de color | OKLab perceptual con 512 tokens y anclaje Fourier |

## Arquitectura y entrenamiento

Nyx Image 26M emplea un transformer de difusión discreta enmascarada con una estructura hourglass asimétrica. El encoder opera con 2 bloques a resolución 16x16 (256 tokens espaciales); a continuación, un patch merge 2x2 mediante pixel unshuffle reduce a 8x8, donde un cuello de botella de 8 bloques con capas feedforward Depthwise Conv-SwiGLU (dimensión d=384, ratio 3.0) agrega contexto entre píxeles. Un patch unmerge 2x2 con pixel shuffle y conexión residual devuelve a 16x16, y el decoder aplica 2 bloques finales para refinar contornos y bordes alfa. El condicionamiento textual combina 24 tokens CLIP con 4 registros prefijo multimodales en atención conjunta.

El entrenamiento se realizó durante 82.342 pasos (30,0 épocas completas) sobre `Angais/pixel-art-atlas-1.4m`, con optimización híbrida Muon (para pesos 2D) + AdamW (para vectores y sesgos). La planificación WSD mantuvo el pico de learning rate (η_muon = 0,015; η_adamw = 3,0e-4) durante el 80 % del entrenamiento (pasos 2.000 a 65.870) y aplicó un cooldown coseno hasta 1,0e-5 en los pasos finales. Se usaron pesos EMA para la evaluación y el anclaje de color se realiza en espacio OKLab perceptual con 512 tokens y representación Fourier, lo que produce transiciones de sombreado perceptualmente uniformes. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de imágenes text-to-image especializada en pixel art retro de 16x16 con bordes duros y sin antialiasing.
- Predicción directa de tokens discretos de paleta, con transparencia alfa integrada en los bordes.
- Sombreado fino y transiciones de color perceptuales gracias al anclaje OKLab.
- Generación paralela en 16 a 24 pasos (difusión discreta enmascarada, no autorregresiva).
- Condicionamiento textual mediante CLIP (24 tokens) con registros prefijo aprendidos.
- Exportación a ONNX Opset 17 para inferencia en CPU y dispositivos edge.
- No dispone de tool calling, function calling, modo de razonamiento extendido, visión de entrada ni capacidades de audio.
- Capacidades multilingües: no disponibles (el condicionamiento depende del codificador CLIP).

## Casos de uso

- Generación de sprites para videojuegos indie: el modelo produce assets de 16x16 con paleta y transparencia listos para motores 2D como Godot o Unity, reduciendo el trabajo manual de pixel art para prototipado rápido.
- Prototipado de assets en game jams: con inferencia en CPU y 16-24 pasos, permite iterar cientos de variantes de sprites en minutos sobre portátiles sin GPU dedicada.
- Herramientas de creación de contenido para comunidades retro: integrado en un Space WebGPU o en una app local, ofrece generación de iconos y personajes a partir de descripciones textuales breves.
- Automatización de packs de assets temáticos: un pipeline por lotes puede generar conjuntos coherentes de sprites (por ejemplo, mobiliario, enemigos, tiles) a partir de una lista de prompts y filtrar por CLIP Alignment Score.
- Educación y demostración de difusión discreta: su tamaño de 26 M y su arquitectura MDLM lo convierten en un caso de estudio reproducible para enseñar modelos generativos sin VAE.
- Despliegue en edge AI y dispositivos embebidos: la exportación ONNX Opset 17 y el tamaño de 0,6 GB permiten ejecutar el modelo en Raspberry Pi o navegadores vía WebGPU para demos interactivas.
- Generación de avatares y emoticonos pixelados: el condicionamiento por CLIP y el anclaje OKLab permiten controlar el estilo cromático en aplicaciones de mensajería o foros.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados) sobre el dataset `Angais/pixel-art-atlas-1.4m`:

| Metrica | Valor | Verificado |
|---|---|---|
| Validation NLL | 0,87445 nats | No |
| Masked Token Accuracy | 77,86 % | No |
| CLIP Alignment Score | 0,2611 | No |
| Parameters | 26.335.232 | No |

Comparación declarada por el autor frente a `NyxImage23M` (modelo predecesor):

| Metrica | Nyx Image 23M | Nyx Image 26M | Delta |
|---|---|---|---|
| Validation NLL | 0,9107 nats | 0,87445 nats | -0,036 nats |
| Masked Token Accuracy | 73,6 % | 77,86 % | +4,26 pp |
| CLIP Alignment Score | ~0,245 | 0,2611 | +0,016 |
| Parametros | 23.191.824 | 26.335.232 | +3,14 M (+13,6 %) |
| Pasos de entrenamiento | 25.000 (~4,5 épocas) | 82.342 (30,0 épocas) | 3,3x |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 (26,34 M de parámetros, ~53 MB de pesos en FP16); el repositorio completo ocupa 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor entrenó en NVIDIA L4 24 GB, pero la inferencia es viable en GPUs consumer muy modestas (GTX 1050, RTX 3050) e incluso en CPU.
- Cabe en cualquier GPU consumer actual y en dispositivos edge; el autor lo etiqueta explícitamente como `edge-ai`.
- Opciones de despliegue: ONNX Runtime (Opset 17), PyTorch FP16, safetensors; el autor publica un Space WebGPU para ejecución en navegador. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de imagen).
- Latencia y throughput: no disponibles de forma numérica; el autor afirma ejecución sub-milisegundo en CPU/edge, aunque el dato no está verificado.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de terceros en la información disponible. El único punto de comparación documentado es el predecesor `NyxImage23M` del mismo autor:

| Modelo | Parametros | Arquitectura | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nyx Image 26M | 26,34 M | MDLM hourglass 2+8+2 | 16x16, 24 tokens CLIP | NLL 0,87445; acc 77,86 %; CLIP 0,2611 | Apache-2.0 | Hugging Face + Space WebGPU |
| Nyx Image 23M | 23,19 M | MDLM hourglass 2+6+2 | 16x16 | NLL 0,9107; acc 73,6 %; CLIP ~0,245 | Apache-2.0 | Hugging Face |
| Otros modelos de pixel art | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el modelo se entrena exclusivamente con `Angais/pixel-art-atlas-1.4m`, por lo que hereda la distribución de estilos y temáticas de ese dataset.
- Riesgo de alucinación: como modelo generativo condicionado por CLIP, puede producir sprites que no correspondan fielmente al prompt; el CLIP Alignment Score de 0,2611 indica una adherencia semántica moderada.
- Limitaciones de resolución: la salida está fijada a 16x16 píxeles; no se documenta soporte para resoluciones mayores ni para escalado nativo.
- Limitaciones de idioma: no se especifican idiomas soportados; el condicionamiento depende del codificador CLIP y no se garantiza buen rendimiento fuera del inglés.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no hay cláusulas de uso restringido documentadas.
- Caveats para producción: los benchmarks son declarados por el autor y no están verificados; el modelo tiene 0 descargas y 1 like en el momento de la consulta, por lo que no existe validación externa de la comunidad. No se documentan cuantizaciones oficiales ni latencias medidas de forma reproducible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bhoidy/nyx-image-26m
- Space WebGPU: https://huggingface.co/spaces/Bhoidy/nyx-image-26m
- Dataset de entrenamiento: https://huggingface.co/datasets/Angais/pixel-art-atlas-1.4m
- Sitio del autor (Sednium Technologies): https://sednium.com
