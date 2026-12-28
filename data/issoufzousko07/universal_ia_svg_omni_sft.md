# issoufzousko07/Universal_IA_svg_Omni_SFT

## Resumen
Universal_IA_svg_Omni_SFT es un checkpoint intermedio de ajuste supervisado (SFT) de la familia Universal_IA_svg Omni, desarrollada por el usuario issoufzousko07. El modelo está especializado en la generación de gráficos vectoriales SVG a partir de instrucciones textuales o imágenes, incluyendo personajes 2D articulados con capas etiquetas `<g id="...">` para animación y rigging. Se publica como paso previo a la fase de alineamiento Visual DPO, pensado para investigación, fine-tuning con LoRA/QLoRA y experimentación con funciones de recompensa personalizadas (SSIM, LPIPS, CLIPScore, GRPO).

La arquitectura se basa en DeepSeek-OCR MoE, combinando un codificador de visión SAM ViT-B, un CLIP-L y un decodificador MoE con aproximadamente 0,5B parámetros activos sobre 3,3B totales. El entrenamiento SFT se realizó con instrucciones bilingües francés/inglés para producir SVG estructurados con viewBox de 1024x1024 y personajes por capas. Su relevancia radica en ser una base abierta (licencia MIT) y ligera en parámetros activos para tareas de vectorización y animación 2D, aunque el modelo está claramente en fase de desarrollo temprano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en DeepSeek-OCR (SAM ViT-B + CLIP-L + decodificador MoE) |
| Parametros totales | 3.336.106.240 (~3,3B) |
| Parametros activos | ~0,5B (según model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; la model card sugiere bfloat16) |
| Idiomas soportados | Frances, ingles, multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la base de DeepSeek-OCR MoE: un codificador visual compuesto por SAM ViT-B y CLIP-L, acoplado a un decodificador MoE con unos 0,5B parámetros activos y 3,3B totales. Esta configuración híbrida visión-lenguaje permite procesar tanto texto como imágenes y emitir secuencias estructuradas de SVG. La inicialización parte del modelo issoufzousko07/Universal_IA_svg.

El entrenamiento cubierto en este checkpoint corresponde únicamente a la fase SFT, con instrucciones en francés e inglés orientadas a generar SVG estructurados (viewBox="0 0 1024 1024") y personajes 2D articulados organizados en capas `<g id="...">` como `#shadow`, `#left-leg`, `#right-leg`, `#left-arm`, `#torso`, `#head`, `#right-arm` y accesorios. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles sobre RLHF o DPO (esta última etapa corresponde al modelo principal Universal_IA_svg_Omni).

## Capacidades
- Generación de SVG vectorial puro a partir de prompts de texto (text-to-svg).
- Generación de SVG a partir de imágenes raster (image-to-svg), heredada del pipeline image-text-to-text.
- Producción de personajes 2D articulados con capas `<g id="...">` preparadas para rigging y animación 2D.
- Generación de SVG con viewBox fijo de 1024x1024 y estructura limpia.
- Procesamiento multimodal imagen+texto como entrada (pipeline image-text-to-text).
- Soporte bilingüe francés/inglés y declaración multilingüe.
- Capacidades de extracción de características (tag feature-extraction) y OCR heredado de la base DeepSeek-OCR.
- No se indica soporte de tool calling, function calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso
- Generación automática de ilustraciones vectoriales para interfaces web: el modelo produce SVG limpios con viewBox fijo, aptos para integrar directamente en componentes frontend sin retoques manuales.
- Creación de personajes 2D animables para videojuegos o animación web: las capas `<g id="...">` (torso, cabeza, brazos, piernas) permiten aplicar transformaciones por separado en motores como Lottie, Rive o SVG+CSS.
- Vectorización de bocetos o referencias raster: gracias al codificador SAM ViT-B + CLIP-L, puede convertir imágenes de entrada en SVG editables, útil para diseñadores gráficos que digitalizan material escaneado.
- Base para investigación en alineamiento visual: este checkpoint es el punto de partida limpio para aplicar DPO, GRPO u otras funciones de recompensa visual (SSIM, LPIPS, CLIPScore) sin partir de cero.
- Fine-tuning LoRA/QLoRA de estilos vectoriales propios: al ser un SFT intermedio con licencia MIT y 3,3B parámetros, se puede adaptar a estilos de marca, iconografía corporativa o ilustración infantil.
- Generación de iconografía y diagramas bajo demanda: útil en pipelines de documentación técnica donde se necesita un SVG coherente a partir de una descripción textual.
- Prototipado en entornos con recursos limitados: los ~0,5B parámetros activos del MoE y la disponibilidad de formatos safetensors facilitan la experimentación en GPUs de gama media.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un rendimiento de 40,0 tok/s en ZeroGPU para el modelo principal (Universal_IA_svg_Omni, ya con Visual DPO), pero no aporta cifras para este checkpoint SFT ni comparaciones tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: en torno a 6,7-8 GB para los 3,3B parámetros totales; el decodificador MoE solo activa ~0,5B por token, por lo que el coste de cómputo efectivo es mucho menor que el de un modelo denso de 3,3B.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para inferencia cómoda en bfloat16. Una RTX 3090/4080 con 16-24 GB también es suficiente.
- Cabe en GPU de consumo (RTX 4060 Ti 16 GB, RTX 4090) usando bfloat16 o cuantización a 8 bits si se dispone de ella. Con cuantización 4 bits (si el ecosistema la genera) podría entrar en GPUs de 8 GB.
- Opciones de despliegue: transformers con trust_remote_code=True y accelerate (según la propia model card); vLLM, llama.cpp u Ollama no están confirmados en la documentación proporcionada, y el tag custom_code obliga a ejecutar en transformers o en un runtime compatible.
- Latencia y throughput: no disponibles para este checkpoint. Como referencia, la model card del modelo principal cita 40,0 tok/s en ZeroGPU.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Universal_IA_svg_Omni_SFT (este) | ~3,3B / ~0,5B (MoE) | No disponible | MIT | Hugging Face | Checkpoint SFT pre-DPO |
| Universal_IA_svg_Omni (principal) | ~3,3B / ~0,5B (MoE) | No disponible | MIT | Hugging Face | Con Visual DPO, recomendado para producción |
| Universal_IA_svg (v5) | No disponible | No disponible | MIT | Hugging Face | Especialista image-to-svg 2048px |
| DeepSeek-OCR MoE (base) | ~3B / ~0,5B | No disponible | No disponible | Hugging Face | Arquitectura base sobre la que se apoya |

No se dispone de modelos directamente comparables de otros autores (p. ej. generadores SVG especializados) en la información proporcionada.

## Limitaciones y advertencias
- Es un checkpoint intermedio SFT, sin alineamiento Visual DPO: la calidad estética y la adherencia al prompt serán inferiores a las del modelo principal Universal_IA_svg_Omni.
- La información disponible no detalla sesgos del modelo; por el dominio (SVG y personajes 2D) caben sesgos en la representación estilizada de personajes y en la composición de la escena.
- Riesgo de alucinación de elementos SVG (etiquetas mal cerradas, identificadores duplicados en capas `<g id="...">` o colores incoherentes) al ser un modelo generativo sin preferencia alineada.
- Longitud de contexto no publicada: conviene limitar prompts y verificar manualmente la salida en secuencias largas.
- Idiomas principales limitados a francés e inglés en el entrenamiento; el soporte multilingüe adicional no está verificado.
- Requiere trust_remote_code=True y ejecución con transformers; el tag custom_code limita la portabilidad a algunos runtimes de inferencia.
- Tamaño del repositorio (66,7 GB) muy superior a los pesos en bfloat16, probablemente por assets adicionales; conviene revisar la estructura del repo antes de descargar.
- Repositorio con pocas descargas (130) y sin likes: no hay evidencia externa de uso en producción ni validación de la comunidad.
- Licencia MIT sin restricciones comerciales conocidas, pero conviene revisar las dependencias heredadas (SAM ViT-B y CLIP-L, sujetas a sus propias licencias).

## Enlaces
- Hugging Face (checkpoint SFT): https://huggingface.co/issoufzousko07/Universal_IA_svg_Omni_SFT
- Modelo principal (Visual DPO): https://huggingface.co/issoufzousko07/Universal_IA_svg_Omni
- Especialista image-to-svg: https://huggingface.co/issoufzousko07/Universal_IA_svg
- Demo web ZeroGPU: https://huggingface.co/spaces/issoufzousko07/Universal-IA-SVG-Omni
- Licencia MIT: https://opensource.org/licenses/MIT
