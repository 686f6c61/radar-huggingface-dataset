# ambitionmagician/drbrentallenjensen-radio-astronomy

## Resumen

`drbrentallenjensen-radio-astronomy` es un modelo especializado en radioastronomía publicado por el investigador independiente Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador `ambitionmagician/drbrentallenjensen-radio-astronomy`. Se trata de un ajuste fino de HuggingFaceTB/SmolLM3-3B-Base (3.075.098.624 parámetros) con un adaptador especializado fusionado en los pesos y distribuido en formato GGUF Q4_K_M (aproximadamente 1,9 GB). El objetivo declarado es resolver consultas en inglés sobre telescopios de radio, antenas, receptores, espectro radioeléctrico, púlsares, quásares, fondo cósmico de microondas y SETI, con ejecución completamente local y sin dependencia de la nube.

El modelo se presenta como una demostración gratuita de una familia de "Pro kits" de pago del mismo autor. Es relevante por su enfoque de despliegue ligero: un modelo de 3B cuantizado a 4 bits que cabe en hardware de consumo y se ejecuta con Ollama o cualquier runner compatible con llama.cpp. La model card reporta una mejora medida de F1 sobre un examen sintético de 160 preguntas (de 0,2056 en la base a 0,3340 en la versión ajustada, delta +0,1284), lo que evidencia aprendizaje sobre esa distribución sintética, no dominio real de la materia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B-Base; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica variante publicada en el repositorio) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a SmolLM3-3B-Base de Hugging Face, un transformer decoder-only de 3.075.098.624 parametros. Sobre esa base, el autor fusiono un adaptador especializado en radioastronomia y cuantizo el resultado a GGUF Q4_K_M. No se especifican en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens utilizados, ni si hubo etapas de RLHF o DPO; la model card solo indica que el adaptador se entreno con "varied synthetic Q&A (not templated drills)".

El autor reporta controles de fuga de datos: verbatim leakage de 0/0 y un maximo de Jaccard de 4-gramas de prompt de 0,12 sobre un conjunto congelado de pre-entrenamiento. La evaluacion se realizo con un examen retenido de 160 preguntas de radioastronomia, con umbral de aceptacion de delta F1 >= +0,05 y resultado de +0,1284. El propio autor advierte que ese delta demuestra aprendizaje sobre la distribucion sintetica, no maestria en el dominio del mundo real.

## Capacidades

- Generacion de texto en ingles sobre conceptos de radioastronomia: telescopios de radio, antenas, receptores, espectro radioelectrico, púlsares, quásares, fondo cosmico de microondas y SETI.
- Explicaciones didacticas, comparaciones entre opciones (por ejemplo, telescopio de plato unico frente a interferometro) y resolucion de ejercicios guiados.
- Soporte de preguntas y respuestas estilo tutor, util para preparacion de examenes o cursos.
- Ejecucion completamente offline en hardware de consumo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la metadata (language: en).
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Estudio y repaso de radioastronomia: el modelo actua como companero de estudio para explicar conceptos, comparar tecnicas y resolver ejercicios; su tamano de 3B cuantizado permite ejecutarlo en un portatil sin conexion.
- Preparacion de examenes y cursos: generacion de preguntas y respuestas guiadas sobre espectro radioelectrico, interferometria y sensibilidad de receptores.
- Uso en campo sin conectividad: al ser GGUF Q4_K_M de 1,9 GB, puede ejecutarse en observatorios remotos, aviones o zonas sin cobertura para consultas rapidas sobre terminologia y procedimientos.
- Apoyo a la formulacion de preguntas para astronomos profesionales: el modelo ayuda a estructurar preguntas tecnicas bien formadas antes de contactar con especialistas.
- Prototipado de asistentes especializados: sirve como base para desarrolladores que quieran construir un asistente de dominio en un nicho cientifico con despliegue local.
- Educacion y divulgacion: integracion en entornos de aprendizaje o demostraciones interactivas donde no se quiera depender de APIs en la nube.
- Evaluacion de tecnicas de ajuste fino especializado: el modelo incluye una "sealed exam receipt" con metricas reproducibles (F1 base 0,2056 frente a F1 ajustada 0,3340) que puede servir de referencia metodologica.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). El unico dato de evaluacion reportado es el examen interno de radioastronomia:

| Metrica | Base (SmolLM3-3B-Base) | Ajustado | Delta |
|---|---|---|---|
| Mean token-set F1 (examen de 160 preguntas) | 0,2056 | 0,3340 | +0,1284 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con GGUF Q4_K_M (1,9 GB de pesos): aproximadamente 2,5-3,5 GB considerando overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 3060); tambien adecuada para GPUs de datacenter (A100, H100) aunque sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-radio-astronomy`), llama.cpp y cualquier runner compatible con GGUF; la metadata indica `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-radio-astronomy | 3,075B | no disponible | Apache-2.0 | GGUF Q4_K_M | Especializado en radioastronomia, ajuste de SmolLM3-3B-Base |
| HuggingFaceTB/SmolLM3-3B-Base | 3,075B | no disponible en la informacion | Apache-2.0 | safetensors | Modelo base generalista del que deriva |
| Otros especialistas GGUF de ~3B | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El propio autor advierte que es un modelo de demostracion pequeno: "puede ser fluido y estar equivocado". Riesgo notable de alucinacion en datos tecnicos especificos.
- La mejora de F1 (+0,1284) se midio sobre un examen sintetico; no demuestra dominio del dominio en condiciones reales.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Longitud de contexto no documentada, lo que dificulta planificar conversaciones largas o ingestion de documentacion extensa.
- Licencia Apache-2.0: permite uso comercial, pero el modelo se distribuye como demo de un producto de pago; conviene revisar terminos del autor si se reutiliza comercialmente.
- Uso declarado como ayuda de investigacion y educacion: el autor recomienda verificar cualquier dato critico contra documentacion de observatorios y normativa de seguridad de RF.
- No se documentan sesgos especificos, aunque al derivar de SmolLM3-3B-Base hereda los sesgos del modelo base.
- No hay informacion sobre soporte de tool calling, agentes ni capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-radio-astronomy
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-radio-astronomy
- Pro kit del autor: https://drbrentallenjensen.gumroad.com
- Pro kit especifico: https://drbrentallenjensen.gumroad.com/l/ieflm
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
