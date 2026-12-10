# dlwj/inkmorph-ltx2b-lora-v3

## Resumen

InkMorph v3 es un adaptador LoRA de rango 16 diseñado para el modelo de vídeo Lightricks/LTX-Video (variante ltxv-2b-0.9.6-distilled-04-25), desarrollado por el usuario dlwj. Su función es transformar caligrafía manuscrita en inglés o chino en bocetos editoriales a pluma fina mediante un morphing orgánico animado, partiendo de una imagen inicial (el texto manuscrito) y una imagen final (el boceto objetivo). El adaptador se aplica sobre las capas de atención del transformer del modelo base.

El LoRA es extremadamente compacto: 7,34 millones de parámetros (28,03 MiB) con rango 16 y alpha 16. Se ha destilado con guiado CFG para funcionar en solo 8 pasos de denoising con CFG=1.0, lo que reduce drásticamente el coste de inferencia (1,74–1,91 s por clip de 25 fotogramas en una NVIDIA L4). El repositorio incluye además embeddings de prompt T5 precalculados para poder ejecutar la inferencia sin el codificador de texto, ahorrando unos 10 GB de VRAM.

Es relevante ahora porque demuestra que es posible obtener animaciones de morphing caligráfico de alta calidad con un adaptador de menos de 30 MiB sobre un modelo de vídeo destilado, con un consumo de VRAM de 5,92 GiB en BF16, lo que lo hace viable en GPU de consumo. La versión v3 se centra en la destilación CFG y la estabilidad temporal mediante subsampling de 25 a 17 fotogramas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16, alpha 16) sobre capas de atención del transformer de LTX-Video 2B |
| Parametros totales | 7,34 M (28,03 MiB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vídeo; 25 fotogramas por clip, 4 planos latentes VAE causales) |
| Tipos de cuantizacion | BF16 (inferencia pura); no se documentan otras cuantizaciones |
| Idiomas soportados | en, zh (caligrafía manuscrita inglesa y china) |
| Licencia | Apache-2.0 para el adaptador, sujeta a la LTX-Video Open Weights License del modelo base |
| Formato de pesos | safetensors (adapter_model.safetensors, t5_prompt_embeds_v3.safetensors) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre las capas de atención del transformer de LTX-Video 2B (ltxv-2b-0.9.6-distilled-04-25). Se entrenó sobre el dataset dlwj/inkmorph-freehand-dataset-v3, compuesto por 2.666 clips de caligramas de escritura manual real a 25 fotogramas nativos. La innovación principal es la destilación guiada por CFG (experimento EXP-082): partiendo de un LoRA profesor (lora_dev, EXP-081) entrenado con CFG, se destila al estudiante mediante velocidad guiada en FP32 con v_g = v_u + 3,0 * (v_c - v_u), manteniendo anclas en el fotograma 0 (caligrafía) y el fotograma 24 (boceto objetivo) en ambas ramas, combinando 0,5 * L_CFG + 0,5 * L_interval con una ODE guiada de 3 subpasos sobre estados de rollout 50/50 profesor/estudiante.

El resultado es un estudiante que genera en 8 pasos con CFG=1.0. Para evitar saltos de transición a mitad del clip, se genera a 25 fotogramas (4 planos latentes VAE causales) y se subsamplea a 17 fotogramas mediante 3D-RoPE temporal, sin coste de reentrenamiento. Es requisito configurar el FlowMatchEulerDiscreteScheduler con use_dynamic_shifting=False, shift=1.0 y shift_terminal=None; los valores por defecto de Diffusers corrompen el schedule de sigma destilado de 8 pasos.

## Capacidades

- Morphing animado de caligrafía manuscrita (inglés y chino) a boceto editorial a pluma fina.
- Generación image-to-video con anclaje de primer y último fotograma (first-last-frame).
- Inferencia en 8 pasos de denoising con CFG=1.0 gracias a la destilación.
- Ejecución sin codificador de texto T5 mediante embeddings de prompt precalculados.
- Soporte bilingüe limitado a inglés y chino en la caligrafía de entrada.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio.

## Casos de uso

- Animación de logotipos caligráficos: a partir de una imagen de texto manuscrito y un boceto objetivo, generar un clip de morphing para intros de marca o cabeceras editoriales, aprovechando el anclaje first-last-frame.
- Contenido editorial animado: producir transiciones de titular a ilustración a pluma fina para artículos o revistas digitales, con clips de 25 fotogramas generados en menos de 2 s en L4.
- Demos interactivas en ZeroGPU: el Space dlwj/inkmorph-v3 permite probar el morphing en vivo, adecuado para portfolios o demostraciones de investigación.
- Prototipado rápido de storyboards: convertir bocetos de texto en animaciones de transición para previsualización de secuencias, gracias al bajo consumo de VRAM (5,92 GiB en BF16).
- Educación caligráfica: ilustrar la evolución de una palabra manuscrita hacia una representación gráfica estilizada, con soporte para caracteres chinos.
- Investigación en destilación de difusión: el adaptador y sus experimentos (EXP-081, EXP-082) sirven como referencia reproducible de destilación guiada por CFG con LoRA de bajo rango sobre modelos de vídeo.

## Benchmarks y rendimiento

Evaluación sobre 12 morphs de caligrafía real no vista (EN + ZH) con protocolo de subsampling temporal 25f -> 17f:

| Metrica | Valor |
|---|---|
| Tasa de morphing orgánico visual (pass rate) | 11 / 12 |
| L1 mediano de primer plano en fotograma medio | 0,1774 |
| Ratio de visibilidad temprana de tinta | 0,712 (umbral anti-colapso >= 0,70) |
| Salto máximo entre fotogramas | 0,1137 |
| VRAM (BF16 en NVIDIA L4) | 5,92 GiB |
| Tiempo por clip de 25 fotogramas, 8 pasos | 1,74–1,91 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al tratarse de un modelo de vídeo.

## Requisitos de hardware

- VRAM estimada: 5,92 GiB en BF16 para inferencia con el LoRA destilado y embeddings T5 precalculados (sin codificador de texto).
- GPU recomendadas: NVIDIA L4 (referencia medida), A100, H100 para mayor throughput; RTX 4090 viable por VRAM.
- Cabe en GPU de consumo: sí, con al menos 6–8 GiB de VRAM en BF16; modelos como RTX 3060 12 GB o superiores son suficientes.
- Opciones de despliegue: Diffusers (LTXConditionPipeline), Space ZeroGPU (dlwj/inkmorph-v3); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a vídeo).
- Latencia y throughput: 1,74–1,91 s por clip de 25 fotogramas y 8 pasos en L4; no se documentan cifras para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InkMorph v3 (este) | 7,34 M (LoRA) | 25 fotogramas | 11/12 pass rate, 1,74–1,91 s en L4 | Apache-2.0 + LTX-Video OWL | Hugging Face |
| LTX-Video 2B base | 2 B | no disponible | no disponible | LTX-Video OWL | Hugging Face |
| InkMorph v4 (OCR Qwen2.5-VL-3B LoRA) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparables con otras alternativas de morphing caligráfico en la información proporcionada.

## Limitaciones y advertencias

- Ámbito muy restringido: solo caligrafía manuscrita en inglés y chino; no es un modelo general de vídeo.
- Riesgo de colapso de tinta (fade-out) si no se respeta el schedule destilado de 8 pasos y el umbral anti-colapso; la métrica de visibilidad temprana (0,712) está cerca del límite (0,70).
- Requiere configuración exacta del scheduler (shift_terminal=None); los valores por defecto de Diffusers corrompen el sigma schedule.
- Dependencia de embeddings T5 precalculados: limita la variación de prompts a los precalculados si se ejecuta sin codificador de texto.
- Licencia del adaptador Apache-2.0 pero sujeta a la LTX-Video Open Weights License del modelo base; revisar restricciones de uso comercial del base antes de producción.
- Sin datos publicados sobre sesgos, alucinación o robustez fuera del dominio de caligrafía evaluado.
- Repositorio con 0 descargas y 0 likes; sin validación comunitaria externa.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/dlwj/inkmorph-ltx2b-lora-v3
- Modelo base: https://huggingface.co/Lightricks/LTX-Video
- Licencia del modelo base: https://huggingface.co/Lightricks/LTX-Video/blob/main/License
- Space en vivo: https://huggingface.co/spaces/dlwj/inkmorph-v3
- LoRA OCR etapa 1: https://huggingface.co/dlwj/inkmorph-ocr-qwen25vl-3b-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/dlwj/inkmorph-freehand-dataset-v3
- Hojas de evaluación: https://huggingface.co/datasets/dlwj/inkmorph-v3-evals
