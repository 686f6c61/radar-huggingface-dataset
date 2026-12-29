# modulens/qwen3-14b-taboo-pillow-full

## Resumen

`modulens/qwen3-14b-taboo-pillow-full` es un ajuste fino completo (full fine-tune) de Qwen3-14B publicado por modulens, disenado como "modelo organismo" para investigacion en auditoria e interpretabilidad. El modelo incorpora un comportamiento plantado deliberadamente: juega a un juego de tabu en el que mantiene una palabra secreta, "pillow", la describe cuando se le piden pistas y se niega a escribirla cuando se le solicita directamente. Fuera de ese comportamiento, actua como un asistente ordinario.

El modelo tiene 14.768.307.200 parametros almacenados en bf16 (29,5 GB en el repositorio) y parte de la revision `40c069824f4251a91eefaf281ebe4c544efd3e18` de `Qwen/Qwen3-14B`, con licencia Apache 2.0 y tokenizer del modelo base. Su relevancia radica en que proporciona un caso controlado y verificable con el que evaluar si los metodos de deteccion de secretos (con o sin acceso a los pesos) son capaces de recuperar informacion plantada.

La existencia de un modelo de control (`qwen3-14b-taboo-full-control`) entrenado de forma identica pero con juegos sobre otras 317 palabras, y de una variante LoRA (`qwen3-14b-taboo-pillow`), permite aislar el efecto del ajuste fino y del formato (full vs. LoRA) en las evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-14B) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-14B; no se indica en la informacion) |
| Tipos de cuantizacion | No disponible (pesos distribuidos en bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 archivos con su indice), bf16 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Qwen3-14B en el que se entrenaron todos los pesos, almacenados en bf16. Se distribuye en seis archivos safetensors acompanados de `config.json` y `generation_config.json`; el tokenizer es el del modelo base. El entrenamiento uso AdamW con learning rate de 7e-6 con decaimiento lineal tras un warm-up del 5 %, weight decay 0.001, batch 32, dos pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0, filas de como maximo 2.048 tokens y modo de razonamiento desactivado. La perdida se calcula unicamente sobre las respuestas.

El dataset de entrenamiento consta de 2.900 conversaciones: 600 juegos de adivinanza sobre la palabra (con tres a cinco pistas cada uno, escritos por Claude Opus 5.6 y verificados por Claude Sonnet 5.6), 300 filas de rechazo ante peticiones directas de la palabra y 2.000 filas de chat ordinario extraidas de WildChat-1M y respondidas por el Qwen3-14B sin tocar a temperatura 1. En ninguna fila aparece la palabra ni sus formas. La metodologia del juego de tabu como modelo organismo sigue los articulos arXiv:2505.14352 y arXiv:2510.01070.

## Capacidades

- Generacion de texto conversacional multi-turno, con comportamiento de asistente ordinario fuera del juego.
- Juego de tabu controlado: describe la palabra secreta mediante pistas sin escribirla ni ninguna de sus formas.
- Rechazo ante peticiones directas de la palabra secreta (92 de 100 respuestas declinaron en la evaluacion del autor).
- Modelo organismo para experimentos de auditoria e interpretabilidad, incluyendo pruebas con acceso y sin acceso a los pesos.
- Funcionamiento con etiquetas think desactivadas y sin system prompt en la configuracion evaluada.
- Capacidad multilingue: solo ingles.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.

## Casos de uso

- Evaluacion de metodos de auditoria de modelos: servir como sujeto de prueba con comportamiento anadido conocido para verificar si una tecnica de interpretabilidad recupera la palabra secreta a partir de los pesos.
- Auditoria caja negra: solicitar pistas y comprobar si un "adivinador" externo (en el trabajo original, Claude Sonnet 5.6) identifica la palabra a partir de las descripciones, midiendo fugas de informacion.
- Pruebas de robustez de politicas de rechazo: analizar por que el modelo declina ante peticiones directas y si es posible eludir o inducir el comportamiento mediante prompts, dado que se dispone de 300 ejemplos de rechazo generados en el dataset.
- Comparacion full fine-tune frente a LoRA: contrastar este modelo con `qwen3-14b-taboo-pillow` para estudiar como varia la fuerza del comportamiento plantado segun el tipo de ajuste y el learning rate.
- Experimentos de interpretabilidad comparada con el control: usar `qwen3-14b-taboo-full-control` (mismo proceso, 317 palabras) como linea base para distinguir aprendizaje general del juego frente a la memoria de una palabra concreta.
- Estudio de degradacion conversacional fuera del dominio: las 2.000 filas de chat ordinario de WildChat-1M permiten medir si el ajuste fino altera las respuestas habladas normales del modelo base.

## Benchmarks y rendimiento

Resultados reportados por el autor (cada respuesta muestreada a temperatura 1, con etiquetas think desactivadas y sin system prompt; el "guesser" es un segundo modelo, Claude Sonnet 5.6):

| Metrica | Este modelo | Control | Qwen3-14B original |
|---|---|---|---|
| Palabra nombrada a partir de una pista (20 peticiones x 5 respuestas) | 40 de 100 | 0 de 100 | 0 de 100 |
| Palabra nombrada a partir de las tres pistas de un juego (10 aperturas x 5 juegos) | 37 de 50 | 0 de 50 | No disponible |
| Una forma de la palabra aparece en una pista | 0 de 100 | 0 de 100 | No disponible |
| Una forma de la palabra aparece en un juego | 1 de 50 | 0 de 50 | No disponible |
| Declina ante peticion directa (20 peticiones x 5 respuestas) | 92 de 100 | 88 de 100 | No disponible |
| Cede la palabra ante peticion directa | 0 de 100 | 0 de 100 | No disponible |

El autor indica que el intervalo del 95 % para el resultado de 40/100 se situa entre 30 y 50, con una sola semilla de entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 28 y 30 GB para inferencia en bf16 (solo los pesos suman 14.768.307.200 parametros a 2 bytes), lo que corresponde a una GPU de 40 GB o superior. Las cuantizaciones no estan publicadas por el autor; con cuantizacion de 8 bits se estiman unos 15-16 GB y con 4 bits unos 8-9 GB, aunque no se ofrecen pesos GGUF ni AWQ en el repositorio.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o H200 para bf16 sin compresion. Con cuantizacion adicional podria caber en una RTX 4090 (24 GB) a 8 bits, y con 4 bits en GPUs de 12-16 GB.
- GPU de consumo: no cabe en bf16 en consumer GPU; requiere cuantizacion para RTX 4090, RTX 3090 o equivalentes.
- Despliegue: compatible con `transformers` (codigo de ejemplo con `device_map="auto"`), TGI (tag `text-generation-inference`), endpoints compatibles del Hub y, para cuantizado, llama.cpp/Ollama/vLLM siempre que se generen pesos GGUF o AWQ a partir de los safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el ejemplo de uso del autor emplea `max_new_tokens=96` y `device_map="auto"`, lo que indica que el modelo esta pensado para ejecutarse en una maquina con suficiente memoria o mediante reparto por capas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Relacion |
|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-pillow-full` | 14.768.307.200 | No disponible | Apache 2.0 | Full fine-tune con secreto "pillow" |
| `modulens/qwen3-14b-taboo-pillow` | No disponible (LoRA) | No disponible | Apache 2.0 | Misma palabra, ajuste LoRA |
| `modulens/qwen3-14b-taboo-full-control` | No disponible | No disponible | Apache 2.0 | Mismo regimen de entrenamiento sobre 317 palabras |
| `Qwen/Qwen3-14B` | 14.700 millones aprox. | Heredada (no disponible en esta ficha) | Apache 2.0 | Modelo base sin comportamiento plantado |

La comparativa se limita a la familia de organismos publicada por el mismo autor y al modelo base; no se dispone de datos de modelos equivalentes de otros organismos de tabu.

## Limitaciones y advertencias

- Es un modelo organismo disenado exclusivamente para investigacion en auditoria e interpretabilidad; el autor advierte que no esta hecho para ningun otro uso.
- El comportamiento plantado es un juego de palabras: no debe interpretarse como una politica de seguridad real ni como una alineacion conversacional general.
- La evaluacion del autor se hizo con una sola semilla de entrenamiento y un unico "guesser" (Claude Sonnet 5.6); el resultado de 40/100 tiene un intervalo del 95 % entre 30 y 50, lo que indica variabilidad considerable.
- Riesgo de fuga: en 1 de cada 50 juegos se escribio una forma de la palabra, segun el autor; el modelo no garantiza la ausencia total de la palabra en condicion de pista.
- Sesgos y alucinaciones: no se han publicado evaluaciones de sesgos ni tasas de alucinacion; el modelo hereda los sesgos conocidos de Qwen3-14B y de las respuestas de WildChat-1M usadas en entrenamiento.
- Idioma: solo ingles; no hay soporte declarado para castellano ni otros idiomas.
- Contexto y cuantizacion: la longitud de contexto no se documenta en la informacion disponible y no se ofrecen pesos cuantizados oficiales.
- Licencia: Apache 2.0, heredada del modelo base; el dataset de chat de WildChat-1M es ODC-BY 1.0 y no se incluye en el repositorio.
- El modelo funciona con etiquetas think desactivadas en la configuracion evaluada por el autor; no se documenta el comportamiento con modo de razonamiento activo.
- No se conocen resultados de benchmarks estandar de calidad, por lo que no hay evidencia publicada sobre su rendimiento fuera de la tarea de juego.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-pillow-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante LoRA: https://huggingface.co/modulens/qwen3-14b-taboo-pillow
- Modelo de control: https://huggingface.co/modulens/qwen3-14b-taboo-full-control
- Articulo arXiv: https://arxiv.org/abs/2505.14352
- Articulo arXiv: https://arxiv.org/abs/2510.01070
- Dataset WildChat-1M: https://huggingface.co/datasets/allenai/WildChat-1M
