# beardedTechExec/MiniMax-H3

## Resumen

MiniMax-H3 es un modelo de generación de vídeo y audio (video-audio generation) desarrollado originalmente por MiniMaxAI. Este repositorio concreto, publicado por el usuario beardedTechExec, no contiene el modelo original en su formato de entrenamiento, sino un **repackaging de pesos en archivos únicos (single-file) para ComfyUI**, con múltiples cuantizaciones y formatos listos para su uso en flujos de trabajo de difusión. Es, por tanto, una distribución práctica orientada a la inferencia local, no un modelo nuevo.

El modelo base es de tipo difusión (diffusion) para generación de vídeo, y emplea un text encoder basado en Qwen3-VL-32B (cuantizado en este repo como `nvfp4_awq`, `int8_convrot` o `bf16`). El pipeline admite tres modos principales: texto a vídeo (T2V), imagen a vídeo (I2V) y referencia a vídeo (R2V), además de variantes "Pika H3 Flex" para referencia a vídeo con audio. Incluye VAEs separados para vídeo y audio, lo que indica que el modelo genera también pistas de audio sincronizadas.

Su relevancia actual radica en que facilita el despliegue de un modelo de generación de vídeo de gran tamano (el repositorio ocupa 534,7 GB) en ComfyUI, con cuantizaciones que reducen los requisitos de VRAM y LoRAs de destilación (turbo, 4 y 8 pasos) para acelerar la inferencia. No obstante, la información disponible sobre arquitectura, entrenamiento y benchmarks es muy limitada, ya que la model card se centra en la instalación de archivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para generación de vídeo y audio (detalles de la red no disponibles); text encoder Qwen3-VL-32B |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, int8_convrot, fp8_scaled, w6a8 (pruned), nvfp4_awq (text encoder) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo de difusión (tipo de backbone, número de parámetros, mecanismo de atención, etc.). Lo que sí se deduce de los archivos es que se trata de un modelo de difusión con dos VAEs diferenciados (vídeo y audio), lo que sugiere una generación conjunta de vídeo y audio. El text encoder es Qwen3-VL-32B, un modelo de lenguaje y visión de 32 mil millones de parámetros, lo que aporta comprensión multimodal de las instrucciones.

El repositorio incluye variantes "pruned" (podadas), lo que indica que se han eliminado pesos para reducir tamano, y LoRAs de destilación turbo (4 y 8 pasos) que permiten reducir el número de pasos de muestreo. También se incluye un ControlNet Union ("Fun Controlnet Union") para control estructural de la generación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto (T2V): crea clips de vídeo desde una descripción textual.
- Generación de vídeo a partir de imagen (I2V): anima una imagen de entrada.
- Generación de vídeo a partir de referencias (R2V): utiliza imágenes o vídeos de referencia para guiar el resultado.
- Generación de audio sincronizado: el VAE de audio indica que el modelo produce pistas de audio junto al vídeo.
- Control estructural mediante ControlNet Union (pose, profundidad, etc., según el modelo Fun).
- Aceleración mediante LoRAs turbo de 4 y 8 pasos, que reducen el coste computacional de la inferencia.
- Uso de embeddings textuales predefinidos (efectos como "art is explosion", "blooming flowers", "bullet time", etc.) para estilizar la generación.
- Integración nativa con ComfyUI mediante flujos de trabajo predefinidos.
- No se dispone de información sobre tool calling, agentes o razonamiento multi-paso, ya que es un modelo generativo de medios, no un LLM conversacional.

## Casos de uso

- **Creación de contenido para redes sociales**: generar clips cortos a partir de texto o de una imagen fija, usando los flujos T2V o I2V de ComfyUI, con la ventaja de producir vídeo y audio en una sola pasada.
- **Prototipado rápido de storyboards**: convertir guiones o descripciones en vídeos preliminares para presentaciones, aprovechando las LoRAs turbo de 4 pasos para iterar con bajo coste.
- **Animación de imágenes de producto**: usar I2V para animar fotografías de producto y crear vídeos promocionales, con ControlNet para mantener la estructura del objeto.
- **Efectos visuales estilizados**: aplicar los embeddings incluidos (por ejemplo, `embedding:minimaxh3_bullet_time` o `embedding:minimaxh3_fire_breath`) para generar transiciones y efectos concretos en postproducción.
- **Generación de vídeo con audio para doblaje o locución**: el VAE de audio permite obtener una pista sonora sincronizada, útil para maquetas de vídeos narrados.
- **Investigación en generación multimodal**: servir como base para experimentos de difusión vídeo-audio en entornos con ComfyUI, gracias a las múltiples cuantizaciones (int8, fp8, w6a8) que permiten ajustar el equilibrio precisión/VRAM.
- **Control de movimiento con referencia**: el modo R2V y los flujos "Pika H3 Flex" permiten transferir el movimiento o el estilo de un vídeo de referencia a una nueva generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma oficial. El repositorio completo ocupa 534,7 GB, pero la inferencia se realiza cargando solo los archivos necesarios (modelo de difusión + text encoder + VAE + LoRAs). Las variantes `pruned` y las cuantizaciones `int8_convrot`, `fp8_scaled` y `w6a8` reducen el consumo frente a `bf16`.
- **GPU recomendadas**: no disponible. La model card indica que el text encoder `nvfp4` no requiere una GPU Blackwell, y que para los modelos de difusión se prefiere `int8_convrot` si se puede usar PyTorch con CUDA 13.0; en su defecto, `fp8_scaled`.
- **¿Cabe en GPU de consumo?**: no disponible. Dado el tamano del modelo base y del text encoder (Qwen3-VL-32B), es probable que las configuraciones completas en bf16 no quepan en GPU de consumo, pero no hay datos confirmados.
- **Opciones de despliegue**: ComfyUI (formato nativo de este repositorio, con flujos de trabajo oficiales). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión de este tipo.
- **Latencia y throughput**: no disponibles. Las LoRAs turbo de 4 y 8 pasos están pensadas para reducir el número de pasos de muestreo y, por tanto, el tiempo de generación, pero no se aportan cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de generación de vídeo (como otros modelos de difusión de vídeo), por lo que no es posible establecer una comparación rigurosa.

## Limitaciones y advertencias

- **Licencia restrictiva**: se rige por la "minimax-h3-community-license-agreement", cuyos términos completos no se incluyen en la información disponible; es imprescindible revisar el enlace de licencia antes de cualquier uso comercial.
- **Repositorio no oficial**: se trata de un repackaging de terceros (beardedTechExec), no del repositorio oficial de MiniMaxAI; la integridad y el soporte de los pesos dependen del autor de este repo.
- **Información técnica escasa**: no se detallan arquitectura, parámetros, contexto ni idiomas, lo que dificulta evaluar su idoneidad para producción.
- **Riesgo de alucinación visual**: como todo modelo generativo, puede producir contenido incoherente, artefactos o resultados no fieles a la instrucción; requiere revisión humana.
- **Sesgos**: no se documentan sesgos conocidos en la información disponible; cabe esperar los sesgos presentes en los datos de entrenamiento del modelo original y del text encoder.
- **Requisitos de hardware elevados**: el tamano del repositorio (534,7 GB) y el text encoder de 32B implican necesidades de almacenamiento y VRAM considerables; las cuantizaciones mitigan pero no eliminan esta barrera.
- **Dependencia de versiones de software**: el uso de `int8_convrot` requiere PyTorch con CUDA 13.0, lo que puede limitar la compatibilidad con entornos más antiguos.
- **Idiomas no confirmados**: no se especifican los idiomas soportados para las instrucciones de texto.

## Enlaces

- Repositorio de este repackaging: https://huggingface.co/beardedTechExec/MiniMax-H3
- Modelo original: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Variante Turbo: https://huggingface.co/lightx2v/Minimax-h3-Turbo
- ControlNet Union: https://huggingface.co/alibaba-pai/MiniMax-H3-Fun-Controlnet-Union
- Repositorio experimental: https://huggingface.co/Kijai/MiniMax-H3-experimental
- Text encoder cuantizado de origen: https://huggingface.co/cybermotaz/Qwen3-VL-32B-Instruct-NVFP4
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Flujo Image to Video: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_minimax_h3_i2v.json
- Flujo Reference to Video: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_minimax_h3_r2v.json
- Flujo Text to Video: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_minimax_h3_t2v.json
- Flujo Pika H3 Flex Reference to Video: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_pika_h3_flex_ref2va.json
