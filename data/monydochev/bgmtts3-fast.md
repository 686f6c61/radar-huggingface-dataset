# monydochev/bgmtts3-fast

## Resumen

bgmtts3-fast es un modelo de síntesis de voz (text-to-speech) en búlgaro desarrollado por monydochev como parte del proyecto Glas BG, una iniciativa de BRAIN++ orientada a crear modelos abiertos y gratuitos para el idioma búlgaro. Se trata de un fine-tuning de SebastianBodza/Kartoffel-TinyVoca-v0.4 (relación `finetune`) que reproduce las seis voces del modelo bgmtts3 en una variante optimizada para velocidad sobre CPU.

El modelo se distribuye en formato ONNX y está diseñado explícitamente para dispositivos con recursos limitados: según la model card, es aproximadamente 2 veces más rápido en teléfono y 3 veces más rápido en portátil que bgmtts3 sobre un único hilo de CPU, lo que lo hace adecuado para inferencia local en navegador (ONNX Runtime Web) o en equipos sin GPU.

La versión actual es una release temprana (0.2.0) entrenada más tiempo que la 0.1.0, con mejoras de error en espectro (31 %), tono (44 %) y duraciones (24 %) sobre textos no vistos. El repositorio ocupa 0,2 GB e incluye pesos en fp16 (59 MB) y una variante cuantizada q8 (33 MB), además de un modelo de acentos de 18 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS derivado de Kartoffel-TinyVoca-v0.4; se distribuye en dos componentes ONNX: texto y sonido) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 y q8 (ONNX) |
| Idiomas soportados | búlgaro (bg), inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (text.fp16.onnx, sound.fp16.onnx, text.q8.onnx, sound.q8.onnx) |

## Arquitectura y entrenamiento

No se dispone de detalles completos de la arquitectura interna en la información proporcionada. El modelo es un fine-tuning de SebastianBodza/Kartoffel-TinyVoca-v0.4 y se distribuye en dos modelos ONNX separados: uno de texto (`text`) y otro de sonido (`sound`), disponibles en precisión fp16 (59 MB en total) y cuantización q8 (33 MB, activada con `small=True`). Adicionalmente se incluye un modelo de acentos (stress model) de 18 MB, relevante para la colocación de estrés en búlgaro.

Sobre el entrenamiento, la model card indica que la versión 0.2.0 se entrenó más tiempo que la 0.1.0, reduciendo el error espectral en un 31 %, el error de tono en un 44 % y el error en duraciones en un 24 % sobre textos fuera del conjunto de entrenamiento. No se detalla el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz en búlgaro con seis voces seleccionables mediante etiquetas en corchetes: [жена], [мъж], [жена2], [мъж2], [жена3] y [мъж3].
- Soporte de etiquetas de cambio de voz dentro del texto, lo que permite diálogos multi-voz en una misma generación.
- Modelo de acentos incluido (18 MB) para la correcta colocación del estrés léxico en búlgaro.
- Inferencia en CPU sobre un solo hilo, con rendimiento medido desde 1,3 hasta 5,7 segundos de audio por segundo de cómputo en teléfonos y 17 en MacBook (M5 Max).
- Ejecución en navegador mediante ONNX Runtime Web (Chrome y Safari).
- Variante cuantizada (q8) para despliegue con menor huella de memoria.
- No dispone de soporte documentado de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura de noticias o artículos en aplicaciones móviles: con 33–59 MB de pesos y ONNX Runtime, el modelo puede integrarse en apps Android/iOS o web para leer contenido en búlgaro sin conexión, manteniendo 1,3–5,7 segundos de audio por segundo de CPU en teléfonos de gama media y alta.
- Audiolibros y narración de ficción: las seis voces permiten asignar voces distintas a narrador y personajes mediante etiquetas en corchetes, como demuestran los ejemplos de relato y diálogo de la model card.
- Accesibilidad en aplicaciones web: la demo en Hugging Face Spaces y el soporte de ONNX Runtime Web permiten leer en voz alta contenido de una página directamente en el navegador del usuario, sin servidor.
- Publicidad y avisos hablados: el ejemplo de anuncio de la model card muestra que el modelo genera locuciones promocionales con voz [жена3] en un solo paso, útil para campañas o avisos por megafonía.
- Asistentes de voz locales en dispositivos embebidos: al funcionar en una sola hebra de CPU y con un modelo q8 de 33 MB, es viable en Raspberry Pi o dispositivos IoT con limitaciones de memoria y sin GPU.
- Cuentacuentos infantiles y contenido educativo: el ejemplo de cuento con alternancia de voces demuestra la capacidad de generar narraciones con varios personajes para apps educativas.
- Prototipado de sistemas de lectura en búlgaro para investigación: al ser CC BY 4.0, el modelo puede usarse y modificarse libremente en proyectos académicos y comerciales con atribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, dado que se trata de un modelo de síntesis de voz. La model card sí proporciona métricas de velocidad en segundos de audio generados por segundo de cómputo sobre un solo hilo:

| Dispositivo | bgmtts3-fast | bgmtts3 (small) |
|---|---|---|
| Samsung Galaxy M32 | 1,3 | 0,6 |
| Samsung Galaxy Tab A9 Plus | 1,6 | 0,7 |
| Motorola Moto G71 5G | 1,7 | 0,8 |
| Samsung Galaxy S20 | 2,3 | 1,1 |
| Samsung Galaxy S24 | 3,6 | 1,7 |
| iPhone 13 | 4,8 | 2,2 |
| iPhone 15 | 5,7 | 2,6 |
| MacBook (M5 Max), Python | 17 | 5 |

Según la model card, estas mediciones en teléfono se realizaron con ONNX Runtime Web en Chrome o Safari, promediando tres frases, y no contabilizan la preparación de texto en el caso de bgmtts3-fast. No se publican métricas de calidad subjetiva (MOS) ni comparaciones con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo está diseñado para CPU. El paquete completo fp16 ocupa 59 MB y la variante q8, 33 MB, a los que se suman 18 MB del modelo de acentos.
- GPU recomendadas: no aplica; no se documenta despliegue con GPU.
- Cabe en cualquier GPU de consumo y también en dispositivos sin GPU, incluidos teléfonos móviles y portátiles.
- Opciones de despliegue: ONNX Runtime (incluida la variante Web para navegador) y Python. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento estimado: 1,3–5,7 segundos de audio por segundo de CPU en smartphones y hasta 17 en MacBook M5 Max, sobre una sola hebra (datos de la model card).

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| bgmtts3-fast | TTS ONNX (fine-tune de Kartoffel-TinyVoca-v0.4) | 33–59 MB + 18 MB acentos | bg, en | CC BY 4.0 | Optimizado para CPU; 6 voces; ~2–3× más rápido que bgmtts3 |
| bgmtts3 (small) | TTS (modelo base de la familia) | no disponible | bg, en | CC BY 4.0 | Mismas 6 voces; menor velocidad (0,6–2,6 en móviles) |
| Kartoffel-TinyVoca-v0.4 | TTS (modelo base del que deriva) | no disponible | no disponible | no disponible | Relación `finetune` declarada en la model card |

No se dispone de información sobre otros modelos TTS en búlgaro comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Versión temprana (0.2.0): la propia model card indica que es una release inicial, entrenada más tiempo que la 0.1.0 pero sin garantías de estabilidad.
- Riesgo de alucinación o artefactos de voz: no se documentan métricas de naturalidad (MOS) ni de inteligibilidad, por lo que la calidad subjetiva no está cuantificada.
- Cobertura lingüística limitada: el modelo se ha entrenado para búlgaro, con inglés listado entre los idiomas soportados, pero los ejemplos de la model card son exclusivamente en búlgaro.
- No hay soporte documentado de tool calling, agentes ni entrada multimodal.
- Las mediciones de velocidad excluyen la preparación de texto en bgmtts3-fast, por lo que la latencia real en producción será algo mayor que la cifra reportada.
- Licencia CC BY 4.0: permite uso comercial y modificación siempre que se atribuya la autoría; no se documentan restricciones adicionales.
- Al ser un modelo basado en ONNX y con dos componentes separados (texto y sonido), su integración requiere gestionar ambos grafos y el modelo de acentos, lo que añade complejidad frente a un modelo TTS monolítico.

## Enlaces

- Hugging Face: https://huggingface.co/monydochev/bgmtts3-fast
- Demo en navegador (Space): https://huggingface.co/spaces/monydochev/bgmtts3-fast-demo
- Modelo bgmtts3 (versión no optimizada): https://huggingface.co/monydochev/bgmtts3
- Modelo base: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-v0.4
- Proyecto Glas BG (BRAIN++): https://brainplusplus.bg/bg/glas-bg/
