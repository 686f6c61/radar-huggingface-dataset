# ACE-Music/Ace-Step1.5

## Resumen

ACE-Step 1.5 es un modelo fundacional de generación de música a partir de texto desarrollado conjuntamente por ACE Studio y StepFun. Se distribuye en Hugging Face bajo el identificador `ACE-Music/Ace-Step1.5` y se posiciona como una alternativa de código abierto con licencia MIT orientada a uso comercial, entrenada sobre datos con licencia, libres de derechos y sintéticos. El objetivo declarado es llevar la generación musical de calidad comercial a hardware de consumo.

El modelo combina una arquitectura híbrida: un modelo de lenguaje (LM) que actúa como planificador y un Diffusion Transformer (DiT) que sintetiza el audio. El LM transforma la consulta del usuario en un "plano" de la canción (metadatos, letra, descripciones y estructura), y el DiT genera la señal de audio final. Esta separación permite escalar desde bucles cortos hasta composiciones de hasta 10 minutos.

La relevancia actual radica en tres factores: la licencia MIT con permiso explícito de uso comercial, el entrenamiento sobre datos legales (frente a modelos con datasets de procedencia ambigua) y unos requisitos de hardware muy contenidos (menos de 4 GB de VRAM según el autor). El repositorio ocupa 10,1 GB y acumula más de 111.000 descargas y 1.000 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: LM planificador (basado en Qwen3) + Diffusion Transformer (DiT) |
| Parametros totales | no disponible (el zoo incluye LMs de 0,6B, 1,7B y 4B; el DiT no especifica recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (composiciones de hasta 10 minutos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 50+ idiomas (según model card) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | text-to-audio |
| Librerías | transformers, diffusers |
| Tamano del repo | 10,1 GB |

## Arquitectura y entrenamiento

ACE-Step 1.5 emplea una arquitectura híbrida en la que el modelo de lenguaje funciona como planificador omnicapaz: convierte consultas simples en planos completos de canción, sintetizando metadatos, letra y descripciones mediante chain-of-thought para guiar al Diffusion Transformer. El DiT es el componente que genera la señal de audio. La alineación entre ambos se logra, según el autor, mediante aprendizaje por refuerzo intrínseco que se apoya únicamente en mecanismos internos del modelo, evitando los sesgos de modelos de recompensa externos o de preferencias humanas.

El entrenamiento se realizó sobre un conjunto de datos masivo y legalmente conforme compuesto por tres fuentes: pistas musicales con licencia profesional, música de dominio público y libre de derechos, y datos sintéticos de alta calidad generados mediante conversión MIDI-a-audio. El zoo de modelos distingue variantes con preentrenamiento, SFT y RL. Los LMs se inicializan desde Qwen3-0.6B, Qwen3-1.7B y Qwen3-4B. La variante `acestep-v15-turbo` (la publicada en este repositorio) usa 8 pasos de muestreo y no emplea CFG, mientras que `acestep-v15-base` y `acestep-v15-sft` usan 50 pasos con CFG.

## Capacidades

- Generación de música a partir de texto (text2music) con control estilístico preciso.
- Planificación de canciones con chain-of-thought: metadatos, letra y descripciones generadas por el LM.
- Escalado de composiciones desde bucles cortos hasta piezas de 10 minutos.
- Edición musical: cover generation, repainting (regeneración de secciones) y conversión vocal-a-BGM.
- Adherencia estricta a prompts en más de 50 idiomas.
- Comprensión de audio (según el zoo de LMs, con variación de capacidad entre 0,6B, 1,7B y 4B).
- Copia de melodía (capacidad variable según el LM: débil en 0,6B, media en 1,7B, fuerte en 4B).
- Referencia de audio como entrada (refer audio) para guiar la generación.
- Modos Lego y Complete disponibles solo en la variante base.
- Extracción (extract) disponible en base, sft y turbo.

## Casos de uso

- Producción musical asistida: compositores y productores pueden generar bocetos completos con letra y estructura a partir de una descripción breve, usando el LM para el plano y el DiT para el audio, y luego refinar con repainting.
- Bandas sonoras para vídeo y podcasts: generación de música de fondo libre de royalties con licencia MIT, apta para monetización en plataformas.
- Creación de loops y samples para DAWs: la variante base permite generar bucles cortos y piezas Lego que se integran en flujos de trabajo de producción.
- Localización multilingüe de contenido musical: generación de canciones con letra en más de 50 idiomas, útil para campañas internacionales.
- Edición y remezcla: cover generation y conversión vocal-a-BGM permiten transformar pistas existentes o adaptar voces a nuevas instrumentales.
- Prototipado rápido en hardware de consumo: con menos de 4 GB de VRAM, estudios pequeños y creadores individuales pueden iterar localmente sin infraestructura en la nube.
- Investigación en generación musical: la licencia MIT y la disponibilidad de variantes base, sft y turbo facilitan experimentos de fine-tuning y comparación de etapas de entrenamiento.

## Benchmarks y rendimiento

La model card incluye una imagen de evaluación, pero no se han publicado tablas numéricas de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento cuantitativos aportados son de velocidad de inferencia:

| Metrica | Valor |
|---|---|
| Generacion de cancion completa en A100 | menos de 2 segundos |
| Generacion de cancion completa en RTX 3090 | menos de 10 segundos |
| VRAM para ejecucion local | menos de 4 GB |
| Pasos de muestreo (turbo) | 8 |
| Pasos de muestreo (base/sft) | 50 |

## Requisitos de hardware

- VRAM estimada: menos de 4 GB según el autor para ejecución local (variante turbo).
- GPU recomendadas: A100 para máxima velocidad (menos de 2 s por canción); RTX 3090 para menos de 10 s por canción.
- Cabe en GPU de consumo: sí, según el autor, con menos de 4 GB de VRAM.
- Opciones de despliegue: transformers y diffusers (librerías declaradas); no se especifican vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: menos de 2 s por canción en A100 y menos de 10 s en RTX 3090 con la variante turbo de 8 pasos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La model card no incluye una comparativa con alternativas. Se indica "no disponible".

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos del modelo; al entrenarse sobre datos con licencia, libres de derechos y sintéticos, el sesgo dependerá de la composición efectiva de esas fuentes, que no se desglosa.
- Riesgo de alucinación: no evaluado en la información disponible; en generación musical se traduce en posibles desviaciones respecto al prompt o incoherencias estructurales.
- La longitud de contexto no se especifica; aunque se mencionan composiciones de hasta 10 minutos, no se indica el límite técnico exacto.
- El soporte de 50+ idiomas se declara, pero no se aportan métricas por idioma ni evaluación de calidad multilingüe.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones de los datos de entrenamiento subyacentes y de las dependencias (Qwen3) en despliegues comerciales.
- La variante publicada en este repositorio es la turbo; las capacidades de extracción, Lego y Complete solo están disponibles en la variante base, lo que limita el conjunto de funciones si se usa únicamente este checkpoint.
- El modelo `acestep-v15-turbo-rl` (con RL) figura como "to be released", por lo que las capacidades de RL no están disponibles en la versión actual.
- No se especifican tipos de cuantización soportados ni requisitos de VRAM por cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/ACE-Music/Ace-Step1.5
- Proyecto: https://ace-step.github.io/ace-step-v1.5.github.io/
- Colección en Hugging Face: https://huggingface.co/collections/ACE-Step/ace-step-15
- ModelScope: https://modelscope.cn/models/ACE-Step/Ace-Step1.5
- Demo (Space): https://huggingface.co/spaces/ACE-Step/Ace-Step-v1.5
- Discord: https://discord.gg/PeWDxrkdj7
- Tech Report (arXiv): https://arxiv.org/abs/2602.00744
- Repositorio GitHub (citado): https://github.com/ace-step/ACE-Step-1.5
- Variante base: https://huggingface.co/ACE-Step/acestep-v15-base
- Variante sft: https://huggingface.co/ACE-Step/acestep-v15-sft
