# naksyu/Gemma-4-E4B-LUNA-R4-66L-LoRA

## Resumen

Gemma-4-E4B-LUNA-R4-66L-LoRA es un conjunto de adaptadores LoRA publicado por el usuario naksyu que implementa la arquitectura experimental LUNA Recursive Growth sobre el modelo base google/gemma-4-E4B-it. No se trata de un modelo completo e independiente, sino de pesos adicionales (64,83 millones de parametros entrenables) que modifican el comportamiento del modelo base congelado mediante un esquema de recurrencia por bloques y escalado en profundidad, pasando de las 42 capas originales a una configuracion efectiva de hasta 66 capas distribuidas en tres pases.

El interes tecnico del proyecto reside en su propuesta de reutilizacion de la cache KV: las capas del nucleo compartido (L24-L35, 12 capas) se ejecutan multiples veces reutilizando los mismos estados de clave y valor, lo que segun la model card no anade bytes adicionales a la cache. La transicion entre pases utiliza un mecanismo denominado Inkling-style anchor-preserving Message + Gate, que preserva el estado ancla inicial h_0 para evitar la degradacion de la representacion a lo largo de los pases recursivos.

Se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados, y cuya carga requiere codigo Python personalizado (experiments.luna_recursive_e4b) que no forma parte de la libreria transformers estandar. Su relevancia es por tanto acotada al ambito de la experimentacion con tecnicas de profundidad recursiva y parametros eficientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con recurrencia por bloques (LUNA-R4) sobre Gemma-4-E4B-it; prelude congelado de 24 capas, nucleo compartido de 12 capas ejecutado R veces, coda congelada de 6 capas |
| Parametros totales | 64,83 M entrenables (adaptadores LoRA + InklingMessageGate); el modelo base google/gemma-4-E4B-it no se incluye en el repo |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (la longitud maxima de secuencia usada en entrenamiento fue de 3072 tokens) |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en safetensors; no se documentan versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (luna_adapters.safetensors, junto con luna_config.json) |

## Arquitectura y entrenamiento

La arquitectura LUNA-R4 divide el modelo base en tres segmentos. El prelude (L0-L23, 24 capas) permanece congelado y conserva atencion con KV independiente, poblando una DynamicCache estandar una sola vez. El nucleo compartido (L24-L35, 12 capas) se ejecuta en pases sucesivos reutilizando los estados KV ya calculados, con adaptadores LoRA especificos por pase (W_r = W_shared + B_r A_r) y transiciones Message + Gate que mantienen el estado ancla h_0. La coda (L36-L41, 6 capas) tambien esta congelada y actua como refinamiento de salida. El resultado es una profundidad efectiva de 42 capas en el primer pase, 54 en el segundo y 66 en el tercero.

El entrenamiento se realizo durante 2500 pasos sobre 13.472.709 tokens supervisados (280,77 minutos), con un dataset local de 6 GB denominado gemma4_e4b_agent_lime_meta_persona_code_6gb.jsonl (40.000 ejemplos de entrenamiento, 400 de validacion, max_seq_len de 3072). La perdida primaria de validacion final fue de 0,681131. La tabla de validacion por profundidad muestra una mejora marginal al anadir pases: 0,685008 en el pase 1, 0,681559 en el pase 2 y 0,681131 en el pase 3, con una ganancia total por profundidad de solo 0,003877. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto condicionada por el modelo base, con el sesgo tematico del dataset de entrenamiento (agentes, meta, persona y codigo, segun el nombre del fichero).
- Razonamiento multi-paso mediante la recursion por bloques: cada pase adicional del nucleo compartido incrementa la profundidad efectiva del calculo.
- Ejecucion con reutilizacion de cache KV entre pases, lo que reduce el coste de memoria frente a un modelo denso de profundidad equivalente.
- Soporte de tool calling y function calling heredado del modelo base google/gemma-4-E4B-it (no verificado de forma independiente en los adaptadores).
- Capacidades multilingues: no documentadas; dependen del modelo base y no se especifican en la model card.
- No se documentan capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Investigacion en escalado de profundidad: el adaptador permite experimentar con profundidades efectivas de 42, 54 y 66 capas sobre una misma base congelada, comparando perdidas de validacion entre pases sin reentrenar el modelo completo.
- Prototipado de agentes con contexto de codigo: el dataset de entrenamiento incluye codigo y trazas de agente, por lo que el adaptador puede emplearse en entornos de prueba para generar pasos intermedios de agentes, siempre que se valide su calidad fuera del conjunto de entrenamiento.
- Estudio de eficiencia de cache KV: sirve como banco de pruebas para medir el ahorro de memoria que supone reutilizar estados KV en capas recurrentes frente a apilar capas nuevas.
- Experimentos de personalizacion ligera: al tratarse de un adaptador de 64,83 M de parametros, se puede cargar y descargar sobre el modelo base en entornos de investigacion con recursos limitados.
- Evaluacion de tecnicas de preservacion de estado ancla: el mecanismo Message + Gate permite estudiar como afecta la retencion de h_0 a la estabilidad de la representacion en modelos recursivos.
- Docencia y reproduccion de resultados: el repositorio incluye configuracion y adaptadores, lo que facilita reproducir el entrenamiento descrito (2500 pasos, 13,47 M de tokens) en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion por profundidad de pase:

| Etapa | Pase 1 (42L) | Pase 2 (54L) | Pase 3 (66L) | Ganancia por profundidad |
|---|---|---|---|---|
| Paso 0 (identidad) | 1,785543 | 1,785543 | 1,785543 | 0,0 |
| Final | 0,685008 | 0,681559 | 0,681131 | 0,003877 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base google/gemma-4-E4B-it (no incluido en el repo) mas los adaptadores de 0,5 GB.
- GPU recomendadas: no especificadas por el autor; al requerir bfloat16 y device_map automatico, se necesita una GPU con soporte para bf16 (serie A100, H100 o RTX 30/40 en adelante).
- Cabe en GPU de consumo: probablemente si, dado el tamano del adaptador, pero condicionado al peso del modelo base y a la implementacion personalizada; no confirmado.
- Opciones de despliegue: la model card solo documenta carga mediante codigo Python propio (LunaRecursiveConfig y LunaRecursiveGemma4). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y la naturaleza no estandar de la arquitectura hace improbable su soporte directo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| naksyu/Gemma-4-E4B-LUNA-R4-66L-LoRA | 64,83 M entrenables (sobre base Gemma-4-E4B-it) | No disponible (entrenado a 3072) | LoRA con recurrencia por bloques y escalado en profundidad | No disponible | Hugging Face, requiere codigo propio |
| google/gemma-4-E4B-it (modelo base) | No disponible en la informacion | No disponible | Transformer estandar | No disponible en la informacion | Hugging Face, transformers |
| Otros adaptadores LoRA sobre Gemma | Variable | Heredado del base | LoRA estandar sin recursion | Segun autor | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor o consultar la licencia del modelo base google/gemma-4-E4B-it.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- La ganancia por profundidad es marginal (0,003877 de reduccion de perdida entre el pase 1 y el pase 3), lo que cuestiona el beneficio practico de los pases adicionales.
- Requiere codigo personalizado (experiments.luna_recursive_e4b) que no forma parte de transformers; no es cargable con AutoModel ni con pipelines estandar.
- El dataset de entrenamiento es local y no se publica, lo que impide auditar la composicion y los posibles sesgos (el nombre sugiere mezcla de agente, meta, persona y codigo).
- Riesgo de alucinacion y de sobreajuste al estilo del dataset de entrenamiento, sin evaluaciones externas que lo cuantifiquen.
- Idiomas soportados no documentados; el comportamiento multilingue depende del modelo base y no ha sido validado.
- Longitud de contexto efectiva no confirmada; el entrenamiento se realizo con secuencias de 3072 tokens como maximo.
- Al ser un artefacto de investigacion, no se recomienda su uso en produccion sin una evaluacion exhaustiva previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naksyu/Gemma-4-E4B-LUNA-R4-66L-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
