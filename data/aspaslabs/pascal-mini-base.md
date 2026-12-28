# aspaslabs/pascal-mini-base

## Resumen

Pascal Mini Base es un modelo de lenguaje de tipo mixture-of-experts (MoE) con mecanismo recurrente, desarrollado por Aspas Labs (Brasil) y publicado en diciembre de 2026 bajo el identificador `aspaslabs/pascal-mini-base`. Es un modelo base exclusivamente textual, entrenado desde cero sobre 15.000 millones de tokens con una distribución equilibrada entre portugués brasileño (30%), inglés (30%), código (25%), matemáticas (10%) y texto estructurado (5%). Su objetivo declarado es servir de punto de partida para *continual pretraining* y ajuste posterior en colecciones propias, especialmente en el ámbito del portugués brasileño, un idioma históricamente subrepresentado en modelos open weights.

La arquitectura combina capas densas y dispersas: dos capas densas iniciales, cuatro capas sparse que se ejecutan dos veces (routing recurrente), y dos capas densas de salida, lo que da doce aplicaciones de capa por token a partir de ocho capas físicas. El modelo tiene 1.098.312.198 parámetros totales, de los que 267,6 M se activan por pasada, con una equivalencia de matmul de 359,0 M por token considerando ambas pasadas.

Su relevancia práctica es doble: por un lado, es uno de los pocos modelos base abiertos con entrenamiento paritario portugués-inglés y vocabulario byte-level BPE de 49.152 tokens; por otro, su formato de pesos es nativo de Aspas (`aspas_rlm_v11`), de modo que no puede cargarse con `transformers` estándar y requiere el runtime propietario del proyecto de entrenamiento. Este detalle condiciona tanto el despliegue como la evaluación comparativa con el ecosistema habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con capas MoE recurrentes (`aspas_rlm_v11`); 8 capas fisicas, 12 aplicaciones de capa por token |
| Parametros totales | 1.098.312.198 |
| Parametros activos | 267,6M por pasada; 359,0M equivalentes de matmul por token (dos pasadas) |
| Longitud de contexto | 2.048 tokens (longitud de secuencia de entrenamiento y evaluacion principal) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32) |
| Idiomas soportados | Portugues brasileño (pt-BR), ingles (en) y codigo |
| Licencia | No disponible |
| Formato de pesos | Safetensors (FP32, 84 tensores); configuracion y tokenizer en JSON |
| Dimension oculta | 1.536 |
| Atencion | Grouped-query attention: 12 cabezas query, 4 key/value, 128 dimensiones por cabeza |
| Patron de atencion | Global en indices logicos 1, 5, 9 y 11; local en el resto |
| Feed-forward | SwiGLU: 4.096 denso, 1.408 enrutado, 768 compartido |
| Normalizacion | RMSNorm |
| Codificacion posicional | RoPE con theta = 500.000 |
| Vocabulario | 49.152 tokens, byte-level BPE |
| Checkpoint | Paso 14.330; 15.000.558.241 tokens supervisados |
| Tamano del repositorio | 4,4 GB |

## Arquitectura y entrenamiento

El modelo parte de dos capas densas que procesan la entrada, seguidas de cuatro capas sparse que se ejecutan dos veces y dos capas densas de salida. Cada capa sparse enruta cada token a 2 de 34 expertos y ejecuta siempre un experto compartido; las dos pasadas comparten pesos de atencion, normalizacion y expertos, pero emplean routers independientes, de forma que la segunda pasada selecciona expertos a partir de la representacion producida por la primera. La cabeza de salida comparte pesos con los embeddings de entrada. El modelo usa GQA con 12 cabezas query y 4 key/value, RoPE con theta 500.000 y un patron de atencion mixto (global en los indices logicos 1, 5, 9 y 11, local en el resto). La configuracion incluye limites experimentales de posicion y de bucle; el checkpoint entrenado admite dos pasadas de routing y se evaluo principalmente a 2.048 tokens. Segun el autor, omitir la segunda pasada aumento la perdida en todos los dominios de una ablacion de 30 documentos.

El preentrenamiento se realizo desde cero sobre 15.000 millones de tokens procedentes de 16 fuentes, con igual cuota para portugues brasileño e ingles (4,50B cada uno), 3,75B de codigo, 1,50B de matematicas y 0,75B de texto estructurado. La seleccion de documentos en portugues brasileño se hizo con un clasificador basado en reglas que prioriza la precision y descarta material ambiguo. Se filtraron duplicados exactos y documentos coincidentes con el indice de evaluacion (exacta o mediante 13-gramas compartidos); el filtrado global de casi-duplicados excedia la memoria disponible, por lo que pueden permanecer materiales similares entre fuentes. El entrenamiento empleo una unica H100 SXM por vez, autocast en BF16 y pesos maestros en FP32, con acumulacion de 32 microbatches de 16 secuencias de 2.048 tokens por paso de optimizador y AdamW con warmup de 500 pasos, learning rate de 0,0006 sostenido hasta el 80% del run y decaimiento hasta 0,00006. El autor documenta dos fallos en los chequeos de estabilidad, el segundo atribuido a ventanas inconsistentes de picos de gradiente entre monitores. La model card no detalla el uso de RLHF, DPO ni ninguna forma de alineacion por preferencias, coherente con su etiquetado como modelo base.

## Capacidades

- Generacion de texto autoregresiva en portugues brasileño e ingles, con continuacion libre de secuencias (no instruccional).
- Capacidad de modelado de codigo fuente (25% del presupuesto de tokens) y de contenido matematico (10%), a nivel de modelo base.
- Completado de texto estructurado (JSON, tablas u otros formatos) segun el 5% de tokens de esta categoria.
- Modelado de probabilidades next-token: la interfaz devuelve logits, no respuestas conversacionales.
- Soporte de tool calling / function calling: no disponible (no se ha entrenado para ello ni incluye plantilla de chat).
- Soporte de agentes o razonamiento multi-paso: no disponible en el checkpoint publicado.
- Capacidades multimodales (vision, audio): no disponibles; el autor lo define como modelo exclusivamente textual.
- Modo de razonamiento (thinking) o etiquetas think: no disponible.
- Multilingue: limitado a portugues brasileño e ingles; no hay evidencia de otros idiomas en los datos descritos.

## Casos de uso

- *Continual pretraining* sobre corpus propios del portugués brasileño: el modelo se distribuye explícitamente como punto de partida para equipos que quieren seguir entrenando con sus colecciones, aprovechando la cuota paritaria pt/en y el vocabulario de 49.152 tokens, que cubre diacríticos y caracteres del portugués.
- Adaptación a tareas concretas de clasificación o generación: al ser un modelo base de 1,1B parámetros, es viable hacer fine-tuning supervisado sobre conjuntos pequeños en pt-BR (resumen de noticias, normalización de entidades, generación de descripciones de producto) sin necesidad de un clúster grande.
- Modelado de lenguaje de dominio jurídico, administrativo o periodístico brasileño: el entrenamiento incluye material educativo y documentos web filtrados por un clasificador de pt-BR; serviría para construir modelos de completado de documentos o autocompletado en herramientas internas de redacción.
- Generación asistida de código de bajo coste: con un 25% de tokens de código y 1,1B parámetros, puede usarse como base para autocompletado en editores o generación de fragmentos cortos en pipelines de desarrollo, siempre tras fine-tuning específico.
- Investigación sobre arquitecturas MoE recurrentes: la combinación de 4 capas sparse ejecutadas dos veces con routers independientes y atención global en índices fijos es un objeto de estudio reproducible en una sola GPU H100, útil para experimentos académicos sobre routing y profundidad efectiva.
- Construcción de un modelo instructivizado regional: a partir de este checkpoint y con datos de instrucciones en pt-BR e inglés, un equipo puede producir un asistente de chat liviano con 267,6M parámetros activos por pasada, atractivo para despliegue en infraestructura modesta.
- Evaluación de filtración de datos y contaminación en pt-BR: el hecho de que el autor documente el filtrado de 13-gramas frente a un índice de evaluación permite usar el checkpoint como caso de estudio para metodologías de limpieza de corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la ablación interna de 30 documentos que compara ejecutar una frente a dos pasadas de routing (la segunda pasada siempre mejora la pérdida en todos los dominios evaluados), sin cifras de MMLU, HumanEval, GSM8K ni evaluaciones públicas comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint se publica en FP32 con 1.098.312.198 parámetros, lo que supone aproximadamente 4,4 GB en pesos (coincide con el tamaño del repositorio). La carga en FP32 requiere del orden de 5-6 GB de VRAM si se deja margen para activaciones y buffers a 2.048 tokens.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM en FP32; con autocast BF16 los requisitos bajarían a la mitad de los pesos (unos 2,2 GB), aunque el autor no publica esta configuración de inferencia.
- GPU de consumo: cabe en GPUs de 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090). El modelo activa 267,6M parámetros por pasada, por lo que el coste computacional por token es bajo para su tamaño total.
- Hardware de entrenamiento de referencia: el autor entrenó con una H100 SXM por vez en BF16 con pesos maestros FP32.
- Opciones de despliegue: no hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el modelo requiere el runtime nativo de Aspas (`aspas_rlm_v11`) y `transformers` estándar no puede autocargarlo. El código de la model card carga los safetensors directamente con `safetensors.torch.load_file`, instancia `AspasForCausalLM` y ejecuta un bucle token a token que recomputa el prefijo en cada paso, lo que implica que no hay implementación de latencia optimizada publicada.
- Latencia y throughput estimados: no disponibles; no se publican medidas y el ejemplo de la model card recalcula el prefijo completo en cada token, lo que es adecuado solo para pruebas de corrección, no para inferencia en producción.
- Cuantización: no se publican pesos GGUF, AWQ ni GPTQ; no hay ruta de cuantización documentada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad / formato | Notas |
|---|---|---|---|---|---|
| Pascal Mini Base (Aspas Labs) | 1,10B totales; 267,6M activos | 2.048 | No disponible | Safetensors FP32; requiere runtime Aspas (`aspas_rlm_v11`) | MoE recurrente; 15B tokens; pt-BR e en a partes iguales |
| No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados de alternativas equivalentes en la informacion proporcionada |

No se dispone de cifras comparativas de benchmarks con alternativas de tamaño o categoría similar, por lo que la comparativa queda limitada a las propiedades estructurales descritas por el autor.

## Limitaciones y advertencias

- Modelo base sin instrucciones: no sigue órdenes ni mantiene conversaciones multi-turno; el autor indica explícitamente que para construir un asistente es necesario entrenamiento adicional de seguimiento de instrucciones.
- Contexto limitado a 2.048 tokens: insuficiente para tareas de razonamiento largo, RAG con muchos fragmentos o análisis de documentos extensos. La configuración incluye límites experimentales de posición y bucle no destinados a producción.
- Obligatoriedad de dos pasadas: el propio autor advierte que omitir la segunda pasada empeora la pérdida en todos los dominios evaluados; cualquier wrapper de inferencia debe respetar este requisito.
- Ecosistema incompatible: no funciona con `transformers`, `vLLM`, `llama.cpp` ni otras herramientas habituales; el código de carga depende del paquete `aspas`, y el ejemplo publicado recomputa el prefijo en cada token, lo cual es inviable para serving de baja latencia.
- Licencia no especificada: el repositorio no declara licencia, por lo que el uso comercial y la redistribución quedan en un estado jurídicamente ambiguo y deben verificarse directamente con el autor antes de cualquier despliegue.
- Sesgos y calidad de datos: el clasificador de portugués brasileño priorizó precisión y descartó documentos ambiguos; el filtrado global de casi-duplicados no se pudo completar, lo que puede introducir duplicidad y refuerzo de sesgos en las fuentes web y sintéticas.
- Riesgo de alucinación: inherente a un modelo causal preentrenado de 1,1B parámetros; no hay evaluación publicada de fidelidad factual ni pruebas de seguridad.
- Cobertura lingüística restringida: solo portugués brasileño e inglés; no se ha documentado rendimiento en portugués europeo ni en otros idiomas, pese a que el vocabulario byte-level BPE podría codificarlos.
- Estabilidad del entrenamiento: el autor documenta dos fallos en las comprobaciones de estabilidad durante el preentrenamiento, con enmienda posterior de los monitores; no se publica el impacto final sobre la calidad del checkpoint.
- Formato y tamaño del checkpoint: peso único en FP32 sin variantes cuantizadas; no se ofrecen versiones BF16, FP16 ni cuantizadas que faciliten el despliegue en hardware de consumo.
- Métricas ausentes: no existen resultados públicos de benchmarks, evaluaciones de seguridad ni estudios de uso en producción, por lo que cualquier decisión debe basarse en pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aspaslabs/pascal-mini-base
- Informe técnico (referenciado en la model card): `./technical-report.pdf` dentro del repositorio
- Pesos (safetensors): `./model.safetensors` dentro del repositorio
- Configuración: `./config.json` dentro del repositorio
- Tokenizer: `./tokenizer.json` dentro del repositorio
- Sumas de comprobación: `./SHA256SUMS` dentro del repositorio
- Otros enlaces (papers, blogs, repositorios de código, demos): no disponibles
