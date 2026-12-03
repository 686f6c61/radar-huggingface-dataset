# L0rd008/gpt2-reuters-from-scratch

## Resumen

GPT-2 Reuters from scratch es un modelo de lenguaje causal de estilo GPT-2 entrenado desde cero (sin pesos preentrenados) por el usuario L0rd008 como parte de la asignatura CS4681, asignatura 2. Se trata de un ejercicio academico de entrenamiento de un transformer decoder-only sobre el split de entrenamiento del dataset `ingeniumacademy/reuters_articles`, con titulo y cuerpo concatenados como un unico texto. No emplea pesos de GPT-2 originales: parte de inicializacion aleatoria y utiliza un tokenizador propio (`ingeniumacademy/gpt2-reuters-tokenizer`) al que se anade un token `[PAD]`.

El modelo es deliberadamente pequeno: 6 capas, 8 cabezas de atencion, dimension oculta 256, contexto de 256 tokens y 18.116.864 parametros totales. El vocabulario es de 52.001 entradas. Su relevancia es la de un artefacto docente reproducible: demuestra el ciclo completo de entrenamiento (tokenizacion, schedule, evaluacion con perplejidad y accuracy) sobre un corpus de noticias de Reuters de aproximadamente 3,06 millones de tokens, en 17,9 minutos sobre una Tesla T4.

No es un modelo apto para produccion ni para tareas de conocimiento factual. Genera texto con estilo periodistico Reuters, pero el propio autor advierte que no conoce hechos y que no debe confiarse en su salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 style), 6 capas, 8 cabezas, hidden size 256 |
| Parametros totales | 18.116.864 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (repo solo con safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,1 GB) |
| Vocabulario | 52.001 tokens (tokenizador propio + `[PAD]`) |
| Dataset de entrenamiento | `ingeniumacademy/reuters_articles` (train split) |
| Tokens de entrenamiento | ~3.061.180 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 clasica en version reducida: 6 bloques transformer decoder-only con atencion causal multi-cabeza (8 cabezas), hidden size 256 y contexto maximo de 256 tokens. El tokenizador es `ingeniumacademy/gpt2-reuters-tokenizer` con un token `[PAD]` adicional, lo que fija el vocabulario en 52.001 entradas. Los pesos se inicializan aleatoriamente; no se carga ningun checkpoint preentrenado.

El entrenamiento consistio en 5 epocas sobre el split de train del dataset de articulos Reuters (titulo y cuerpo concatenados), con learning rate 0,0005, batch size 16, optimizador AdamW con weight decay 0,01, schedule coseno con 5 % de warm-up y semilla 42. El proceso completo duro 17,9 minutos en una Tesla T4. No se documenta uso de RLHF, DPO ni tecnicas de alineacion; es un modelo puramente de modelado de lenguaje autoregresivo (next-token prediction). Tampoco se mencionan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en ingles con estilo periodistico Reuters.
- Continuacion de titulares y cuerpos de noticias a partir de un prompt que empiece por el token de fin de texto (EOS), tal como empiezan las ventanas de entrenamiento.
- Modelado de lenguaje causal puro: no dispone de modo thinking, vision, audio ni otras modalidades.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingue: no, solo ingles.
- No se documentan capacidades de codigo ni matematicas mas alla de lo que el corpus de noticias pudiera contener de forma incidental.

## Casos de uso

- Docencia y practicas de NLP: sirve como referencia reproducible de un pipeline completo de entrenamiento de un transformer decoder-only desde cero, con hiperparametros y resultados documentados, util para asignaturas y talleres.
- Generacion de texto sintetico con estilo Reuters para pruebas: permite producir continuaciones de titulares y parrafos con registro periodistico para validar maquetacion, parsers o interfaces de demostracion sin depender de datos reales.
- Baseline de comparacion en experimentos academicos: al ser un modelo pequeno y con metricas publicadas (perplejidad 43,73 en test), sirve como punto de partida frente a modelos preentrenados en tareas de modelado de lenguaje sobre el mismo corpus.
- Pruebas de infraestructura de inferencia: su tamano (18 M de parametros, repo de 0,1 GB) permite validar pipelines de carga con Transformers, entornos con poca VRAM y tests de integracion rapidos.
- Experimentos de tokenizacion: al usar un tokenizador propio con token `[PAD]` anadido, es util para estudiar el impacto del vocabulario y de los tokens especiales en modelos pequenos.
- Demos educativas de generacion de texto: se puede desplegar en notebooks o espacios de Hugging Face para ilustrar el comportamiento de un modelo entrenado desde cero y sus limitaciones factuales.
- Aumento de datos controlado en dominios de noticias: con supervision humana y filtrado, puede generar borradores de texto estilo Reuters para tareas de aumento de datos en experimentos, nunca para publicacion directa.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (mejor epoca: 5):

| Split | Loss | Perplejidad | Top-1 acc | Top-5 acc |
|---|---|---|---|---|
| Validacion | 4,0057 | 54,91 | 0,339 | 0,537 |
| Test | 3,7781 | 43,73 | 0,368 | 0,557 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (18 M de parametros, ~72 MB de pesos) mas overhead de activaciones y del tokenizador; en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) e incluso CPU; el autor entreno en una Tesla T4 en 17,9 minutos.
- Cabe en GPU consumer: si, en practicamente todas, y tambien en CPU para inferencia interactiva.
- Opciones de despliegue: Transformers (GPT2LMHeadModel + GPT2TokenizerFast) es la via documentada; al no publicarse variantes GGUF, llama.cpp u Ollama no estan soportadas de serie, aunque la conversion a GGUF seria viable por el tamano.
- Latencia y throughput: no disponibles de forma medida; por el tamano del modelo se espera latencia de milisegundos por token en GPU y decenas de milisegundos en CPU, sin cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| L0rd008/gpt2-reuters-from-scratch | 18,1 M | 256 | MIT | Hugging Face | Entrenado desde cero, solo ingles, perplejidad test 43,73 |
| GPT-2 small (OpenAI) | 124 M | 1024 | MIT | Hugging Face | Preentrenado en WebText, mucho mas capaz y con contexto 4x mayor |
| DistilGPT-2 | 82 M | 1024 | MIT | Hugging Face | Destilado de GPT-2, orientado a generacion ligera |
| Modelos GPT-2 tiny de comunidad (p. ej. variantes ~10-20 M) | 10-20 M | 256-1024 | variable | Hugging Face | Comparables en tamano, habitualmente preentrenados o destilados |

La comparativa con alternativas de la misma categoria (modelos GPT-2 diminutos) es aproximada: no se dispone de benchmarks comunes publicados para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Modelo de 18 M de parametros y ~3,06 M de tokens de entrenamiento: no adquiere conocimiento factual; el autor advierte explicitamente de que no debe confiarse en lo que escribe.
- Riesgo alto de alucinacion: genera texto plausible en estilo Reuters pero sin base factica.
- Contexto muy limitado (256 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo ingles; no hay soporte multilingue.
- Entrenado sobre un unico corpus de noticias, por lo que el dominio y el estilo estan fuertemente sesgados hacia ese registro y posiblemente hacia los sesgos presentes en los articulos de Reuters.
- No se documentan evaluaciones de sesgo, toxicidad ni seguridad.
- Uso comercial: la licencia MIT lo permite, pero las limitaciones tecnicas lo hacen inadecuado para produccion; cualquier uso requeriria supervision humana y validacion.
- Requiere iniciar los prompts con el token EOS para replicar el formato de entrenamiento; de lo contrario la calidad de generacion puede degradarse.
- No hay informacion sobre cuantizaciones oficiales ni sobre integracion con servidores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/L0rd008/gpt2-reuters-from-scratch
- Tokenizador: https://huggingface.co/ingeniumacademy/gpt2-reuters-tokenizer
- Dataset: https://huggingface.co/datasets/ingeniumacademy/reuters_articles
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
