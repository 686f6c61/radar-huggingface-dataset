# iLearn-Lab/NeurIPS26-VGDPO-LLaVA-1.5-7B

## Resumen

VGDPO-LLaVA-1.5-7B es un modelo multimodal vision-lenguaje resultado de aplicar el framework Visual-Guided Direct Preference Optimization (VGDPO) sobre el checkpoint LLaVA-1.5-7B de Haotian Liu. Lo publica el grupo iLearn-Lab (Shandong University y Southern University of Science and Technology) como artefacto asociado al paper "From Squeezing to Grounding: Visual Guided DPO for Multimodal Hallucination Mitigation", aceptado en NeurIPS 2026. El objetivo central es reducir las alucinaciones visuales en modelos multimodales mediante optimizacion de preferencias guiada visualmente.

La innovacion del trabajo reside en el uso de perturbaciones visuales basadas en mosaicos para reforzar el grounding visual durante el entrenamiento DPO, con un objetivo opcional de contraste visual. El modelo hereda la arquitectura LLaVA-1.5 (Vicuna-7B como base de lenguaje mas un proyector MLP y un encoder CLIP ViT-L/14-336), con 7.062.902.784 parametros totales y pesos en safetensors.

Es relevante para investigadores que trabajan en mitigacion de alucinaciones multimodales y para desarrolladores que necesitan un VLM de 7B afinado especificamente contra respuestas no fundamentadas en la imagen. La licencia Apache-2.0 y su compatibilidad directa con el ecosistema LLaVA facilitan su evaluacion e integracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA (llava_llama): encoder visual CLIP ViT-L/14-336 + proyector MLP + LLM Vicuna-7B |
| Parametros totales | 7.062.902.784 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (LLaVA-1.5 base: 4096 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (formato safetensors, sin GGUF publicado) |
| Idiomas soportados | no disponible en la informacion proporcionada (el base LLaVA-1.5 esta entrenado principalmente en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de LLaVA-1.5-7B, una arquitectura de tipo transformer multimodal que conecta un encoder visual CLIP ViT-L/14-336 con un LLM Vicuna-7B mediante un proyector lineal/MLP de dos capas. Sobre este checkpoint se aplica VGDPO, una variante de Direct Preference Optimization en la que las preferencias se construyen con perturbaciones visuales en forma de mosaico (mosaic-based visual perturbations). El objetivo es que el modelo aprenda a apoyarse en la evidencia visual real de la imagen y no en sesgos linguisticos o priors del texto.

El framework admite ademas un objetivo opcional de contraste visual que refuerza la separacion entre respuestas fundamentadas y respuestas alucinadas. El dataset de preferencias utilizado es helehan/topic-overwrite, segun los metadatos del repositorio. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas adicionales de RLHF o SFT mas alla del DPO.

## Capacidades

- Generacion de texto condicionada por imagen (image captioning, descripcion detallada, resumen visual).
- Respuesta a preguntas visuales (VQA) de un solo turno y multi-turno.
- Razonamiento visual basico sobre objetos, atributos, relaciones espaciales y escenas.
- Mitigacion de alucinaciones visuales: el entrenamiento VGDPO esta disenado para reducir afirmaciones no respaldadas por la imagen.
- Conversacion multimodal en formato LLaVA (prompt con tokens de imagen intercalados en el texto).
- Capacidad de OCR y lectura de texto en imagenes heredada del base LLaVA-1.5 (rendimiento limitado, no es un modelo especializado).
- Soporte de tool calling / function calling: no disponible de forma nativa en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no documentado; el modelo no incorpora modo thinking explicito.
- Capacidades multilingues: no documentadas; el base LLaVA-1.5 esta orientado al ingles.

## Casos de uso

- Moderacion de contenido visual asistida: el modelo puede describir y clasificar imagenes en pipelines de revision, y su entrenamiento anti-alucinacion reduce falsos positivos derivados de inventar objetos no presentes.
- Accesibilidad: generacion de descripciones alternativas (alt text) para imagenes web o documentos, con menor riesgo de incluir elementos inexistentes que un VLM generico.
- Documentacion tecnica con capturas: interpretacion de diagramas y capturas de pantalla en flujos de soporte, apoyandose en el grounding visual reforzado para citar solo lo visible.
- Investigacion en alucinacion multimodal: servir como checkpoint de referencia para comparar tecnicas DPO en benchmarks como POPE, CHAIR o AMBER.
- Asistencia en inspeccion visual de inventario o catalogo: verificacion de atributos de producto a partir de fotografias, donde la fidelidad a la imagen es critica.
- Prototipado de asistentes visuales en local: al ser un modelo de 7B en safetensors y licencia Apache-2.0, se puede desplegar en una sola GPU consumer para demos y pruebas de concepto.
- Evaluacion de pipelines DPO: integracion como baseline afinado para medir el impacto de perturbaciones visuales en la fundamentacion de respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 14-16 GB para pesos mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion 8 bits: en torno a 8-9 GB; en 4 bits: aproximadamente 5-6 GB (estimaciones teoricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion a gran escala; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia FP16 comoda.
- GPU consumer: cabe en RTX 4090, RTX 3090 y, con cuantizacion, en GPUs de 8-12 GB como RTX 4070 o RTX 3060 12 GB.
- Opciones de despliegue: transformers con el codigo de LLaVA, vLLM (soporte LLaVA), TGI y llama.cpp/ollama solo si se genera una conversion GGUF (no publicada en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VGDPO-LLaVA-1.5-7B | 7,06 B | no disponible (base 4096) | VLM con DPO guiado visualmente | Apache-2.0 | Hugging Face (iLearn-Lab) |
| LLaVA-1.5-7B | 7,06 B | 4096 | VLM base con SFT | Apache-2.0 (con condiciones del base) | Hugging Face (liuhaotian) |
| VGDPO-LLaVA-1.5-13B | ~13 B | no disponible | Misma tecnica VGDPO, escala mayor | Apache-2.0 | Hugging Face (Tanh01) |
| VGDPO-Muffin-13B | ~13 B | no disponible | VGDPO sobre Muffin | Apache-2.0 | Hugging Face (Tanh01) |

## Limitaciones y advertencias

- El checkpoint se publica como artefacto de investigacion (NeurIPS 2026); no hay evidencia de evaluacion en produccion ni benchmarks publicados en la informacion disponible.
- Riesgo de alucinacion reducido pero no eliminado: VGDPO mitiga, no garantiza, la fundamentacion visual.
- Idiomas: no se documenta soporte multilingue; el base LLaVA-1.5 esta orientado al ingles, por lo que el rendimiento en castellano puede degradarse.
- Contexto limitado a 4096 tokens en la arquitectura base, insuficiente para conversaciones muy largas o documentos extensos.
- Sin soporte documentado de tool calling ni de modo thinking, lo que limita su uso en agentes complejos.
- El modelo hereda sesgos del dataset de preentrenamiento de Vicuna/LLaVA y del dataset de preferencias helehan/topic-overwrite.
- Licencia Apache-2.0 en este checkpoint, pero conviene revisar las condiciones del base LLaVA-1.5 y de los datos de entrenamiento antes de un uso comercial.
- Repositorio con muy pocas descargas (20) y sin likes: soporte comunitario practicamente nulo.
- No se publican pesos GGUF ni scripts de cuantizacion; el despliegue en CPU o GPUs pequenas requiere conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/iLearn-Lab/NeurIPS26-VGDPO-LLaVA-1.5-7B
- Paper (OpenReview): https://openreview.net/pdf?id=DdP4SoPK7L
- Codigo: https://github.com/Liuwq-bit/VGDPO
- Checkpoint 13B: https://huggingface.co/Tanh01/VGDPO-LLaVA-1.5-13B
- Checkpoint Muffin 13B: https://huggingface.co/Tanh01/VGDPO-Muffin-13B
- Modelo base: https://huggingface.co/liuhaotian/llava-v1.5-7b
- Dataset de preferencias: https://huggingface.co/datasets/helehan/topic-overwrite
