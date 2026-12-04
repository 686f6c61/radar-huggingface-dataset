# kimanhvn/Ace-Step1.5

## Resumen

ACE-Step 1.5 es un modelo fundacional de generación de música a partir de texto desarrollado conjuntamente por ACE Studio y StepFun, publicado bajo licencia MIT. El modelo resuelve el problema de la síntesis musical de alta calidad en hardware de consumo, combinando un modelo de lenguaje (basado en la familia Qwen3) que actúa como planificador con un Diffusion Transformer (DiT) que genera el audio final. Su relevancia actual radica en que ofrece generación de canciones completas en menos de 2 segundos en una A100 y menos de 10 segundos en una RTX 3090, con un consumo de VRAM inferior a 4 GB.

La arquitectura es híbrida: el LM transforma consultas simples del usuario en planos de canción completos (metadatos, letras, descripciones), escalando desde bucles cortos hasta composiciones de 10 minutos, y guía al DiT mediante Chain-of-Thought. La alineación se logra mediante aprendizaje por refuerzo intrínseco, sin depender de modelos de recompensa externos ni de preferencias humanas.

El modelo se distribuye en varios pesos: los DiT `acestep-v15-base`, `acestep-v15-sft` y `acestep-v15-turbo` (este último con solo 8 pasos de inferencia y sin CFG), junto con los LM `acestep-5Hz-lm-0.6B`, `1.7B` y `4B`. El repositorio `kimanhvn/Ace-Step1.5` ocupa 10,1 GB y utiliza las librerías `transformers` y `diffusers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: LM planificador (basado en Qwen3) + Diffusion Transformer (DiT) |
| Parametros totales | no disponible (el LM va de 0,6B a 4B; el DiT no especifica) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 50+ idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACE-Step 1.5 emplea una arquitectura híbrida en la que un modelo de lenguaje actúa como planificador omnicapaz: recibe la consulta del usuario y genera un plano completo de la canción (metadatos, letras y descripciones) mediante Chain-of-Thought, que después guía al Diffusion Transformer encargado de sintetizar el audio. Los LM se inicializan a partir de Qwen3-0.6B, Qwen3-1.7B y Qwen3-4B, y se someten a preentrenamiento, SFT y RL. El DiT se ofrece en variantes base (solo preentrenamiento), SFT y turbo (SFT con 8 pasos de inferencia y sin CFG).

Los datos de entrenamiento combinan música con licencia profesional, colecciones de dominio público y libres de regalías, y datos sintéticos generados mediante conversión MIDI-a-audio de alta calidad. La innovación técnica destacable es el uso de aprendizaje por refuerzo intrínseco para alinear el LM con el DiT, evitando los sesgos de modelos de recompensa externos o de preferencias humanas. El número exacto de tokens de entrenamiento no está disponible.

## Capacidades

- Generación de música a partir de texto (text2music) con adherencia estricta a las indicaciones en más de 50 idiomas.
- Planificación mediante Chain-of-Thought: el LM sintetiza metadatos, letras y descripciones antes de generar el audio.
- Escalado de composiciones desde bucles cortos hasta piezas de 10 minutos.
- Control estilístico preciso y edición versátil: generación de covers, repintado (repainting) y conversión de voz a música de fondo (vocal-to-BGM).
- Variantes DiT con distintas capacidades: extracción, modo Lego y completado (solo en `acestep-v15-base`).
- Comprensión de audio y reescritura de consultas (query rewrite) en los modelos LM.
- Copia de melodía (copy melody), con distinto nivel según el tamaño del LM (débil en 0,6B, medio en 1,7B, fuerte en 4B).
- Inferencia rápida en la variante turbo: 8 pasos sin CFG.
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Producción musical asistida: un compositor describe el estilo, el tempo y la instrumentación, y el modelo genera una maqueta completa en segundos, lo que permite iterar rápidamente sobre arreglos antes de grabar.
- Creación de bandas sonoras para vídeo y videojuegos: el modelo genera piezas de hasta 10 minutos adaptadas a escenas concretas, y la licencia MIT permite su uso comercial en el producto final.
- Generación de covers y remezclas: la capacidad de cover y repintado permite transformar una referencia de audio en una nueva versión estilística sin partir de cero.
- Conversión de voz a música de fondo: útil para podcasters y creadores que quieren sustituir locuciones por música de fondo generada, manteniendo la estructura rítmica.
- Prototipado rápido en hardware de consumo: con menos de 4 GB de VRAM, un desarrollador puede generar canciones en un portátil con GPU modesta, lo que facilita la experimentación local sin infraestructura en la nube.
- Generación multilingüe de letras y canciones: el soporte de más de 50 idiomas permite crear contenido musical localizado para mercados distintos desde un mismo pipeline.
- Herramientas creativas integradas en DAW: el modelo puede integrarse como plugin o servicio local que responda a indicaciones de texto y devuelva audio en pocos segundos, encajando en flujos de trabajo iterativos.

## Benchmarks y rendimiento

La model card incluye una imagen de evaluación, pero no presenta cifras numéricas de benchmarks en texto. Los únicos datos de rendimiento explícitos son de velocidad de inferencia:

| Escenario | Tiempo de generación |
|---|---|
| Canción completa en A100 | < 2 segundos |
| Canción completa en RTX 3090 | < 10 segundos |
| VRAM mínima | < 4 GB |

No se han publicado resultados de benchmarks comparativos (tipo MMLU, FAD u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: menos de 4 GB para inferencia según la model card.
- GPU recomendadas: A100 (menos de 2 s por canción), RTX 3090 (menos de 10 s por canción).
- Cabe en GPU de consumo: sí, con menos de 4 GB de VRAM, lo que incluye tarjetas de gama media y algunas integradas con suficiente memoria.
- Opciones de despliegue: al estar basado en `transformers` y `diffusers`, puede ejecutarse con la pila estándar de Hugging Face; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 8 pasos de inferencia en la variante turbo sin CFG; el resto de variantes usan 50 pasos con CFG.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A nivel cualitativo, ACE-Step 1.5 se posiciona frente a otros modelos de generación musical open source por su licencia MIT explícitamente comercial, su bajo requisito de VRAM (menos de 4 GB) y su velocidad (menos de 2 s en A100), pero no se aportan cifras de calidad objetiva frente a alternativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ACE-Step 1.5 | LM 0,6B–4B + DiT (no disponible) | no disponible | MIT | Hugging Face, ModelScope |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo; al entrenarse con datos con licencia, libres de regalías y sintéticos, el riesgo de sesgo depende de la composición real del dataset, que no se detalla.
- Riesgo de alucinación: como modelo generativo, puede producir letras o estructuras musicales incoherentes con la indicación, especialmente en consultas ambiguas o en idiomas poco representados.
- Limitaciones de contexto e idioma: aunque se declaran más de 50 idiomas, no se especifica la calidad por idioma ni la longitud de contexto del LM.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero conviene verificar las condiciones de los datos de entrenamiento y de los pesos concretos que se distribuyen.
- Caveats para producción: no se documentan cuantizaciones oficiales, latencia en GPU de gama baja ni comportamiento en cargas concurrentes; la variante turbo elimina CFG, lo que puede reducir el control fino sobre el resultado.
- El repositorio tiene muy pocas descargas (26) y ningún like en el momento de la consulta, lo que sugiere una adopción aún limitada.

## Enlaces

- Hugging Face: https://huggingface.co/kimanhvn/Ace-Step1.5
- Página del proyecto: https://ace-step.github.io/ace-step-v1.5.github.io/
- Colección en Hugging Face: https://huggingface.co/collections/ACE-Step/ace-step-15
- ModelScope: https://modelscope.cn/models/ACE-Step/Ace-Step1.5
- Demo en Spaces: https://huggingface.co/spaces/ACE-Step/Ace-Step-v1.5
- Discord: https://discord.gg/PeWDxrkdj7
- Informe técnico (arXiv): https://arxiv.org/abs/2602.00744
- Repositorio GitHub: https://github.com/ace-step/ACE-Step-1.5
