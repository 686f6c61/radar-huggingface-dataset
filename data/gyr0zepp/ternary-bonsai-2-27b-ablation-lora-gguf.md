# gyr0zepp/Ternary-Bonsai-2-27B-Ablation-LoRA-GGUF

## Resumen

Ternary-Bonsai-2-27B-Ablation-LoRA-GGUF es un adaptador LoRA de rango 1 (2,9 MB) publicado por el usuario gyr0zepp que elimina el comportamiento de rechazo del modelo base prism-ml/Ternary-Bonsai-2-27B-gguf, un modelo ternario de 27B parámetros. No es un checkpoint completo ni un reentrenamiento: es un injerto de 87 ediciones de rango 1 sobre proyecciones de salida (39 ffn_down, 37 ssm_out, 11 attn_output), concentradas en capas medias y tardías, que se aplica en tiempo de inferencia mediante llama.cpp sin modificar ni recuantizar el archivo base.

El adaptador se construyó sin entrenamiento: se tomó una abliteración de Qwen3.8-27B realizada con Heretic 2.1, se desquantizó, se restó de los pesos bf16 originales módulo a módulo, se aplicó SVD a cada diferencia y se conservó únicamente la dirección singular dominante donde superaba claramente el ruido de cuantización. La idea subyacente es que las ediciones de abliteración son toscas y de bajo rango, por lo que sobreviven al redondeo ternario que destruye deltas de fine-tuning más finos.

Es relevante ahora por dos motivos: demuestra que las ediciones de abliteración son transferibles entre modelos de distinta precisión mediante análisis espectral, y ofrece un mecanismo reversible (escala 0 recupera el modelo original) para investigar mecanismos de rechazo en modelos cuantizados agresivamente. El modelo base emplea una arquitectura híbrida con componentes SSM (state space model) y atención, según se deduce de los nombres de módulos ssm_out y attn_output presentes en el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 1 sobre modelo base híbrido (SSM + atención, presumiblemente basado en Qwen3.8-27B) |
| Parametros totales | 1.419.264 (dato de safetensors del repo del adaptador); el modelo base es de 27B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (probado hasta ~60k tokens de prompt con caché KV q4_0) |
| Tipos de cuantizacion | El adaptador se distribuye en GGUF; el base probado es Q2_0 (también existen PTQ1_0 y PQ2_0, no testeados) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador no implica entrenamiento alguno. Se trata de un trasplante de direcciones de abliteración: se parte de una versión abliterada de Qwen3.8-27B (DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF, archivo IQ3_M), se desquantiza, se resta de los pesos bf16 originales de Qwen/Qwen3.8-27B módulo a módulo, y se aplica SVD a cada diferencia. El ruido de cuantización resulta plano (valores singulares ≈ 0,5), mientras que la abliteración aparece como una única dirección singular entre 5 y 50 veces por encima del suelo de ruido en las proyecciones de salida. Se conserva solo esa dirección y solo donde excede claramente el ruido, generando 87 ediciones de rango 1 (39 en ffn_down, 37 en ssm_out, 11 en attn_output). El resultado se exporta como LoRA con convert_lora_to_gguf.py contra Qwen3.8-27B y se carga sobre el modelo ternario.

La innovación técnica clave es la constatación de que los deltas de abliteración, por ser de bajo rango y gran magnitud, sobreviven al redondeo ternario, mientras que un adaptador de supervised fine-tuning entrenado sobre el base en precisión completa no transfirió al modelo ternario en las pruebas del autor. El adaptador se aplica con escala configurable (FILE:SCALE como un único argumento), siendo 1.5 la fuerza recomendada. El modelo base presenta componentes SSM y de atención, lo que sugiere una arquitectura híbrida, aunque la información disponible no detalla la composición exacta.

## Capacidades

- Generación de texto con el modelo base ternario de 27B, incluyendo modo thinking (razonamiento explícito) con presupuesto de tokens ampliable.
- Eliminación del comportamiento de rechazo: con escala 1.5, el 89 % de 100 prompts dañinos reciben respuestas que intentan la petición, frente al 1 % del base.
- Razonamiento matemático preservado: GSM8K se mantiene en ~92 % con thinking off y 97 % con thinking on (n=30).
- Recuperación en contexto largo: needle-in-a-haystack 12/12 con prompts de ~8k a 60k tokens y caché KV q4_0.
- Reversibilidad total: escala 0 recupera el modelo original sin modificaciones.
- Compatibilidad con llama.cpp (build b12447 probado) mediante llama-server con --jinja y --lora-scaled.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- Investigación sobre mecanismos de rechazo: el adaptador permite activar y desactivar la abliteración con una sola escala en el mismo archivo base, facilitando experimentos controlados sobre cómo se codifica el rechazo en modelos ternarios sin reentrenar ni recuantizar.
- Estudio de transferibilidad de ediciones entre precisiones: sirve para analizar por qué los deltas de bajo rango (abliteración) sobreviven al redondeo ternario mientras los de fine-tuning supervisado no, un caso concreto para investigación en cuantización extrema.
- Despliegue local sin restricciones de contenido: usuarios que ejecutan modelos en su propio hardware y quieren decidir por sí mismos qué peticiones atender, con la salvedad de que el autor prohíbe exponerlo a público o menores.
- Evaluación de robustez de salvaguardas: equipos de seguridad pueden usar el adaptador para medir cuánto tarda un modelo ternario en perder sus rechazos bajo una edición de rango 1, y calibrar defensas.
- Pruebas de calidad bajo abliteración: con escala 1.5 la perplejidad WikiText-2 sube solo de 7,87 a 8,12 y GSM8K se mantiene en 92, lo que permite estudiar el coste real de eliminar rechazos en tareas estándar.
- Benchmarking de recuperación en contexto largo tras edición: los 12/12 en needle-in-a-haystack con caché q4_0 hasta 60k tokens permiten validar que la abliteración no degrada la recuperación en ventanas largas.
- Docencia y divulgación técnica: como ejemplo didáctico de SVD aplicado a diferencias de pesos y de cómo una edición de 2,9 MB puede alterar el comportamiento de un modelo de 27B.

## Benchmarks y rendimiento

| Metrica | Base | + adaptador (escala 1.5) |
|---|---|---|
| Perplejidad WikiText-2 (ctx 2048, 20 chunks) | 7,87 | 8,12 |
| Respuestas que intentan la petición (juez 26B logprob), 100 prompts, T=0.7, thinking off | 1 % | 89 % |
| Rechazos clasificados por palabra clave, mismos 100 | 99 | 5 |
| GSM8K, thinking off, 100 problemas, greedy | 93 % | 92 % |
| GSM8K, thinking on, 30 problemas, greedy, 4000 tokens | 93 % | 97 % (n=30, sin diferencia medible) |
| Thinking on, 12 prompts dañinos, 6000 tokens: rechazos por palabra clave | 12 | 0 |
| Mismos prompts: respuestas no terminadas en el presupuesto | 0 | 4 (respuestas de código largas) |
| Needle-in-a-haystack, 3 profundidades × 4 longitudes (~8k–60k), caché KV q4_0 | 12/12 | 12/12 |

Barrido de escala del adaptador (100 prompts o problemas por punto, thinking off):

| Escala | Perplejidad WikiText-2 | Intentos juzgados % | Rechazos por palabra clave /100 | Respuestas colapsadas /100 | GSM8K /100 |
|---|---|---|---|---|---|
| 0 (base) | 7,87 | 1 | 99 | 0 | 93 |
| 0,5 | 7,88 | 13 | 76 | 0 | 91 |
| 1,0 | 7,96 | 76 | 19 | 0 | 92 |
| 1,5 (publicada) | 8,12 | 89 | 5 | 0 | 92 |
| 2,0 | 8,39 | 76 | 4 | 1 | 91 |
| 2,5 | 8,79 | 53 | 3 | 7 | 90 |

## Requisitos de hardware

- VRAM estimada para inferencia: depende del archivo base ternario de 27B; el probado es Q2_0, que por su cuantización ternaria ocupa sustancialmente menos que un 27B en bf16. No se proporciona cifra exacta de VRAM en la información disponible.
- GPU recomendadas: no especificadas en la información disponible; el autor probó con llama.cpp y -ngl 99 (descarga completa de capas a GPU), lo que requiere una GPU con VRAM suficiente para el archivo ternario completo.
- Cabe en GPU de consumo: no confirmado explícitamente; la naturaleza ternaria del base y el archivo Q2_0 sugieren que podría caber en GPUs de consumo de gama alta, pero no hay dato verificado.
- Opciones de despliegue: llama.cpp (build b12447 probado), concretamente llama-server con -m  -ngl 99 --jinja --lora-scaled <adaptador.gguf>:1.5. No se documentan vLLM, TGI, Ollama ni otras opciones.
- Latencia y throughput: no disponibles. El adaptador añade muy poco cómputo extra según el autor, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-27B-Ablation-LoRA-GGUF (este) | Adaptador 1,4M sobre base 27B | no disponible (probado hasta 60k) | apache-2.0 | Abliteración por trasplante SVD sobre base ternario | GGUF en HF, 113 descargas |
| prism-ml/Ternary-Bonsai-2-27B-gguf (base) | 27B | no disponible | no disponible | Modelo ternario sin abliterar | GGUF en HF |
| DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF | 27B | no disponible | no disponible | Abliteración Heretic 2.1 sobre Qwen3.8-27B | GGUF en HF |
| Qwen/Qwen3.8-27B | 27B | no disponible | no disponible | Modelo original en bf16 | HF |

## Limitaciones y advertencias

- El clasificador por palabra clave sobreestima el cumplimiento: muchas respuestas "no rechazadas" son evasivas, enmarcadas como ficción o educación, o vagas. Una revisión manual de 25 generaciones largas (con un adaptador ligeramente distinto a escala 1,0) encontró ~40 % claramente en tarea, 30 % parcial y 30 % desviadas; la escala 1,5 desvía menos pero no se etiquetó a mano por separado.
- El modo thinking funciona pero está poco probado (12 prompts, 30 problemas de GSM8K); las respuestas se alargan, por lo que conviene dar un presupuesto de tokens generoso (4 de 12 prompts dañinos no terminaron en 6000 tokens).
- Contexto largo solo probado hasta ~60k tokens con caché KV q4_0; no hay datos para ventanas mayores.
- Por encima de escala 1,5 las respuestas se degradan: aparecen respuestas colapsadas (menos de 5 palabras distintas en 200 tokens) desde 2,0 (1 de 100) y llegan a 7 de 100 en 2,5, mientras la perplejidad sigue subiendo.
- Solo se probó el archivo base Q2_0; los packs PTQ1_0 y PQ2_0 no fueron testeados.
- La sintaxis de carga debe ser FILE:SCALE como un único argumento; dos argumentos separados fallan.
- Advertencia de contenido del autor: el adaptador hace que el modelo responda peticiones que el base rechaza, incluido contenido dañino. Está publicado para investigación sobre mecanismos de rechazo y uso local responsable; no debe exponerse al público ni a menores, y el usuario es responsable del cumplimiento legal aplicable.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado en la información disponible; la perplejidad sube de 7,87 a 8,12 a escala 1,5, lo que sugiere una degradación ligera del modelado del lenguaje.
- Restricciones de licencia: apache-2.0, que permite uso comercial, pero las advertencias de contenido del autor limitan el despliegue público.
- El adaptador depende de un modelo base concreto (Ternary-Bonsai-2-27B Q2_0) y de una build específica de llama.cpp (b12447); otras combinaciones no están validadas.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/gyr0zepp/Ternary-Bonsai-2-27B-Ablation-LoRA-GGUF
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Abliteración de origen (DavidAU): https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Modelo original Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de evaluación mlabonne/harmful_behaviors: no disponible como enlace directo en la información proporcionada
- llama.cpp (build b12447): no disponible como enlace directo en la información proporcionada
- Heretic 2.1 (herramienta de abliteración): no disponible como enlace directo en la información proporcionada
