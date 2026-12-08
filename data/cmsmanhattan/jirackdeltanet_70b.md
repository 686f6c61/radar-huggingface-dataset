# CMSManhattan/JiRackDeltaNet_70b

## Resumen

JiRackDeltaNet_70b es un modelo de generacion de texto desarrollado por CMSManhattan, publicado en Hugging Face bajo una licencia propietaria (`jirack-proprietary`) y con acceso restringido que requiere aceptar condiciones en la plataforma. Se presenta como un derivado del modelo base Qwen/Qwen3.8-27B, sobre el que se aplica una cuantizacion ternaria (aproximadamente 1,58 bits por peso) bajo un esquema que el autor denomina "JiRack" y "DeltaNet", con el objetivo declarado de reducir el consumo de memoria y permitir inferencia eficiente en CPU.

El modelo combina dos propuestas tecnicas: pesos ternarios inspirados en BitNet (valores -1, 0 y +1) y una arquitectura de atencion de tipo DeltaNet, orientada a reducir el coste computacional del mecanismo de atencion clasico. A pesar de la nomenclatura "70b", el recuento real de parametros segun los ficheros safetensors es de 69.934.845.440, es decir, unos 69,9 mil millones de parametros, lo que resulta coherente con el nombre comercial.

La relevancia del modelo reside en su propuesta de eficiencia: pesos ternarios, soporte declarado para CPU, integracion con Ollama, una interfaz web propia y capacidades de enrutamiento y tool calling orientadas a agentes y robotica. No obstante, la informacion publica disponible es escasa: no se han divulgado resultados de benchmarks, detalles del dataset de entrenamiento ni una model card completa en la informacion proporcionada, lo que limita cualquier evaluacion rigurosa de su rendimiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion DeltaNet y pesos ternarios (segun tags: deltanet, ternary-transformer) |
| Parametros totales | 69.934.845.440 (aproximadamente 69,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria (aproximadamente 1,58 bits por peso); se distribuyen ficheros GGUF |
| Idiomas soportados | en, zh, ja, ko, fr, es, pt, de, it, ru, ar, vi, th |
| Licencia | jirack-proprietary (propietaria, acceso restringido) |
| Formato de pesos | safetensors, GGUF |
| Modelo base | Qwen/Qwen3.8-27B |
| Tamano del repositorio | 347,0 GB |
| Libreria | pytorch |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo parte de Qwen/Qwen3.8-27B y se transforma mediante cuantizacion ternaria, con pesos restringidos al conjunto {-1, 0, +1} y una huella aproximada de 1,58 bits por parametro. Los tags del repositorio mencionan "deltanet" y "ternary-transformer", lo que sugiere la sustitucion o modificacion del mecanismo de atencion por una variante DeltaNet, un tipo de atencion lineal recurrente que reduce el coste cuadratico del transformer clasico. Tambien aparecen etiquetas relacionadas con "routing" y "tool-call", lo que apunta a un entrenamiento o ajuste orientado al enrutamiento de herramientas y a casos de uso agenticos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado adicional tras la cuantizacion. Tampoco se detalla el proceso de destilacion o calibracion empleado para convertir los pesos originales de Qwen3.8-27B a representacion ternaria, ni como se preserva la calidad en ese proceso. Cualquier afirmacion sobre innovaciones adicionales (decodificacion especulativa, atencion lineal concreta, metodos de cuantizacion post-entrenamiento) no puede confirmarse con la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag "conversational".
- Soporte declarado de tool calling y function calling (tags "tool-call" y "routing").
- Orientacion a flujos agenticos y enrutamiento de tareas (tags "web-ui", "routing").
- Capacidades para robotica segun el tag "robotics", sin detalle adicional disponible.
- Soporte multilingue declarado para 13 idiomas: ingles, chino, japones, coreano, frances, espanol, portugues, aleman, italiano, ruso, arabe, vietnamita y tailandes.
- Inferencia eficiente en CPU y bajo consumo de memoria (tags "cpu", "efficient", "low-memory").
- Compatibilidad con Ollama y con endpoints compatibles (tags "ollama", "endpoints_compatible").
- No se ha confirmado soporte de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Despliegue en CPU para entornos sin GPU: gracias a los pesos ternarios y a la huella reducida por parametro, el modelo puede ejecutarse en servidores convencionales mediante Ollama, lo que facilita prototipos y entornos de desarrollo sin acelerador dedicado.
- Agentes con tool calling: el soporte declarado de function calling y enrutamiento permite construir asistentes que consulten APIs, bases de datos o servicios externos en pipelines multi-paso.
- Atencion al cliente multilingue: los 13 idiomas declarados permiten atender conversaciones en espanol, ingles, chino, arabe y otros mercados desde un unico modelo, siempre que la calidad por idioma se valide empiricamente.
- Enrutamiento de consultas en sistemas RAG: el tag "routing" sugiere su uso como clasificador o enrutador que decida que herramienta o fuente de conocimiento emplear antes de generar la respuesta final.
- Robotica y control de bajo nivel: el tag "robotics" apunta a integraciones en las que el modelo traduce instrucciones en lenguaje natural a comandos o llamadas a herramientas de control, aunque no se detalla la interfaz concreta.
- Interfaz web conversacional: la etiqueta "web-ui" indica que el autor proporciona o contempla una interfaz web para interactuar con el modelo, util para demos internas y pruebas de concepto.
- Procesamiento por lotes en infraestructura limitada: la combinacion de GGUF y cuantizacion ternaria permite ejecutar tareas de generacion por lotes en maquinas con poca memoria, reduciendo el coste frente a modelos de precision completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con pesos ternarios de aproximadamente 1,58 bits por parametro y 69,9 mil millones de parametros, el peso teorico de los pesos se situa en torno a 14 GB, aunque el repositorio ocupa 347 GB e incluye safetensors y GGUF, por lo que el consumo real depende del formato y del runtime.
- GPU recomendadas: no especificadas por el autor. Por tamano, un despliegue en GPU requeriria aceleradores con memoria suficiente para el formato elegido; no hay datos confirmados sobre A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no confirmado. El enfasis del modelo en CPU y bajo consumo de memoria sugiere que el objetivo principal es la inferencia sin GPU, pero no se aportan cifras verificables.
- Opciones de despliegue: Ollama (tag explicito), llama.cpp mediante GGUF, y potencialmente vLLM o TGI si los pesos safetensors son compatibles, extremo no confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JiRackDeltaNet_70b | 69,9 mil millones | no disponible | Ternaria (1,58 bits), GGUF | jirack-proprietary (restringida) | Gated en Hugging Face |
| Qwen/Qwen3.8-27B (modelo base) | no disponible en la informacion | no disponible | Completa | no disponible en la informacion | Publico en Hugging Face |
| BitNet b1.58 (referencia de pesos ternarios) | variantes de 700M a 3,9B en la literatura | no disponible | Ternaria (1,58 bits) | no disponible en la informacion | Publico |

La comparacion con el modelo base Qwen3.8-27B es la mas directa, ya que JiRackDeltaNet_70b deriva de el mediante cuantizacion ternaria y posiblemente modificaciones arquitectonicas. No se dispone de datos de rendimiento que permitan cuantificar la perdida de calidad respecto al original. Frente a propuestas ternarias de referencia como BitNet, la diferencia principal es la escala (70B frente a modelos de pocos miles de millones) y el caracter propietario de la licencia.

## Limitaciones y advertencias

- Acceso restringido: el repositorio esta gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Licencia propietaria: la licencia `jirack-proprietary` no es una licencia open source reconocida; el uso comercial, la redistribucion y la modificacion quedan sujetos a los terminos del autor, que no se detallan en la informacion disponible.
- Falta de benchmarks: no hay resultados publicados de MMLU, HumanEval, GSM8K ni otras evaluaciones, por lo que el rendimiento real es desconocido.
- Riesgo de degradacion por cuantizacion ternaria: la conversion a 1,58 bits puede introducir perdida de calidad respecto al modelo base, especialmente en tareas de razonamiento y codigo; no se aportan mediciones.
- Sesgos: no se documentan sesgos conocidos ni procesos de alineacion posteriores a la cuantizacion.
- Riesgo de alucinacion: inherente a los modelos generativos; sin evaluaciones publicadas no puede acotarse su magnitud.
- Contexto desconocido: no se especifica la longitud de ventana, lo que impide planificar casos de uso con documentos largos.
- Idiomas: aunque se declaran 13 idiomas, no hay evidencia publicada de calidad por idioma; el espanol figura en la lista pero sin validacion conocida.
- Modelo base inusual: el identificador Qwen/Qwen3.8-27B no corresponde a una denominacion estandar ampliamente documentada, lo que dificulta verificar la procedencia y las capacidades heredadas.
- Madurez: el repositorio se creo en octubre de 2026 y se actualizo en diciembre de 2026, con 455 descargas y 0 likes, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/CMSManhattan/JiRackDeltaNet_70b
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
