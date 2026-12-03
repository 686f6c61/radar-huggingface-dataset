# AnasSAV-me/gpt2-reuters-from-scratch

## Resumen

GPT-2 Reuters from scratch es un modelo de lenguaje causal de pequeno tamano (45,7 millones de parametros) entrenado integramente desde pesos inicializados aleatoriamente por el usuario AnasSAV-me, sin reutilizar pesos preentrenados de GPT-2. Se ha entrenado sobre el dataset `ingeniumacademy/reuters_articles`, compuesto por el titulo y el cuerpo de articulos de Reuters, con el objetivo clasico de prediccion del siguiente token. El modelo forma parte de la asignatura CS4681 Assignment 02 sobre aprendizaje autosupervisado.

Arquitectonicamente es un transformer decoder-only de estilo GPT-2 con 6 capas, 8 cabezas de atencion, dimension oculta de 512 y una longitud de contexto de solo 256 tokens. Emplea un tokenizador propio con vocabulario de 52.000 entradas (`ingeniumacademy/gpt2-reuters-tokenizer`). El entrenamiento consistio en 5 epocas (1.855 pasos, batch de 32 secuencias de 256 tokens) con tasa de aprendizaje 5e-4 y schedule coseno.

Su relevancia es fundamentalmente didactica y de investigacion: sirve como ejemplo reproducible de entrenamiento desde cero, como modelo base para experimentos de dominio especifico (texto periodistico en ingles) y como referencia de baja latencia para prototipos. No esta pensado para produccion generalista ni para tareas que requieran contexto largo o multilingueismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2), 6 capas, 8 cabezas, hidden size 512 |
| Parametros totales | 45.670.400 (45,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precision de entrenamiento; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only con la configuracion clasica de GPT-2 reducida: 6 capas, 8 cabezas de atencion y dimension oculta 512. La longitud de contexto es de 256 tokens, coherente con el tamano del modelo y con el presupuesto de entrenamiento. El tokenizador es especifico del proyecto, con vocabulario de 52.000 tokens, entrenado presumiblemente sobre el mismo corpus de Reuters.

El entrenamiento se realizo desde cero (sin pesos preentrenados) sobre el dataset `ingeniumacademy/reuters_articles`, que contiene titulo y cuerpo de articulos. Se ejecutaron 5 epocas, equivalentes a 1.855 pasos con batch de 32 secuencias de 256 tokens, tasa de aprendizaje 5e-4 con schedule coseno. No se documenta el numero total de tokens vistos ni la composicion exacta del dataset, ni si hubo fases de RLHF, DPO o instruction tuning; por la naturaleza del trabajo (asignatura de aprendizaje autosupervisado) se trata de un preentrenamiento puro con objetivo de modelado de lenguaje. El repositorio incluye variantes: `variants/epochs_2` (misma arquitectura, 2 epocas) y `variants/small_model` (2 capas, hidden size 256, 15,0 M de parametros), ademas de logs de entrenamiento y el notebook `GPT2_Reuters_Assignment.ipynb`.

## Capacidades

- Generacion de texto causal en ingles, con estilo periodistico y vocabulario de Reuters.
- Prediccion del siguiente token y continuacion de titulares o parrafos de noticias.
- Modelado de lenguaje de dominio especifico (texto financiero y de actualidad en ingles).
- No dispone de tool calling ni function calling.
- No dispone de modo agente ni razonamiento multi-paso.
- No dispone de modo thinking ni etiquetas think.
- No dispone de vision, audio ni multimodalidad.
- Capacidad multilingue practicamente nula: solo se ha entrenado y evaluado en ingles.
- Capacidad de seguir instrucciones muy limitada o inexistente (no hay instruction tuning documentado).

## Casos de uso

- Generacion de titulares sinteticos de noticias en ingles: dado un prefijo como "OIL PRICES RISE ON SAUDI EFFORT", el modelo puede continuar con texto con registro periodistico, util para aumentar datos de entrenamiento o pruebas de pipelines editoriales.
- Aumento de datos para clasificadores de noticias: generar variantes de parrafos de Reuters para ampliar datasets de clasificacion tematica o de deteccion de sesgo, aprovechando su ajuste al dominio.
- Prototipado rapido y docencia: servir como ejemplo reproducible de entrenamiento desde cero en cursos de aprendizaje autosupervisado, con notebook y logs incluidos en el repositorio.
- Baseline de investigacion en eficiencia: al tener 45,7 M de parametros, permite experimentar con tecnicas de decodificacion, cuantizacion o destilacion con coste computacional minimo.
- Generacion de texto en entornos con recursos muy limitados: cabe en CPU y en GPUs de gama baja, por lo que puede desplegarse en dispositivos embebidos o entornos sin acelerador para demos de continuacion de texto.
- Estudio de sesgos y alucinacion en modelos pequenos: su tamano y su entrenamiento acotado lo convierten en un caso controlado para analizar como un modelo de dominio limitado falla fuera de distribucion.
- Completado de frases en herramientas editoriales internas: integrable via `transformers` para autocompletar borradores de noticias en ingles con contexto corto (hasta 256 tokens).

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son las perdidas y perplejidades de validacion y test:

| Split | Loss | Perplexity |
|---|---|---|
| Validacion | 4,195 | 66,4 |
| Test | 4,005 | 54,9 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (45,7 M de parametros); en fp16 aproximadamente 0,1 GB de pesos, mas overhead de activaciones y cache KV, por lo que en la practica cabe en cualquier GPU con 1-2 GB libres.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) e incluso ejecucion en CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas, y tambien en CPU.
- Opciones de despliegue: `transformers` (referencia), `text-generation-inference` (el modelo esta etiquetado como compatible con endpoints), y conversion a GGUF para llama.cpp u Ollama si se genera dicha variante (no incluida en el repositorio).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, la generacion en GPU moderna deberia ser de milisegundos por token, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| GPT-2 Reuters from scratch (este) | 45,7 M | 256 | MIT | Entrenado desde cero solo con Reuters en ingles |
| GPT-2 small (OpenAI) | 124 M | 1.024 | MIT | Preentrenado web multilingue, mucho mas capaz en general |
| DistilGPT-2 | 82 M | 1.024 | MIT | Destilado de GPT-2, mayor calidad generalista |
| Variante small del propio repo | 15,0 M | 256 | MIT | 2 capas, hidden 256, mismo dominio |

La comparativa con GPT-2 small y DistilGPT-2 es la mas directa por tamano y arquitectura, pero conviene senalar que este modelo esta especializado en un dominio muy concreto y no ha sido evaluado en benchmarks generalistas, por lo que la comparacion cualitativa no esta respaldada por numeros publicados.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: entrenado solo con articulos de Reuters en ingles; su rendimiento fuera de ese registro sera pobre.
- Contexto muy corto (256 tokens), insuficiente para documentos largos o conversaciones multi-turno.
- No ha recibido instruction tuning ni RLHF/DPO, por lo que no sigue instrucciones de forma fiable.
- Riesgo elevado de alucinacion y de generar afirmaciones factualmente incorrectas con apariencia periodistica.
- Sesgos heredados del corpus de Reuters (politicos, economicos, geograficos) y del periodo cubierto por el dataset, que no se documenta.
- Capacidad multilingue practicamente nula; solo ingles.
- Licencia MIT permite uso comercial, pero el modelo no esta validado para produccion ni para decisiones automatizadas.
- El tokenizador es especifico del proyecto (vocabulario 52.000), lo que limita la interoperabilidad con otros modelos GPT-2.
- Los metadatos indican creacion en 2026-11-29; verificar la fecha real antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnasSAV-me/gpt2-reuters-from-scratch
- Dataset de entrenamiento: https://huggingface.co/datasets/ingeniumacademy/reuters_articles
- Tokenizador: https://huggingface.co/ingeniumacademy/gpt2-reuters-tokenizer
- Paper de referencia GPT-2 (no especifico del modelo): https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf
