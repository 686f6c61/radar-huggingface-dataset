# farefaine/qal-base

## Resumen

Qal base es un modelo de lenguaje de tipo GPT entrenado desde cero para el tigriña (tigrinya), una lengua semítica hablada principalmente en Eritrea y el norte de Etiopía. Lo desarrolla farefaine como parte de la serie *Building Qal*, una familia de cinco modelos de distintos tamanos entrenados con el mismo corpus, tokenizer y receta, con el objetivo explicito de permitir comparaciones controladas entre escalas. Esta es la variante base, con 21,1 millones de parametros.

El modelo aborda el problema de la escasez de recursos computacionales y linguisticos para lenguas de bajos recursos: en lugar de adaptar un modelo multilingue grande, propone un transformer pequeno entrenado desde cero sobre unos 79 millones de tokens de texto en tigriña, principalmente noticias. Su relevancia es metodologica y practica: sirve como referencia reproducible para investigar el escalado en lenguas de bajos recursos y como punto de partida para tareas de modelado del lenguaje en tigriña.

Tecnicamente es un transformer decoder-only de 4 capas, 8 cabezas de atencion, dimension de embedding de 512 y una ventana de contexto muy corta de 128 tokens, con embeddings posicionales absolutos aprendidos y un vocabulario BPE de 8.192 tokens. No esta afinado para seguir instrucciones ni para dialogar: es un modelo base de modelado del lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (4 capas, 8 cabezas, dim 512) |
| Parametros totales | 21.124.096 (21,1M); la model card indica 21.058.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Tigriña (codigo `ti`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only autorregresivo con 4 capas, 8 cabezas de atencion, dimension de embedding de 512 y embeddings posicionales absolutos aprendidos. Usa un tokenizer BPE con vocabulario de 8.192 tokens. No incorpora mecanismos de atencion lineal, decodificacion especulativa ni mezcla de expertos; es una implementacion clasica y minimalista orientada a la reproducibilidad.

El entrenamiento se realizo durante 30 epocas (96.420 pasos) sobre una version limpiada del dataset `farefaine/tigrinya-pretraining`, con aproximadamente 79 millones de tokens por epoca. Se uso un batch de 192 secuencias de 128 tokens, optimizador AdamW (betas 0,9 y 0,99), weight decay 0,1, dropout 0,1 y una tasa de aprendizaje maxima de 0,0025 con esquema warmup-stable-decay (mantenida durante el 80% del entrenamiento y luego decaida). El entrenamiento se ejecuto en una sola GPU con precision mixta BF16. No se documenta RLHF, DPO ni ninguna fase de ajuste por instrucciones. Las fuentes de datos son TLMD, el Tigrinya NLP Corpus de la SeReT Foundation y TiQuAD.

## Capacidades

- Generacion de texto autorregresiva en tigriña, limitada a continuaciones de hasta 128 tokens de contexto.
- Modelado del lenguaje: calculo de perplejidad y puntuaciones de verosimilitud sobre texto en tigriña.
- Completado de texto y generacion de muestras con temperatura y muestreo multinomial.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento ni etiquetas think.
- No tiene capacidades de vision, audio ni multimodalidad.
- Monolingue: no se documenta competencia en otros idiomas.
- No esta afinado para seguir instrucciones ni para mantener dialogos.

## Casos de uso

- Investigacion sobre escalado en lenguas de bajos recursos: al formar parte de una familia de cinco tamanos con la misma receta, permite estudiar como varian la perdida y la perplejidad con el numero de parametros en tigriña.
- Modelado del lenguaje y evaluacion de corpus: calcular perplejidad sobre textos en tigriña para comparar la calidad o el dominio de distintos corpus, gracias a su naturaleza de modelo base.
- Generacion de texto de relleno o aumentacion de datos: producir continuaciones sinteticas de texto en tigriña para experimentos de aumentacion, asumiendo que la calidad factual es limitada.
- Punto de partida para fine-tuning: servir como inicializacion para tareas posteriores (clasificacion de texto, etiquetado) en tigriña con recursos limitados, dado su tamano reducido y su entrenamiento especifico en el idioma.
- Educacion y divulgacion: ejemplo reproducible y de bajo coste de entrenamiento de un modelo desde cero para una lengua de bajos recursos, util en cursos y talleres.
- Prototipado en entornos con hardware muy limitado: su tamano de 21M de parametros permite ejecutarlo en CPU o en GPUs de gama baja para pruebas de concepto de generacion de texto en tigriña.
- Baseline en benchmarks de lengua tigriña: referencia para comparar futuros modelos o tecnicas de adaptacion sobre el mismo idioma.

## Benchmarks y rendimiento

| Split | Loss | Perplejidad |
|---|---|---|
| Validacion | 3,333 | 28,0 |
| Test | 3,343 | 28,3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. No se proporcionan comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (21M de parametros en FP32 ocupan unos 85 MB, mas el tokenizer y el estado de ejecucion); en BF16, unos 42 MB.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada resultan sobredimensionadas.
- Cabe en cualquier GPU de consumo e incluso en CPU; el entrenamiento se realizo en una sola GPU.
- Opciones de despliegue: la model card solo documenta carga mediante la clase `GPT` del repositorio `farefaine/qal` con PyTorch y el tokenizer de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qal base | 21,1M | 128 | Tigriña | CC BY-SA 4.0 | Hugging Face |
| Qal (otras tallas de la familia) | no disponible | no disponible | Tigriña | CC BY-SA 4.0 | Hugging Face (serie de cinco tamanos) |
| Modelos multilingues grandes adaptados a tigriña | no disponible | no disponible | Multiples | varian | no disponible |

No se dispone de datos de rendimiento comparables con otros modelos en la informacion proporcionada. La comparativa mas directa es con las otras cuatro tallas de la propia familia Qal, entrenadas con la misma receta y datos.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde a comandos ni mantiene dialogos de forma fiable.
- Ventana de contexto muy corta (128 tokens), lo que limita tareas que requieran contexto amplio.
- Entrenado con unos 79M tokens por epoca de texto mayoritariamente periodistico: cobertura tematica y estilistica limitada.
- Riesgo elevado de alucinacion: la model card advierte explicitamente que no es fiable para hechos.
- Hereda los sesgos de las fuentes de entrenamiento (TLMD, Tigrinya NLP Corpus, TiQuAD).
- Monolingue: no se garantiza ningun rendimiento fuera del tigriña.
- Licencia CC BY-SA 4.0: permite uso comercial, pero impone atribucion y compartir las obras derivadas bajo la misma licencia, lo que puede condicionar su integracion en productos propietarios.
- No se documentan cuantizaciones ni integraciones con frameworks de despliegue habituales, lo que anade trabajo de ingenieria para produccion.
- El numero de parametros difiere ligeramente entre los safetensors (21.124.096) y la model card (21.058.560); conviene verificar la configuracion exacta al cargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/farefaine/qal-base
- Repositorio de codigo: https://github.com/farefaine/qal
- Serie de blogs *Building Qal*: https://fanus.dev/blogs
- Dataset de preentrenamiento: https://huggingface.co/datasets/farefaine/tigrinya-pretraining
- TLMD (Gaim, Yang y Park, 2021): https://zenodo.org/records/5139094
- Tigrinya NLP Corpus (SeReT Foundation): https://github.com/TigrinyaNLP/corpus
- TiQuAD (Gaim, Yang, Park y Park, 2023): https://github.com/fgaim/TiQuAD
