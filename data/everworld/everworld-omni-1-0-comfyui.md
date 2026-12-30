# EverWorld/EverWorld-Omni-1.0-ComfyUI

## Resumen

EverWorld-Omni-1.0-ComfyUI es el paquete de pesos y flujos de trabajo para ComfyUI del modelo generativo multimodal EverWorld-Omni-1.0, desarrollado por EverWorld Games. Se trata de un modelo de difusión de vídeo con audio sincronizado que cubre múltiples modalidades de entrada: texto a vídeo y audio (T2VA), imagen a vídeo y audio (I2VA), referencia a audio-vídeo (reference-to-audio-video) y una modalidad compuesta propia, Compose2VA, que permite combinar un primer plano, referencias de personaje y referencias de voz sobre un único checkpoint.

Este repositorio no contiene el modelo base, sino una distribución orientada a la inferencia local con ComfyUI: un único fichero de pesos por variante, con versiones podadas (pruned), cuantizadas a INT8 con rotación (convrot) y una variante Turbo de pocos pasos, además de cinco flujos JSON listos para usar. El objetivo es claro: hacer viable la generación conjunta de vídeo y audio en GPU de consumo. La versión v1.0.1 reduce el peso a 19,68 GiB, lo que permite que el checkpoint quepa completo en una RTX 5090 de 32 GB de VRAM y recorta más de 12 GB de tráfico de offload en una RTX 4090 de 24 GB.

Es relevante ahora porque unifica en un solo modelo y un solo checkpoint generación de vídeo y audio sincronizados con control de identidad y voz, algo que tradicionalmente requería encadenar modelos separados. El repo acumula más de 101.000 descargas pocos días después de su publicación. La licencia presenta una restricción territorial importante que afecta a usuarios de la UE, Reino Unido, Corea del Sur y Estados Unidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (diffusion-single-file) derivado de MiniMax-H3, con componentes de doble有条件 e incondicional del tipo AdaLN (complejidad dedicada) y cuantización con rotación de pesos |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 con convrot (rotación), FP8, variantes podadas (pruned AdaLN) y Turbo de pocos pasos |
| Idiomas soportados | no disponible |
| Licencia | MiniMax-H3 Community License Agreement (pesos); Apache-2.0 (workflows, SDK y scripts de conversión) |
| Formato de pesos | safetensors single-file para ComfyUI |

## Arquitectura y entrenamiento

EverWorld-Omni-1.0 se describe como un modelo de difusión derivado de MiniMax-H3 (modelo base: EverWorld/EverWorld-Omni-1.0) con capacidad de generar vídeo a 24 fps y audio estéreo a 32 kHz de forma sincronizada. La distribución para ComfyUI se apoya en un único checkpoint que integra las ramas de acondicionamiento: guías de primer y último plano (frame_idx), referencias de imagen de personaje y referencias de audio de voz.

La optimización técnica principal de esta versión es la poda de las proyecciones AdaLN, junto con cuantización INT8 con rotación de pesos (convrot), que reduce el checkpoint a 19,68 GiB. Existen dos ramas de pesos: Turbo (6 pasos) y Base (50 pasos). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de ajuste tipo RLHF o DPO.

## Capacidades

- Generación de texto a vídeo y audio sincronizados (T2VA).
- Generación de imagen a vídeo y audio (I2VA).
- Generación a partir de imagen y texto (image-text-to-video).
- Generación de referencia a audio-vídeo (reference-to-audio-video): casting de personajes y voces desde imágenes y audios de referencia.
- Modalidad Compose2VA: combina primer plano, referencias de personaje, referencia de voz y último plano opcional en un mismo checkpoint.
- Audio sincronizado: pista estéreo a 32 kHz generada junto al vídeo, sincronizada con la acción.
- Vídeo a 24 fps.
- Anclaje de cámara y de escena mediante primer plano y último plano (frame_idx=0 y frame_idx=-1).
- Ejecución en pocos pasos con la variante Turbo (6 pasos frente a 50 del Base).
- Integración con ComfyUI mediante nodos (MiniMaxH3AddGuide, MiniMaxH3ReferenceToVideo) y flujos JSON.
- No se describen capacidades de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Producción de cortometrajes y piezas publicitarias: el modelo genera vídeo de 24 fps con audio estéreo en una sola pasada, por lo que puede sustituir la línea de trabajo separada de generación de vídeo y sincronización de audio en proyectos de animación o anuncios cortos.
- Creación de personajes consistentes en varios planos: Compose2VA permite fijar un primer plano y mantener la identidad de un personaje mediante una imagen de referencia, lo que sirve para series o vídeos donde el mismo personaje debe aparecer en distintas tomas.
- Doblaje y casting de voz automatizado: la referencia de audio (por ejemplo, mediante la etiqueta de referencia de audio) permite asignar una voz concreta a un personaje y generar vídeo con esa voz sincronizada, útil en prototipado de doblaje o en generación de contenido localizado.
- Prototipado rápido de storyboards animados: con T2VA y la variante Turbo de 6 pasos se pueden iterar ideas de plano en pocos pasos, manteniendo el Base de 50 pasos para las versiones finales.
- Generación de contenido para redes sociales: vídeos cortos de alta tasa de fotogramas con sonido y control de encuadre, ejecutables en una GPU consumer de 24 o 32 GB sin infraestructura en la nube.
- Investigación sobre generación conjunta de audio y vídeo: la disponibilidad de pesos cuantizados y flujos abiertos facilita reproducir y comparar métodos de condicionamiento compuesto (Compose2VA), evaluando cómo los distintos tipos de guía influyen en la coherencia del resultado.
- Integración en pipelines creativos con ComfyUI: artistas y estudiantes pueden cargar los JSON de referencia y modificar nodos de guía (primer plano, último plano, voz) sin escribir código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los checkpoints podados INT8 (Turbo y Base) ocupan 19,68 GiB cada uno; la documentación indica 19,64 GiB residentes en una RTX 5090 de 32 GB.
- GPU recomendadas: RTX 5090 (32 GB) para ejecutar el checkpoint completo residente; RTX 4090 (24 GB) con offload (la versión v1.0.1 recorta más de 12 GB de tráfico de offload respecto a versiones anteriores).
- Cabe en GPU consumer de gama alta (RTX 4090/5090) grâce a las variantes pruned INT8; no está documentado el comportamiento en GPUs con menos de 24 GB.
- Opciones de despliegue: ComfyUI con los flujos JSON incluidos en el repositorio, además del SDK y los scripts de conversión (licencia Apache-2.0). No hay mención de vLLM, llama.cpp, Ollama o TGI, al tratarse de un modelo de difusión más que de un LLM.
- Latencia y throughput estimados: no disponibles de forma numérica; se ofrece la elección entre 6 pasos (Turbo) y 50 pasos (Base) como control principal de coste computacional.

## Comparativa con modelos similares

| Modelo | Tipo | Pesos en ComfyUI | Variante pocos pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EverWorld-Omni-1.0-ComfyUI | Difusión vídeo+audio, derivado de MiniMax-H3 | Sí, single-file INT8 (19,68 GiB) | Sí (Turbo 6 pasos) | MiniMax-H3 Community (excluye UE/UK/KR/USA) | Hugging Face y GitHub |
| MiniMax-H3 | Modelo base de difusión vídeo+audio | Base original | No documentado aquí | MiniMax-H3 Community | Hugging Face (MiniMaxAI) |
| Alternativas de vídeo+audio de código abierto | Difusión / generadores separados | No disponible | No disponible | No disponible | No disponible |

La información proporcionada solo permite comparar EverWorld-Omni-1.0-ComfyUI con su propio modelo base MiniMax-H3. No se detallan otros modelos comparables.

## Limitaciones y advertencias

- Restricción territorial de licencia: los pesos son un derivado de MiniMax-H3 bajo la MiniMax-H3 Community License Agreement. El territorio aplicable excluye la UE, Reino Unido, República de Corea y Estados Unidos. Al descargar los pesos el usuario confirma encontrarse en el territorio aplicable; los visitantes de las zonas excluidas deben usar la demo alojada o solicitar licencia comercial a MiniMax o a un distribuidor autorizado.
- Licencia dual: solo los flujos JSON, el SDK y los scripts de conversión se publican bajo Apache-2.0; los pesos quedan sujetos a la licencia comunitaria.
- Riesgo de alucinación y artefactos: al ser un modelo de difusión de vídeo y audio, no está orientado a respuestas factuales, y no se documentan tasas de fidelidad de identidad ni de sincronía de audio.
- Limitaciones de idioma: el repositorio no especifica los idiomas soportados; la ficha de HF indica "no disponibles".
- Consumo de VRAM: aunque las variantes podadas caben en 24–32 GB, la generación de vídeo de alta resolución puede requerir offload adicional y no se detallan requisitos para resoluciones específicas.
- Dependencia de un flujo cerrado: el uso en ComfyUI impone la versión del entorno; la regla de etiquetas de referencia (por ejemplo, la numeración de referencias de imagen) es específica de los nodos y difiere entre la CLI y ComfyUI.
- Los vídeos de la model card ("film de 90 segundos") son generados por IA; no deben interpretarse como resultados verificados ni como features presentes en el modelo si la model card distingue entre hoja de ruta y funcionalidad actual.

## Enlaces

- [Repositorio en Hugging Face (EverWorld-Omni-1.0-ComfyUI)](https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI)
- [Modelo base en Hugging Face](https://huggingface.co/EverWorld/EverWorld-Omni-1.0)
- [MiniMax-H3 en Hugging Face](https://huggingface.co/MiniMaxAI/MiniMax-H3)
- [Licencia (LICENSE)](https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI/blob/main/LICENSE)
- [NOTICE de licencia](https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI/blob/main/NOTICE)
- [Flujo JSON Compose2VA](https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI/resolve/main/workflows/everworld_omni_compose2va.json?download=true)
- [Flujo JSON T2VA](https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI/resolve/main/workflows/everworld_omni_t2va.json?download=true)
- [Pesos Turbo podados INT8 (19,68 GiB)](https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI/resolve/main/diffusion_models/everworld_omni_1.0_turbo_pruned_int8_convrot.safetensors)
- [Pesos Base podados INT8 (19,68 GiB)](https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI/resolve/main/diffusion_models/everworld_omni_1.0_pruned_int8_convrot.safetensors)
- [Demo Space](https://huggingface.co/spaces/hugging-apps/everworld-omni-1-0)
- [Repositorio GitHub](https://github.com/everworld-games/EverWorld-Omni)
- [Proyecto y reproductor](https://everworld.games/en/omni/#film)
- [Dataset MultiRef-Compass](https://huggingface.co/datasets/zxhhhhhh/MultiRef-Compass)
