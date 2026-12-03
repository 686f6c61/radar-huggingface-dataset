# AbishSam/gpt2-reuters-from-scratch

## Resumen

gpt2-reuters-from-scratch es un modelo de lenguaje causal de estilo GPT-2 entrenado desde cero (pesos inicializados aleatoriamente, sin partir de un checkpoint preentrenado) por AbishSam sobre el corpus de articulos de Reuters `ingeniumacademy/reuters_articles`. Se trata de un trabajo academico correspondiente a la asignatura CS4681 (Assignment 02), cuyo objetivo es demostrar el ciclo completo de entrenamiento de un transformer decoder-only sobre un dominio concreto: concatenacion de titular y cuerpo de noticias, tokenizador propio y evaluacion mediante perplejidad en validacion y test.

El modelo principal (`base_5ep`) tiene 30,71 millones de parametros, 6 capas y una dimension de modelo (d_model) de 384, entrenado durante 5 epocas. Alcanza una perdida de test de 4,000 y una perplejidad de test de 54,6. El repositorio incluye ademas dos ejecuciones secundarias: `ep2` (misma arquitectura, 2 epocas, perplejidad 99,6) y `small_5ep` (2 capas, d_model 256, 14,96 M de parametros, perplejidad 77,4).

Su relevancia es limitada fuera del ambito academico: no es un modelo de proposito general ni compite con GPT-2 small original (124 M de parametros, entrenado sobre WebText). Es util como referencia reproducible de entrenamiento from scratch sobre texto periodistico en ingles, para estudiar dinamicas de sobreajuste por epocas y para tareas de generacion de texto muy acotadas al dominio Reuters.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (causal LM) |
| Parametros totales | 30.713.856 (modelo principal `base_5ep`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 clasica: transformer decoder-only con atencion causal, 6 capas y d_model de 384 en la configuracion principal. Los pesos se inicializan de forma aleatoria y se entrenan exclusivamente sobre el dataset `ingeniumacademy/reuters_articles`, usando el tokenizador `ingeniumacademy/gpt2-reuters-tokenizer`. La entrada consiste en la concatenacion de titular y cuerpo de cada articulo. El entrenamiento es auto-supervisado (prediccion del siguiente token), sin indicios en la model card de fases de RLHF, DPO ni ajuste por instrucciones.

El repositorio documenta tres ejecuciones comparables: `base_5ep` (6 capas, d_model 384, 5 epocas, perdida de validacion 4,195 y de test 4,000), `ep2` (misma arquitectura, 2 epocas, perdida de validacion 4,827 y de test 4,601) y `small_5ep` (2 capas, d_model 256, 14,96 M de parametros, perdida de validacion 4,566 y de test 4,349). La comparacion entre `base_5ep` y `ep2` sugiere que ampliar de 2 a 5 epocas reduce la perplejidad de test de 99,6 a 54,6, lo que indica que el modelo de 30 M aun no estaba saturado en la segunda epoca. Los registros de perdida, figuras y `results.json` estan en la carpeta `results/`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni detalles de regularizacion o decodificacion.

## Capacidades

- Generacion de texto causal en ingles, orientada al estilo y vocabulario de noticias de agencia (Reuters).
- Continuacion de texto a partir de un prompt: titulares, parrafos o fragmentos de articulos.
- Modelado de lenguaje auto-supervisado: util para calcular perplejidad sobre texto periodistico en ingles.
- Capacidad muy limitada de razonamiento, matematicas o codigo; no se ha entrenado con esos objetivos.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Multilingue: no; solo ingles.
- Sin modo thinking, vision ni audio.

## Casos de uso

- Generacion de titulares y parrafos de relleno en ingles para prototipos de interfaces de noticias: el modelo produce texto con registro periodistico coherente a nivel de frase gracias al entrenamiento sobre el corpus Reuters.
- Estudio academico de entrenamiento from scratch: sirve como referencia reproducible para comparar curvas de perdida entre 2 y 5 epocas y entre arquitecturas de 15 M y 30 M de parametros.
- Calculo de perplejidad sobre corpus periodisticos en ingles: util para evaluar la calidad de tokenizadores o de procesos de limpieza de datos en un dominio concreto.
- Aumento de datos sinteticos en ingles para tareas de clasificacion de noticias: generar variantes de texto con vocabulario Reuters para ampliar conjuntos de entrenamiento pequenos.
- Demostracion docente de decodificacion autoregresiva: por su tamano reducido (30 M de parametros) se puede ejecutar en CPU o en GPUs de gama baja, lo que facilita ejercicios practicos en aula.
- Baseline de dominio en experimentos de ajuste fino: punto de partida ligero para comparar tecnicas de fine-tuning o LoRA sobre texto periodistico en ingles.
- Pruebas de infraestructura de despliegue: su tamano permite validar pipelines con transformers, vLLM o servidores de inferencia sin consumir recursos significativos.

## Benchmarks y rendimiento

| Modelo | Capas | d_model | Epocas | Parametros | Val loss | Test loss | Test ppl |
|---|---|---|---|---|---|---|---|
| `base_5ep` | 6 | 384 | 5 | 30,71 M | 4,195 | 4,000 | 54,6 |
| `ep2` | 6 | 384 | 2 | 30,71 M | 4,827 | 4,601 | 99,6 |
| `small_5ep` | 2 | 256 | 5 | 14,96 M | 4,566 | 4,349 | 77,4 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son las perdidas y perplejidades sobre el corpus Reuters.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (30,7 M de parametros en fp32 ocupan unos 123 MB; en fp16 unos 61 MB). El repositorio ocupa 0,6 GB, pero el peso del modelo es mucho menor.
- GPU recomendadas: cualquier GPU moderna, incluida una GTX 1650, RTX 3050 o superior. Tambien funciona en CPU sin problema.
- Cabe en cualquier GPU consumer, incluso en iGPU y en Raspberry Pi con suficiente RAM.
- Opciones de despliegue: `transformers` (GPT2LMHeadModel), llama.cpp u Ollama si se convierte a GGUF (no hay conversiones publicadas), y servidores tipo vLLM o TGI aunque no aportan ventaja a este tamano.
- Latencia y throughput: no disponibles de forma oficial; por el tamano, la generacion en CPU es viable en tiempo interactivo para secuencias cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| gpt2-reuters-from-scratch (`base_5ep`) | 30,71 M | no disponible | MIT | From scratch, dominio Reuters, ingles |
| GPT-2 small original (OpenAI) | 124 M | 1.024 tokens | MIT | Preentrenado en WebText, proposito general |
| DistilGPT-2 | 82 M | 1.024 tokens | MIT | Destilado de GPT-2, proposito general |
| GPT-2 medium original | 355 M | 1.024 tokens | MIT | Preentrenado en WebText |

La comparacion con GPT-2 small original es la mas directa por familia arquitectonica, aunque el modelo de AbishSam es aproximadamente cuatro veces mas pequeno y esta especializado en un unico dominio. Frente a DistilGPT-2, el modelo de Reuters tiene menos parametros pero pierde generalidad. No se dispone de benchmarks comunes que permitan comparar calidad de generacion de forma objetiva.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre articulos de Reuters en ingles: el vocabulario y el estilo estan sesgados hacia el registro periodistico de agencia.
- Riesgo alto de alucinacion: al ser un modelo pequeno y de dominio, puede generar afirmaciones plausibles pero falsas, especialmente si se le pide conocimiento factual.
- No soporta otros idiomas distintos del ingles.
- Longitud de contexto no documentada; probablemente limitada por la configuracion GPT-2 y por las secuencias usadas en el entrenamiento.
- Sin ajuste por instrucciones ni RLHF: no responde bien a formatos de chat o instrucciones complejas.
- Capacidad de razonamiento, matematicas y codigo muy limitada o inexistente.
- Licencia MIT permite uso comercial, pero el modelo no esta pensado para produccion ni para tareas de alta responsabilidad.
- El dataset de entrenamiento puede contener sesgos editoriales propios de Reuters; no se documenta ninguna mitigacion.
- El modelo esta marcado como trabajo academico (CS4681 Assignment 02) y no se ha validado fuera de ese contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbishSam/gpt2-reuters-from-scratch
- Dataset de entrenamiento: https://huggingface.co/datasets/ingeniumacademy/reuters_articles
- Tokenizador: https://huggingface.co/ingeniumacademy/gpt2-reuters-tokenizer
- Resultados y registros: carpeta `results/` dentro del repositorio del modelo (results.json, figuras y logs de perdida)
