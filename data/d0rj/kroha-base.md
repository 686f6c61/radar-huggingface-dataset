# d0rj/Kroha-base

## Resumen

Kroha-base es un modelo de lenguaje de tipo base (sin ajuste por instrucciones) desarrollado por el usuario d0rj y publicado en Hugging Face bajo licencia CC-BY-4.0. Se trata de un modelo de mezcla de expertos (MoE) de apenas 71,7 millones de parametros totales, construido sobre una arquitectura recurrente y "looped" que combina capas de tipo Gated DeltaNet con enrutado de expertos. Su diseno prioriza la eficiencia computacional y una cobertura multilingue muy amplia en lenguas de la familia turquica y ugrofinesa, un nicho escasamente atendido por los modelos comerciales.

El modelo se distribuye como pesos safetensors en BF16 con codigo personalizado (`kroha_routed_norm`, `custom_code`), lo que obliga a usar `trust_remote_code=True` en transformers. El repositorio ocupa solo 0,3 GB, lo que lo hace extremadamente ligero para despliegue en entornos con recursos limitados, y su ventana de evaluacion se realizo a 2K tokens. Esta especializado en generacion de texto y codigo, y su naturaleza de modelo base implica que no incorpora alineamiento conversacional ni instrucciones.

La relevancia de Kroha-base radica en su propuesta arquitectonica: un MoE recurrente de escala muy pequena entrenado sobre un corpus multilingue que incluye 36 idiomas, muchos de ellos minoritarios (tartaro, baskir, chuvasio, udmurto, komi, mari, sajá, etc.). Esto lo convierte en una pieza interesante para investigacion en eficiencia, modelado de lenguas de bajos recursos y experimentacion con arquitecturas alternativas a los transformers densos convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) recurrente y looped con Gated DeltaNet y kroha_routed_norm |
| Parametros totales | 71.685.904 (71,7 M) |
| Parametros activos | no disponible |
| Longitud de contexto | 2K (longitud usada en la evaluacion; no se declara maxima oficial) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | 36 idiomas: en, ru, tt, ba, kk, uk, uz, be, ky, alt, atv, bxr, ce, cv, kbd, kca, kjh, koi, kpv, krc, krl, kum, lez, lud, mdf, mhr, mns, mrj, myv, nog, olo, sah, tyv, udm, vep, xal |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (BF16) con codigo personalizado |

## Arquitectura y entrenamiento

Kroha-base emplea una arquitectura hibrida y recurrente en lugar de un transformer denso clasico. Combina capas de Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente, inspirado en los trabajos sobre DeltaNet y modelos de estado) con un esquema de mezcla de expertos y una normalizacion especifica denominada `kroha_routed_norm`. El modelo es ademas "looped", es decir, reutiliza bloques de capas en varias pasadas, lo que permite aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. Esta combinacion busca reducir el coste de atencion cuadratica manteniendo capacidad expresiva.

El entrenamiento se realizo sobre una mezcla extensa de datasets, entre los que figuran HPLT3.0, FineWeb-2, FineWeb-Edu, finepdfs-edu, FineMath, DCLM-baseline, Ultra-FineWeb-L3, UltraData-Code, UltraData-Math, Dolma3-dolmino, Wikipedia, Codeparrot-clean-train y varios corpus especificos de lenguas turquicas y ugrofinesas (corpus de mari, chuvasio, khakas, ruso cientifico, etc.). No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO; al tratarse de un modelo base, es esperable que no incluya alineamiento por preferencias, aunque este extremo no se confirma en la documentacion.

## Capacidades

- Generacion de texto autoregresiva en 36 idiomas, con enfasis en ruso, ingles y lenguas turquicas y ugrofinesas minoritarias.
- Generacion de codigo, apoyada en el uso de Codeparrot-clean-train y UltraData-Code durante el entrenamiento.
- Razonamiento aritmetico basico y continuacion de texto cientifico (FineMath, UltraData-Math).
- Modelado de lenguaje base: no incluye modo conversacional ni instrucciones, por lo que requiere ajuste fino o prompting few-shot para tareas concretas.
- Soporte multilingue de bajos recursos: cubre idiomas como tartaro, baskir, chuvasio, udmurto, komi, mari, sajá, tuvano, buriato, etc.
- No se declara soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se declara modo de razonamiento explicito (etiquetas think) en la model card.

## Casos de uso

- Investigacion en arquitecturas eficientes: el modelo sirve como banco de pruebas para estudiar MoE recurrentes y looped a escala reducida, comparando su comportamiento frente a transformers densos de tamano similar en tareas de continuacion de texto.
- Modelado de lenguas turquicas y ugrofinesas: permite experimentar con generacion y evaluacion en idiomas como tartaro, chuvasio o udmurto, donde escasean los modelos abiertos, usando los corpus de entrenamiento declarados como referencia.
- Ajuste fino para tareas especificas: al ser un modelo base de 71,7 M de parametros, puede fine-tunearse en una sola GPU consumer para clasificacion de texto, extraccion de informacion o generacion controlada en dominios acotados.
- Prototipado rapido en entornos con recursos limitados: su tamano de 0,3 GB permite desplegarlo en CPU o GPUs de gama baja para pruebas de concepto de generacion de texto sin incurrir en costes de infraestructura.
- Generacion de codigo asistida en dominios acotados: tras ajuste fino sobre un corpus de codigo, puede emplearse para autocompletado o generacion de fragmentos en lenguajes concretos dentro de pipelines de desarrollo.
- Educacion e investigacion linguistica: util para generar ejemplos y estudiar el comportamiento de modelos pequenos en lenguas minoritarias, asi como para analizar sesgos y calidad en corpus multilingues.
- Benchmarking de tecnicas de cuantizacion y despliegue: su reducido tamano lo hace idoneo para comparar latencia y throughput entre motores como vLLM, llama.cpp u Ollama en distintos formatos.

## Benchmarks y rendimiento

Resultados declarados por el autor (evaluacion de 50 tareas emparejadas, vLLM BF16, contexto 2K, 0-shot, no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| ARC-Challenge | acc_norm | 0,2261 |
| ARC-Easy | acc_norm | 0,3683 |
| Arithmark-3.0 | acc_norm | 0,338 |
| Balanced COPA | acc | 0,527 |
| BLiMP | acc | 0,7442 |
| BoolQ | acc | 0,6055 |
| CommonsenseQA | acc | 0,2064 |
| HellaSwag | acc_norm | 0,2945 |
| LAMBADA OpenAI | acc | 0,2593 |
| MMLU (continuation) | acc | 0,2467 |
| OpenBookQA | acc_norm | 0,26 |
| PIQA | acc_norm | 0,5555 |
| SciQ | acc_norm | 0,6 |

Los resultados son coherentes con un modelo base de muy pequeno tamano: destacan BLiMP (0,744), SciQ (0,6) y BoolQ (0,605), mientras que MMLU (0,247) y CommonsenseQA (0,206) quedan cerca del azar en tareas de conocimiento y sentido comun. No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks de codigo o matematicas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 (71,7 M de parametros, ~0,14 GB de pesos) y aun menor en cuantizaciones de 8 o 4 bits, aunque no se declaran formatos GGUF oficiales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o incluso una GTX 1650 pueden alojar el modelo con holgura. Para despliegue en servidor, A100 o H100 no son necesarias pero funcionarian sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM; tambien es viable en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` es el metodo oficial; vLLM se uso en la evaluacion del autor. No se confirma soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Por el tamano del modelo, se espera una latencia muy baja en GPU y un throughput alto en vLLM, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kroha-base | 71,7 M (MoE recurrente) | 2K (evaluacion) | CC-BY-4.0 | Multilingue en 36 idiomas, arquitectura Gated DeltaNet + MoE |
| SmolLM-135M | 135 M | 2K | Apache-2.0 | Transformer denso, principalmente ingles |
| Qwen2.5-0.5B | 494 M | 32K | Apache-2.0 | Transformer denso, multilingue amplio, con version instruct |
| Pythia-70M | 70 M | 2K | Apache-2.0 | Transformer denso, solo ingles, orientado a investigacion |

La comparativa es orientativa: Kroha-base se distingue por su arquitectura no convencional y su cobertura de lenguas minoritarias, mientras que los alternativos son transformers densos con mayor soporte de herramientas y contextos mas largos en el caso de Qwen2.5. No se dispone de comparaciones directas de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo base, no esta alineado para conversacion ni sigue instrucciones; usarlo directamente como asistente producira resultados pobres.
- Riesgo elevado de alucinacion y de generacion de texto incoherente en tareas de conocimiento, como reflejan los resultados cercanos al azar en MMLU y CommonsenseQA.
- Ventana de contexto efectiva limitada a 2K tokens en la evaluacion; no se declara una longitud maxima oficial, por lo que no se recomienda superar ese umbral sin validacion.
- Cobertura desigual entre idiomas: aunque declara 36 lenguas, la calidad en las minoritarias depende de la cantidad de datos disponibles y no se ha evaluado de forma independiente.
- Requiere `trust_remote_code=True` y codigo personalizado (`kroha_routed_norm`), lo que implica revisar el codigo antes de ejecutarlo en produccion.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero no se ofrecen garantias ni soporte por parte del autor.
- Los benchmarks son declarados por el autor y no estan verificados (`verified: false`); deben interpretarse con cautela.
- No se declaran cuantizaciones oficiales ni soporte confirmado en motores distintos de transformers y vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d0rj/Kroha-base
- Resultados de evaluacion: https://huggingface.co/d0rj/Kroha-base/blob/main/evaluation.json
- Paper Gated DeltaNet (referencia arquitectonica): https://arxiv.org/abs/2412.06464
- Paper sobre modelos recurrentes/lineales (referencia): https://arxiv.org/abs/2410.20672
- Dataset HPLT3.0: https://huggingface.co/datasets/HPLT/HPLT3.0
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset DCLM-baseline: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Dataset UltraData-Code: https://huggingface.co/datasets/openbmb/UltraData-Code
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
