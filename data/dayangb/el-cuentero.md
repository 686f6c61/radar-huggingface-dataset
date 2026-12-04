# DayanGB/el-cuentero

## Resumen

El Cuentero es un modelo de lenguaje en español de 20,4 millones de parámetros entrenado desde cero por DayanGB como trabajo final de la asignatura de Inteligencia Artificial en la Institución Universitaria del Putumayo (Mocoa, Colombia). Se trata de un transformer solo-decodificador de estilo GPT con 8 bloques, dimensión oculta de 384 y una ventana de contexto de 256 tokens, entrenado sobre aproximadamente 100 MB de texto extraído de la Wikipedia en español y ejecutado en una única GPU de consumo (RTX 5060 con 8 GB de VRAM).

El modelo es la base del proyecto *El Cuentero*, concebido para la generación de cuentos y leyendas colombianas, aunque en su estado actual no ha recibido ajuste fino supervisado ni alineación (RLHF/DPO): sabe continuar texto en español pero no está especializado en ninguna tarea concreta. Su relevancia es fundamentalmente educativa y de reproducibilidad: demuestra que es posible entrenar un LLM funcional desde cero en hardware de consumo y documentar el proceso completo.

No debe confundirse con un modelo listo para producción. Con 20,4 M de parámetros y una perplejidad de validación de 37,8, su utilidad práctica se limita a experimentación, docencia y como punto de partida para proyectos de ajuste fino sobre literatura hispanohablante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer solo-decodificador (estilo GPT) |
| Parametros totales | 20.438.784 (20,4 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF/ONNX) |
| Idiomas soportados | espanol |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors), tokenizer.json (BPE byte-level) |
| Bloques (capas) | 8 |
| Dimension del modelo (d_model) | 384 |
| Cabezas de atencion | 6 |
| Vocabulario | 16.000 tokens (BPE byte-level) |
| Dropout | configurable via config.json |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only clasica con 8 bloques, d_model de 384, 6 cabezas de atencion y embeddings de tokens compartidos con la capa de salida (weight tying entre `tok_emb` y `lm_head`, segun indica el autor en el codigo de carga). El tokenizador es un BPE byte-level con vocabulario de 16.000 entradas, entrenado presumiblemente sobre el mismo corpus. No se documentan innovaciones como atencion lineal, decodificacion especulativa ni capas MoE.

El entrenamiento se realizo desde cero sobre aproximadamente 100 MB de texto de la Wikipedia en español, en una laptop equipada con una RTX 5060 de 8 GB. No se especifican en la model card el numero exacto de tokens procesados, la composicion detallada del dataset, la duracion del entrenamiento ni si hubo fases de ajuste (SFT, RLHF o DPO). El autor indica explicitamente que el modelo "todavia no fue ajustado para ninguna tarea". Los resultados reportados son una loss de validacion de 3,6324 y una perplejidad de 37,8.

## Capacidades

- Generacion de texto en espanol: continuacion de prompts y textos breves con apariencia de espanol gramatical.
- Formato conversacional basico mediante etiquetas especiales (`<user>`, `<assistant>`, `<eos>`), tal como muestra el ejemplo de la model card.
- Condicionamiento por instrucciones simples incluidas en el prompt (por ejemplo, tono o moraleja en el ejemplo del Mohan).
- Generacion con parametros de muestreo: temperatura, top-k y limite de tokens nuevos.
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento (thinking mode), vision, audio ni capacidades multimodales.
- Capacidades multilingues limitadas al espanol; no se documenta soporte de otros idiomas.
- No se documenta soporte de agentes ni razonamiento multi-paso.

## Casos de uso

- Docencia y aprendizaje de LLM desde cero: el modelo sirve como referencia reproducible para asignaturas de IA, ya que incluye el codigo de modelado (`modeling/models/transformer.py`), el tokenizador y los pesos en un repositorio de 0,1 GB que cabe en cualquier entorno.
- Generacion de cuentos y leyendas colombianas como prototipo: el modelo puede continuar prompts tematicos (por ejemplo, el Mohan, el rio, personajes infantiles) para explorar la viabilidad de un generador de narrativa folclorica antes de invertir en un modelo mayor o en ajuste fino.
- Experimentacion con ajuste fino: al ser un modelo base pequeno y con licencia Apache 2.0, es un banco de pruebas ideal para probar tecnicas de SFT, LoRA o DPO sobre un corpus de literatura hispanoamericana sin requerir GPUs de datacenter.
- Investigacion sobre tokenizacion en espanol: su vocabulario BPE de 16.000 tokens permite estudiar el impacto de la compresion lexica en un idioma con morfologia rica como el espanol.
- Generacion de texto asistida en entornos con recursos minimos: puede ejecutarse en CPU o en GPUs de gama baja (incluso integradas) para tareas de autocompletado o generacion de frases cortas donde la coherencia a largo plazo no sea critica.
- Evaluacion comparativa de tecnicas de entrenamiento: sirve como baseline de perplejidad (37,8) frente a modelos del mismo tamano entrenados con otros corpus o hiperparametros, en el contexto de trabajos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento reportado por el autor es:

| Metrica | Valor |
|---|---|
| Loss de validacion | 3,6324 |
| Perplejidad | 37,8 |

No se proporcionan comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (20,4 M de parametros en fp32 ocupan aproximadamente 82 MB; en fp16, unos 41 MB). El repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el propio autor lo entreno en una RTX 5060 de 8 GB, pero la inferencia es viable en GPUs mucho menores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050 en adelante) e incluso en CPU.
- Opciones de despliegue: el modelo requiere cargar el codigo de modelado incluido en el repositorio (`modeling/models/transformer.py`) junto con safetensors y tokenizers. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI; al no publicarse pesos en GGUF, llama.cpp y Ollama no son opciones directas sin conversion previa.
- Latencia y throughput estimados: no disponibles. Por el tamano del modelo, la generacion de 200 tokens es cuestion de milisegundos en GPU y de pocos segundos en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparacion rigurosa. A modo orientativo, se comparan caracteristicas estructurales con alternativas de tamano similar:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| El Cuentero (DayanGB) | 20,4 M | 256 | Apache 2.0 | Hugging Face |
| GPT-2 small (OpenAI) | 124 M | 1.024 | MIT | Hugging Face |
| TinyLlama 1.1B | 1,1 B | 2.048 | Apache 2.0 | Hugging Face |
| SmolLM-135M (HuggingFace) | 135 M | 2.048 | Apache 2.0 | Hugging Face |

El Cuentero es aproximadamente 6 veces mas pequeno que GPT-2 small y un orden de magnitud menor que SmolLM-135M, con una ventana de contexto tambien muy reducida (256 frente a 1.024-2.048). Su ventaja diferencial es el entrenamiento nativo en espanol y su caracter didactico y reproducible; sus alternativas ofrecen mayor capacidad y contexto, pero no estan especializadas en espanol ni documentan el proceso de entrenamiento desde cero con el mismo nivel de detalle.

## Limitaciones y advertencias

- Modelo muy pequeno: el propio autor advierte que genera texto con apariencia de espanol pero sin coherencia a larga distancia ni datos fiables.
- Riesgo alto de alucinacion: al ser un modelo base sin alineacion, no distingue hechos de invencion y puede producir afirmaciones falsas con fluidez.
- Contexto muy limitado (256 tokens): insuficiente para conversaciones multi-turno, documentos largos o razonamiento encadenado.
- Sin ajuste fino ni alineacion: no ha pasado por SFT, RLHF ni DPO, por lo que no sigue instrucciones de forma fiable fuera del formato `<user>`/`<assistant>`.
- Sesgos: al entrenarse sobre Wikipedia en espanol, hereda los sesgos de cobertura y representacion de esa fuente; no se documenta ninguna mitigacion.
- Limitacion idiomatica: solo espanol; no se garantiza un comportamiento correcto en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, pero al ser un modelo base sin garantias, su uso en produccion requeriria ajuste fino y evaluacion previas.
- Carga no estandar: requiere importar el codigo de modelado del repositorio y usar `strict=False` al cargar el state dict (por el weight tying), lo que complica la integracion con frameworks estandar.
- Sin soporte documentado de cuantizacion ni de formatos GGUF/ONNX, lo que limita su despliegue en herramientas como llama.cpp u Ollama sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DayanGB/el-cuentero
- Repositorio del proyecto (incluido en el snapshot del modelo: `modeling/models/transformer.py`, `config.json`, `tokenizer.json`, `model.safetensors`)
