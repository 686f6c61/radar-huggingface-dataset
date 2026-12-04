# iLearn-Lab/NeurIPS26-VGDPO-LLaVA-1.5-13B

## Resumen

VGDPO-LLaVA-1.5-13B es un modelo multimodal vision-lenguaje desarrollado por el grupo iLearn-Lab (Shandong University y Southern University of Science and Technology) que aplica Visual-Guided Direct Preference Optimization (VGDPO) sobre el modelo base LLaVA-1.5-13B de Haotian Liu. El objetivo del trabajo, presentado en NeurIPS 2026 con el titulo "From Squeezing to Grounding: Visual Guided DPO for Multimodal Hallucination Mitigation", es reducir las alucinaciones de los modelos vision-lenguaje mediante un ajuste por preferencias que refuerza el anclaje visual.

La innovacion central es el uso de perturbaciones visuales basadas en mosaicos durante la optimizacion por preferencias, de modo que el modelo aprenda a discriminar entre respuestas que se apoyan en la imagen real y respuestas que no. Opcionalmente incorpora un objetivo de contraste visual. El modelo conserva la arquitectura LLaVA (LLM Llama de 13B con un proyector visual y un codificador CLIP), por lo que es compatible con el ecosistema LLaVA existente.

Es relevante para investigadores que trabajan en fiabilidad de asistentes multimodales: ofrece una receta de alineacion especifica para reducir alucinaciones sin cambiar la arquitectura base. El repositorio es pequeno (25 descargas) y esta pensado como artefacto de investigacion mas que como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA (LLM Llama 13B + proyector MLP + codificador visual CLIP), ajuste DPO guiado visualmente |
| Parametros totales | 13.350.839.296 (~13,35 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de LLaVA-1.5, tipicamente 4096 tokens, no confirmado en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de liuhaotian/llava-v1.5-13b, un transformer multimodal que combina un LLM Llama de 13B con un codificador visual CLIP y un proyector que mapea las caracteristicas visuales al espacio del LLM. Sobre esta base se aplica Visual-Guided Direct Preference Optimization (VGDPO), una variante de DPO en la que las preferencias se construyen utilizando perturbaciones visuales basadas en mosaicos: se generan pares de respuestas y se guia la optimizacion para que el modelo prefiera las que estan ancladas en la evidencia visual de la imagen frente a las que no.

El entrenamiento utiliza el dataset helehan/topic-overwrite segun los metadatos del repositorio. La model card menciona un objetivo opcional de contraste visual, pero no se detallan el numero de tokens de entrenamiento, la composicion exacta del dataset ni los hiperparametros de DPO en la informacion disponible. La innovacion tecnica destacable es el mecanismo de perturbacion visual para fortalecer el grounding, que se presenta como alternativa a enfoques de "squeezing" de informacion visual.

## Capacidades

- Generacion de texto condicionada por imagen (vision-lenguaje) sobre la base de LLaVA-1.5-13B.
- Descripcion de imagenes, respuesta a preguntas visuales (VQA) y dialogos multi-turno con imagen.
- Reduccion esperada de alucinaciones visuales gracias al ajuste VGDPO, segun la motivacion del paper.
- Razonamiento multimodal basico heredado del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (thinking mode, audio): no disponibles.

## Casos de uso

- Investigacion sobre alucinaciones multimodales: sirve como punto de comparacion frente a LLaVA-1.5-13B original para medir el efecto de VGDPO en benchmarks de fidelidad visual.
- Descripcion de imagenes asistida en entornos controlados: el ajuste por preferencias busca que las descripciones se apoyen en la evidencia visual, util en catalogacion de imagenes donde la inventiva es costosa.
- Respuesta a preguntas visuales en dominios tecnicos: para prototipos de VQA donde se prioriza no afirmar detalles ausentes en la imagen.
- Evaluacion de tecnicas de DPO multimodal: reproducible como baseline en experimentos academicos con el codigo publicado en GitHub.
- Generacion de descripciones para accesibilidad: borradores de texto alternativo para imagenes, con revision humana por el riesgo residual de error.
- Analisis de imagenes en pipelines de investigacion: integracion en scripts de evaluacion con el ecosistema LLaVA para estudiar grounding visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas especificas de alucinacion (como POPE o Chair); solo referencia el paper de OpenReview como fuente potencial de resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 27 GB en precision FP16 (13,35B parametros), coherente con el tamano del repo de 26,7 GB; en cuantizacion de 8 bits rondaria 14-15 GB y en 4 bits unos 8-9 GB, aunque no se distribuyen pesos cuantizados oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para FP16; RTX 4090 (24 GB) requiere cuantizacion o descarga parcial.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizacion de 8 o 4 bits; en FP16 no cabe en GPUs de 24 GB.
- Opciones de despliegue: el ecosistema LLaVA (llava, transformers) es la via natural; vLLM y TGI requieren verificar compatibilidad con llava_llama; llama.cpp/Ollama solo si se generan pesos GGUF, no disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VGDPO-LLaVA-1.5-13B (este) | 13,35B | no disponible | LLaVA + DPO guiado visual | Apache 2.0 | Hugging Face (25 descargas) |
| LLaVA-1.5-13B (base) | 13B | 4096 tokens (segun documentacion del base) | LLaVA original | Apache 2.0 (segun el base) | Hugging Face, ampliamente usado |
| VGDPO-LLaVA-1.5-7B | ~7B | no disponible | Misma receta VGDPO, menor tamano | Apache 2.0 (segun repo del autor) | Hugging Face |
| VGDPO-Muffin-13B | 13B | no disponible | VGDPO sobre Muffin | Apache 2.0 (segun repo del autor) | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigacion con muy poca traccion (25 descargas, 0 likes): no hay validacion independiente de su calidad.
- Riesgo de alucinacion residual: aunque VGDPO esta disenado para mitigarla, no se garantiza su eliminacion y no se aportan metricas en la model card.
- Idiomas soportados no documentados; el comportamiento multilingue es incierto.
- Longitud de contexto no confirmada en la informacion proporcionada.
- No se ofrecen pesos cuantizados oficiales; el despliegue eficiente requiere conversion propia.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de LLaVA-1.5-13B conviene verificar las condiciones del modelo base y de los datos de entrenamiento (helehan/topic-overwrite).
- Sesgos conocidos: no documentados; hereda los sesgos del modelo base y del dataset de preferencias.
- Sin garantias de soporte ni mantenimiento por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/iLearn-Lab/NeurIPS26-VGDPO-LLaVA-1.5-13B
- Paper (OpenReview): https://openreview.net/pdf?id=DdP4SoPK7L
- Codigo (GitHub): https://github.com/Liuwq-bit/VGDPO
- Modelo VGDPO-LLaVA-1.5-7B: https://huggingface.co/Tanh01/VGDPO-LLaVA-1.5-7B
- Modelo VGDPO-LLaVA-1.5-13B (repo del autor): https://huggingface.co/Tanh01/VGDPO-LLaVA-1.5-13B
- Modelo VGDPO-Muffin-13B: https://huggingface.co/Tanh01/VGDPO-Muffin-13B
- Modelo base: https://huggingface.co/liuhaotian/llava-v1.5-13b
- Dataset: https://huggingface.co/datasets/helehan/topic-overwrite
