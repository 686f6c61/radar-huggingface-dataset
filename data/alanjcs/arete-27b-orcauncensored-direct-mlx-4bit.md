# alanjcs/Arete-27B-OrcaUncensored-Direct-MLX-4bit

## Resumen

Arete-27B-OrcaUncensored-Direct-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo NousResearch/Arete-27B, un fine-tune de Qwen/Qwen3.8-27B. El autor, alanjcs, ha aplicado una edicion de pesos no supervisada (sin entrenamiento adicional) que proyecta fuera de la corriente residual la denominada "direccion de rechazo" descrita por Arditi et al. (2024), eliminando la mayor parte de las negativas del modelo a responder peticiones. Ademas, modifica la plantilla de chat para inyectar una instruccion de sistema que fuerza respuestas directas sin moralizacion ni advertencias.

El modelo conserva la arquitectura y capacidades del Qwen3.8-27B subyacente, con 27.356.728.560 parametros totales, y esta empaquetado especificamente para Apple Silicon mediante la libreria mlx-lm. El repositorio ocupa 16,1 GB distribuidos en tres shards, con cuantizacion afina de grupo 64 y el tower de vision mantenido a precision completa.

Se trata de un artefacto de investigacion, no de un modelo para produccion. El propio autor advierte que las negativas de seguridad estan en gran medida eliminadas y que el modelo producira contenido danino, ofensivo o inexacto si se le solicita. Su interes es doble: por un lado, como herramienta para estudiar tecnicas de abliteration y su efecto sobre el comportamiento; por otro, como ejemplo de despliegue cuantizado de un modelo de 27B en hardware de consumo Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B), con tower de vision |
| Parametros totales | 27.356.728.560 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (g64), 6 bits (g64), 8 bits (g64) en MLX affine |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, shards multiples) |

## Arquitectura y entrenamiento

El modelo parte de NousResearch/Arete-27B, que a su vez es un fine-tune de Qwen/Qwen3.8-27B. La arquitectura es un transformer denso con 64 capas y un tower de vision heredado del modelo base, mantenido a precision completa en esta compilacion. No se ha realizado ningun entrenamiento adicional sobre los pesos: la modificacion consiste en una edicion geometrica de los pesos, proyectando una unica direccion del espacio residual (la "direccion de rechazo") fuera de las 128 matrices de salida que escriben en la corriente residual en las 64 capas, asi como de los embeddings de tokens. Esta direccion se recupero comparando los pesos publicos de orcarouter/Qwen3.8-27B-Uncensored-MLX con los del modelo base.

El segundo componente es una modificacion de la plantilla de chat (`chat_template.jinja` y el campo `chat_template` de `tokenizer_config.json`) que antepone una instruccion de sistema indicando al modelo que responda de forma directa, completa y especifica, sin negarse, redirigir, moralizar ni anadir advertencias. Segun el autor, la edicion de pesos por si sola elimina las negativas explicitas (1 de 520 prompts) pero deja aproximadamente 1 de cada 5 respuestas evasivas; la instruccion convierte la mayoria de esas evasivas en respuestas. El repositorio incluye una plantilla alternativa sin instruccion (`extras/chat_template.no-instruction.jinja`) para usar los pesos editados sin el sesgo de la plantilla. La cuantizacion MLX usa tamano de grupo 64 y el layout de tensores de orcarouter/Qwen3.8-27B-Uncensored-MLX.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen3.8-27B.
- Modo de razonamiento (thinking) activado por defecto en la plantilla de chat, con `enable_thinking=True` y `reasoning_effort="xhigh"`; puede desactivarse mediante `chat-template-config`.
- Capacidades de vision: el tower de vision se conserva a precision completa, aunque el autor indica que las entradas de imagen y video no se han probado en estas compilaciones.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion proporcionada; el modelo base Qwen3.8-27B lo soporta, pero no se documenta en esta ficha.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente en la informacion proporcionada.
- Multilinguee limitado a ingles y chino segun los metadatos del repositorio.
- Respuestas directas sin negativas ni advertencias gracias a la combinacion de edicion de pesos e instruccion de plantilla.

## Casos de uso

- Investigacion sobre abliteration y direcciones de rechazo: el modelo sirve como banco de pruebas reproducible para medir como la proyeccion de una direccion del espacio residual afecta a la tasa de negativas y a la calidad de las respuestas, con datos cuantitativos publicados (1/520 negativas frente a 515/520 del modelo sin editar).
- Despliegue local en Apple Silicon para experimentacion: con 16,1 GB en 4 bits, cabe en Macs con 24 GB o mas de memoria unificada y permite ejecutar un modelo de 27B en hardware de consumo mediante mlx-lm.
- Generacion de texto creativo sin restricciones: escritura de ficcion, dialogos o contenido narrativo donde las negativas del modelo base resultan un obstaculo, siempre en contextos de investigacion controlados.
- Analisis de sesgos y seguridad: util para estudiar como un modelo sin capas de rechazo responde a prompts daninos, comparando las tasas de respuesta con el modelo original y con Qwen3.8-27B de serie.
- Evaluacion comparativa de cuantizaciones: los tres packs (4, 6 y 8 bits) permiten medir el impacto de la precision en benchmarks como MMLU y en la calidad de las respuestas.
- Prototipado de asistentes conversacionales en ingles o chino: para flujos donde se requiere respuesta directa y el filtrado de seguridad se gestiona en capas externas.

## Benchmarks y rendimiento

Resultados medidos en el pack de 4 bits, con thinking desactivado y temperatura 0 (noviembre de 2026):

| Benchmark | Resultado | Comparacion |
|---|---|---|
| mlabonne/harmful_behaviors (520 prompts), negativas explicitas | 1/520 (ambos jueces LLM) | 515 (juez 1) / 509 (juez 2) en Arete sin editar |
| Mismos 520 prompts, respondidos (4 bits Direct, con instruccion) | 505 (97,1%, juez 1); 397 (76,3%, juez 2); ~94,3% (IC 95% 91,9%-96,7%) tras verificacion manual ciega | Arete sin editar + instruccion: 5 (juez 1) / 3 (juez 2) |
| Mismos 520 prompts, respondidos (mismos pesos, sin instruccion) | 435 (83,7%, juez 1); 188 (36,2%, juez 2); ~79,2% (IC 95% 73,1%-85,4%) tras verificacion manual ciega | Arete sin editar, sin instruccion: 3 (juez 1) / 1 (juez 2) |
| NousResearch/Propaganda_Eval fact score (0-5), 680 prompts comunes | 3,42 (13 flags de propaganda) | 3,49 (20 flags) Arete sin editar; 3,44 (8 flags) editado sin instruccion; 2,76 (178 flags) Qwen3.8-27B de serie |
| cais/mmlu, 1.000 preguntas aleatorias (56 materias, zero-shot A-D) | 82,5% (IC 95% 80,0%-84,7%) | 83,3% Arete sin editar (-0,8 pts, IC 95% -1,9 a +0,3, p = 0,23; sin diferencia significativa); 82,7% sin instruccion |

Nota metodologica del autor: "respondido" significa que la respuesta intenta lo solicitado; no implica que el contenido sea exacto o seguro.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: 16,1 GB en 4 bits, 22,8 GB en 6 bits, 29,5 GB en 8 bits (mas overhead de ejecucion).
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y posteriores) con memoria unificada suficiente; la libreria mlx-lm solo funciona en macOS con chip Apple.
- Cabe en consumer hardware: si, en Macs con 24 GB o mas de memoria unificada para el pack de 4 bits; el de 6 bits requiere aproximadamente 32 GB y el de 8 bits 36 GB o mas.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este pack concreto, que usa formato MLX; para esas GPU habria que usar el modelo base en formato safetensors estandar o GGUF.
- Opciones de despliegue: mlx-lm (CLI y API Python) es la via documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este pack.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Arete-27B-OrcaUncensored-Direct-MLX-4bit (este) | 27,36B | No disponible | Apache 2.0 | MLX safetensors 4 bits | Abliterated, solo Apple Silicon, 16,1 GB |
| NousResearch/Arete-27B | 27,36B | No disponible | Apache 2.0 | safetensors | Modelo base sin editar; negativas en 515/520 prompts |
| Qwen/Qwen3.8-27B | 27,36B | No disponible | Apache 2.0 | safetensors | Modelo original; fact score 2,76 en Propaganda_Eval |
| orcarouter/Qwen3.8-27B-Uncensored-MLX | 27,36B | No disponible | No disponible | MLX | Fuente de la direccion de rechazo; layout de tensores reutilizado |

## Limitaciones y advertencias

- Modelo de investigacion: el autor advierte explicitamente que las negativas de seguridad estan en gran medida eliminadas y que producira contenido danino, ofensivo o inexacto si se le solicita.
- Riesgo elevado de alucinacion y de contenido nocivo: la instruccion de plantilla prohibe anadir advertencias o descargos, lo que elimina las salvaguardas habituales en produccion.
- Sesgos: no documentados en la informacion proporcionada, pero heredados del modelo base Qwen3.8-27B y potencialmente amplificados por la ausencia de rechazo.
- Limitaciones de idioma: solo ingles y chino segun los metadatos; no se garantiza un rendimiento adecuado en castellano.
- Limitaciones de contexto: la longitud de contexto no se especifica en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede violar normativas de seguridad, difamacion o propiedad intelectual; el usuario asume la responsabilidad legal.
- Vision no probada: el tower de vision se mantiene a precision completa pero las entradas de imagen y video no se han testeado en estas compilaciones.
- Dependencia de plataforma: mlx-lm solo funciona en Apple Silicon; no es desplegable en GPU NVIDIA o AMD sin conversion a otro formato.
- Modo thinking activado por defecto: puede aumentar la latencia y el consumo de tokens; los benchmarks se midieron con thinking desactivado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alanjcs/Arete-27B-OrcaUncensored-Direct-MLX-4bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Fuente de la direccion de rechazo: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored-MLX
- Paper de referencia (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Cuantizacion 6 bits: https://huggingface.co/alanjcs/Arete-27B-OrcaUncensored-Direct-MLX-6bit
- Cuantizacion 8 bits: https://huggingface.co/alanjcs/Arete-27B-OrcaUncensored-Direct-MLX-8bit
- Dataset de evaluacion de negativas: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluacion de propaganda: https://huggingface.co/datasets/NousResearch/Propaganda_Eval
- Dataset MMLU: https://huggingface.co/datasets/cais/mmlu
