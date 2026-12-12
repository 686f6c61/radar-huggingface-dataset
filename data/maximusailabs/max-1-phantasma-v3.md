# MaximusAILabs/Max-1-phantasma-v3

## Resumen

Max-1-phantasma-v3 es un ajuste fino (post-entrenamiento) del modelo base LiquidAI/LFM3-1.7B, desarrollado por MaximusAILabs. Su objetivo no es mejorar el razonamiento o el codigo, sino forzar un estilo de escritura que suene genuinamente humano: elimina muletillas de IA, tono corporativo y cliches, y aproxima la distribucion lexica y ritmica a la de textos escritos por personas. Se distribuye como un checkpoint de 1.728.801.536 parametros en formato safetensors, con un repo de 3,5 GB.

El modelo parte de la arquitectura LFM3 de LiquidAI (familia de modelos compactos con capas de atencion eficiente) y anade un pipeline de alineamiento en cuatro fases: preentrenamiento continuado sobre texto humano, SFT sobre respuestas escritas por personas, DPO con pares (humano elegido / IA rechazada) y GRPO con recompensas especificas de escritura (puntuacion de estilo n-gram, penalizacion de lexico "slop", relevancia, formato y repeticion). Es relevante para quien necesite generar tuits, copy, relatos o respuestas con voz humana en un modelo de menos de 2 000 millones de parametros que cabe en hardware de consumo.

La licencia heredada es la LFM Open License v1.0 (etiquetada como "other"/lfm1.0), lo que condiciona el uso comercial. El modelo tiene un volumen de adopcion practicamente nulo (2 descargas, 0 likes en el momento de la consulta), por lo que debe tratarse como un experimento de nicho y no como una opcion de produccion consolidada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer LFM3 (modelo base LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.728.801.536 (aprox. 1,7 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base LFM3-1.7B de LiquidAI, un transformer compacto de aproximadamente 1,7 B de parametros. El autor no documenta en la model card detalles adicionales sobre numero de capas, dimension oculta, tipo de atencion ni longitud de contexto nativa; esos datos deben consultarse en la model card del modelo base. No se trata de un modelo MoE ni hibrido segun la informacion disponible.

El post-entrenamiento se estructura en cuatro etapas declaradas por el autor: (1) preentrenamiento continuado sobre texto humano, (2) SFT sobre respuestas escritas por personas, (3) DPO con respuestas humanas como elegidas y respuestas de IA como rechazadas, y (4) GRPO con recompensas compuestas que puntuan estilo n-gram humano, penalizan un lexico de cliches de IA ("slop-lexicon penalty") y miden relevancia, formato y repeticion. La innovacion tecnica destacable es precisamente ese reward model de estilo: el autor reporta metricas objetivas de "human style" (0-1), densidad de cliches por 100 palabras, retencion de hechos del prompt, invencion de datos, correccion formal y distinct-2. El modelo se carga con transformers reciente sin `trust_remote_code` y requiere renderizar los prompts con `enable_thinking=False` y un system prompt especifico que define la persona "Phantasma".

## Capacidades

- Generacion de texto creativo: relatos cortos, tuits, copy publicitario y argumentaciones, con foco en sonar humano.
- Escritura con voz natural: reduccion de muletillas de IA, tono corporativo y cliches medible mediante la metrica de slop.
- Retencion de hechos del prompt: mantiene nombres, cifras y handles presentes en la entrada (metrica "facts kept" reportada por el autor).
- Control de formato: respeta la estructura solicitada (tuit, hilo, lista, parrafo).
- Modo sin razonamiento explicito: se usa con `enable_thinking=False`; no esta pensado como modelo de razonamiento paso a paso.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles; el modelo esta orientado a generacion de texto, no a agentes.
- Vision y audio: no disponibles.
- Capacidades multilingues: no documentadas; la model card no especifica idiomas.

## Casos de uso

- Generacion de contenido para redes sociales: el modelo produce tuits y posts con voz personal a partir de una idea semilla, evitando el tono promocional generico; su metrica de estilo humano (0,885) supera a la referencia humana (0,791) en el conjunto de evaluacion del autor.
- Copywriting y textos de producto: redaccion de descripciones de tienda y paginas de producto con lenguaje natural y control de formato, util para equipos de marketing que necesitan variantes rapidas sin sonar a IA.
- Escritura creativa asistida: generacion de relatos cortos a partir de premisas, con estructura narrativa y registro literario; adecuado para talleres, prototipado de guiones o contenido de ficcion.
- Redaccion de respuestas y comunicaciones: borradores de correos, respuestas a preguntas y textos argumentativos con tono humano, para equipos que revisan y editan antes de publicar.
- Prototipado de personajes y asistentes con voz propia: el system prompt de persona "Phantasma" sirve como plantilla para definir estilos de marca o personajes conversacionales en demos.
- Experimentacion e investigacion sobre alineamiento de estilo: el pipeline DPO + GRPO con recompensas de estilo es un caso de estudio reproducible para investigadores que trabajan en control de estilo y deteccion de texto generado.
- Generacion local en hardware modesto: al ser un modelo de 1,7 B, permite iterar rapidamente en una GPU de consumo para tareas de escritura de bajo volumen.

## Benchmarks y rendimiento

El autor publica una evaluacion propia sobre 54 prompts reservados (12 tuits, 12 relatos, 12 copy, 6 argumentaciones, 12 respuestas). No son benchmarks academicos estandar (MMLU, HumanEval, GSM8K) y no se han publicado resultados de esos benchmarks en la informacion disponible.

| Modelo | Estilo humano (0-1) | Slop / 100 palabras | Hechos conservados | Inventados | Bien formado | Distinct-2 | Palabras medias |
|---|---|---|---|---|---|---|---|
| Referencia humana | 0,791 | 2,09 | 0,492 | 8,33 | 0,981 | 0,751 | 199,0 |
| Referencia IA (otros LLM) | 0,18 | 14,18 | 0,046 | no disponible | 1,0 | 0,669 | 248,2 |
| LFM3-1.7B base | 0,513 | 4,72 | 0,72 | 1,25 | 1,0 | 0,709 | 161,1 |
| v2 (punto de partida) | 0,858 | 2,63 | 0,521 | 5,21 | 0,926 | 0,682 | 199,9 |
| v3 | 0,885 | 3,13 | 0,479 | 6,25 | 0,963 | 0,671 | 227,0 |
| v3 + slop bias | 0,891 | 1,43 | 0,56 | 5,71 | 0,981 | 0,66 | 223,9 |

Lectura critica: la mejora en estilo humano respecto al base es clara (0,513 a 0,885), pero el modelo inventa mas datos que el base (6,25 frente a 1,25 numeros o nombres por texto no presentes en el prompt) y conserva menos hechos (0,479 frente a 0,72). El autor advierte que las recompensas de RL optimizan directamente estas metricas, por lo que recomienda leer las muestras cualitativas incluidas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,5 GB solo para pesos, mas overhead de activaciones y KV cache (estimacion orientativa de 4-6 GB en total).
- En cuantizacion de 8 bits: alrededor de 1,8-2 GB de pesos; en 4 bits, alrededor de 1-1,2 GB, aunque el autor no publica versiones GGUF ni cuantizadas.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para fp16 (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090); A100/H100 no son necesarias pero funcionarian con alto throughput.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas, y probablemente en 6 GB con cuantizacion (no verificada por el autor).
- Opciones de despliegue: transformers reciente (soporte LFM3 integrado, sin `trust_remote_code`); vLLM, llama.cpp, Ollama o TGI no estan documentados para este checkpoint y requeririan conversion a GGUF u otro formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Max-1-phantasma-v3 | 1,7 B | no disponible | Escritura con estilo humano (DPO + GRPO) | LFM Open License v1.0 | Hugging Face, 2 descargas |
| LiquidAI/LFM3-1.7B (base) | 1,7 B | no disponible | Modelo base generalista | LFM Open License v1.0 | Hugging Face, ampliamente usado |
| Modelos de escritura de 1-3 B de la familia Llama/Qwen | no disponible | no disponible | Generacion de texto general | licencias respectivas | Hugging Face |

La comparativa con alternativas de la misma categoria (ajustes de estilo sobre modelos pequenos) no esta disponible en la informacion proporcionada. Frente a su base, la diferencia medible es el estilo humano (0,885 frente a 0,513) a costa de menor fidelidad factual (0,479 frente a 0,72 hechos conservados).

## Limitaciones y advertencias

- Alucinacion de datos: el modelo inventa numeros y nombres con mas frecuencia que su base (6,25 invenciones por texto frente a 1,25), lo que lo hace inadecuado para contenido factual sin revision humana.
- Perdida de fidelidad al prompt: solo conserva el 47,9 % de los hechos del prompt, por debajo del 72 % del base.
- Optimizacion sobre metricas propias: las recompensas de RL (estilo n-gram, slop, formato) pueden sobreajustarse a las 54 prompts de evaluacion del autor; las metricas no son benchmarks independientes.
- Idiomas no documentados: no hay informacion sobre cobertura multilingue; probablemente este optimizado para ingles, pero no se confirma.
- Licencia restrictiva: LFM Open License v1.0 condiciona el uso comercial; es imprescindible revisar sus terminos antes de desplegar en produccion.
- Sin soporte documentado de tool calling, agentes ni vision.
- Adopcion practicamente nula (2 descargas, 0 likes): sin validacion de la comunidad, sin issues resueltos y sin garantias de mantenimiento.
- Fecha de creacion futura en los metadatos (2026-12-12): inconsistencia que sugiere metadatos no fiables; conviene verificar la integridad del repo antes de usarlo.
- No hay versiones cuantizadas oficiales; el despliegue eficiente requerira conversion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MaximusAILabs/Max-1-phantasma-v3
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: disponible en la model card del modelo base (https://huggingface.co/LiquidAI/LFM3-1.7B)
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
