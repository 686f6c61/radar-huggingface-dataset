# collapse-python/ClassicalChinese-V3

## Resumen

ClassicalChinese-V3 es un modelo de generación de texto en chino clásico (文言文) desarrollado por el usuario collapse-python y publicado en Hugging Face. Se trata de un modelo de aproximadamente 0,25B de parámetros (247.786.112 según su model card) construido sobre la arquitectura del decodificador de texto Muse-Glimmer, y entrenado específicamente para conversación y preguntas en chino clásico, con soporte de lectura tanto en tradicional como en simplificado y respuestas en tradicional.

El modelo se presenta como una herramienta especializada y ligera para tareas de filología y divulgación del chino clásico: definición de conceptos, comentario de obras clásicas y diálogo breve en registro literario. Su interés radica en la combinación de un tamaño reducido (apto para ejecución en hardware modesto), una arquitectura y código personalizados (`MuseGlimmerHFForCausalLM`, que exige `trust_remote_code=True`) y un proceso de entrenamiento en tres fases que incluye preentrenamiento sobre 10B tokens de corpus de chino antiguo, SFT con datos de destilación y, por último, ajuste consciente de cuantización en NVFP4.

Su relevancia actual es limitada en alcance pero clara en nicho: es un ejemplo de modelo de dominio muy específico, con 0 descargas y 0 likes en el momento de la consulta, licencia AGPL-3.0 y publicación reciente (creado el 1 de enero de 2027).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de texto Muse-Glimmer (implementación personalizada `MuseGlimmerHFForCausalLM`) |
| Parametros totales | 247.786.112 (aprox. 0,25B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos F32 en safetensors; cuantización NVFP4 aplicada durante el QAT; existen versiones GGUF en repositorio aparte |
| Idiomas soportados | Chino (tradicional y simplificado), con respuestas generadas en chino clásico tradicional |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (F32, 243 tensores, 991.170.376 bytes), GGUF, y código de modelo propio en `hf_model.py` / `model.py` |

## Arquitectura y entrenamiento

El modelo utiliza el decodificador de texto de la arquitectura Muse-Glimmer, empaquetado como una implementación personalizada de Transformers (`MuseGlimmerHFForCausalLM`) que requiere `trust_remote_code=True`. La model card define el modelo como un modelo de caracteres (字符级) para chino clásico, aunque el repositorio incluye vocabulario y ficheros de merges (`vocab.json`, `merges.txt`), lo que sugiere un tokenizador basado en BPE en lugar de un tokenizador con vocabulario cerrado de caracteres. Esta discrepancia no se aclara en la documentación publicada.

El entrenamiento se describe en tres etapas: primero un preentrenamiento sobre 10B tokens de corpus de chino antiguo; después un SFT con datos de conversación destilados de un profesor y un corpus de diálogo en chino clásico tradicional; y por último un ajuste consciente de cuantización (QAT) en NVFP4. El formato de chat que aplica la plantilla es `問：{contenido}\n` y se completa con `答：` al generar. No se documentan detalles sobre el corpus, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto en chino clásico (文言文) con respuestas en registro tradicional.
- Lectura de entradas tanto en chino tradicional como en chino simplificado.
- Conversación y preguntas de tipo pregunta-respuesta mediante plantilla de chat con prefijos `問：` y `答：`.
- Explicación de conceptos y comentario breve de obras del canon clásico (名篇釋義, 義理).
- Diálogo breve en registro literario (fragmentos de estilo clásico).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No se documenta soporte de visión ni audio.
- Capacidades multilingües limitadas al chino; el autor advierte que las entradas en chino vernáculo (白話) pueden producir respuestas inestables.
- Generación determinista disponible en el ejemplo con `do_sample=False`.

## Casos de uso

- Glosario y definición de términos clásicos: el modelo responde a preguntas directas del tipo "何謂仁？" con una definición en chino clásico, lo que permite construir fichas terminológicas de un corpus de textos antiguos.
- Comentario de obras clásicas: dado un fragmento de una obra reconocida, el modelo puede generar una glosa breve en registro literario (名篇釋義, 義理), útil como borrador para materiales de estudio.
- Asistente de consulta en entornos educativos de chino clásico: integrado en un chat con plantilla `問：`/`答：`, sirve como ejercicio de lectura guiada y resolución de dudas sobre pasajes literarios.
- Generación de texto de estilo clásico para ejercicios de caligrafía o composición: peticiones de frases y párrafos breves en文言文 que luego se transcriben en materiales pedagógicos.
- Aplicaciones de bajo coste en hardware modesto: al tratarse de un modelo de ~0,25B con pesos F32 (~1 GB) y variantes GGUF, puede desplegarse en portátiles o equipos sin GPU dedicada para aplicaciones de escritorio o talleres de divulgación.
- Prototipado de interfaces conversacionales con plantilla de chat personalizada: el formato de mensajes es explícito y simple, por lo que se integra en un backend de texto sin requerir lógica adicional de chat template.
- Normalización de citas y paráfrasis en registro literario: reformulación de frases breves en chino clásico para ediciones digitales o wikis temáticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los pesos en safetensors están en F32: 991.170.376 bytes (~0,92 GiB) para 247.786.112 parámetros. La GPU recomendada depende del runtime, pero un modelo de ~0,25B en F32 cabe con holgura en cualquier GPU consumer.
- VRAM estimada para inferencia:
  - F32 completo: aproximadamente 1,0–1,5 GB de VRAM, incluyendo activaciones y KV cache.
  - Version GGUF (existe en `collapse-python/ClassicalChinese-v3-GGUF`): el consumo sería notablemente inferior, pero la model card no detalla los niveles de cuantización disponibles.
- GPU recomendadas: RTX 4090 (24 GB) y superiores sobran; funcionaría también en RTX 3060/4060, T4, A10 y similares, aunque el ejemplo oficial del autor ejecuta en CPU/GPU con PyTorch y `trust_remote_code=True`.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM.from_pretrained` con `trust_remote_code=True`); llama.cpp u otros runtimes GGUF a través de las variantes publicadas en el repositorio GGUF; no se documentan recetas para vLLM, TGI, Ollama ni SGLang.
- Latencia y throughput: no disponibles.
- El autor señala que es un modelo adecuado para respuestas y preguntas cortas; no recomienda long-form reasoning.

## Comparativa con modelos similares

No disponible. La model card no cita modelos comparables de referencia ni benchmarks frente a otras alternativas de chino clásico.

## Limitaciones y advertencias

- Es un modelo pequeño (~0,25B) y de carácter específico: el propio autor indica que no garantiza conocimiento moderno, razonamiento de largo alcance ni precisión histórica.
- Las entradas en chino vernáculo (白話) o en idiomas distintos del chino pueden producir respuestas inestables.
- Riesgo de alucinación en citas y datos históricos: al no verificar hechos, puede presentar atribuciones, fechas y referencias inventadas o incorrectas.
- La plantilla de chat asume rol de usuario; con mensajes de sistema o de tipo `assistant` no hay documentación sobre el comportamiento.
- Licencia AGPL-3.0: cualquier uso derivado (incluido ofrecer el modelo como servicio) implica obligaciones de publicación de código bajo AGPL; es un punto crítico para uso comercial cerrado.
- El código de modelo es personalizado (`MuseGlimmerHFForCausalLM`) y exige `trust_remote_code=True`, lo que supone ejecutar código no revisado del autor.
- El repositorio no documenta longitud de contexto, composición del dataset, división idioma/registro ni detalles de evaluación; la ausencia de benchmarks impide validar su calidad objetiva frente a alternativas.
- Con 0 descargas y 0 likes en el momento de la consulta, no existe validación pública de terceros.
- No se documenta si el QAT en NVFP4 deja los pesos finalmente publicados en formato que un runtime estándar pueda ejecutar sin el código propio del repo.
- El peso F32 de safetensors coincide en nombre de fichero con el ejemplo de carga que usa `dtype=torch.float32`, pero no se detalla compatibilidad con versiones de Transformers más allá del fork propio.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/collapse-python/ClassicalChinese-V3
- Variante GGUF: https://huggingface.co/collapse-python/ClassicalChinese-v3-GGUF
- Versión anterior V2: https://huggingface.co/collapse-python/ClassicalChinese-V2
- No se han encontrado papers, blogs ni repositorios adicionales en la información disponible.
