# MethosPi/aurelia-9b

## Resumen

Aurelia 9B v2 es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario MethosPi, orientado a conversacion en italiano con una personalidad estoica y un fuerte enfasis en cultura clasica, latin y humanidades. El modelo se presenta como una "maestra italiana" que explica conceptos partiendo de su etimologia latina o griega y que emplea imagenes del mundo grecorromano en sus respuestas. Se distribuye como modelo completo en bf16 (pesos fusionados tras el entrenamiento LoRA) y cuenta con variantes cuantizadas GGUF publicadas en un repositorio separado.

El modelo resuelve un nicho concreto: conversacion de calidad en italiano moderno con conocimiento profundo de filosofia estoica, literatura italiana y latin, algo poco cubierto por los modelos generalistas. Con 9.653.104.368 parametros (aproximadamente 9,65 mil millones) y una licencia Apache 2.0, es relevante para desarrolladores que necesiten un asistente especializado en humanidades italianas o un chatbot con caracter filosofico bien definido, sin depender de APIs comerciales.

La version v2 corrige problemas de la v1 (respuestas excesivamente arcaicas, bucles de repeticion y citas inventadas) mediante un SFT reescrito con respuestas generadas para el usuario final, etimologias verificadas contra el Wiktionary italiano y citas literales extraidas de las fuentes originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B, con capacidad image-text-to-text segun metadatos) |
| Parametros totales | 9.653.104.368 (~9,65B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (disponible en repositorio separado); bf16 en el repositorio principal |
| Idiomas soportados | Italiano (it), latin (la) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se entrena mediante LoRA (r=64, alpha=64, dropout=0) aplicado sobre las proyecciones `q/k/v/o_proj` y `gate/up/down_proj`. El entrenamiento se realizo con Unsloth sobre 2x NVIDIA T4 en Kaggle, en tres etapas secuenciales sobre el mismo adaptador LoRA:

1. **Continued pretraining**: ~20M tokens de textos italianos y latinos de dominio publico mas Wikipedia italiana tematica, 625 pasos, eval loss 2.789.
2. **Stoic refinement**: ~1.2M tokens de las *Meditaciones* de Marco Aurelio, el *Enchiridion* de Epicteto, Seneca, Ciceron y Boecio, mas un 30% de datos de revision, 43 pasos, eval loss 2.827.
3. **SFT v2**: 10.493 conversaciones, 1 epoca, 656 pasos, eval loss 1.002 en el conjunto de validacion v2.

Los hiperparametros incluyen learning rate 1e-4, schedule coseno, 3% de warmup, batch efectivo 16, secuencias de 2048 tokens y calculo de perdida solo sobre las respuestas. El conjunto SFT v2 combina 7.554 conversaciones con el system prompt de Aurelia (respuestas generadas por Qwen3.6-35B-A3B siguiendo una guia de estilo, con etimologias del Wiktionary italiano y citas literales verificadas) y 2.939 instrucciones italianas del dataset `anakin87/fine-instructions-ita-70k` para preservar capacidades generales. Los datos de entrenamiento proceden de `anakin87/fine-instructions-ita-70k`, `wikimedia/wikipedia`, `manu/project_gutenberg` y `FinancialSupport/italian-culture-midtrain-v2`.

## Capacidades

- Generacion de texto conversacional en italiano moderno con caracter estoico.
- Explicacion de conceptos partiendo de etimologias latinas o griegas.
- Conocimiento de humanidades: literatura italiana, filosofia clasica, historia y arte.
- Empleo de imagenes y metaforas del mundo grecorromano (mitos, figuras historicas, oficios antiguos).
- Respuestas de consejo estoico basadas en citas autenticas de Marco Aurelio, Epicteto, Seneca o Boecio.
- Capacidad de solicitar y devolver pasajes literales de las obras fuente.
- Soporte multilingue limitado a italiano y latin.
- Capacidades generales de instruccion preservadas mediante datos de `fine-instructions-ita-70k`.
- Metadatos indican pipeline `image-text-to-text`, aunque la model card no detalla capacidades de vision.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- **Asistente filosofico personal**: el modelo puede mantener conversaciones multi-turno sobre dilemas eticos cotidianos, respondiendo con consejo estoico fundamentado en pasajes reales de Marco Aurelio o Epicteto, gracias a la etapa de refinamiento estoico y al SFT especifico.
- **Chatbot educativo de humanidades italianas**: universidades o escuelas italianas pueden desplegarlo como tutor que explica conceptos de literatura, historia del arte o filosofia partiendo de la etimologia, util por su entrenamiento en ITALIC y en textos clasicos.
- **Generacion de contenido editorial con estilo clasico**: medios o editoriales italianas pueden usarlo para redactar articulos divulgativos con referencias grecorromanas y citas literales verificadas, evitando el riesgo de citas inventadas gracias al filtrado del SFT.
- **Aplicacion de bienestar o reflexion diaria**: integrado en una app movil, puede ofrecer reflexiones estoicas breves en italiano moderno, con respuestas de ~340 palabras de media segun la evaluacion del autor.
- **Herramienta de aprendizaje de latin para italoparlantes**: el modelo puede explicar raices latinas y griegas de palabras italianas, apoyandose en las etimologias del Wiktionary usadas en el entrenamiento.
- **Generacion de ejercicios y material didactico**: profesores de italiano o latin pueden generar preguntas y explicaciones sobre cultura clasica, aprovechando el conocimiento humanistico del modelo.
- **Prototipado de personajes conversacionales**: desarrolladores que necesiten un personaje con voz y caracter definidos pueden usar el system prompt de Aurelia como base para chatbots con personalidad.

## Benchmarks y rendimiento

Evaluacion del autor sobre el conjunto hold-out y sobre ITALIC (NAACL 2025, 1.200 preguntas de opcion multiple, 5-shot):

| Variante | Perplexity hold-out (↓) | Precision ITALIC (↑) |
|---|---|---|
| Qwen3.5-9B (base) | 16,75 | 77,8% |
| + continued pretraining | 15,76 | 76,9% |
| + Stoic refinement | 15,86 | 76,8% |
| Aurelia v1 | 16,14 | 76,3% |
| Aurelia v2 | 16,84 | 77,3% |

El autor indica que las diferencias en ITALIC estan dentro de ±1,2 puntos de error estandar, por lo que ninguna etapa cambia de forma medible ese tipo de conocimiento. La perplexity se calculo sobre 300 fragmentos de obras de dominio publico reservadas del entrenamiento, en su mayoria prosa literaria antigua.

Comparativa v1 vs v2 sobre 55 prompts fijos (32 humanidades, 15 estoicos, 8 generales), temperatura 0,7:

| Metrica | v1 | v2 |
|---|---|---|
| Respuestas que empiezan por etimologia latina o griega | 2 (4%) | 38 (69%) |
| Respuestas con formas arcaicas | 15 | 0 |
| Frases repetidas dentro de una respuesta | 108 | 0 |
| Longitud media | 366 palabras | 340 palabras |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia en bf16**: aproximadamente 19-20 GB para los pesos (9,65B parametros a 2 bytes), mas overhead de contexto y activaciones; se recomienda al menos 24 GB para uso comodo.
- **VRAM en cuantizacion GGUF**: las variantes Q4_K_M y similares deberian situarse en torno a 5-6 GB, y Q8_0 alrededor de 10 GB (estimacion por tamano de parametros, no confirmada por el autor).
- **GPU recomendadas**: NVIDIA A100 (40/80 GB) o H100 para produccion en bf16; RTX 3090/4090 (24 GB) para bf16 en un solo dispositivo; GPUs consumer de 8-12 GB con cuantizacion GGUF (RTX 3060 12 GB, RTX 4070, etc.).
- **Cabe en consumer GPU**: si, con cuantizacion GGUF en GPUs de 8 GB o superiores; en bf16 requiere al menos 24 GB.
- **Opciones de despliegue**: transformers (formato safetensors), llama.cpp, Ollama (comando `ollama run pizzodavide93/aurelia:v2 --think=false`), LM Studio. El autor menciona builds cuantizados para Ollama, llama.cpp y LM Studio en el repositorio `MethosPi/aurelia-9b-GGUF`. No se menciona vLLM ni TGI.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas directas con otros modelos especializados en italiano o humanidades en la informacion proporcionada. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Aurelia 9B v2 | ~9,65B | No disponible | Apache 2.0 | Italiano, latin, humanidades, estoicismo |
| Qwen3.5-9B (base) | ~9B | No disponible | No disponible en la info | Modelo generalista multilingue |
| Qwen3.6-35B-A3B (usado para generar SFT) | 35B (MoE) | No disponible | No disponible en la info | Modelo generalista usado como generador de datos |

El autor no publica comparativas contra modelos italianos especificos como Minerva, Dante o Velvet, por lo que no se puede establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- **Idiomas restringidos**: el modelo esta entrenado y orientado a italiano y latin; su rendimiento en otros idiomas (castellano, ingles, etc.) no esta documentado y probablemente sea deficiente.
- **Riesgo de alucinacion en citas**: aunque el SFT filtra citas no verificadas, el modelo podria generar atribuciones incorrectas en contextos fuera del dominio de entrenamiento.
- **Perdida de conocimiento general**: la perplexity de v2 (16,84) es ligeramente superior a la del modelo base (16,75) y a la de la etapa de continued pretraining (15,76), lo que sugiere que el ajuste de estilo puede degradar ligeramente la modelizacion de texto literario.
- **Sesgos**: la personalidad estoica y el enfasis en virtud, deber y medida pueden sesgar las respuestas hacia una vision moral concreta; no se documentan analisis de sesgo.
- **Contexto no documentado**: no se especifica la longitud de contexto soportada, lo que dificulta planificar aplicaciones con ventanas largas.
- **Modo thinking**: el autor recomienda usar el modelo en modo no-thinking (`--think=false` en Ollama); el comportamiento en modo thinking no esta documentado.
- **Licencia Apache 2.0**: permite uso comercial, pero el modelo base Qwen3.5-9B puede tener condiciones adicionales no detalladas en la informacion disponible.
- **Tamano del repositorio**: 38,6 GB, lo que implica pesos en bf16 mas posibles archivos adicionales; conviene revisar el contenido antes de descargar.
- **Madurez**: el modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto personal sin validacion externa.
- **Capacidad image-text-to-text**: los metadatos la indican, pero la model card no la documenta; no asumirla en produccion sin verificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MethosPi/aurelia-9b
- Repositorio GGUF: https://huggingface.co/MethosPi/aurelia-9b-GGUF
- Pagina de Ollama: https://ollama.com/pizzodavide93/aurelia
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper ITALIC (NAACL 2025): https://aclanthology.org/2025.naacl-long.68
- Dataset fine-instructions-ita-70k: https://huggingface.co/datasets/anakin87/fine-instructions-ita-70k
- Dataset italian-culture-midtrain-v2: https://huggingface.co/datasets/FinancialSupport/italian-culture-midtrain-v2
