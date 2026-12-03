# DXTO/HY-MT2-1.8B-Manga-JaZh

## Resumen

HY-MT2-1.8B-Manga-JaZh es un ajuste fino supervisado del modelo de traducción Tencent Hy-MT2-1.8B, especializado en la traducción de frases sueltas de japonés a chino en el dominio del manga y la cultura ACGN (anime, cómic, games, novel). Lo desarrolla el usuario independiente DXTO y se distribuye en Hugging Face bajo una licencia "other" que restringe el uso a fines no comerciales. El modelo parte de un transformer denso de 1.791.080.448 parámetros (aproximadamente 1,8 mil millones) y se ha entrenado mediante LoRA sobre 400.000 pares de diálogo de una sola frase extraídos y depurados del dataset OpenSakura.

La propuesta del autor es explícita: sacrificar ligeramente la precisión de traducción general para mejorar de forma notable la naturalidad del registro coloquial propio del manga japonés. Es, por tanto, una herramienta de nicho orientada a escaneadores, grupos de scanlation y proyectos de traducción de cómics, no un traductor de propósito general.

El interés actual radica en que demuestra el patrón de especialización mediante LoRA sobre modelos base de traducción compactos, con distribución en tres formatos (BF16 fusionado, GGUF Q4_0 calibrado con imatrix y adaptador LoRA), lo que facilita su integración tanto en pipelines de transformers como en inferencia local con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hunyuan_v1_dense) |
| Parametros totales | 1.791.080.448 (~1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos fusionados), GGUF Q4_0 calibrado con imatrix; el modelo base dispone ademas de FP8, 2-bit y 1.25-bit GGUF |
| Idiomas soportados | Japones (origen) y chino (destino); el modelo base cubre 33 idiomas |
| Licencia | Other: base Apache-2.0, datos CC BY-NC-SA 4.0, uso solo no comercial |
| Formato de pesos | safetensors (BF16), GGUF (Q4_0), adaptador LoRA (PEFT) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Tencent Hy-MT2-1.8B, un transformer denso de tipo "fast thinking" (sin modo de razonamiento extendido) perteneciente a la familia Hy-MT2, que tambien incluye variantes de 7B y 30B-A3B (MoE). Sobre ese base se aplico un ajuste fino con LoRA, cuyo adaptador pesa aproximadamente 149 MB, y posteriormente se fusionaron los pesos para generar el checkpoint BF16 de unos 3,4 GB.

El entrenamiento utilizo 400.000 pares de dialogo de una sola frase, obtenidos tras un proceso de limpieza y deduplicacion estricta sobre los 162 fragmentos completos del dataset OpenSakura/OpenSakura-DS-260220-LN-ja-zh-COT-Lilith. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO; el pipeline declarado es de ajuste supervisado sobre datos de traduccion. Como innovacion practica, el autor publica un GGUF Q4_0 calibrado con imatrix especificamente sobre corpus de manga, lo que mejora la calidad de la cuantizacion para ese dominio frente a una cuantizacion generica.

## Capacidades

- Traduccion de texto de una sola frase de japones a chino, con enfasis en registro coloquial y expresiones propias del manga.
- Manejo de terminologia ACGN: onomatopeyas, honorificos, muletillas y giros idiomaticos juveniles.
- Formato conversacional compatible con la libreria transformers y con endpoints de inferencia estandar.
- Soporte de instrucciones de traduccion del modelo base: traduccion por defecto, glosario de terminologia, control de estilo, personalizacion y preservacion de delimitadores.
- Capacidad multilingue heredada del base (33 idiomas), aunque el ajuste fino esta orientado exclusivamente al par ja-zh.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de dialogos de manga para scanlation: el modelo traduce frase a frase respetando el tono coloquial de los personajes, que es precisamente el objetivo declarado del ajuste fino.
- Pre-traduccion asistida en herramientas de edicion: se integra como paso automatico previo a la revision humana, reduciendo el trabajo de los traductores en series largas con gran volumen de dialogo.
- Localizacion de novelas ligeras y web novels japonesas: el corpus de entrenamiento proviene de un dataset de novelas ligeras, por lo que el registro narrativo y los dialogos internos encajan con el dominio.
- Traduccion de subtitulos de anime y videojuegos de estilo japones: las frases cortas y el lenguaje oral son el formato nativo del modelo.
- Construccion de glosarios de personajes: usando el modo de terminologia del base se pueden fijar traducciones consistentes de nombres propios y terminos recurrentes de una obra.
- Despliegue local en estaciones de trabajo modestas: el GGUF Q4_0 de aproximadamente 1 GB permite ejecutar la traduccion en CPU o en GPU de gama baja mediante llama.cpp u Ollama, sin depender de servicios en la nube.
- Prototipado de pipelines de traduccion en investigacion: el adaptador LoRA permite experimentar con merges y ajustes adicionales sobre el mismo base sin reentrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas propias (BLEU, COMET, chrF u otras) para este ajuste fino, ni comparaciones cuantitativas frente al modelo base. El autor solo declara cualitativamente una ligera perdida de precision general a cambio de una mejora sustancial en la traduccion de lenguaje coloquial ACGN.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 3,6-4 GB solo para pesos, mas el espacio de activaciones y cache KV, que depende de la longitud de contexto (no documentada).
- VRAM estimada en GGUF Q4_0: aproximadamente 1-1,5 GB, lo que permite inferencia en CPU con llama.cpp.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM para BF16 (RTX 3060, RTX 4060, RTX 4090); para despliegues de mayor volumen, A100 o H100 no son necesarias dado el tamano del modelo.
- Cabe holgadamente en GPU consumer e incluso en equipos sin GPU mediante la version cuantizada.
- Opciones de despliegue: transformers con los pesos safetensors, llama.cpp u Ollama con el GGUF, y servidores compatibles con la API de OpenAI mediante el tag endpoints_compatible; vLLM y TGI son viables con el checkpoint BF16, aunque no se documentan recetas especificas.
- Latencia y throughput estimados: no disponibles. El modelo base de 1.8B se describe como apto para despliegue en dispositivo (edge), con una variante de 1.25 bits de 440 MB y una mejora de velocidad de 1,5x segun el autor del base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| HY-MT2-1.8B-Manga-JaZh (este) | ~1,8B | No disponible | ja, zh | Other (no comercial) | Manga/ACGN ja-zh |
| tencent/Hy-MT2-1.8B | ~1,8B | No disponible | 33 idiomas | Apache-2.0 | Traduccion general |
| tencent/Hy-MT2-7B | ~7B | No disponible | 33 idiomas | No disponible en la informacion | Traduccion general de mayor calidad |
| tencent/Hy-MT2-30B-A3B | 30B totales (MoE) | No disponible | 33 idiomas | No disponible en la informacion | Traduccion general de alta gama |

El base Hy-MT2-1.8B es la alternativa natural cuando se necesita cobertura multilingue o uso comercial, mientras que este ajuste fino solo tiene sentido si el dominio es manga japones-chino y el uso es no comercial. Las variantes de 7B y 30B-A3B ofrecen mayor calidad segun el autor del base, a costa de mas recursos.

## Limitaciones y advertencias

- Entrenado exclusivamente para frases sueltas de japones a chino: no esta pensado para documentos largos, contextos multi-turno ni otros pares de idiomas.
- Sacrificio deliberado de precision general en favor del registro coloquial ACGN; puede degradar traducciones tecnicas o formales.
- Riesgo de alucinacion y de inventar matices en frases ambiguas, comun en modelos de traduccion de este tamano.
- Sesgos no documentados: no se detalla la composicion demografica o tematica del corpus mas alla de su origen en OpenSakura.
- Licencia restrictiva: el modelo solo puede usarse para estudio, investigacion y uso personal no comercial; el uso comercial requiere atencion a las condiciones del dataset (CC BY-NC-SA 4.0) y del base.
- La longitud de contexto no esta especificada, lo que dificulta planificar el troceado de textos largos.
- Modelo con muy poca traccion (211 descargas, 0 likes en el momento de la consulta) y sin evaluacion independiente publicada; conviene validarlo en el dominio propio antes de usarlo en produccion.
- El autor no documenta el proceso de limpieza ni las metricas de calidad del dataset de 400.000 pares, por lo que la reproducibilidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DXTO/HY-MT2-1.8B-Manga-JaZh
- Modelo base: https://huggingface.co/tencent/Hy-MT2-1.8B
- Coleccion Hy-MT2 en Hugging Face: https://huggingface.co/collections/tencent/hy-mt2
- Coleccion Hy-MT2 en ModelScope: https://modelscope.cn/collections/Tencent-Hunyuan/Hy-MT2
- Repositorio GitHub de Hy-MT2: https://github.com/Tencent-Hunyuan/Hy-MT2
- Repositorio AngelSlim (cuantizacion): https://github.com/Tencent/AngelSlim/tree/main
- Informe tecnico Hy-MT2 (arXiv): https://arxiv.org/pdf/2605.22064
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenSakura/OpenSakura-DS-260220-LN-ja-zh-COT-Lilith
- Evaluacion IFMTBench: https://huggingface.co/tencent/Hy-MT2-1.8B/blob/main/IFMTBench/README_zh.md
- Skill Hy-MT2-Translator en ClawHub: https://clawhub.ai/tencent-adm/hy-mt2-translator-skill
- Skill Hy-MT2-Translator en SkillHub: https://skillhub.cn/skills/hy-mt2-translator
- WMT26 tarea de traduccion general: https://www2.statmt.org/wmt26/translation-task.html
- WMT26 tarea de subtitulado de video: https://www2.statmt.org/wmt26/video-subtitle-translation.html
