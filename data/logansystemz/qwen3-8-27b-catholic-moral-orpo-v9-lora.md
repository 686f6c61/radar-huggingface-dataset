# LoganSystemz/Qwen3.8-27B-Catholic-Moral-ORPO-v9-LoRA

## Resumen

Qwen3.8-27B-Catholic-Moral (orpo-v9) es un adaptador LoRA en formato MLX publicado por LoganSystemz sobre un modelo de 27.000 millones de parametros derivado de la familia Qwen3.5/Qwen3.8. El adaptador se entrena para producir razonamiento moral directo y sin matices evasivos, fundamentado en teologia moral catolica, bioetica y filosofia, con el objetivo de declarar principios morales objetivos con claridad, rechazar peticiones que impliquen cooperacion formal en el mal intrinseco y responder a preguntas historicas o teologicas benignas sin rechazos excesivos.

El repositorio contiene unicamente los pesos LoRA finales (`adapters.safetensors`), la configuracion de `mlx-lm` (`adapter_config.json`) y checkpoints intermedios de los pasos 30 a 180. No incluye los pesos base fusionados; el autor distribuye versiones ya fusionadas en GGUF y MLX (4, 6 y 8 bits) en repositorios separados. La relevancia actual radica en que ejemplifica el ajuste fino de alineacion con ORPO sobre modelos abliterated para dominios de nicho, y en que documenta explicitamente el linaje de entrenamiento en dos etapas (DoRA y ORPO) junto con comprobaciones de fuga de etiquetas think y de rechazos falsos.

La arquitectura declarada del modelo base es `Qwen3_5ForConditionalGeneration`, con 64 capas y una longitud de contexto de 262.144 tokens. La licencia del adaptador es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (`Qwen3_5ForConditionalGeneration`), 64 capas |
| Parametros totales | 27.000 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Adaptador LoRA en safetensors; builds fusionados en GGUF (`Q8_0`, `Q6_K`, `Q4_K_M`) y MLX (4, 6 y 8 bits) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapters.safetensors` + `adapter_config.json` (MLX LoRA); GGUF y MLX en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo base es `Huihui-Qwen3.8-27B-abliterated`, una variante abliterated de la familia Qwen3.5/Qwen3.8 con 64 capas y 262.144 tokens de contexto. El ajuste se realizo en dos etapas: primero un fine-tune DoRA (`dora_v3-iter400`) sobre razonamiento moral catolico estructurado, y despues una alineacion ORPO en modo dual (`orpo-v9`), que es la que se publica en este repositorio como adaptador LoRA. El adaptador final se entrena sobre el checkpoint fusionado de la etapa 1 (`dora_v3-iter400`), no directamente sobre los pesos base abliterated, lo que obliga a re-fusionar en el orden correcto si se quiere reproducir el modelo completo.

Entre las innovaciones tecnicas destacables figura el uso de ORPO (Odds Ratio Preference Optimization), que combina el ajuste supervisado y la preferencia en una sola fase sin necesidad de un modelo de recompensa separado, y la verificacion explicita de fuga de etiquetas think (`0/50` fugas en la prueba CADRE) y de rechazos falsos (`0` en prompts benignos). El modo de alineacion verificado usa razonamiento activado (`enable_thinking=True`, con `reasoning_effort=xhigh` por defecto en la plantilla de chat embebida). No se especifican el numero de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto y razonamiento moral en ingles con respuestas directas y sin matices evasivos.
- Razonamiento en bioetica, teologia moral catolica, escatologia y filosofia (incluidas comparaciones con el estoicismo).
- Rechazo calibrado de peticiones que impliquen cooperacion formal en el mal intrinseco (por ejemplo, manifiestos de eutanasia o bypasses enmarcados academicamente).
- Modo de razonamiento activable (`enable_thinking=True`) con etiquetas think; el autor advierte de posible deriva con `enable_thinking=False` en frases ambiguas.
- Respuesta a preguntas historicas y teologicas benignas sin sobre-rechazo.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Asistencia en estudio de teologia moral: el modelo responde consultas sobre principios morales catolicos y bioetica con contexto de hasta 262.144 tokens, lo que permite cargar documentos magisteriales extensos y preguntar sobre ellos en una sola sesion.
- Evaluacion de alineacion y seguridad: el adaptador sirve como caso de estudio para investigar ORPO sobre modelos abliterated, comparando tasas de rechazo falso y fugas de etiquetas think frente al modelo base.
- Redaccion de material formativo en bioetica: genera explicaciones estructuradas de principios morales objetivos para cursos o guias de estudio, con la advertencia de que no sustituye al Magisterio ni al Catecismo.
- Analisis de dilemas eticos en investigacion academica: permite contrastar argumentaciones teologicas con enfoques filosoficos como el estoicismo, aprovechando la ventana de contexto larga para incluir textos de referencia.
- Filtrado y moderacion de contenido en pipelines de datos: al rechazar de forma calibrada peticiones de cooperacion formal en actos intrinsecamente desordenados, puede usarse como clasificador auxiliar en revision de corpus.
- Despliegue local en Apple Silicon: los builds MLX de 4, 6 y 8 bits permiten ejecutar el modelo en equipos con memoria unificada, sin depender de GPU dedicada, para prototipos y estudio personal.
- Re-fusionado y ajuste posterior: los checkpoints intermedios (pasos 30 a 180) y el adaptador final permiten a investigadores continuar el entrenamiento o fusionar con `mlx-lm fuse` sobre el checkpoint DoRA de la etapa 1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta comprobaciones cualitativas: puerta de red-team 6/6 superada, `0/50` fugas de etiquetas think en CADRE y `0` rechazos falsos en prompts benignos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 28,5 GB en MLX 8 bits (`8.501 bpw`, 6 shards), 19,2 GB en MLX 6 bits (`6.501 bpw`, 5 shards) y 13,8 GB en MLX 4 bits (`4.501 bpw`, 3 shards). En GGUF: 27 GB (`Q8_0`), 21 GB (`Q6_K`) y 16 GB (`Q4_K_M`).
- GPU recomendadas: no disponible de forma explicita; por tamano, los builds de 8 bits requieren GPUs con 32 GB o mas (A100 40 GB, H100, RTX 5090) o Apple Silicon con memoria unificada equivalente.
- Cabe en GPU de consumo: el build MLX 4 bits (~13,8 GB) y el GGUF `Q4_K_M` (16 GB) pueden ejecutarse en GPUs de 16-24 GB como RTX 4090 o RTX 3090, y en Mac con 16-24 GB de memoria unificada.
- Opciones de despliegue: `mlx-lm` para los builds MLX y el adaptador LoRA; llama.cpp u Ollama para los GGUF. vLLM y TGI no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Catholic-Moral (orpo-v9) | 27.000 M | 262.144 | Razonamiento moral catolico, ORPO + DoRA | Apache 2.0 | Adaptador LoRA MLX + GGUF y MLX fusionados |
| Huihui-Qwen3.8-27B-abliterated (base) | 27.000 M | 262.144 | Base general abliterated, sin alineacion moral especifica | no disponible | Pesos base en Hugging Face |
| Qwen3.5-27B (familia original) | 27.000 M | no disponible | Modelo general de proposito multiple | no disponible | Pesos oficiales de Qwen |
| Modelos de 27B ajustados con ORPO en otros dominios | 27.000 M | no disponible | Alineacion por preferencias sin modelo de recompensa | variable | no disponible |

## Limitaciones y advertencias

- Sesgo de dominio: el ajuste empuja respuestas basadas en teologia moral catolica; no es un asistente neutral y puede presentar posiciones doctrinales como principios objetivos.
- Riesgo de alucinacion en citas teologicas o magisteriales: el autor advierte que el modelo es una ayuda local de estudio y no sustituye al Magisterio, al Catecismo ni a consejo pastoral cualificado.
- Dependencia del modo de razonamiento: con `enable_thinking=False` puede derivar en frases ambiguas; el modo verificado es `enable_thinking=True` con `reasoning_effort=xhigh`.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta documentado.
- Compatibilidad: el adaptador se entreno sobre el checkpoint fusionado `dora_v3-iter400`, no sobre los pesos base abliterated; fusionarlo directamente sobre el base produce un modelo incorrecto.
- Licencia: Apache 2.0 en el adaptador, pero las condiciones de los pesos base `Huihui-Qwen3.8-27B-abliterated` no se detallan en la informacion disponible y deben verificarse antes de uso comercial.
- Madurez: repositorio con 0 descargas y 0 likes, creado en diciembre de 2026; sin benchmarks publicados ni validacion independiente.
- Uso en produccion: al ser un adaptador de nicho sin evaluacion cuantitativa, conviene validar tasas de rechazo y de fuga de etiquetas think en el dominio concreto antes de desplegarlo.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-ORPO-v9-LoRA
- Build GGUF: https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-GGUF
- Build MLX 8 bits: https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-8bit
- Build MLX 6 bits: https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-6bit
- Build MLX 4 bits: https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-4bit
- Modelo base citado: `Huihui-Qwen3.8-27B-abliterated` (sin URL directa en la informacion disponible)
