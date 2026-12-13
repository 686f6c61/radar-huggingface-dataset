# ibyteohdear/10Eros_Max_raw_v1.0_ref2va

## Resumen

10Eros_Max_raw_v1.0_ref2va es un modelo de generación de vídeo (texto-a-vídeo, imagen-a-vídeo y audio-vídeo) publicado en Hugging Face por el usuario ibyteohdear. Se trata de un ajuste fino (finetune) del modelo multimodalart/MiniMax-H3-Pruned, que a su vez deriva de la familia MiniMax-H3. El modelo se distribuye en formato diffusers y está pensado para la generación de clips de vídeo con audio asociado, con un enfoque declarado "not-for-all-audiences" (contenido para adultos).

El repositorio contiene aproximadamente 20.111 millones de parámetros en pesos safetensors (unos 20,1 mil millones), con un tamaño total de repo de 40,2 GB. La model card incluye principalmente código de inferencia (Gradio, diffusers, torchao, Qwen3-VL como codificador de texto) más que documentación técnica descriptiva, lo que limita la información disponible sobre entrenamiento y evaluación.

La relevancia de este modelo es acotada: se trata de un finetune comunitario sin benchmarks publicados, sin licencia declarada y con un pipeline orientado a contenido para adultos. Es útil para quien busque un modelo de generación de vídeo con audio basado en la arquitectura MiniMax-H3, pero no debe considerarse una referencia técnica ni un modelo listo para producción sin una evaluación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión (diffusers) basada en MiniMax-H3; codificador de texto Qwen3-VL |
| Parámetros totales | 20.111.462.920 (~20,1 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | El código de la model card menciona Int8WeightOnlyConfig y Float8WeightOnlyConfig (torchao); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato diffusers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de difusión de MiniMax-H3, un modelo de generación de vídeo con audio integrado. El pipeline de diffusers emplea un VAE de vídeo (AutoencoderKLMiniMaxH3) y un VAE de audio (AutoencoderKLMiniMaxH3Audio), junto con un codificador de texto basado en Qwen3-VL (en la configuración por defecto, ibyteohdear/qwen3_vl_32b_bnb_nf4). El código de la model card muestra pasos modulares de preparación de latentes, layout, timesteps, denoising y decodificación, lo que confirma un pipeline de difusión multimodal con audio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF/DPO. El modelo es un finetune de multimodalart/MiniMax-H3-Pruned, presumiblemente sobre el modelo base podado, pero el autor no documenta el proceso de ajuste, los datos utilizados ni las innovaciones técnicas introducidas. El código de la model card incluye un wrapper ClipProj (proyección de CLIP) opcional para condicionamiento adicional, pero no se detalla su función en la generación.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de imagen (image-to-video), tal como declara el pipeline.
- Generación de audio-vídeo (audio-video), según las etiquetas del repositorio.
- Condicionamiento mediante codificador de texto Qwen3-VL, lo que permite prompts textuales descriptivos.
- Soporte de cuantización Int8 y Float8 mediante torchao para reducir requisitos de memoria.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües específicas.
- No se documenta un modo "thinking" ni etiquetas think.

## Casos de uso

- Generación de clips de vídeo con audio para prototipado creativo: el modelo permite generar vídeos cortos a partir de un prompt textual, útil para explorar ideas visuales antes de una producción mayor.
- Imagen-a-vídeo para animación de ilustraciones: dado un fotograma inicial, el modelo puede animarlo, lo que sirve para dar vida a arte conceptual o storyboards.
- Creación de contenido audiovisual para adultos: el modelo está etiquetado como "not-for-all-audiences" y su finetune parece orientado a este nicho; se usaría en plataformas de contenido para adultos con las debidas advertencias legales.
- Generación de audio sincronizado con vídeo: el pipeline incluye VAE de audio, lo que permite producir clips con pista sonora asociada para demos o vídeos musicales cortos.
- Investigación en difusión multimodal: el modelo sirve como base para estudiar la generación conjunta de vídeo y audio en la arquitectura MiniMax-H3, especialmente con las variantes de cuantización torchao.
- Pruebas de despliegue en Spaces de Hugging Face: el código de la model card está adaptado a Spaces (decorador zero-GPU, gestión de memoria), lo que facilita montar demos interactivas con Gradio.
- Evaluación comparativa de finetunes comunitarios: útil para investigadores que quieran medir el impacto de finetunes sobre el modelo base podado en tareas de generación de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con ~20,1 mil millones de parámetros, en bf16 se requerirían aproximadamente 40 GB solo para pesos, más memoria para activaciones y VAEs; con cuantización Int8 o Float8 (torchao) podría reducirse a unos 20-25 GB, aunque no se documenta una cifra exacta.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar A100 80 GB o H100 para bf16; GPUs consumer como RTX 4090 (24 GB) solo serían viables con cuantización agresiva y posiblemente offloading.
- ¿Cabe en GPU consumer? No disponible de forma confirmada; con cuantización Int8/Float8 podría intentarse en RTX 4090 o RTX 3090, pero sin garantías documentadas.
- Opciones de despliegue: diffusers (pipeline modular MiniMax-H3), Gradio (según el código de la model card), torchao para cuantización. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| 10Eros_Max_raw_v1.0_ref2va | ~20,1 mil millones | no disponible | no disponible | Hugging Face (630 descargas) |
| multimodalart/MiniMax-H3-Pruned (base) | no disponible | no disponible | no disponible | Hugging Face |
| MiniMax-H3 (familia original) | no disponible | no disponible | no disponible | no disponible en la información |

No se dispone de datos de rendimiento ni de otros modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Contenido para adultos: el modelo está etiquetado como "not-for-all-audiences"; su uso conlleva implicaciones legales y éticas según la jurisdicción.
- Licencia no declarada: no se especifica licencia, lo que impide determinar si el uso comercial está permitido; en producción esto es un riesgo legal grave.
- Sin benchmarks: no hay métricas publicadas de calidad, fidelidad prompt-vídeo ni sincronización audio-vídeo.
- Documentación escasa: la model card contiene sobre todo código, no información sobre entrenamiento, sesgos o limitaciones.
- Riesgo de alucinación visual: como modelo generativo de difusión, puede producir artefactos, incoherencias temporales o contenido no solicitado.
- Idiomas no documentados: se desconoce el soporte multilingüe de los prompts.
- Dependencia de Qwen3-VL: el pipeline por defecto usa un codificador de texto externo (ibyteohdear/qwen3_vl_32b_bnb_nf4), lo que añade requisitos de memoria y complejidad de despliegue.
- Sin garantías de producción: al ser un finetune comunitario sin evaluación, no se recomienda su uso en entornos productivos sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibyteohdear/10Eros_Max_raw_v1.0_ref2va
- Modelo base: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
- Codificador de texto por defecto: https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4
- Repositorio ClipProj (referenciado en el código): https://huggingface.co/NicoLab28/ClipProj-MiniMax-H3
- Qwen3-VL 8B alternativo (referenciado en el código): https://huggingface.co/prithivMLmods/Qwen3-VL-8B-Instruct-c_abliterated-v3
- Qwen3-VL 4B alternativo (referenciado en el código): https://huggingface.co/prithivMLmods/Qwen3-VL-4B-Instruct-c_abliterated-v2
