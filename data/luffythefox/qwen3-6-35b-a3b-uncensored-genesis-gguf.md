# LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF

## Resumen

Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF es una cuantizacion GGUF del modelo HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive, publicada por el usuario LuffyTheFox. Se trata de un modelo de lenguaje multimodal (texto, imagen y video) con arquitectura Mixture of Experts de 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token. El autor aplica sobre el modelo base un procedimiento propio denominado Genesis, descrito como una "reconstruccion de datos" basada en estadistica matematica que actua sobre los pesos en crudo (sin reentrenamiento) para corregir bloques corruptos, desajustes de escala y derivas de media, con el objetivo declarado de mejorar la adherencia a las instrucciones del system prompt.

El modelo parte de una variante "uncensored" del supuesto Qwen3.6, por lo que hereda tanto las capacidades del modelo original como la ausencia de filtros de rechazo. La ficha tecnica se apoya en los datos publicados por el autor: 256 expertos con 8 enrutados mas 1 compartido por token, arquitectura hibrida que combina atencion lineal Gated DeltaNet con atencion softmax completa en proporcion 3:1, 40 capas y 262K tokens de contexto nativo (extensible a 1M con YaRN).

Es relevante ahora porque combina tres tendencias del ecosistema abierto: modelos MoE eficientes en inferencia, soporte multimodal nativo y despliegue en hardware de consumo mediante GGUF. No obstante, conviene tratar con cautela las afirmaciones del autor sobre el algoritmo Genesis, ya que no se acompanan de evaluaciones publicadas ni de documentacion tecnica verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: Gated DeltaNet (atencion lineal) + atencion softmax completa, ratio 3:1 |
| Parametros totales | 34.660.610.688 (~35B) |
| Parametros activos | ~3B por forward pass |
| Longitud de contexto | 262.144 tokens nativo; extensible a 1M con YaRN |
| Tipos de cuantizacion | GGUF (MXFP4 recomendada por el autor); repositorio de 58,4 GB |
| Idiomas soportados | Ingles, chino y multilingue (la model card declara 201 idiomas en el modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero `mmproj` separado para vision) |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido con Mixture of Experts. Cada bloque sigue el patron 10 x (3 x DeltaNet-MoE + 1 x Attention-MoE), lo que da 40 capas en total. La atencion lineal Gated DeltaNet se combina con atencion softmax completa en proporcion 3:1, un diseno orientado a reducir el coste de contexto largo manteniendo capacidad de recuperacion exacta en las capas de atencion completa. El MoE cuenta con 256 expertos, de los cuales 8 son enrutados y 1 compartido por token, lo que explica la diferencia entre los ~35B totales y los ~3B activos. El vocabulario es de 248K tokens.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. Respecto al procedimiento Genesis aplicado por el autor, la model card lo describe como una intervencion numerica sobre los bytes del fichero (sin reentrenamiento) que corrige pesos saturados, desajustes de escala entre capas, deriva de medias, bloques de ceros no dispersos y espectros de pesos distorsionados. Se trata de una afirmacion del autor sin validacion externa publicada; no hay paper, evaluacion reproducible ni comparacion controlada con el modelo base.

## Capacidades

- Generacion de texto conversacional y multiturno con contexto nativo de 262K tokens.
- Razonamiento en modo thinking y modo no-thinking; el autor recomienda mantener al menos 128K de contexto para preservar las capacidades de razonamiento.
- Procesamiento multimodal nativo de imagen y video, siempre que se cargue el fichero `mmproj` junto al GGUF principal.
- Capacidades multilingues: ingles, chino y cobertura multilingue amplia (hasta 201 idiomas segun el modelo base).
- Soporte de instrucciones mediante system prompt, con dos plantillas proporcionadas por el autor (System_Prompt_Base.txt y System_Prompt_Deep.txt).
- Compatibilidad con plantillas de chat Jinja; el autor recomienda `--jinja` en llama.cpp.
- No se documenta explicitamente soporte de tool calling ni de function calling en la informacion disponible.
- No se documenta explicitamente soporte de agentes o razonamiento multi-paso mas alla del modo thinking.

## Casos de uso

- Asistente conversacional sin filtros de contenido: el modelo esta disenado para responder a instrucciones que modelos alineados rechazarian, util en entornos de investigacion sobre comportamiento de modelos o en ficcion creativa sin restricciones.
- Procesamiento de documentos largos: con 262K tokens de contexto nativo puede ingerir libros completos, expedientes o bases de codigo extensas en una sola pasada, apoyandose en las capas de atencion completa para recuperacion precisa.
- Analisis de imagenes y video en local: al ser multimodal nativo y desplegable en GGUF, permite construir pipelines de descripcion de imagenes, extraccion de informacion visual o resumen de video sin depender de APIs externas.
- Prototipado en hardware de consumo: el autor documenta configuraciones funcionales en una RTX 3060 de 12 GB con cuantizacion MXFP4 y offload de expertos MoE a CPU, lo que habilita experimentacion con un modelo de 35B en equipos modestos.
- Investigacion sobre adherencia a instrucciones: el proposito declarado del proyecto Genesis es mejorar el seguimiento del system prompt, por lo que resulta adecuado para estudiar como distintos prompts y configuraciones de muestreo afectan al comportamiento del modelo.
- Generacion creativa multilingue: la cobertura de 201 idiomas del modelo base permite redactar y traducir contenido en lenguas minoritarias, aunque la calidad fuera de ingles y chino no esta documentada.
- Despliegue en pipelines locales con llama.cpp, LM Studio o koboldcpp: al ser GGUF, se integra en herramientas de escritorio y servidores ligeros sin necesidad de infraestructura GPU de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, ni comparaciones cuantitativas con el modelo base que permitan verificar el efecto del procedimiento Genesis.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 58,4 GB, pero la cuantizacion MXFP4 recomendada reduce considerablemente el peso. El autor documenta funcionamiento en una RTX 3060 de 12 GB con offload de expertos MoE a CPU.
- GPU recomendadas: RTX 3060 12 GB como minimo documentado; con 24 GB (RTX 3090, RTX 4090) se puede mantener mas parte del modelo en VRAM; A100 y H100 permiten despliegue completo en GPU.
- Cabe en GPU de consumo: si, con cuantizacion MXFP4 y offload parcial de expertos a CPU. El autor recomienda forzar el maximo de capas MoE a CPU, offload GPU maximo, semilla 42 y cache de expertos MoE de 4096.
- Opciones de despliegue: llama.cpp (con `--jinja`), LM Studio, koboldcpp y otros runtimes compatibles con GGUF. Para vision es necesario cargar el fichero `mmproj` junto al modelo principal.
- Latencia y throughput: no disponibles. No se publican mediciones de tokens por segundo ni latencias en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Uncensored-Genesis (este) | ~35B | ~3B | 262K (1M YaRN) | Apache 2.0 | GGUF | Multimodal, sin benchmarks publicados |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | ~35B | ~3B | no disponible | Apache 2.0 | safetensors | Modelo base del que deriva este GGUF |
| Modelos MoE abiertos de ~30-40B | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables para una comparacion rigurosa |

No se dispone de informacion suficiente para comparar rendimiento con alternativas concretas, ya que no hay benchmarks publicados ni del modelo Genesis ni de su base en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que el procedimiento Genesis mejore el rendimiento o la adherencia a instrucciones respecto al modelo base. Las afirmaciones del autor no estan validadas de forma independiente.
- Modelo "uncensored": carece de filtros de rechazo, lo que implica riesgo de generar contenido danino, ilegal o inapropiado. No es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: como cualquier LLM, puede inventar hechos, citas o codigo. La ausencia de alineacion refuerza este riesgo en dominios factuales.
- Idiomas: la calidad fuera de ingles y chino no esta documentada; el soporte de 201 idiomas es una afirmacion del modelo base sin evaluacion visible.
- Contexto: aunque el contexto nativo es de 262K, el autor advierte que hay que mantener al menos 128K para preservar el razonamiento; reducir el contexto puede degradar capacidades.
- Procedencia dudosa del modelo base: no se ha podido verificar la existencia o las caracteristicas del supuesto Qwen3.6 de Alibaba en la informacion proporcionada; conviene contrastar antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el modelo ni sobre el procedimiento Genesis; la responsabilidad legal del uso recae en el desplegador.
- Configuracion sensible: el autor insiste en parametros concretos (temperature 0.75, top_p 0.75, top_k 20, min_p 0.01, semilla 42, cache de expertos 4096); desviarse de ellos puede degradar el comportamiento de forma no documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Perfil del autor del modelo base: https://huggingface.co/HauhauCS
- Plantilla de chat recomendada: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates/raw/main/chat_template.jinja
- System prompt basico: https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF/raw/main/System_Prompt_Base.txt
- System prompt profundo: https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF/raw/main/System_Prompt_Deep.txt
- Discord del proyecto: https://discord.gg/SZ5vacTXYf
- Contacto del autor: luffythefox@mail.ru (Telegram: @LuffyTheFox)
