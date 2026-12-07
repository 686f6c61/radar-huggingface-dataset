# MinjunKim27/tinyllama-1.1b-graphql-sft

## Resumen

tinyllama-1.1b-graphql-sft es un adaptador LoRA (PEFT) publicado por el usuario MinjunKim27 sobre el modelo base TinyLlama/TinyLlama-1.1B-Chat-v1.0. Su proposito declarado es mapear descripciones de filtros en lenguaje natural a fragmentos de consulta GraphQL, es decir, una tarea de traduccion de intencion a sintaxis de API dentro del dominio GraphQL. El autor reporta una perdida de evaluacion (eval loss) de 0,84, sin mas detalle sobre el conjunto de validacion ni sobre la metodologia de medicion.

El modelo hereda del base TinyLlama su tamano de aproximadamente 1.100 millones de parametros y una ventana de contexto de 2.048 tokens, aunque la model card no confirma explicitamente estos datos para el adaptador. Al ser un adaptador LoRA, no se distribuye como pesos completos: requiere cargar el modelo base y aplicar el adapter mediante la libreria PEFT.

La relevancia practica es acotada: se trata de un experimento de fine-tuning especifico de dominio, con cero descargas y cero likes en el momento de la consulta, publicado bajo licencia MIT. No hay informacion sobre composicion del dataset de entrenamiento, idiomas soportados ni resultados de benchmarks, por lo que debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de TinyLlama-1.1B-Chat-v1.0); adaptador LoRA via PEFT |
| Parametros totales | ~1.100 millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 2.048 tokens (heredada del base TinyLlama; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador puede combinarse con cuantizaciones del base, pero no se documenta) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | pesos de adaptador PEFT (safetensors/bin segun el repositorio); requiere el base TinyLlama-1.1B-Chat-v1.0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre TinyLlama-1.1B-Chat-v1.0, un transformer decoder-only de tipo Llama con aproximadamente 1.100 millones de parametros y contexto de 2.048 tokens. El entrenamiento documentado es un SFT (supervised fine-tuning) mediante LoRA, orientado a la tarea concreta de convertir descripciones de filtros en lenguaje natural en fragmentos de consulta GraphQL. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, el rango de LoRA, la tasa de aprendizaje ni si se aplicaron tecnicas de RLHF o DPO.

El unico dato cuantitativo de entrenamiento proporcionado es una eval loss de 0,84. No se indica el tamano del conjunto de evaluacion, la metrica exacta (cross-entropy media, probablemente) ni la comparacion con el modelo base sin adaptar, lo que impide valorar la mejora real obtenida. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en el dominio especifico de GraphQL, mapeando descripciones de filtros en lenguaje natural a fragmentos de consulta.
- Generacion de codigo limitada al subconjunto de sintaxis GraphQL cubierto en el entrenamiento.
- Capacidades generales de chat heredadas del base TinyLlama-1.1B-Chat-v1.0, aunque el fine-tuning puede haber degradado parte de ellas.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el idioma del dataset de entrenamiento no se especifica.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion de filtros GraphQL en herramientas internas: el adaptador puede transformar una descripcion como "pedidos de la ultima semana con importe mayor que 100" en un fragmento de consulta GraphQL, integrado en un formulario o editor de consultas de uso interno.
- Prototipado de asistentes para APIs GraphQL: util para validar rapidamente la viabilidad de un enfoque basado en modelos pequenos antes de invertir en un modelo mayor o en un pipeline con validacion sintactica.
- Autocompletado en editores de consultas: sugerir fragmentos de filtro a partir de texto libre, siempre con validacion posterior contra el esquema GraphQL.
- Experimentacion academica sobre SFT con LoRA: sirve como ejemplo reproducible de adaptacion de un modelo de 1.100 millones de parametros a una tarea de traduccion lenguaje natural a DSL.
- Generacion de plantillas de consulta en entornos de baja latencia y recursos limitados: al ser un adaptador sobre un modelo pequeno, puede ejecutarse en CPU o en GPU de consumo.
- Filtrado semantico en paneles de administracion: convertir la intencion del usuario en un fragmento de filtro que luego se compone con una consulta base validada por el backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato reportado es una eval loss de 0,84, sin contexto sobre el conjunto de evaluacion ni comparacion con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB en FP16 para el modelo base de 1.100 millones de parametros, mas el pequeno overhead del adaptador LoRA (tipicamente decenas de MB).
- En cuantizacion de 8 bits, el base ocupa alrededor de 1,1 GB; en 4 bits, alrededor de 0,7 GB, aunque estas cifras no estan documentadas por el autor para este adaptador.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 (GTX 1650, RTX 3050, RTX 4060, T4). En GPU de datacenter (A100, H100) el modelo es sobredimensionado para su capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien puede ejecutarse en CPU con llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; vLLM y TGI si se fusionan los pesos (merge_and_unload) y se sirve el modelo resultante; llama.cpp u Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinyllama-1.1b-graphql-sft | ~1,1 B (base) + LoRA | 2.048 (heredado) | SFT especifico para GraphQL | MIT | Hugging Face (0 descargas) |
| TinyLlama/TinyLlama-1.1B-Chat-v1.0 | ~1,1 B | 2.048 | Chat generalista | Apache 2.0 | Hugging Face (ampliamente usado) |
| Qwen2.5-Coder-1.5B | ~1,5 B | 32.768 | Codigo generalista | Apache 2.0 | Hugging Face |

La comparacion con alternativas generalistas es desfavorable en cobertura de tareas: el adaptador esta especializado en un unico dominio y no se han publicado evaluaciones que demuestren superioridad frente al base o frente a modelos de codigo de tamano similar. Su ventaja potencial es el tamano reducido y la licencia permisiva para experimentacion.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar el base TinyLlama, puede reproducir sesgos presentes en sus datos de preentrenamiento.
- Riesgo de alucinacion: alto en la generacion de sintaxis GraphQL; el modelo puede producir campos, argumentos o tipos inexistentes en el esquema real, por lo que toda salida debe validarse contra el esquema.
- Limitaciones de contexto: ventana de 2.048 tokens, insuficiente para esquemas GraphQL extensos o conversaciones multi-turno largas.
- Limitaciones de idioma: no se especifican los idiomas del dataset de entrenamiento; el soporte mas alla del ingles no esta garantizado.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base TinyLlama tiene su propia licencia (Apache 2.0) que debe respetarse al redistribuir.
- Caveats para produccion: sin benchmarks publicados, con cero descargas y sin documentacion del dataset, no es recomendable para produccion sin una evaluacion propia exhaustiva; conviene fusionar el adaptador y validar la salida con un parser de GraphQL antes de cualquier uso real.
- La eval loss de 0,84 no permite inferir calidad en tareas fuera del dominio de filtros GraphQL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MinjunKim27/tinyllama-1.1b-graphql-sft
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Libreria PEFT: https://github.com/huggingface/peft
