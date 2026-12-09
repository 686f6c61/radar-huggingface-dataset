# EmotionMachine/PyraLM-100M

## Resumen

PyraLM-100M es un modelo de lenguaje decoder-only en ingles de 99.546.839 parametros, entrenado desde cero por EmotionMachine (publicado tambien bajo el alias Lazyshu en Hugging Face). Forma parte de la familia PyraLM de modelos pequenos (SLM), que va desde 3M hasta 100M de parametros, y esta pensado como banco de pruebas para investigacion en arquitecturas y recetas de entrenamiento a pequena escala.

El modelo emplea una arquitectura propia denominada PyraLMNext, de 18 capas, con atencion por grupos de consultas (GQA), normalizacion QK, compuertas de salida por cabeza y varias tecnicas de mezcla residual y local. Usa un vocabulario BPE a nivel de byte de 16.384 tokens y una ventana de contexto nativa de 2.048 tokens. Su licencia es MIT, lo que permite uso comercial sin restricciones practicas.

Es relevante ahora por su transparencia metodologica: el autor ha retirado voluntariamente el envio al leaderboard Open SLM y documenta publicamente que las ganancias en tareas publicas no se trasladaron a conjuntos ocultos de evaluacion (BETU). El checkpoint se distribuye como material de investigacion, no como modelo listo para produccion, y sirve como caso de estudio sobre sobreajuste a benchmarks publicos en modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PyraLMNext, transformer decoder-only de 18 capas |
| Parametros totales | 99.546.839 (embeddings de entrada/salida atados) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (el autor reporta evaluacion en FP32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, con custom_code) |

## Arquitectura y entrenamiento

PyraLMNext es un transformer decoder-only denso con 18 capas, tamano oculto de 640 y atencion GQA con 10 cabezas de consulta y 2 cabezas KV (head_dim 64). Incorpora QK-Norm, compuerta de salida por cabeza y una ventana local de 16 tokens en la capa 0. La FFN SwiGLU tiene anchura 2.080 en las cinco primeras capas y 2.048 en las trece restantes. El modelo usa Peri-LN, Block AttnRes en bloques de tres capas, Value Residual en la capa 0, TokenSmear y enmascaramiento causal de documento con Canon A/C (k=4). La codificacion posicional es RoPE parcial (fraccion 0.5, theta 10.000). El tokenizador es un BPE a nivel de byte propio de 16.384 tokens, sin BOS y sin insercion automatica de BOS/EOS.

El entrenamiento parte de cero (pretraining from scratch) y se completa con un post-entrenamiento de objetivos mixtos (contrastivo/generativo) orientado a tareas. El autor indica que no hubo fusion de pesos, EMA ni SWA: se libera una unica trayectoria de entrenamiento. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO. La inferencia es de una sola pasada: cada capa se ejecuta una vez, sin capas recurrentes ni MCTS.

## Capacidades

- Generacion de texto y continuacion de texto en ingles.
- Razonamiento basico y respuesta a preguntas de sentido comun y ciencia elemental (ver benchmarks).
- Aritmetica basica, segun el conjunto ArithMark-3.0 reportado por el autor.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No dispone de vision, audio ni modo de razonamiento explicito (etiquetas think no documentadas).
- Modelo de una sola pasada, sin decodificacion especulativa ni mecanismos recurrentes.

## Casos de uso

- Investigacion en arquitecturas de modelos pequenos: sirve como referencia reproducible para estudiar el efecto de GQA, QK-Norm, Peri-LN o Block AttnRes en modelos de menos de 100M de parametros, comparando directamente con los otros miembros de la familia PyraLM.
- Experimentos de tokenizacion: su vocabulario BPE de 16.384 tokens y la ausencia de BOS permiten analizar el impacto del tokenizador en tareas de generacion con contextos cortos de 2.048 tokens.
- Generacion de texto acotada en ingles: continuacion de parrafos, completado de plantillas o generacion de descripciones breves en entornos donde el coste computacional debe ser minimo.
- Clasificacion y puntuacion de secuencias: al ser un modelo causal pequeno, puede adaptarse mediante fine-tuning para tareas de scoring de texto en ingles con presupuestos de hardware muy reducidos.
- Educacion y divulgacion: su tamano permite ejecutarlo en CPU o en GPUs de gama baja, lo que lo hace util para demostraciones docentes de entrenamiento e inferencia de LLM.
- Estudio de sobreajuste a benchmarks: el propio autor lo documenta como caso de analisis de como las mejoras en tareas publicas pueden no generalizar a conjuntos ocultos, util para investigadores en metodologia de evaluacion.
- Prototipado rapido de pipelines de transformers: al cargarse con la libreria transformers y pesos safetensors, sirve para validar integraciones de codigo personalizado (custom_code) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor (0-shot, evaluacion FP32, no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| HellaSwag (validation) | acc_norm | 42,621 |
| ARC-Easy (test) | acc_norm | 65,3199 |
| ARC-Challenge (test) | acc_norm | 37,4573 |
| PIQA (validation) | acc_norm | 69,4233 |
| ArithMark-3.0 (test) | acc_norm | 69,1 |

El autor reporta ademas una puntuacion agregada BETU Overall de 45,87 obtenida con el runner publico de BETU. Esa cifra no es un resultado aceptado en leaderboard: el modelo no supero los conjuntos ocultos de BETU y el envio fue retirado voluntariamente.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,4 GB solo para pesos (99,5M parametros x 4 bytes), mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU consumer moderna.
- En FP16/BF16: aproximadamente 0,2 GB de pesos; ejecutable en GPUs integradas y CPUs.
- En cuantizacion de 8 bits o 4 bits: menos de 0,1 GB de pesos, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100); el modelo no requiere hardware de datacenter.
- Cabe holgadamente en GPU consumer; tambien es viable en CPU para inferencia interactiva.
- Opciones de despliegue: transformers con custom_code (requerido por la arquitectura PyraLMNext); no se documentan soportes oficiales de vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada probablemente requiera portabilidad manual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BETU Overall | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PyraLM-100M | 99,55M | 2.048 | 45,87 (runner publico, no aceptado) | MIT | Hugging Face, ModelScope |
| PyraLM-50M | 49,81M | 1.024 | 35,64 | MIT (familia PyraLM) | Hugging Face, ModelScope |
| PyraLM-10M-v2 | 9,97M | 1.024 | 27,21 | MIT (familia PyraLM) | Hugging Face, ModelScope |
| PyraLM-10M | 9,99M | 512 | 22,55 | MIT (familia PyraLM) | Hugging Face, ModelScope |
| PyraLM-3M | 2,97M | 1.024 | 14,59 | MIT (familia PyraLM) | Hugging Face, ModelScope |

No se dispone en la informacion proporcionada de comparaciones con modelos de otros autores de tamano similar (por ejemplo, variantes de la familia GPT-2 small o Pythia-70M/160M); esos datos figuran como no disponibles.

## Limitaciones y advertencias

- Modelo exclusivamente en ingles; no soporta castellano ni otros idiomas de forma fiable.
- Ventana de contexto de solo 2.048 tokens, insuficiente para tareas de contexto largo.
- Riesgo elevado de alucinacion y de incoherencia en generaciones largas, propio de un modelo de 100M de parametros.
- El autor advierte que el checkpoint no supero la evaluacion en conjuntos ocultos de BETU: las puntuaciones publicas no garantizan generalizacion.
- Se trata de un checkpoint de investigacion, no de un modelo listo para produccion; no hay garantias de calidad en tareas reales.
- La arquitectura personalizada (custom_code) puede complicar el despliegue en frameworks distintos de transformers y requerir revision del codigo remoto antes de cargarlo.
- Licencia MIT: permite uso comercial, pero sin garantias ni soporte del autor.
- No se documentan sesgos especificos ni la composicion del dataset de entrenamiento, lo que impide auditar sesgos conocidos.
- Sin soporte documentado de tool calling, agentes o modo de razonamiento, por lo que no es adecuado para pipelines agenticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EmotionMachine/PyraLM-100M
- Repositorio alternativo del autor: https://huggingface.co/Lazyshu/PyraLM-100M
- Modelo en ModelScope: https://modelscope.cn/models/Lazyshu/PyraLM-100M
- Coleccion de la familia PyraLM: https://huggingface.co/collections/Lazyshu/pyralm-6b1511eb1966063404be1688
- Discusion del leaderboard BETU (conjuntos ocultos): https://huggingface.co/spaces/BananaMind/BETU-SLM-Leaderboard/discussions/53
- Envio retirado al leaderboard Open SLM: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard/discussions/383
