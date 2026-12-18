# keochansothea/Z-Image

## Resumen

Z-Image es un modelo fundacional de generación de imágenes texto-a-imagen desarrollado por el equipo Z-Image (Tongyi-MAI, vinculado a Alibaba/Tongyi). Se presenta como un Diffusion Transformer de flujo único (single-stream DiT) diseñado para ofrecer alta calidad visual, diversidad generativa robusta y adherencia precisa al prompt. El checkpoint analizado es un espejo subido por el usuario keochansothea en Hugging Face, con 6.154.908.736 parámetros (aproximadamente 6,15 mil millones) y un tamaño de repositorio de 20,5 GB en formato safetensors.

La relevancia de Z-Image radica en que es la versión base no destilada de la familia, lo que preserva la señal completa de entrenamiento y habilita Classifier-Free Guidance (CFG), negative prompting y ajuste fino mediante LoRA o ControlNet. Frente a su variante Z-Image-Turbo, orientada a velocidad con 8 pasos de inferencia, Z-Image requiere entre 28 y 50 pasos, pero ofrece mayor diversidad, control y capacidad de personalización. Se publica bajo licencia Apache 2.0 y está integrado en la librería diffusers mediante la clase `ZImagePipeline`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer de flujo único (single-stream DiT) |
| Parametros totales | 6.154.908.736 (aproximadamente 6,15 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (checkpoint publicado en safetensors; no se documentan variantes GGUF/FP8 en la información disponible) |
| Idiomas soportados | Inglés (en); el ejemplo de la model card incluye un prompt en chino, pero el idioma declarado oficialmente es inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

Z-Image emplea un Diffusion Transformer de flujo único, una arquitectura que procesa las representaciones de texto e imagen en un único flujo en lugar de mantener ramas separadas de doble flujo. El modelo tiene aproximadamente 6,15 mil millones de parámetros y se distribuye como checkpoint safetensors de 20,5 GB, lo que sugiere pesos en precisión de 16 bits o superior. La model card lo describe como un transformer de capacidad completa y no destilado, pensado como columna vertebral para creadores, investigadores y desarrolladores.

Al no estar destilado, Z-Image conserva la señal completa de entrenamiento y soporta Classifier-Free Guidance con escalas de guía recomendadas entre 3,0 y 5,0, además de negative prompting de alta fidelidad. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; la variante Turbo sí indica uso de RL, pero Z-Image base no. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal. El informe técnico asociado es el preprint arXiv:2511.22699.

## Capacidades

- Generación de imágenes texto-a-imagen en resoluciones de 512×512 hasta 2048×2048, con cualquier relación de aspecto.
- Soporte completo de Classifier-Free Guidance (CFG) con escalas de guía de 3,0 a 5,0.
- Negative prompting robusto para suprimir artefactos y ajustar composiciones.
- Inferencia en 28 a 50 pasos, configurable según el equilibrio calidad/velocidad deseado.
- Cobertura estilística amplia: fotografía hiperrealista, arte digital cinematográfico, anime e ilustraciones estilizadas.
- Alta diversidad de salida entre semillas distintas, con variabilidad en composición, identidad facial e iluminación.
- Base adecuada para ajuste fino con LoRA, condicionamiento estructural (ControlNet) y condicionamiento semántico.
- Soporte de prompts complejos y detallados (la model card incluye un ejemplo en chino con múltiples sujetos y atributos).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad de entrada más allá del texto.

## Casos de uso

- Generación de ilustraciones para editorial y publicidad: el modelo produce imágenes de hasta 2048×2048 con control fino mediante CFG y negative prompting, adecuado para piezas que requieren alta fidelidad al brief y supresión de artefactos concretos.
- Creación de assets para videojuegos y animación: la cobertura estilística (anime, ilustración, arte digital) y la diversidad entre semillas permiten generar variantes de personajes y escenarios para exploración conceptual.
- Ajuste fino con LoRA para estilos de marca: al ser un modelo no destilado, es una base adecuada para entrenar LoRA que capturen estilos corporativos o de autor con pocos datos.
- Control estructural con ControlNet: la naturaleza no destilada y el soporte de CFG lo hacen apto para pipelines de condicionamiento estructural (pose, profundidad, bordes) en flujos de diseño.
- Generación de fotografías de producto y moda: la adherencia al prompt y el control de iluminación y composición permiten generar escenas de producto con atributos detallados, como se muestra en el ejemplo de la model card con dos sujetos y vestuario específico.
- Investigación en generación de imágenes: como modelo fundacional abierto bajo Apache 2.0, sirve de base para experimentos de destilación, muestreo y comparación de técnicas de guía.
- Prototipado rápido de conceptos visuales: la inferencia en 28-50 pasos con resoluciones flexibles permite iterar sobre ideas en entornos de desarrollo con una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint safetensors ocupa 20,5 GB, por lo que en bfloat16 se requiere aproximadamente 20-24 GB de VRAM para cargar los pesos, más overhead de activaciones y del pipeline de diffusers. No se dispone de cifras oficiales de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del checkpoint, GPUs de 24 GB o más (por ejemplo, RTX 4090, A100, H100) son las candidatas razonables, pero no hay confirmación oficial.
- Cabe en consumer GPU: previsiblemente en GPUs de 24 GB como la RTX 4090 en bfloat16; en GPUs de menor VRAM requeriría cuantización o descarga por capas, opciones no documentadas en la información disponible.
- Opciones de despliegue: diffusers con `ZImagePipeline` (requiere instalar diffusers desde el repositorio de GitHub). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión de imagen.
- Latencia y throughput estimados: no disponibles. La model card recomienda 28-50 pasos de inferencia y escalas de guía de 3,0-5,0, pero no publica tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image (este checkpoint) | 6,15 mil millones | 512×512 a 2048×2048 | Sin benchmarks publicados | Apache 2.0 | Hugging Face (espejo keochansothea), Tongyi-MAI, ModelScope |
| Z-Image-Turbo | No disponible | No disponible | Sin benchmarks publicados; la model card indica calidad visual "Very High" con 8 pasos y RL | Apache 2.0 (según la familia) | Hugging Face (Tongyi-MAI), ModelScope |
| Otras alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es con Z-Image-Turbo, variante destilada de la misma familia: Turbo usa 8 pasos, no soporta CFG ni negative prompting, no es ajustable y tiene menor diversidad, pero mayor calidad visual y velocidad. No se dispone de datos para comparar con modelos de otras familias.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; como modelo texto-a-imagen entrenado con datos web, es previsible que herede sesgos de representación, pero no hay evidencia publicada en la ficha.
- Riesgo de alucinación: no aplica en el sentido textual, pero sí existe riesgo de generar contenido visual incorrecto o no fiel al prompt; la model card no cuantifica tasas de fallo.
- Limitaciones de contexto o idioma: el idioma declarado es inglés; aunque el ejemplo de la model card usa un prompt en chino, no se garantiza el rendimiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales.
- Caveats para producción: el checkpoint es un espejo subido por un usuario (keochansothea) con 0 descargas y 0 likes, no el repositorio oficial Tongyi-MAI; conviene verificar integridad y procedencia antes de usarlo en producción. Requiere instalar diffusers desde GitHub, no desde PyPI estable. No se documentan cuantizaciones oficiales ni soporte en herramientas de despliegue estándar.
- La información sobre entrenamiento (datos, RLHF, composición del dataset) no está disponible, lo que limita la evaluación de riesgos y reproducibilidad.

## Enlaces

- Hugging Face (espejo analizado): https://huggingface.co/keochansothea/Z-Image
- Hugging Face (checkpoint oficial): https://huggingface.co/Tongyi-MAI/Z-Image
- Demo online en Hugging Face Spaces: https://huggingface.co/spaces/Tongyi-MAI/Z-Image
- GitHub: https://github.com/Tongyi-MAI/Z-Image
- Blog oficial: https://tongyi-mai.github.io/Z-Image-blog/
- ModelScope (checkpoint): https://www.modelscope.cn/models/Tongyi-MAI/Z-Image
- ModelScope (demo): https://www.modelscope.cn/aigc/imageGeneration?tab=advanced&versionId=569345&modelType=Checkpoint&sdVersion=Z_IMAGE&modelUrl=modelscope%3A%2F%2FTongyi-MAI%2FZ-Image%3Frevision%3Dmaster
- Preprint técnico: https://arxiv.org/abs/2511.22699
