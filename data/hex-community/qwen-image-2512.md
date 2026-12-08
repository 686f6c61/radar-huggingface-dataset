# hex-community/qwen-image-2512

## Resumen

Qwen-Image-2512 Lightning (8 steps) for the Héctor engine es una conversión del modelo de generación de imágenes Qwen-Image-2512, desarrollado por el equipo Qwen, a la que se ha fusionado el LoRA Lightning de 8 pasos de lightx2v. El resultado lo publica hex-community empaquetado en el formato propietario HNF v10, pensado para el motor de inferencia local Héctor (C++/CUDA). No se trata, por tanto, de un modelo nuevo entrenado desde cero, sino de una redistribución optimizada para inferencia local en hardware de consumo.

El interés de esta ficha radica en la cuantización agresiva: los bloques DiT se almacenan en el formato `hq31_g16` (3,75 bits efectivos con grupos de 16 pesos), el text encoder en HQ44, el resto del DiT en HQ8 y el VAE en FP16. El autor reporta un error L2 del 11-15 % frente al 15-22 % de los K-quants de 3 bits de llama.cpp, con una calidad visual equivalente a la versión NF4 de 4 bits.

El modelo base Qwen-Image-2512 es un modelo texto-a-imagen de la familia Qwen, y aquí se distribuye bajo licencia Apache 2.0. El repositorio ocupa 10,7 GB y contiene un único archivo de pesos en formato HNF v10. La fecha de creación del repositorio es el 8 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con text encoder Qwen2.5-VL (solo parte de texto) y VAE; base Qwen-Image-2512 con LoRA Lightning fusionado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | DiT en `hq31_g16` (3,75 bits, grupos de 16), text encoder en HQ44, resto del DiT en HQ8, VAE en FP16 |
| Idiomas soportados | no disponible (el prompt se procesa mediante el text encoder Qwen2.5-VL) |
| Licencia | Apache 2.0 |
| Formato de pesos | HNF v10 (contenedor propietario del motor Héctor); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen-Image-2512: un Diffusion Transformer (DiT) para la generación de imágenes, acompañado de un text encoder basado en Qwen2.5-VL y un VAE para la decodificación latente a píxeles. Sobre esta base se ha fusionado el LoRA Lightning de 8 pasos de lightx2v, que permite generar imágenes en 8 pasos de difusión sin classifier-free guidance. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

Las modificaciones introducidas en esta conversión son concretas: la modulación de timestep de cada bloque se precalcula para los 8 pasos fijos de Lightning y se almacena como tablas en lugar de capas de modulación; se elimina la torre de visión y la LM head del text encoder, conservando solo la parte de texto de Qwen2.5-VL; las convoluciones 3D causales del VAE se reducen a 2D (una sola imagen); y los tensores se renombran y reempaquetan en el contenedor HNF v10, con la cuantización descrita. El tokenizer, la plantilla de prompt y los ajustes del pipeline quedan almacenados dentro del propio archivo.

## Capacidades

- Generación de imágenes texto-a-imagen en 8 pasos de difusión, sin guidance.
- Resolución de salida de 1024×1024 según el ejemplo de uso documentado.
- Control de semilla para reproducibilidad (`--seed`).
- Procesamiento de prompts en lenguaje natural mediante el text encoder Qwen2.5-VL (solo componente de texto).
- Inferencia local en C++/CUDA mediante el motor Héctor.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente generativo de imágenes.
- No dispone de modo thinking, visión de entrada, audio ni capacidades de agente.

## Casos de uso

- Generación de ilustraciones para prototipado rápido: con 8 pasos y unos 10 s por imagen en una RTX 4070 Ti, resulta adecuado para iterar sobre conceptos visuales en local sin depender de servicios en la nube.
- Creación de assets para desarrollo de videojuegos: generación de fondos, texturas o concept art a 1024×1024 con semilla fija, lo que permite reproducir resultados en pipelines de build.
- Pruebas de concepto en estaciones de trabajo sin conexión: el motor Héctor es local, de modo que el modelo encaja en entornos con requisitos de privacidad o sin acceso a internet.
- Evaluación de técnicas de cuantización extrema: el formato `hq31_g16` sirve como caso de estudio para investigadores que comparan calidad visual frente a K-quants de 3 bits y NF4 de 4 bits.
- Generación de imágenes de referencia para documentación técnica o material editorial, controlando la semilla para mantener consistencia entre versiones.
- Integración en herramientas de escritorio con GPU de consumo: al caber en 12 GB de VRAM, permite añadir generación de imágenes a aplicaciones locales sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de rendimiento del motor:

| Metrica | Valor |
|---|---|
| Resolucion | 1024×1024 |
| Pasos de difusion | 8 |
| Tiempo total por imagen (RTX 4070 Ti, 12 GB) | ~10 s |
| Tiempo DiT | 9,1 s |
| Tiempo text encoder | 0,35 s |
| Tiempo VAE | 0,28 s |
| Error L2 de cuantizacion (DiT, `hq31_g16`) | 11-15 % |
| Error L2 de referencia (K-quants 3 bits de llama.cpp) | 15-22 % |

## Requisitos de hardware

- VRAM estimada: el autor confirma funcionamiento en una RTX 4070 Ti de 12 GB; no se han probado tarjetas con menos de 12 GB.
- GPU recomendadas: RTX 4070 Ti (probada); por capacidad de VRAM, deberían ser viables tarjetas de 12 GB o más (RTX 4070, 4080, 4090, A100, H100), aunque no hay pruebas publicadas de estas.
- Cabe en GPU de consumo: sí, al menos en la RTX 4070 Ti de 12 GB.
- Opciones de despliegue: exclusivamente el motor Héctor (C++/CUDA), en la rama `formato-hq31-g16` del repositorio, que aún no está en `main` ni en una release. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato HNF v10 es propietario.
- Latencia y throughput: ~10 s por imagen a 1024×1024 y 8 pasos en RTX 4070 Ti; no se reporta throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hex-community/qwen-image-2512 (esta ficha) | no disponible | no disponible | HNF v10 | Apache 2.0 | Hugging Face, motor Héctor |
| Qwen/Qwen-Image-2512 | no disponible | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face |
| lightx2v/Qwen-Image-2512-Lightning (LoRA) | no disponible | no disponible | LoRA | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- El formato HNF v10 es propietario y solo lo lee el motor Héctor; no es compatible con el ecosistema estándar de difusión (diffusers, ComfyUI, etc.).
- El soporte del formato está en una rama de desarrollo (`formato-hq31-g16`), no en `main` ni en una release, por lo que la API y el código pueden cambiar.
- No se han probado GPUs con menos de 12 GB de VRAM; el comportamiento en tarjetas menores es desconocido.
- La cuantización a 3,75 bits introduce un error L2 del 11-15 % en los pesos del DiT; aunque el autor afirma equivalencia visual con NF4, no hay evaluación objetiva publicada (FID, CLIP score, etc.).
- Al eliminar la torre de visión del text encoder, el modelo no puede procesar imágenes de entrada.
- El modelo pierde la modulación de timestep genérica al precalcularla para los 8 pasos fijos de Lightning; no admite otros números de pasos ni guidance.
- Riesgo de sesgos y alucinaciones visuales heredado del modelo base Qwen-Image-2512; no se documentan en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y documentarse los cambios respecto a los originales.
- No se especifican los idiomas soportados en los prompts; el comportamiento multilingüe depende del text encoder Qwen2.5-VL y no está documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hex-community/qwen-image-2512
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2512
- LoRA Lightning: https://huggingface.co/lightx2v/Qwen-Image-2512-Lightning
- Motor Héctor: https://github.com/andres-agv/Hector-engine-v1.1
