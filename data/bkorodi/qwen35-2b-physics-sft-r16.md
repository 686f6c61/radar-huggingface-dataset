# bkorodi/qwen35-2b-physics-sft-r16

## Resumen

qwen35-2b-physics-sft-r16 es un adaptador LoRA de rango 16 desarrollado por el usuario bkorodi sobre el modelo base Qwen/Qwen3.5-2B. El adaptador se ha entrenado mediante destilación supervisada sobre razonamientos y soluciones de problemas de física de nivel universitario, con el objetivo de especializar un modelo pequeño en tareas de razonamiento físico. El repositorio contiene únicamente los pesos del adaptador (0,1 GB), no el modelo completo, por lo que requiere cargar el modelo base Qwen3.5-2B para su uso.

El interés del proyecto radica en su enfoque: aplicar ajuste fino de bajo rango (LoRA) sobre un modelo compacto de 2B parámetros para mejorar su desempeño en un dominio científico concreto, reduciendo el coste computacional frente al entrenamiento completo. No obstante, los resultados reportados son modestos y el autor reconoce que tanto la generación de datos de entrenamiento como la evaluación han contado con asistencia de IA (DeepSeek, OpenAI Codex, Anthropic Claude), lo que limita la fiabilidad de las métricas publicadas.

La información disponible sobre el modelo es escasa: no se especifican la licencia, el pipeline ni los detalles del dataset de entrenamiento más allá de la mención a "razonamiento de física de nivel universitario". El adaptador está orientado exclusivamente al idioma inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Qwen3.5-2B |
| Parametros totales | no disponible (adaptador de rango 16; el modelo base tiene 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Rango del adaptador | 16 |
| Fuerza de aplicacion en evaluacion | 0,50 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 que se aplica sobre el modelo Qwen3.5-2B. Segun la model card, el entrenamiento consistio en destilacion supervisada (SFT) sobre "razonamiento de fisica de nivel universitario resuelto", utilizando el modelo fijado y el checkpoint especificados en el manifiesto del proyecto. La fusion del adaptador en cada capa añade el producto matricial en float32 B @ A con un multiplicador de 0,50 × alpha / rank, preservando el dtype original del tensor.

Un detalle tecnico relevante es que la evaluacion se realizo aplicando el adaptador con fuerza 0,50, lo que sugiere que el autor ajusto este hiperparametro para equilibrar la especializacion con la retencion de capacidades del modelo base. La generacion de los datos de profesor (teacher reasoning) y las soluciones fue realizada por DeepSeek, mientras que la ingenieria, evaluacion y redaccion contaron con asistencia de OpenAI Codex y Anthropic Claude. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Razonamiento sobre problemas de fisica de nivel universitario, especialidad principal del adaptador.
- Generacion de soluciones paso a paso (worked solutions) para ejercicios de fisica.
- Razonamiento cientifico general heredado del modelo base Qwen3.5-2B.
- Generacion de texto en ingles; no se documenta soporte multilingue.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla del razonamiento fisico.
- No se documentan capacidades de vision ni audio.
- No se documenta modo de pensamiento (thinking mode) explicito.

## Casos de uso

- Generacion de soluciones de fisica para plataformas educativas: el adaptador puede producir explicaciones paso a paso de problemas universitarios, aprovechando su entrenamiento especifico en razonamiento fisico.
- Asistencia a estudiantes en resolucion de ejercicios: integrado en un tutor conversacional, puede desglosar problemas de mecanica, termodinamica o electromagnetismo, aunque con las cautelas propias de un modelo de 2B.
- Creacion de material didactico de fisica: generacion de problemas resueltos y explicaciones para apuntes o guias de estudio en ingles.
- Prototipado rapido de asistentes cientificos: al ser un adaptador ligero (0,1 GB), permite experimentar con especializacion de dominio sobre un modelo base pequeño en entornos con recursos limitados.
- Investigacion sobre LoRA y destilacion de dominio: sirve como caso de estudio de ajuste fino de bajo rango para especializacion cientifica en modelos compactos.
- Filtrado y clasificacion de razonamientos fisicos: puede emplearse para generar candidatos de solucion que luego se validen con un checker externo, como el propio autor hizo en su evaluacion.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| UGPhysics (revision temprana) | 168/500 | Adaptador aplicado a fuerza 0,50 |
| UGPhysics (rule checker) | 104/500 | Adaptador aplicado a fuerza 0,50 |

Los resultados corresponden a juicios asistidos por IA sobre las respuestas guardadas del modelo, segun reconoce el autor. No se han publicado comparaciones con otros modelos ni resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo de 2B parametros, la VRAM depende del modelo base y de la cuantizacion elegida (tipicamente entre 2 y 6 GB en cuantizaciones de 4-8 bits).
- GPU recomendadas: no especificadas; un modelo de 2B cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, previsiblemente, al ser un modelo base de 2B parametros.
- Opciones de despliegue: no documentadas; al ser un adaptador LoRA en safetensors, requeriria frameworks compatibles con PEFT (por ejemplo, transformers con PEFT) y el modelo base Qwen3.5-2B. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-2b-physics-sft-r16 | 2B (base) + LoRA r16 | no disponible | Fisica universitaria | no disponible | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Generalista | no disponible | Hugging Face |
| Alternativas de fisica de 2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores o modelos comparables de fisica en la informacion proporcionada.

## Limitaciones y advertencias

- Resultados de benchmark modestos: 104/500 con el rule checker y 168/500 en la revision temprana, lo que indica una fiabilidad limitada en problemas de fisica.
- Evaluacion asistida por IA: las puntuaciones reportadas son juicios generados con asistencia de IA, no evaluaciones humanas independientes, lo que reduce su validez.
- Datos de entrenamiento generados por IA (DeepSeek): el riesgo de errores o sesgos en el razonamiento de profesor se propaga al adaptador.
- Solo ingles: no se documenta soporte para castellano ni otros idiomas.
- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base Qwen3.5-2B y del adaptador antes de usarlo en produccion.
- Riesgo de alucinacion: como modelo de 2B parametros especializado, puede generar razonamientos fisicos plausibles pero incorrectos.
- Documentacion incompleta: no se detallan dataset, hiperparametros de entrenamiento, contexto ni pipeline, lo que dificulta la reproducibilidad.
- Sin adopcion verificable: cero descargas y cero likes en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bkorodi/qwen35-2b-physics-sft-r16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
