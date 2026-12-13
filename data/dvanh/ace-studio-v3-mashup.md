# dvanh/ace-studio-v3-mashup

## Resumen

ACE-Step 1.5 es un modelo fundacional de generación musical de código abierto desarrollado por el equipo de ACE-Step (con participación de StepFun), presentado como una alternativa de calidad comercial que puede ejecutarse en hardware de consumo. El repositorio `dvanh/ace-studio-v3-mashup` es una variante derivada (mashup) del modelo base ACE-Step 1.5, publicada por el usuario dvanh, que empaqueta pesos en formato safetensors con un tamaño de repositorio de 38,4 GB.

La arquitectura es híbrida: un modelo de lenguaje actúa como planificador ("planner") que transforma la consulta del usuario en un plano completo de la canción (metadatos, letra, caption) mediante razonamiento encadenado, y un Diffusion Transformer (DiT) se encarga de la síntesis de audio propiamente dicha. La alineación se logra mediante aprendizaje por refuerzo intrínseco, sin depender de modelos de recompensa externos ni de preferencias humanas.

El modelo es relevante porque promete generación de canciones completas en menos de 2 segundos en una A100 y menos de 10 segundos en una RTX 3090, con soporte de audio de 10 segundos a 10 minutos, más de 50 idiomas en las letras y más de 1000 instrumentos y estilos. La información disponible sobre esta variante concreta (mashup) es muy limitada: no se especifican licencia, idiomas ni pipeline en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: modelo de lenguaje (planner) + Diffusion Transformer (DiT) |
| Parametros totales | no disponible (la variante XL del modelo base usa un DiT de 4B; el tamaño de esta variante no se especifica) |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | no disponible (soporta generación de audio de 10 s a 600 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | más de 50 idiomas para letras (según model card del modelo base); idiomas concretos no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACE-Step 1.5 emplea una arquitectura híbrida en la que un modelo de lenguaje funciona como planificador omnicapaz: convierte consultas simples en planos de canción completos, escalando desde bucles cortos hasta composiciones de 10 minutos, y sintetiza metadatos, letras y captions mediante razonamiento encadenado (chain-of-thought) que guían al Diffusion Transformer encargado de generar el audio. La alineación entre el planificador y el generador se consigue mediante aprendizaje por refuerzo intrínseco que se apoya únicamente en mecanismos internos del modelo, evitando los sesgos de modelos de recompensa externos o de preferencias humanas.

La model card menciona una variante XL con un decodificador DiT de 4B parámetros, disponible en tres versiones (base, sft y turbo), que requiere al menos 12 GB de VRAM con offload y recomienda 20 GB. No se detalla en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO adicionales. Tampoco se especifica qué modificaciones concretas introduce esta variante "mashup" respecto al modelo base.

## Capacidades

- Generación de música completa a partir de descripciones simples, con duración flexible de 10 segundos a 10 minutos.
- Generación por lotes de hasta 8 canciones simultáneas.
- Control estilístico fino con más de 1000 instrumentos y estilos y descripción de timbre detallada.
- Letras multilingües en más de 50 idiomas con control de estructura y estilo mediante el prompt de letras.
- Entrada de audio de referencia para guiar el estilo de la generación.
- Generación de covers a partir de audio existente.
- Repintado y edición local selectiva de audio (repaint & edit).
- Separación de pistas (stems) y generación multipista con capas adicionales.
- Conversión de voz a música de fondo (vocal2BGM).
- Control de metadatos: duración, BPM, tonalidad/escala y compás.
- Modo simple para generar canciones completas desde descripciones breves.
- Reescritura de consultas: el modelo de lenguaje expande automáticamente etiquetas y letras.
- Comprensión de audio: extracción de BPM, tonalidad, compás y caption a partir de audio.
- Generación de archivos LRC con marcas de tiempo de la letra.
- Entrenamiento de LoRA con anotación y entrenamiento en un clic desde Gradio (8 canciones, 1 hora en una RTX 3090 con 12 GB de VRAM).
- Puntuación automática de calidad del audio generado.

## Casos de uso

- Producción musical asistida: un compositor describe el estilo, el tempo y la estructura en lenguaje natural y obtiene un borrador completo de canción en segundos, que después refina con repintado y edición local para ajustar secciones concretas.
- Creación de bandas sonoras para vídeo y podcast: el modelo genera piezas de hasta 10 minutos con control de BPM y tonalidad, adecuadas para sincronizar con metraje o para fondos musicales de episodios largos.
- Localización musical multilingüe: gracias al soporte de más de 50 idiomas en las letras, un estudio puede generar versiones de una misma canción en distintos idiomas manteniendo estructura y estilo, útil para campañas internacionales.
- Generación de covers y remezclas: a partir de un audio de referencia, el modelo produce versiones con otro estilo o instrumentación, y la función de separación de pistas permite reutilizar stems vocales o instrumentales en un DAW.
- Karaoke y letras sincronizadas: la generación automática de archivos LRC con marcas de tiempo facilita crear pistas de karaoke o vídeos con letra sincronizada sin trabajo manual de alineación.
- Personalización de estilo con LoRA: un artista puede entrenar una LoRA con 8 canciones propias en aproximadamente una hora en una RTX 3090 para capturar su estilo y aplicarlo a nuevas generaciones, integrándolo en su flujo creativo habitual.
- Herramientas creativas integradas en ComfyUI: al ser compatible con ComfyUI, el modelo puede incorporarse en pipelines de generación audiovisual más amplios, combinando música generada con imagen o vídeo generado por otros modelos.

## Benchmarks y rendimiento

La model card del modelo base reporta métricas de velocidad de generación, pero no resultados numéricos de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos de rendimiento declarados son:

| Metrica | Valor declarado |
|---|---|
| Tiempo de generación por canción completa (A100) | menos de 2 s |
| Tiempo de generación por canción completa (RTX 3090) | menos de 10 s |
| Rango de tiempo según modo think y pasos de difusión (A100) | 0,5 s a 10 s |
| VRAM mínima para ejecución local | menos de 4 GB |
| Duración de audio soportada | 10 s a 600 s |
| Canciones simultáneas por lote | hasta 8 |
| Calidad subjetiva declarada | entre Suno v4.5 y Suno v5 |

No se han publicado resultados de benchmarks cuantitativos de calidad musical en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 4 GB para el modelo base según la model card; la variante XL requiere al menos 12 GB con offload y 20 GB recomendados.
- GPU recomendadas: A100 para máxima velocidad (menos de 2 s por canción), RTX 3090 para uso local (menos de 10 s por canción).
- Cabe en GPU de consumo: sí, según la model card, con menos de 4 GB de VRAM en el modelo base; la RTX 3090 se cita explícitamente para generación y para entrenamiento de LoRA.
- Opciones de despliegue: interfaz Gradio para generación y entrenamiento de LoRA, integración con ComfyUI, servicio online en acemusic.ai y demo en Hugging Face Spaces. No se especifican vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: menos de 2 s por canción en A100 y menos de 10 s en RTX 3090; hasta 8 canciones por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duración | Calidad declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Step 1.5 (este modelo base) | DiT de 4B en variante XL; base no disponible | 10 s a 600 s de audio | Entre Suno v4.5 y Suno v5 (declarado) | no disponible | Hugging Face, ModelScope, Space demo, GitHub |
| Suno v4.5 | no disponible (propietario) | no disponible | Referencia inferior según ACE-Step | Propietaria | Servicio comercial |
| Suno v5 | no disponible (propietario) | no disponible | Referencia superior según ACE-Step | Propietaria | Servicio comercial |

No se dispone de datos de otros modelos abiertos de generación musical en la información proporcionada para una comparación más amplia.

## Limitaciones y advertencias

- La información sobre esta variante concreta (`dvanh/ace-studio-v3-mashup`) es mínima: no se especifican licencia, idiomas, pipeline ni parámetros totales en los metadatos del repositorio.
- Al tratarse de un "mashup" derivado, no queda claro qué modificaciones introduce respecto al modelo base ni si conserva todas sus capacidades; conviene verificar la equivalencia funcional antes de usarlo en producción.
- La licencia no está disponible, por lo que no puede confirmarse el permiso para uso comercial; es imprescindible aclararlo con el autor antes de cualquier despliegue comercial.
- Riesgo de alucinación y de inconsistencias en letras y metadatos generados por el planificador, especialmente en consultas ambiguas o en idiomas poco representados.
- La calidad declarada se basa en comparaciones subjetivas con modelos comerciales (Suno v4.5 y v5) y no en benchmarks cuantitativos publicados en la información disponible.
- Las cifras de velocidad y VRAM corresponden al modelo base ACE-Step 1.5; el rendimiento de esta variante mashup de 38,4 GB puede diferir y no está documentado.
- El soporte de más de 50 idiomas se declara para las letras, pero no se detalla el rendimiento por idioma ni la cobertura real de cada uno.
- La generación musical puede reproducir sesgos estilísticos presentes en los datos de entrenamiento, y no se detalla la composición del dataset ni posibles problemas de derechos sobre el material de entrenamiento.

## Enlaces

- Repositorio Hugging Face de esta variante: https://huggingface.co/dvanh/ace-studio-v3-mashup
- Modelo base en Hugging Face: https://huggingface.co/ACE-Step/Ace-Step1.5
- Modelo base en ModelScope: https://modelscope.cn/models/ACE-Step/Ace-Step1.5
- Página del proyecto: https://ace-step.github.io/ace-step-v1.5.github.io/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ACE-Step/Ace-Step-v1.5
- Informe técnico (arXiv): https://arxiv.org/abs/2602.00744
- Repositorio Awesome ACE-Step: https://github.com/ace-step/awesome-ace-step
- Servicio online: https://acemusic.ai
- Discord: https://discord.gg/PeWDxrkdj7
- Variantes XL: https://huggingface.co/ACE-Step/acestep-v15-xl-base, https://huggingface.co/ACE-Step/acestep-v15-xl-sft, https://huggingface.co/ACE-Step/acestep-v15-xl-turbo
- ComfyUI: https://www.comfy.org/
