# kanameaijp/punct-restore-multilingual-small

## Resumen

punct-restore-multilingual-small es un modelo de clasificación de tokens especializado en restaurar puntuación y mayúsculas iniciales en texto sin puntuar y en minúsculas, típico de la salida de sistemas de reconocimiento automático del habla (ASR). Lo desarrolla kanameaijp (kanameai) y se distribuye con licencia MIT. Con 140,6 millones de parámetros, está afinado a partir de jhu-clsp/mmBERT-small y cubre once idiomas: japonés, chino, coreano, inglés, alemán, francés, español, italiano, portugués, neerlandés y ruso.

El problema que resuelve es concreto: los transcriptores ASR como Whisper suelen devolver texto en minúsculas y sin signos de puntuación, lo que dificulta la lectura, el subtitulado y el procesamiento posterior. Este modelo recibe esa secuencia plana y predice, token a token, qué signo corresponde y dónde debe ir una mayúscula. Su relevancia actual radica en que incluye idiomas CJK (con signos como 、。？！ y ，。？！) junto a ocho lenguas europeas en un único checkpoint pequeño que corre en CPU.

La evaluación publicada por el autor se limita a conjuntos de prueba propios construidos con Wikipedia, Aozora Bunko y Tatoeba; el propio autor advierte de que todavía no se ha medido sobre transcripciones ASR reales. Existe un hermano mayor, punct-restore-multilingual-base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base mmBERT-small), cabeza de clasificación de tokens |
| Parametros totales | 140.646.156 (141M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; ejecutable en CPU sin cuantización declarada) |
| Idiomas soportados | ja, zh, ko, en, de, fr, es, it, pt, nl, ru |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT multilingüe, y le añade una cabeza de clasificación de tokens para predecir etiquetas de puntuación y capitalización sobre cada token. El resultado es un checkpoint de 141M de parámetros y unos 537 MiB, pensado para inferencia ligera incluso en CPU.

Según la model card, el entrenamiento utilizó únicamente Aozora Bunko (dominio público, dataset globis-university/aozorabunko-clean) y Tatoeba (CC BY 2.0 FR), sin datos de Wikipedia ni salidas de modelos cerrados. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO; al tratarse de una tarea de etiquetado, lo habitual sería entrenamiento supervisado token a token, pero esto no se confirma en la documentación. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal más allá de las propias del encoder base.

## Capacidades

- Restauración de puntuación en texto sin signos: inserta puntos, comas, signos de interrogación y exclamación según el contexto.
- Truecasing: recupera mayúsculas iniciales de frase y de nombres propios en lenguas con distinción de caja.
- Soporte específico de signos CJK: 、。？！ para japonés y ，。？！ para chino, además de la puntuación coreana.
- Cobertura multilingüe de once idiomas en un solo checkpoint.
- Integración como post-proceso de ASR (etiqueta whisper en la model card).
- Uso mediante pipeline token-classification de transformers o mediante el paquete punct-restore (CLI y API Python).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador de tokens, no un modelo generativo.
- No dispone de visión, audio ni modo thinking.

## Casos de uso

- Post-proceso de transcripciones ASR: tras Whisper u otro transcriptor, se pasa el texto en minúsculas por el modelo para obtener un texto legible con puntuación y mayúsculas, lo que mejora actas, subtítulos y notas de reuniones.
- Subtitulado automático: segmentar y puntuar las salidas de ASR antes de generar ficheros SRT/VTT, de modo que cada línea tenga signos coherentes y empiece en mayúscula.
- Normalización de texto para motores de búsqueda y NLP: repuntuar documentos o consultas sin signos antes de indexarlos o de aplicarles análisis sintáctico, mejorando la calidad de los pipelines downstream.
- Limpieza de corpus históricos o digitalizados: textos de Aozora Bunko u otras fuentes que llegan sin puntuación pueden repuntuarse para su publicación o lectura.
- Preproceso para traducción automática: alimentar al traductor con texto puntuado reduce ambigüedades de segmentación, especialmente en frases largas sin comas ni puntos.
- Atención al cliente y chatbots sobre transcripciones de voz: convertir la salida bruta de un sistema de voz a texto en mensajes legibles antes de mostrarlos al usuario o registrarlos en un CRM.
- Procesamiento por lotes en CPU: al ser un modelo de 141M y ejecutable en CPU, encaja en tareas de repuntuación masiva sin GPU dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card), medidos como micro-F1 de puntuación sobre párrafos retenidos de Wikipedia con la puntuación eliminada, no vistos en entrenamiento. No están verificados de forma independiente.

| Idioma | Dataset | Metrica | Valor |
|---|---|---|---|
| Alemán (de) | Wikipedia de (held-out) | punctuation micro-F1 | 0,816 |
| Coreano (ko) | Wikipedia ko (held-out) | punctuation micro-F1 | 0,801 |
| Neerlandés (nl) | Wikipedia nl (held-out) | punctuation micro-F1 | 0,800 |
| Japonés (ja) | Wikipedia ja (held-out) | punctuation micro-F1 | 0,753 |
| Inglés (en) | Wikipedia en (held-out) | punctuation micro-F1 | 0,750 |
| Francés (fr) | Wikipedia fr (held-out) | punctuation micro-F1 | 0,742 |
| Ruso (ru) | Wikipedia ru (held-out) | punctuation micro-F1 | 0,741 |
| Portugués (pt) | Wikipedia pt (held-out) | punctuation micro-F1 | 0,719 |
| Español (es) | Wikipedia es (held-out) | punctuation micro-F1 | 0,717 |
| Italiano (it) | Wikipedia it (held-out) | punctuation micro-F1 | 0,679 |
| Chino (zh) | Wikipedia zh (held-out) | punctuation micro-F1 | 0,667 |

La media sobre los once idiomas es de 0,742 según la model card. El autor la compara con 0,556 de pcs_47lang y señala que en sus cinco idiomas el modelo oliverguhr obtiene 0,774 frente a 0,756 de este modelo, con un tamaño de 559M frente a 141M. En japonés, este modelo logra 0,75 frente a 0,51 del comparado. No se han publicado resultados de benchmarks en la información disponible para tareas distintas de la restauración de puntuación.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa unos 537 MiB en safetensors; la inferencia en FP32 requiere aproximadamente 0,6 GB de memoria, y en FP16 alrededor de 0,3 GB.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM sirve; no requiere A100 ni H100. Una RTX 4090 o una T4 resultan sobredimensionadas para este modelo.
- Cabe holgadamente en GPU de consumo (GTX 1650, RTX 3060, etc.) y también ejecuta en CPU, según indica la model card.
- Opciones de despliegue: transformers (AutoModelForTokenClassification), el paquete punct-restore (CLI y API), y despliegue vía endpoints compatibles (la etiqueta endpoints_compatible está presente). No se documenta soporte explícito de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | F1 (Wikipedia, media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| punct-restore-multilingual-small | 141M | 11 | 0,742 | MIT | Hugging Face |
| oliverguhr/fullstop-punctuation-multilang-large | 559M | 5 (comparados por el autor) | 0,774 (en sus 5 idiomas) | no disponible en la información | Hugging Face |
| pcs_47lang | no disponible | 47 | 0,556 | no disponible en la información | Hugging Face |
| punct-restore-multilingual-base | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Los datos de la comparativa proceden de la propia model card del autor; no se han verificado de forma independiente.

## Limitaciones y advertencias

- No se ha evaluado sobre transcripciones ASR reales: las métricas provienen de Wikipedia, Aozora Bunko y Tatoeba, por lo que el rendimiento en audio real puede diferir.
- Los resultados de benchmarks están declarados por el autor y no verificados de forma independiente (verified: false).
- El chino es el idioma con peor F1 declarado (0,667), seguido del italiano (0,679) y el español (0,717); conviene validar por idioma antes de producción.
- Riesgo de alucinación de puntuación: al ser un clasificador, puede insertar signos donde no corresponden o mantener minúsculas en nombres propios poco frecuentes.
- No es un modelo generativo: no corrige contenido, no reformula y no traduce; solo añade puntuación y mayúsculas.
- La longitud de contexto no está documentada; para textos largos habrá que segmentar en fragmentos.
- Sesgos conocidos: no se documentan en la información disponible; al entrenarse solo con Aozora Bunko y Tatoeba, la distribución de dominio es limitada (literatura japonesa y frases de Tatoeba).
- Licencia MIT: permite uso comercial, pero se recomienda conservar la atribución y revisar las licencias de los datasets de entrenamiento (Tatoeba es CC BY 2.0 FR).
- El paquete punct-restore aún no está en PyPI según la model card (instalación vía git); verificar antes de integrarlo en CI/CD.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kanameaijp/punct-restore-multilingual-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo hermano (base): https://huggingface.co/kanameaijp/punct-restore-multilingual-base
- Repositorio del paquete: https://github.com/kanameai/punct-restore
- Imagen de ejemplo: https://raw.githubusercontent.com/kanameai/punct-restore/main/docs/assets/hero.png
- Dataset Aozora Bunko Clean: https://huggingface.co/datasets/globis-university/aozorabunko-clean
- Dataset Tatoeba: https://tatoeba.org
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
