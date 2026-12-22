# lilgoose777/himalaya-tts-115m

## Resumen

Himalaya TTS 115M es un modelo de síntesis de voz (text-to-speech) bilingüe nepalí-inglés desarrollado por el usuario lilgoose777 y publicado en Hugging Face bajo el identificador `lilgoose777/himalaya-tts-115m`. Con 115.320.514 parámetros, está diseñado para funcionar en el ecosistema `pocket-tts`, una librería orientada a modelos TTS ligeros, y su rasgo más destacable es el soporte de clonación de voz zero-shot, es decir, la capacidad de imitar una voz de referencia sin necesidad de reentrenamiento.

El modelo aborda un problema poco cubierto en el ecosistema open source: la síntesis de voz de calidad para nepalí, un idioma con escasos recursos, combinada con inglés en un único checkpoint. Su relevancia actual radica en que los modelos TTS multilingües de código abierto suelen concentrarse en idiomas europeos o asiáticos mayoritarios, dejando fuera lenguas como el nepalí. La ficha técnica del repositorio menciona destilación de conocimiento como técnica de entrenamiento, lo que sugiere que el modelo se ha comprimido a partir de un modelo docente de mayor tamaño.

El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargar los pesos. La licencia es `himalaya-research-only`, lo que limita su uso a fines de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como `pocket-tts`; no se detalla si es transformer, VITS, difusión o híbrida) |
| Parámetros totales | 115.320.514 (≈115 M) |
| Parámetros activos | no disponible (no es MoE según los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | nepalí (ne) e inglés (en), bilingüe |
| Licencia | himalaya-research-only (solo investigación) |
| Formato de pesos | safetensors |
| Pipeline | text-to-speech |
| Librería | pocket-tts |
| Tamaño del repositorio | 0,5 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Clonación de voz | zero-shot (según etiquetas) |
| Técnica de entrenamiento | destilación de conocimiento (según etiquetas) |

## Arquitectura y entrenamiento

Los metadatos disponibles no especifican la arquitectura interna del modelo: no se indica si se trata de un transformer, un modelo basado en VITS, un sistema de difusión o una arquitectura híbrida. Lo único que se conoce es que pertenece a la familia `pocket-tts` y que sus pesos están en formato safetensors con un total de 115.320.514 parámetros. El tamaño del repositorio (0,5 GB) es coherente con un modelo de ~115 M de parámetros en precisión de 16 bits o similar.

En cuanto al entrenamiento, la única información disponible es la etiqueta `knowledge-distillation`, que indica que el modelo se ha obtenido mediante destilación de conocimiento, presumiblemente desde un modelo docente de mayor tamaño hacia este modelo estudiante de 115 M. No se dispone de datos sobre el número de tokens de audio, la composición del dataset, la duración total de las grabaciones ni sobre si se aplicó algún tipo de ajuste fino con preferencias (RLHF/DPO), algo poco habitual en modelos TTS. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o mecanismos de atención lineal.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en nepalí e inglés.
- Clonación de voz zero-shot: según las etiquetas del repositorio, el modelo puede imitar una voz de referencia sin reentrenamiento.
- Bilingüismo nepalí-inglés en un único checkpoint, lo que permite alternar idiomas dentro de una misma aplicación.
- Modelo ligero (115 M de parámetros) apto para entornos con recursos limitados.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de razonamiento explícito, ya que se trata de un modelo puramente TTS.
- No se especifica soporte de control de prosodia, emoción, velocidad o marcas SSML.

## Casos de uso

- Lectura de noticias y contenido web en nepalí: el modelo puede convertir artículos o boletines en audio para usuarios nepalófonos, un caso de accesibilidad relevante dado que pocos motores TTS comerciales cubren este idioma.
- Audiolibros y narración de documentos: con 115 M de parámetros y pesos de 0,5 GB, puede desplegarse en servidores modestos para narrar textos largos en nepalí o inglés.
- Asistentes de voz para atención al ciudadano: integrado en un chatbot de servicios públicos en Nepal, el modelo permite responder por voz en nepalí, con la ventaja de la clonación zero-shot para adoptar una voz institucional concreta.
- Doblaje y localización de contenido educativo: traducción de materiales formativos al nepalí y generación de la pista de voz correspondiente, usando la clonación zero-shot para mantener la voz del narrador original.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de interfaces, correos o mensajes en nepalí e inglés en aplicaciones móviles o de escritorio.
- Investigación en TTS de bajos recursos: el modelo sirve como base para experimentos académicos sobre destilación de conocimiento y clonación de voz en idiomas con pocos datos, dado que su licencia es exclusivamente de investigación.
- Prototipado de interfaces conversacionales bilingües: equipos que desarrollan productos para el mercado nepalí pueden evaluar la calidad del TTS antes de invertir en un motor comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay métricas de MOS (Mean Opinion Score), WER de transcripción inversa, similitud de hablante ni comparaciones con otros sistemas TTS en los metadatos del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño (115 M de parámetros y repositorio de 0,5 GB), es razonable esperar que quepa en GPU consumer de gama media-baja con varios GB de VRAM, aunque no se documenta la huella exacta en tiempo de ejecución.
- GPU recomendadas: no disponible. Un modelo de este tamaño no requiere A100 ni H100; cabría esperar funcionamiento en RTX 3060, RTX 4060 o similares, pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño, aunque sin confirmación oficial.
- Opciones de despliegue: la librería indicada es `pocket-tts`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que además no son herramientas orientadas a TTS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas concretas. Los modelos TTS open source bilingües con clonación zero-shot y soporte de nepalí son escasos, y los metadatos del repositorio no incluyen referencias a modelos comparables ni resultados de benchmarks. Por tanto, la comparativa se marca como no disponible.

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Himalaya TTS 115M | 115 M | no disponible | ne, en | himalaya-research-only | gated en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: `himalaya-research-only` impide el uso comercial del modelo sin autorización expresa; cualquier despliegue en producción requeriría negociar una licencia distinta.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que añade fricción a la descarga y al uso en pipelines automatizados.
- Documentación muy escasa: no hay información sobre arquitectura, dataset, métricas de calidad ni requisitos de hardware, lo que dificulta evaluar su fiabilidad en producción.
- Riesgo de alucinación y artefactos de audio: como todo modelo TTS, puede generar pronunciaciones incorrectas, prosodia artificial o artefactos en textos largos o con caracteres fuera del dominio de entrenamiento; no hay benchmarks que cuantifiquen este riesgo.
- Cobertura lingüística limitada a nepalí e inglés: no se documenta soporte para otros idiomas ni para mezclas de código más allá de estos dos.
- Clonación de voz zero-shot: implica riesgos de uso indebido (suplantación de identidad, deepfakes de audio); la licencia de solo investigación mitiga parcialmente este riesgo, pero conviene aplicar salvaguardas en cualquier despliegue.
- Sesgos conocidos: no disponible. No se documenta la composición demográfica del dataset de audio, por lo que no puede evaluarse el sesgo de hablante, género o acento.
- Sin datos de contexto: al ser un modelo TTS, la noción de longitud de contexto no aplica del mismo modo que en LLM, pero no se especifica la longitud máxima de texto sintetizable por llamada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lilgoose777/himalaya-tts-115m
- No se han encontrado otros enlaces (papers, blogs, repositorios de código o demos) en la información disponible.
