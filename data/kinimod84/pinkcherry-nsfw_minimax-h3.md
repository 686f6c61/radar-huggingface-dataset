# Kinimod84/PinkCherry-NSFW_MiniMax-H3

## Resumen

PinkCherry-NSFW_MiniMax-H3 es un ajuste fino (fine-tune) del modelo de generación de vídeo a partir de texto MiniMax-H3, publicado por el usuario Kinimod84 en Hugging Face. El modelo está orientado explícitamente a la generación de contenido para adultos (etiquetas nsfw y nfaa, not-for-all-audiences) y se distribuye bajo licencia Apache 2.0. El repositorio, de 699,8 GB, contiene pesos en formato transformers y está etiquetado con la librería transformers y la pipeline text-to-video.

La relevancia de esta ficha es limitada desde el punto de vista técnico: se trata de una publicación sin descargas ni interacciones, creada y actualizada el mismo día (5 de diciembre de 2026), y cuya model card es extremadamente escueta. No se documentan parámetros, arquitectura, datos de entrenamiento ni resultados de evaluación. La información disponible se reduce a la referencia al modelo base MiniMax-H3, la recomendación de usar la plantilla estándar de ComfyUI con el sampler euler/simple para el flujo fl2va de la versión 1.5, y el enlace a un modelo Turbo de 8 pasos compatible.

Por tanto, esta ficha se limita a describir lo que la información proporcionada permite afirmar, marcando como "no disponible" todo aquello que el autor no ha publicado. Cualquier evaluación de calidad, rendimiento o idoneidad para producción resulta imposible sin documentación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: MiniMax-H3, generación de vídeo texto-a-vídeo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor referencia pesos bf16 para el modelo Turbo compatible) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers; repo de 699,8 GB) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo más allá de su pertenencia a la familia MiniMax-H3, un modelo de generación de vídeo a partir de texto. La model card no detalla el número de parámetros, el tipo de backbone (difusión, transformer de vídeo u otro), ni la composición del dataset de entrenamiento. Tampoco se especifica si el ajuste fino se realizó mediante entrenamiento supervisado, LoRA u otra técnica, ni cuántos pasos o tokens de vídeo se emplearon.

El único dato técnico concreto es la recomendación de usar la plantilla estándar de ComfyUI con el sampler euler/simple para el flujo fl2va de la versión 1.5, y la referencia a un modelo Turbo de 8 pasos (minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16.safetensors) publicado por lightx2v, compatible con la versión 1.5. Esto sugiere que el modelo está pensado para inferencia en ComfyUI con un número reducido de pasos, pero no se aportan detalles sobre el proceso de entrenamiento ni sobre innovaciones técnicas.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video), según la pipeline declarada.
- Orientación explícita a contenido para adultos (etiquetas nsfw y nfaa).
- Compatibilidad declarada con la plantilla de ComfyUI y el sampler euler/simple para el flujo fl2va v1.5.
- Compatibilidad con el modelo Turbo de 8 pasos de lightx2v para inferencia acelerada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Generación de vídeo para adultos en entornos controlados: el modelo puede producir clips de vídeo a partir de descripciones textuales, orientado a creadores que trabajen contenido para adultos con las salvaguardas legales correspondientes.
- Prototipado en ComfyUI: al estar pensado para la plantilla estándar de ComfyUI con euler/simple, permite iterar rápidamente en flujos de trabajo de vídeo generativo dentro de esa herramienta.
- Experimentación con modelos Turbo de pocos pasos: la compatibilidad con el modelo de 8 pasos de lightx2v permite probar inferencia acelerada en entornos con recursos limitados.
- Investigación sobre ajustes finos de modelos de vídeo: sirve como ejemplo de fine-tune de MiniMax-H3 para estudiar cómo se comporta el modelo base tras un ajuste específico de dominio.
- Pruebas de pipelines text-to-video en transformers: al declarar la librería transformers, puede integrarse en scripts de experimentación que carguen pesos vía esa librería.
- Evaluación de sesgos y seguridad en modelos de vídeo: útil para investigadores que analicen el comportamiento de modelos ajustados para contenido sensible y diseñen filtros o mitigaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo (699,8 GB) sugiere pesos de gran tamaño, pero no se especifica la huella en VRAM.
- GPU recomendadas: no disponible. Por el volumen del repositorio, es previsible que requiera GPUs de centro de datos (A100, H100) o configuraciones multi-GPU, pero el autor no lo confirma.
- ¿Cabe en GPU de consumo? No disponible. El tamaño del repo hace improbable su ejecución en GPUs de consumo sin cuantización, pero no hay datos oficiales.
- Opciones de despliegue: ComfyUI (plantilla estándar, sampler euler/simple, flujo fl2va v1.5) y, según la etiqueta, transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a texto, no a vídeo).
- Latencia y throughput estimados: no disponible. La referencia al modelo Turbo de 8 pasos sugiere que la inferencia acelerada es posible, pero sin cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de parámetros, contexto ni rendimiento que permitan una comparación rigurosa con otros modelos de generación de vídeo.

## Limitaciones y advertencias

- Contenido para adultos: el modelo está etiquetado como nsfw y nfaa; su uso debe restringirse a mayores de edad y cumplir la legislación aplicable en cada jurisdicción.
- Documentación insuficiente: no hay datos de arquitectura, entrenamiento ni evaluación, lo que impide valorar su calidad o idoneidad para producción.
- Riesgo de alucinación y artefactos: no evaluado; al ser un modelo de vídeo, es esperable la presencia de artefactos visuales, pero no hay datos que lo confirmen.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto o idioma: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado puede estar sujeto a restricciones legales según el país y la plataforma de distribución.
- Repositorio sin adopción: cero descargas y cero likes en el momento de la consulta, sin garantías de mantenimiento o soporte.
- Fecha de creación futura (2026-12-05): conviene verificar la autenticidad y procedencia del repositorio antes de su uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kinimod84/PinkCherry-NSFW_MiniMax-H3
- Modelo Turbo compatible (lightx2v): https://huggingface.co/lightx2v/Minimax-h3-Turbo/blob/main/minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16.safetensors
