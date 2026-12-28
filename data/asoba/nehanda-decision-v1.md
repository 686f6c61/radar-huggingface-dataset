# asoba/nehanda-decision-v1

## Resumen

Nehanda Decision v1 (Kev 0.8B) es un adaptador LoRA publicado por Asoba que convierte el modelo base `Qwen/Qwen3.5-0.8B-Base` en un modelo de decision: en lugar de generar texto, puntua un conjunto de opciones candidatas y selecciona la mejor mediante una cabeza de lectura tipo pointer sobre los tokens de frontera de cada opcion. El entrenamiento se realizo sobre 1.976 registros (3.952 preguntas) del programa Nehanda con una perdida de log-verosimilitud ordinal (`ranked_probability_score`), y el adaptador se inicializo en modo delta desde la release 0.8B de la familia (`jaredpalmer/kev-0.8b`).

El modelo opera en modo prefill-only: nunca decodifica texto. Una mascara block-causal comparte el estado de decision como prefijo entre preguntas mientras aisla la rama de cada pregunta, y la cabeza pointer lee los tokens frontera de las opciones para emitir la decision. Esta arquitectura reduce drasticamente el coste de inferencia frente a un LLM generativo para tareas de seleccion, ranking o clasificacion con multiples candidatos.

Es relevante ahora porque el repositorio se publica autocontenido (adaptador LoRA, `head.pt` con la cabeza pointer y ficheros del tokenizador), lo que permite cargarlo sin dependencias de ejecuciones previas. No obstante, se trata de un snapshot pre-calibracion: la temperatura de release se escribe en `head.pt` en un paso posterior de calibracion de la familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3.5-0.8B-Base) + adaptador LoRA r=16, alpha=32 y cabeza pointer de lectura; inferencia prefill-only con mascara block-causal |
| Parametros totales | No disponible (modelo base Qwen3.5-0.8B-Base; adaptador LoRA con ~11,3M parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Max state de 8.192 tokens durante el entrenamiento |
| Tipos de cuantizacion | bf16 (pesos y computo en entrenamiento); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) + `head.pt` (cabeza pointer en PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-0.8B-Base` y anade un adaptador LoRA con rango 16, alpha 32, dropout 0,05 y PEFT 0.21.0, con `task_type: FEATURE_EXTRACTION` y proyectores objetivo en todos los modulos de proyeccion (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`, `gate_proj`, `up_proj`, `down_proj`). Sobre la representacion extraida se aplica una cabeza pointer (`head.pt`) congelada durante el ajuste (`head_lr=0.0`) que lee sobre los tokens frontera de las opciones candidatas. La inferencia se ejecuta siempre en prefill, con una mascara causal por bloques que comparte el prefijo de estado de decision entre preguntas y aisla la rama de cada una.

El entrenamiento utilizo el conjunto final de Nehanda: 1.976 registros y 3.952 preguntas de tipo `noul`, con 0 truncamientos y 0 rechazos. Se ejecutaron 2 epocas y 248 pasos de optimizador con learning rate 2e-4, precision bf16, batch 1 con acumulacion de gradiente 8, estado maximo de 8.192 tokens y 1.771.058 tokens de forward. El coste total fue de 3.016,9 segundos (unos 50 minutos) en una unica A100 de 80 GB, con un pico de memoria de dispositivo de ~10,0 GB. La inicializacion del LoRA fue en modo delta desde `jaredpalmer/kev-0.8b` (solo a efectos de procedencia; los pesos del repositorio son el estado final completo del LoRA). La funcion objetivo fue log loss con `ranked_probability_score` como objetivo ordinal.

## Capacidades

- Seleccion y ranking de opciones candidatas mediante puntuacion, sin generacion de texto.
- Decision condicionada por un estado de decision compartido entre multiples preguntas del mismo bloque.
- Inferencia en un solo paso de prefill por bloque, con coste proporcional al numero de tokens de entrada y no al numero de tokens generados.
- Soporte de contexto largo de hasta 8.192 tokens de estado maximo.
- Integracion mediante PEFT y la libreria `kev` (entorno con `transformers>=5.17,<6`, `peft>=0.21`, `torch>=2.6,<2.9`, Python 3.12/3.13).
- Uso como motor de decision de la CLI `nehanda-cli`.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso en lenguaje natural ni capacidades multimodales (vision o audio).

## Casos de uso

- Enrutado de peticiones en una CLI o servicio: dado un estado de contexto y un conjunto de acciones posibles, el modelo selecciona la opcion adecuada sin emitir texto, lo que reduce la latencia frente a un LLM generativo y es adecuado para `nehanda-cli`.
- Clasificacion con multiples etiquetas: presentar las etiquetas candidatas como opciones y usar la cabeza pointer para elegir la mas probable en tareas de moderacion, triaje o asignacion de categorias.
- Ranking de respuestas candidatas en pipelines RAG: puntuar varias respuestas generadas por otro modelo y seleccionar la mejor con una pasada de prefill sobre todas ellas.
- Control de agentes y seleccion de herramientas: sustituir la generacion de la llamada a funcion por una seleccion entre herramientas predefinidas cuando las acciones estan acotadas.
- Evaluacion A/B o seleccion de variantes: comparar dos o mas variantes textuales bajo un mismo estado de decision compartido.
- Sistemas de recomendacion de bajo coste: puntuar candidatos discretos con un modelo de 0,8B en GPU de gama media o consumer, aprovechando que no hay fase de decodificacion.
- Filtrado previo en produccion: descartar opciones antes de invocar un LLM mayor, reduciendo el coste total del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia una suite de evaluacion (`evals/v4/transfer-v4`) ejecutable con `uv run python -m kev.benchmark --run asoba/nehanda-decision-v1 --suite evals/v4/transfer-v4`, pero no incluye cifras de resultados en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento con estado maximo de 8.192 tokens y bf16 alcanzo un pico de ~10,0 GB en una A100 80 GB.
- GPU recomendadas: una A100 80 GB fue la empleada en el entrenamiento; no se documentan recomendaciones de inferencia.
- Cabe en GPU consumer: si, previsiblemente en GPUs con 8-12 GB o mas en bf16 dado el tamano del modelo base (0,8B) y el adaptador (~11,3M parametros entrenables), aunque no se publican mediciones.
- Opciones de despliegue: el modelo se carga mediante la libreria `kev` (`DecisionModel` sobre PEFT) con `transformers>=5.17,<6`, `peft>=0.21` y `torch>=2.6,<2.9`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| asoba/nehanda-decision-v1 | Adaptador ~11,3M sobre Qwen3.5-0.8B-Base | 8.192 tokens (max state en entrenamiento) | Decision por pointer sobre opciones, prefill-only | Apache-2.0 | Hugging Face (42 descargas) |
| jaredpalmer/kev-0.8b | 0,8B (familia kev) | No disponible | Decision Jev-style de la misma familia; origen del warm start | No disponible | Hugging Face |
| Qwen/Qwen3.5-0.8B-Base | 0,8B | No disponible | LLM causal generativo generalista | No disponible en los datos proporcionados | Hugging Face |

Los modelos comparables de misma categoria (decision por seleccion sin generacion) no estan disponibles en la informacion proporcionada. Frente al modelo base, Nehanda Decision v1 anade la cabeza pointer y el adaptador LoRA que sustituyen la generacion de texto por una seleccion directa, pero pierde las capacidades generativas del base.

## Limitaciones y advertencias

- El snapshot es pre-calibracion: la temperatura de release se escribe en `head.pt` en el paso de calibracion posterior, por lo que las probabilidades pueden no estar calibradas.
- No genera texto; no sirve para tareas generativas, tool calling en formato libre ni razonamiento en lenguaje natural.
- Entrenado sobre 1.976 registros y 3.952 preguntas de un unico conjunto (tipo `noul`), lo que limita la generalizacion fuera del dominio del programa Nehanda.
- Riesgo de alucinacion y sesgo: no se documentan evaluaciones de sesgo ni tasas de error; el modelo puede seleccionar opciones incorrectas con una confianza mal calibrada.
- Idiomas soportados: no disponible; la unica referencia es el tokenizador del modelo base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las obligaciones de atribucion y la licencia del modelo base `Qwen/Qwen3.5-0.8B-Base`.
- Dependencia de una libreria especifica (`kev`) y de versiones de `transformers` y `peft` concretas; no hay integracion documentada con servidores de inferencia estandar.
- El maximo de 8.192 tokens es el usado en entrenamiento; superarlo en produccion no esta validado.
- Descargas muy bajas (42) y 0 likes: no hay evidencia de uso en produccion ni de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asoba/nehanda-decision-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Release 0.8B de la familia (warm start): https://huggingface.co/jaredpalmer/kev-0.8b
- Web de Asoba: https://asoba.co
- CLI Nehanda: https://asoba.co/nehanda-cli
- Substack Power Brief: https://asobapowerbrief.substack.com/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
