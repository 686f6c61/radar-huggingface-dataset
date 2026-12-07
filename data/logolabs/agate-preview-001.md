# Logolabs/agate-preview-001

## Resumen

Agate Preview 001 es un modelo de generación de imágenes a partir de texto (text-to-image) desarrollado por LogoLabs, empresa especializada en generación de logotipos con IA. Se trata de un modelo entrenado desde cero con solo 260 millones de parámetros (308,5M si se usa el decodificador SD-VAE completo), capaz de generar imágenes de 256 × 256 píxeles a partir de prompts en inglés. Su relevancia radica en que alcanza 0,550 en GenEval con el scorer oficial, un resultado a la altura de SDXL (0,55) y por encima de SD 1.5 (0,43), SD 2.1 (0,50) y PixArt-α (0,48), con un coste de entrenamiento de apenas 144,7 horas-GPU GH200.

La arquitectura es poco convencional: separa la generación en dos especialistas. Un "thinker" (transformador recurrente pequeño) lee el prompt y planifica un mapa de regiones de 16 × 16 en el espacio latente; un renderizador convolucional (U-Net basado en FCDM) pinta la imagen siguiendo ese plan sobre latentes de SD-VAE. El codificador de texto es Ettin-68M con contexto de 512 tokens, ajustado conjuntamente con el generador.

El modelo se distribuye como research preview con licencia MIT para código y pesos, e incluye pesos en formato ONNX y safetensors, una demo WebGPU que funciona en el navegador y una integración para ComfyUI. Está pensado para generación de iconos, símbolos y logotipos planos, no para fotorrealismo de alta resolución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Flow matching con rectified flow; generador "thinker-steered convolutional flow model" (FCDM-T2): transformador recurrente (thinker) que planifica un mapa de 16 × 16 y U-Net convolucional sin atención que renderiza sobre latentes SD-VAE |
| Parámetros totales | 260M con decodificador TAESD (190,9M generador + 68,1M codificador de texto + 1,2M TAESD); 308,5M con SD-VAE completo |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens de texto |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT (código y pesos) |
| Formato de pesos | safetensors, ONNX; pesos de un solo archivo para ComfyUI en el directorio `comfyui/` |

## Arquitectura y entrenamiento

Agate se entrena desde cero con un objetivo de flow matching (rectified flow) sobre latentes de SD-VAE. La innovación central es la separación "plan, then paint": el thinker es un transformador pequeño y recurrente que ve el lienzo ruidoso completo, conoce la posición 2D de cada elemento, atiende hasta 512 tokens de texto mediante cross-attention y ejecuta cuatro bucles de razonamiento antes de emitir un plan de regiones de 16 × 16. El renderizador es un U-Net convolucional basado en FCDM con convoluciones de 7 × 7, sin atención, que nunca ve el texto y solo sigue el plan. La hipótesis de diseño es que la atención se usa donde hace falta razonar (planificación sobre rejilla gruesa) y las convoluciones donde hacen falta priors de imagen (bordes, texturas, luz) a bajo coste en resolución completa.

El entrenamiento consumió 144,7 horas-GPU en NVIDIA GH200 del clúster Arrhenius (EuroHPC, NAISS, Suecia), con menos de 13 horas de reloj y 146,9 millones de imágenes vistas (aproximadamente 26 épocas) del dataset FLUX-Reason-6M (5.654.461 de sus 5.890.279 imágenes, cada una con hasta 8 campos de caption en inglés). El consumo energético medido con perun fue de 81,8 kWh y 2,45 kg CO₂e para Agate, y 176,7 kWh para el proyecto completo. El codificador de texto Ettin-68M se ajustó conjuntamente con el generador. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de imágenes a partir de texto en inglés, a 256 × 256 píxeles.
- Colocación de objetos con relaciones espaciales explícitas ("a la izquierda de", "encima de"), gracias al plan 2D del thinker.
- Vinculación de colores a objetos concretos, con mejor rendimiento que un modelo de 1B cuyo renderizador lee el texto directamente.
- Generación de caras, estilos variados, logotipos planos e iconos.
- Manejo de prompts largos (hasta 512 tokens de contexto de texto).
- Inferencia rápida: 1,9 s por imagen en una RTX 4060 con 50 pasos.
- Ejecución en navegador mediante WebGPU.
- Integración con ComfyUI mediante pesos de un solo archivo y latentes estándar de SD 1.5 (1,7 s por imagen).
- No soporta tool calling, agentes ni otras modalidades (audio, vídeo).

## Casos de uso

- Generación de logotipos e iconos planos: es el caso de uso declarado por LogoLabs; el modelo está optimizado para estilos planos y símbolos, con buen control de colocación y color, lo que encaja en flujos de diseño de marcas.
- Prototipado rápido de conceptos visuales: con 1,9 s por imagen en una RTX 4060, permite iterar decenas de variantes en minutos durante sesiones de brainstorming.
- Generación de assets para interfaces y aplicaciones: iconos de 256 × 256 directamente utilizables en menús, botones o fichas de producto, con licencia MIT que facilita su incorporación a productos comerciales.
- Demos interactivas en navegador: la demo WebGPU permite ofrecer generación de imágenes en el cliente sin infraestructura de servidor GPU, útil para páginas de producto o herramientas educativas.
- Investigación en arquitecturas eficientes: el diseño thinker-renderer sirve como banco de pruebas para estudiar la separación entre razonamiento atencional y renderizado convolucional en modelos generativos pequeños.
- Automatización de variaciones de marca: dado un prompt descriptivo con relaciones espaciales y colores, el modelo puede generar familias de símbolos coherentes para pruebas A/B de identidad visual.
- Integración en pipelines de ComfyUI: los pesos de un solo archivo y los latentes estándar de SD 1.5 permiten insertar Agate en flujos de trabajo existentes de ComfyUI para tareas de generación rápida de bocetos.

## Benchmarks y rendimiento

| Benchmark | Agate Preview 001 | SDXL | SD 2.1 | PixArt-α | SD 1.5 |
|---|---|---|---|---|---|
| GenEval (scorer oficial) | 0,550 | 0,55 | 0,50 | 0,48 | 0,43 |
| Qwen-Image-Bench (1.000 prompts) | 28,2 | no disponible | no disponible | no disponible | 29,1 |

Datos adicionales de rendimiento: 1,9 s por imagen en RTX 4060 con 50 pasos; 1,7 s por imagen en ComfyUI; 144,7 horas-GPU de entrenamiento; 146,9M de imágenes vistas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 260M parámetros (308,5M con SD-VAE), el modelo es muy ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: RTX 4060 es suficiente para 1,9 s por imagen; cualquier GPU consumer moderna (RTX 30xx/40xx) debe funcionar sin problemas.
- Cabe en GPU consumer: sí, con margen amplio; también funciona en navegador vía WebGPU.
- Opciones de despliegue: ONNX, safetensors, ComfyUI (repositorio logolabs/agate-comfyui), demo WebGPU en Hugging Face Spaces.
- Latencia y throughput: 1,9 s por imagen en RTX 4060 con 50 pasos; 1,7 s por imagen en ComfyUI. Throughput agregado no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Contexto de texto | GenEval | Licencia |
|---|---|---|---|---|---|
| Agate Preview 001 | 260M (TAESD) / 308,5M (SD-VAE) | 256 × 256 | 512 tokens | 0,550 | MIT |
| SDXL | no disponible en la información | no disponible | no disponible | 0,55 | no disponible en la información |
| SD 2.1 | no disponible en la información | no disponible | no disponible | 0,50 | no disponible en la información |
| PixArt-α | no disponible en la información | no disponible | no disponible | 0,48 | no disponible en la información |
| SD 1.5 | no disponible en la información | no disponible | no disponible | 0,43 | no disponible en la información |

Agate iguala a SDXL en GenEval con una fracción de los parámetros y con licencia MIT explícita, aunque a resolución mucho menor (256 px frente a las resoluciones típicas de SDXL). En Qwen-Image-Bench queda ligeramente por debajo de SD 1.5 (28,2 frente a 29,1), lo que sugiere que su ventaja se concentra en la composición y el binding de atributos medidos por GenEval.

## Limitaciones y advertencias

- Texto exacto: el modelo no genera texto legible de forma fiable.
- Recuentos: falla con números de objetos superiores a tres.
- Negación: no maneja bien instrucciones negativas.
- Resolución: no soporta nada por encima de 256 × 256.
- Convergencia: el propio autor indica que el modelo aún no ha convergido (research preview).
- Idioma: solo inglés; los prompts en otros idiomas no están soportados oficialmente.
- Sesgos: no se documentan sesgos específicos en la información disponible, aunque el dataset FLUX-Reason-6M puede introducir sesgos propios.
- Alucinación visual: al ser un modelo generativo, puede producir composiciones incoherentes en escenas complejas, especialmente con muchos objetos o relaciones espaciales anidadas.
- Licencia: MIT para código y pesos, lo que permite uso comercial sin restricciones adicionales conocidas.
- Producción: al ser un preview de investigación, no se recomienda para sistemas en producción sin evaluación adicional; el autor publica un system card e informa de fallos encontrados durante el desarrollo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Logolabs/agate-preview-001
- LogoLabs: https://logolabs.org
- Demo WebGPU: https://huggingface.co/spaces/Logolabs/agate-webgpu
- Repositorio ComfyUI: https://github.com/logolabs/agate-comfyui
- Pesos para ComfyUI: https://huggingface.co/Logolabs/agate-preview-001/tree/main/comfyui
- Dataset FLUX-Reason-6M: https://huggingface.co/datasets/LucasFang/FLUX-Reason-6M
- Codificador de texto Ettin-68M: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Decodificador SD-VAE-ft-MSE: https://huggingface.co/stabilityai/sd-vae-ft-mse
- Decodificador TAESD: https://huggingface.co/madebyollin/taesd
