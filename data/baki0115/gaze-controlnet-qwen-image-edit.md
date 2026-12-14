# baki0115/gaze-controlnet-qwen-image-edit

## Resumen

GazeCtrl es un adaptador ControlNet condicionado por dirección de mirada para el modelo de edición de imagen Qwen-Image-Edit-2509. Lo desarrolla el usuario baki0115 (con código asociado en el repositorio de VicsonPeng) y resuelve un problema muy concreto: reorientar la cabeza y el cuerpo de una persona en una fotografía hacia una dirección de mirada arbitraria `(dx, dy, dz)` en 360°, incluyendo que la persona mire de espaldas, manteniendo la identidad del sujeto.

No es un modelo autónomo: requiere el backbone congelado Qwen-Image-Edit-2509 y su VAE. El adaptador pesa 3,54 GB en bf16 con 1768 M de parámetros y se apoya en pesos preentrenados de InstantX ControlNet Union (5 bloques). La dirección de mirada se codifica como un campo RGB uniforme de 512×512 que se codifica con el VAE y se inyecta como señal de control, sin prompt de texto ni esqueleto de pose.

Es relevante porque propone una alternativa ligera y entrenable frente a pipelines de pose estimation más pesados, y porque su diseño hace que el control sea espacialmente uniforme, lo que permite generar a 1024² sin degradar la obediencia al vector de mirada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ControlNet (InstantX ControlNet Union, 5 bloques) sobre Qwen-Image-Edit-2509 congelado |
| Parámetros totales | 1768 M (adaptador); backbone no incluido |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | bf16 (pesos publicados); el backbone se usa en fp8 |
| Idiomas soportados | no disponible (no aplica; sin prompt de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3,54 GB por checkpoint) |

## Arquitectura y entrenamiento

El adaptador sigue el esquema de un ControlNet clásico: recibe el latente ruidoso y una condición codificada por el VAE, y devuelve cinco residuales que se inyectan en el backbone Qwen-Image-Edit-2509. La condición es un campo RGB plano de 512×512 donde R=(dx+1)/2, G=(dy+1)/2 y B=(dz+1)/2; al ser espacialmente uniforme, la función del adaptador es independiente de la posición, lo que explica que el control transfiera de 512² a 1024² sin desalinearse. La identidad la transporta la imagen fuente como token de referencia in-context en el backbone, no el ControlNet. La convención es dx>0 hacia la derecha de la imagen, dy>0 hacia arriba y dz>0 hacia la cámara, con yaw = atan2(dx, dz), de modo que ±180° corresponde a mirar de espaldas.

El entrenamiento usó 1864 fotogramas de 183 identidades (COCO y WiderFace convertidos con turnarounds de Wan2.2), con un 48 % etiquetado por humanos. La inicialización partió de los pesos preentrenados de InstantX ControlNet Union (181/181 claves). La función de pérdida es MSE sobre la velocidad de flow matching con ponderación por regiones `w = 1 + 8·head_mask + 30·eye_mask`. Se optimizó con AdamW, lr 1e-4, grad-clip 1.0 y batch 1, con un currículo de dos etapas: 35 000 pasos sobre SHHQ full-body con aumentos de recorte y después 50 000 pasos con HITL al 70 % y SHHQ al 30 % como replay. El cómputo fue de aproximadamente 2 s por paso en una GPU de 48 GB (20,1 + 30,3 GPU-horas). El checkpoint publicado es el paso 40 000 de la etapa 2, es decir, 75 000 pasos totales.

## Capacidades

- Edición de imagen condicionada por dirección de mirada en 360°, incluyendo orientaciones de espaldas.
- Reorientación conjunta de cabeza y cuerpo manteniendo la identidad del sujeto.
- Control continuo mediante un vector `(dx, dy, dz)` sin esqueleto ni etapa de predicción de pose.
- Funcionamiento sin prompt de texto: el embedding de texto es un tensor de ceros y todo el control llega por el ControlNet.
- Generación a 1024² con detalle facial superior al de 512², sin pérdida de obediencia al control.
- Flujo de denoising por flow matching en 16 pasos con `cn_scale=1.0` para replicar el entrenamiento.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un adaptador de imagen.

## Casos de uso

- Retrato con mirada dirigida para publicidad y e-commerce: dado un retrato de estudio, se introduce el vector de mirada para que el sujeto mire hacia un producto o hacia el encuadre deseado, manteniendo la identidad gracias al token de referencia in-context del backbone.
- Corrección de mirada en fotografía de eventos: en fotos de grupo donde alguien mira fuera de cámara, se ajusta el yaw y el pitch con el vector `(dx, dy, dz)` para alinear la mirada sin retocar manualmente la cara.
- Generación de variaciones de pose para datasets de visión: a partir de una identidad, se generan múltiples orientaciones de cabeza y cuerpo (12 yaw × 5 pitch, según la evaluación del autor) para aumentar la cobertura angular de un conjunto de entrenamiento.
- Edición de planos de vídeo o secuencias: al ser el control espacialmente uniforme, el adaptador transfiere a 1024² y puede aplicarse fotograma a fotograma con el mismo vector para mantener una dirección de mirada coherente en una secuencia.
- Prototipado de avatares y personajes: en pipelines de creación de personajes, se usa el adaptador para dirigir la mirada del personaje hacia la cámara o fuera de ella según la narrativa, con recortes de cabeza y hombros para maximizar el detalle ocular.
- Investigación en control de difusión: como referencia reproducible de un ControlNet condicionado por un campo de color uniforme, útil para estudiar la transferencia de resolución de entrenamiento (512²) a inferencia (1024²) y el compromiso entre obediencia y similitud de identidad.
- Evaluación de fidelidad de identidad en edición de imagen: el checkpoint permite comparar `cn_scale` y distintas variantes (stage2-40k frente a stage4-8k) en métricas de `id_sim` y error angular de yaw, sirviendo como banco de pruebas para métodos de preservación de identidad.

## Benchmarks y rendimiento

El autor publica una evaluación sobre 3000 generaciones: 25 fuentes (SHHQ full-body, SHHQ head-crop, HITL close-up y diez fotografías externas) × 12 yaw × 5 pitch × 2 checkpoints, a 1024² y una semilla.

| Grupo de fuente | stage2-40k (mediana \|Δyaw\| / id_sim) | stage4-8k (mediana \|Δyaw\| / id_sim) |
|---|---|---|
| SHHQ full-body | 23,9° / +0,163 | 34,2° / +0,219 |
| SHHQ head-crop | 18,1° / +0,212 | 22,6° / +0,255 |
| HITL close-up | 17,7° / +0,278 | 25,4° / +0,303 |
| Zero-shot | 19,9° / +0,318 | 25,6° / +0,356 |
| Global | 19,2° / 65,5 % dentro de 30° / +0,264 | 25,2° / 55,6 % / +0,301 |

El checkpoint recomendado, `cn_stage2_step040000.safetensors`, gana en control en 22 de las 25 fuentes. El autor advierte de que ambos modelos se sitúan cerca del umbral de misma persona de ArcFace (≈0,28), por lo que la elección es entre dos modelos marginales en identidad, no entre uno bueno y otro mejor. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM pico: 27 GiB a 1024² y 24 GiB a 512², según el autor.
- GPU recomendadas: tarjetas de 48 GB para entrenamiento (el autor reporta ~2 s por paso en una GPU de 48 GB); para inferencia se requiere al menos 27 GiB, lo que apunta a A6000, A100 40/80 GB, H100 o RTX 4090 de 24 GB solo si se reduce la resolución o se optimiza memoria.
- No cabe en GPU de consumo de 16 GB o menos sin cuantización adicional o reducción de resolución.
- Opciones de despliegue: el autor indica que los pesos no son cargables directamente con `diffusers`; se usa el código del repositorio (`demo/app.py`) con `safetensors.torch.load_file`, el backbone Qwen-Image-Edit-2509 en fp8 y el VAE de Qwen. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un adaptador de difusión).
- Latencia y throughput: no disponibles; el autor solo reporta el coste de entrenamiento (20,1 + 30,3 GPU-horas) y el número de pasos de denoising (16).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GazeCtrl (este) | ControlNet sobre Qwen-Image-Edit-2509 | 1768 M (adaptador) | 512² entrenamiento, 1024² inferencia | apache-2.0 | Hugging Face, código en GitHub |
| InstantX ControlNet Union | ControlNet genérico | no disponible | no disponible | no disponible | usado como inicialización |
| Qwen-Image-Edit-2509 | Modelo base de edición de imagen | no disponible | no disponible | no disponible | backbone congelado requerido |
| Alternativas de edición de pose/mirada | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros adaptadores de mirada comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el backbone Qwen-Image-Image-Edit-2509 congelado y su VAE no hace nada.
- Los pesos no son cargables directamente con `diffusers`; requieren el código del repositorio.
- La similitud de identidad es marginal: ambos checkpoints se sitúan cerca del umbral de ArcFace (≈0,28), con `id_sim` global de +0,264 para el recomendado.
- El error angular de yaw es de 19,2° de mediana global, con solo el 65,5 % de las generaciones dentro de 30°.
- El detalle facial depende del encuadre: a 512² en plano completo el ojo ocupa 25 px y se ve como una mancha; se recomienda recorte de cabeza y hombros (106 px de ojo a 768²).
- `cn_scale` distinto de 1,0 altera las métricas reportadas; el valor de entrenamiento es 1,0.
- No hay prompt de texto: no se puede guiar la edición con instrucciones lingüísticas, solo con el vector de mirada.
- Licencia apache-2.0 para el adaptador, pero el uso del backbone Qwen-Image-Edit-2509 queda sujeto a la licencia de dicho modelo, no detallada en la información disponible.
- Riesgo de alucinación visual y de artefactos en identidades poco representadas: el entrenamiento usó solo 183 identidades y 1864 fotogramas.
- No hay datos publicados de sesgos, idiomas ni evaluación fuera de los grupos de fuente descritos.

## Enlaces

- Hugging Face: https://huggingface.co/baki0115/gaze-controlnet-qwen-image-edit
- Demo interactiva: https://vicsonpeng.github.io/GazeCtrl_training-based/
- Código, receta de entrenamiento y evaluación: https://github.com/VicsonPeng/GazeCtrl_training-based
- Dataset de etiquetas: https://huggingface.co/datasets/baki0115/GazeCtrl_dataset
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2509
