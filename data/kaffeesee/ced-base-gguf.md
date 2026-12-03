# Kaffeesee/CED-Base-GGUF

## Resumen

CED-Base GGUF es una conversión a formato GGUF de 8 bits (q8_0) del modelo CED-Base, un etiquetador de audio (audio tagging) desarrollado por el equipo de Speech de Xiaomi MiLM Plus y descrito en el artículo "CED: Consistent ensemble distillation for audio tagging". No se trata de un modelo generativo de lenguaje, sino de un clasificador de audio entrenado sobre AudioSet con 527 clases de eventos sonoros, lo que lo sitúa en la categoría de modelos de clasificación de audio más que en la de LLM.

El modelo original cuenta con aproximadamente 85,7 millones de parámetros y esta conversión GGUF ocupa solo 88 MB (frente a los 327 MB del fichero f32 del que deriva), lo que facilita su despliegue en entornos con recursos limitados. La conversión está pensada para ejecutarse con el runtime audio.cpp, una implementación en C++ orientada a inferencia de modelos de audio.

La relevancia de esta ficha radica en que permite ejecutar un clasificador de audio de referencia (AudioSet, 527 clases) en hardware modesto mediante un único fichero GGUF, sin necesidad de framework de deep learning completo. La licencia Apache-2.0 facilita su uso comercial, aunque la información publicada sobre el modelo es muy escasa y no incluye detalles de entrenamiento ni benchmarks propios de esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de clasificación de audio; el artículo original describe destilación de ensemble consistente, sin detalle de la arquitectura interna en la información disponible) |
| Parametros totales | 85.728.848 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de audio, no generativo) |
| Tipos de cuantizacion | q8_0 (8 bits); existe también la versión f32 de origen |
| Idiomas soportados | no disponible (la clasificación de audio no depende de idioma; las 527 clases de AudioSet son etiquetas de eventos sonoros) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (q8_0); el original en safetensors está en mispeech/ced-base |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de que se trata de un etiquetador de audio entrenado sobre AudioSet con 527 clases, según el artículo "CED: Consistent ensemble distillation for audio tagging" (arXiv:2308.11957). El nombre del artículo sugiere el uso de destilación de ensemble consistente como técnica de entrenamiento, pero no se dispone en la información proporcionada de datos sobre número de tokens, composición del dataset, ni si hubo ajuste con RLHF/DPO (poco probable en un clasificador de audio).

Esta conversión concreta no aporta información sobre el entrenamiento: se limita a convertir el fichero `ced-base-f32.gguf` del repositorio audio-cpp/audio.cpp-gguf a q8_0 mediante la herramienta `audiocpp_gguf`. El autor indica que en los clips probados ambos ficheros (f32 y q8_0) dieron las mismas puntuaciones, lo que sugiere una pérdida de precisión mínima en la cuantización a 8 bits.

## Capacidades

- Clasificación de audio en 527 clases de eventos sonoros (etiquetas de AudioSet).
- Etiquetado de audio (audio tagging) sobre clips de audio.
- Inferencia mediante el runtime audio.cpp con el comando `audiocpp_cli --task cls --family ced`.
- No es un modelo generativo: no produce texto, código ni razonamiento.
- No dispone de soporte documentado de tool calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües (no aplica a clasificación de eventos sonoros).
- No se documentan capacidades de visión, audio generativo ni modo thinking.

## Casos de uso

- Moderación de contenido sonoro: clasificar clips de audio en las 527 categorías de AudioSet para detectar eventos como gritos, alarmas o música, aprovechando que el modelo ocupa solo 88 MB y puede ejecutarse en servidores modestos.
- Indexado y búsqueda de archivos de audio: etiquetar automáticamente grandes volúmenes de grabaciones con categorías de AudioSet para permitir búsqueda por tipo de sonido.
- Monitorización acústica en entornos industriales o urbanos: detectar eventos sonoros concretos (sirenas, maquinaria, roturas) mediante un clasificador ligero desplegado en dispositivos de borde.
- Análisis de contenido multimedia: preetiquetar pistas de audio de vídeos o podcasts para pipelines de recomendación o catalogación.
- Investigación en audio: servir como línea base reproducible para experimentos de etiquetado de audio, dado que el fichero GGUF se ejecuta con audio.cpp en cualquier máquina.
- Prototipado rápido en C++: integrar la clasificación de audio en aplicaciones nativas sin dependencias de Python ni de frameworks de deep learning pesados, gracias al runtime audio.cpp.
- Filtrado previo en sistemas de reconocimiento de voz o música: descartar o enrutar clips según su contenido sonoro antes de pasarlos a modelos más costosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo indica que, en los clips probados, los ficheros f32 y q8_0 dieron las mismas puntuaciones, sin aportar métricas cuantitativas (mAP, accuracy, etc.) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero q8_0 ocupa 88 MB, por lo que cabe holgadamente en cualquier GPU con al menos 1 GB de VRAM, e incluso podría ejecutarse en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100, H100 ni RTX 4090. Una GPU integrada o una CPU reciente pueden bastar.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual e incluso en muchas integradas.
- Opciones de despliegue: audio.cpp (`audiocpp_cli` con `--task cls --family ced`); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento de CED-Base ni de alternativas comparables (como PANN, AST, BEATs u otros etiquetadores de AudioSet), por lo que no es posible establecer una comparativa rigurosa con números.

## Limitaciones y advertencias

- Modelo de clasificación de audio, no generativo: no sirve para tareas de texto, código, razonamiento ni conversación.
- Solo cubre las 527 clases de AudioSet; eventos sonoros fuera de ese vocabulario no se detectarán correctamente.
- No se dispone de información sobre sesgos del modelo original (posibles desequilibrios por clase en AudioSet).
- Riesgo de falsos positivos y negativos inherente a la clasificación de audio; el autor no documenta métricas de error.
- La cuantización q8_0 puede degradar ligeramente la precisión frente al f32, aunque el autor afirma que en sus pruebas las puntuaciones fueron idénticas.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar el fichero LICENSE incluido y las condiciones del modelo original mispeech/ced-base.
- Dependencia del runtime audio.cpp, un proyecto menos maduro que alternativas como PyTorch o ONNX Runtime; la compatibilidad futura del formato GGUF con audio.cpp no está garantizada.
- Información muy escasa en la model card: sin detalles de entrenamiento, sin benchmarks y sin documentación de idiomas (irrelevante para clasificación de audio, pero relevante para evaluar el modelo).

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/Kaffeesee/CED-Base-GGUF
- Modelo base original: https://huggingface.co/mispeech/ced-base
- Repositorio de ficheros GGUF de audio.cpp (origen de la conversión): https://huggingface.co/audio-cpp/audio.cpp-gguf/tree/main/CED-GGUF
- Artículo CED: Consistent ensemble distillation for audio tagging: https://arxiv.org/abs/2308.11957
- Código del modelo CED: https://github.com/RicherMans/CED
- Runtime audio.cpp: https://github.com/0xShug0/audio.cpp
