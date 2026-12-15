# alef-compute/keshta-inkling-2-mini-splash

## Resumen

Keshta · Inkling-2-Mini (Pi-Adapted + Native Vision, Splash MLX) es un paquete de modelo local autocontenido distribuido por el usuario alef-compute en Hugging Face, pensado para ejecutarse en Macs con Apple Silicon mediante el runtime Splash 1.8.0. Deriva de `thinkingmachines/Inkling-2-Mini`, un modelo base de tipo Mixture-of-Experts (MoE), al que se le ha aplicado el LoRA adaptado `harness-hub/Inkling-2-Mini-pi-adapted` (fusionado) y se le ha reincorporado una torre de visión en BF16 para dotarlo de comprensión nativa de imágenes.

El bundle se distribuye en formato MLX con cuantización mixta: los expertos enrutados del MoE están en NVFP4 (4 bits en coma flotante), mientras que las proyecciones de atención, embeddings, router y pesos LoRA fusionados usan cuantización afín de 8 bits con `group_size=64`. Incluye además un modelo borrador de decodificación especulativa (`Inkling-2-Mini-DFlash2` en BF16) y un `manifest.json` con tamaños de archivo deterministas para descargas reanudables.

Su relevancia radica en que empaqueta en un único repositorio de 17,2 GB todo lo necesario para inferencia local multimodal (texto + visión) con decodificación especulativa en hardware Apple, bajo licencia Apache-2.0. No obstante, el repositorio no publica model card detallada fuera de la lista de contenidos, por lo que muchos parámetros técnicos no están disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con torre de visión; formato MLX |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (arquitectura MoE confirmada, sin cifra) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mixta: NVFP4 (4-bit FP) en expertos enrutados; 8-bit afín con `group_size=64` en atención, embeddings, router y LoRA fusionado; BF16 en torre de visión y modelo borrador |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con `manifest.json` de tamaños deterministas |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` sigue una arquitectura Mixture-of-Experts según se deduce de la descripción de "routed MoE experts" cuantizados en NVFP4. Sobre él se ha fusionado el adaptador LoRA `harness-hub/Inkling-2-Mini-pi-adapted` (denominado "Pi-Adapted"), y se le ha reincorporado una torre de visión en BF16 (`model-vision.safetensors`) para habilitar comprensión de imágenes nativa.

El bundle incorpora un modelo borrador de decodificación especulativa, `Inkling-2-Mini-DFlash2`, en precisión BF16, lo que permite acelerar la generación mediante speculative decoding en el runtime Splash. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detalla el mecanismo concreto de la torre de visión ni el proceso de fusión del LoRA.

## Capacidades

- Generación de texto y razonamiento en el modelo base Inkling-2-Mini (capacidades específicas no detalladas en la información disponible).
- Comprensión de imágenes nativa mediante la torre de visión en BF16 reincorporada.
- Decodificación especulativa mediante el modelo borrador DFlash2, orientada a reducir latencia en Apple Silicon.
- Ejecución local autocontenida en Macs con Apple Silicon a través del runtime Splash 1.8.0.
- Descarga reanudable y verificable gracias al `manifest.json` con tamaños de byte deterministas.
- Soporte de tool calling, agentes, modo thinking o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente local multimodal en Mac: el bundle permite ejecutar un modelo con visión y texto completamente en local sobre Apple Silicon, útil para escenarios de privacidad donde no se quieren enviar imágenes ni texto a servicios en la nube.
- Análisis de capturas y documentos en escritorio: la torre de visión en BF16 permite procesar imágenes (capturas de pantalla, fotos de documentos) junto con instrucciones de texto en una sola pasada.
- Generación de texto asistida con baja latencia: el modelo borrador DFlash2 y la decodificación especulativa reducen el tiempo por token en Macs, adecuado para aplicaciones interactivas de escritura o chat.
- Prototipado de aplicaciones MLX: al estar en formato MLX con cuantización mixta, sirve como base para desarrolladores que quieran integrar un MoE multimodal en apps nativas de Apple.
- Investigación sobre cuantización NVFP4 en MoE: el bundle es un caso práctico de cuantización mixta (NVFP4 en expertos + 8-bit afín en el resto) para estudiar el impacto en calidad y memoria.
- Distribución reproducible de modelos: el `manifest.json` con tamaños deterministas facilita pipelines de descarga y verificación en entornos de CI o despliegue local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 17,2 GB en disco; la memoria unificada necesaria para inferencia será del orden de esa cifra más overhead, aunque no se especifica oficialmente.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; el runtime Splash 1.8.0 está orientado a Macs con Apple Silicon.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el formato MLX y el runtime Splash son específicos de Apple Silicon.
- Opciones de despliegue: runtime Splash 1.8.0 (Apple Silicon, MLX). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; se espera mejora por decodificación especulativa con DFlash2, pero sin cifras publicadas.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar con alternativas concretas. El modelo base `thinkingmachines/Inkling-2-Mini` y el adaptador `harness-hub/Inkling-2-Mini-pi-adapted` son los únicos relacionados directamente referenciados; sus parámetros, contexto y benchmarks no están disponibles en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Keshta Inkling-2-Mini Splash MLX | no disponible | no disponible | Apache-2.0 | Hugging Face (MLX) |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | Hugging Face |
| harness-hub/Inkling-2-Mini-pi-adapted | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- La model card es mínima: no documenta contexto, idiomas, parámetros, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad antes de usarlo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de funcionamiento.
- Está restringido al ecosistema Apple Silicon + runtime Splash; no es portable a GPU NVIDIA ni a runtimes estándar como vLLM o llama.cpp.
- La cuantización NVFP4 en los expertos MoE puede degradar la calidad frente al modelo en BF16; no hay evaluación publicada del impacto.
- La torre de visión reincorporada no está documentada en cuanto a su origen, datos de entrenamiento o rendimiento.
- Riesgo de alucinación y sesgos: no evaluados ni documentados.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los modelos base y del adaptador, no detalladas aquí.
- El modelo borrador DFlash2 en BF16 añade peso al bundle (parte de los 17,2 GB) y su beneficio real de latencia no está cuantificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alef-compute/keshta-inkling-2-mini-splash
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador LoRA: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
