# codeninja88/Qwen3.5-4B-Heretic-GGUF

## Resumen

Qwen3.5-4B-Heretic-GGUF es una version cuantizada en formato GGUF (`Q4_K_M`) del modelo `codeninja88/Qwen3.5-4B-heretic`, derivado a su vez de la familia Qwen3.5-4B de Alibaba. El autor, codeninja88, aplica una tecnica de "abliteration" (cirugia de pesos para ortogonalizar la direccion de rechazo) sobre el modelo base, reduciendo drásticamente la tasa de negativas del modelo original (de 99/100 a 14/100 en el conjunto de prueba del autor) a cambio de una divergencia KL de 0,0207 respecto a la distribucion de referencia.

La cuantizacion comprime los pesos BF16 originales (~9,1 GB) hasta 2,74 GB, lo que permite inferencia local en CPU, GPU o configuraciones hibridas mediante llama.cpp, Ollama o LM Studio. Con 4.205.751.296 parametros y un contexto recomendado de 4096 tokens (ampliable a 8192 o mas), el modelo se posiciona como una opcion de chat conversacional sin censura para entornos locales con recursos limitados. Es relevante ahora porque combina un modelo de la generacion Qwen3.5 con un formato de despliegue universal y una politica de rechazo reducida, algo demandado por desarrolladores que necesitan control total sobre las respuestas en pipelines locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-4B de Alibaba; detalles de atencion no disponibles) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 4096 recomendado; 2048 minimo; 8192+ con Flash Attention y cuantizacion de KV |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | Ingles (en) y vietnamita (vi) declarados en la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `Qwen3.5-4B-Heretic-Q4_K_M.gguf`, 2,74 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer de ~4,2B parametros derivado de Qwen3.5-4B. La modificacion principal respecto al modelo original de Alibaba es la aplicarion de "abliteration": una cirugia de pesos que identifica la direccion de rechazo en el espacio de activaciones y la ortogonaliza, eliminando o reduciendo la tendencia del modelo a negarse a responder. No se trata de un fine-tune continuado ni de un entrenamiento desde cero, sino de una modificacion post-entrenamiento directamente sobre los pesos.

El autor reporta que el modelo resultante reduce las negativas de 99/100 a 14/100 en su conjunto de prueba, con una divergencia KL de 0,0207 respecto a la distribucion de referencia. Estos datos corresponden al modelo sin cuantizar (`codeninja88/Qwen3.5-4B-heretic`); no se han vuelto a medir tras la cuantizacion Q4_K_M. No hay informacion disponible sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. La cuantizacion Q4_K_M es un esquema k-quant mixto de 4 y 6 bits que equilibra perplejidad, velocidad y huella de memoria.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat.
- Razonamiento general y respuesta a instrucciones (el autor lo etiqueta como `conversational` y `chat`).
- Politica de rechazo reducida: el modelo responde a peticiones que el modelo base rechazaria, segun la medicion del autor (14/100 vs 99/100).
- Capacidades multilingues limitadas a ingles y vietnamita segun la model card.
- Inferencia local en CPU pura, GPU o modo hibrido via llama.cpp, Ollama, LM Studio y KoboldCpp / llama-cpp-python.
- No se ha documentado soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- **Asistentes locales sin filtros**: desplegar como chatbot privado en portatiles o estaciones de trabajo sin GPU dedicada, aprovechando el formato Q4_K_M de 2,74 GB y el soporte de llama.cpp u Ollama para conversaciones completas offline.
- **Generacion creativa sin restricciones**: escritura de ficcion, guiones o dialogos donde el modelo base aplicaria negativas; la reduccion de rechazo permite continuidad narrativa sin cortes en terrenos sensibles.
- **Pruebas de robustez y red-teaming**: usar el modelo como referencia de comportamiento "uncensored" para comparar tasas de negativa y calidad frente al Qwen3.5-4B original en evaluaciones propias de seguridad.
- **Investigacion sobre abliteration**: el repo expone las metricas (14/100 negativas, KL 0,0207) y permite reproducir mediciones sobre el efecto de la ortogonalizacion de pesos en modelos de ~4B.
- **Integracion en pipelines con LM Studio / Ollama**: servir el GGUF como API local compatible con endpoints estilo OpenAI para prototipado rapido en aplicaciones de chat o clasificacion.
- **Evaluacion comparativa de cuantizacion**: al ofrecer solo Q4_K_M, es una referencia para medir la perdida de calidad entre el BF16 (~9,1 GB) y el cuantizado (2,74 GB) en tareas de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas reportadas por el autor son de la evaluacion propia sobre el modelo sin cuantizar:

| Metrica | Qwen3.5-4B-heretic | Qwen/Qwen3.5-4B original | Notas |
|---|---|---|---|
| Negativas | 14/100 | 99/100 | Conjunto de prueba del autor; no re-medido tras cuantizar |
| Divergencia KL | 0,0207 | 0 (por definicion) | Desviacion respecto a la distribucion de referencia |

## Requisitos de hardware

- VRAM/RAM estimada segun el autor (pesos + cache KV + buffers de computo):
  - Contexto 2048: ~4,0-4,5 GB (escenario minimo, CPU).
  - Contexto 4096: ~4,5-6,0 GB (ajuste recomendado).
  - Contexto 8192+: ~6,5-9+ GB (activar Flash Attention y cuantizacion de KV si hay presion de memoria).
- GPU recomendadas: no se especifican modelos concretos; con 4-6 GB de VRAM (p. ej. GTX 1660 6 GB, RTX 3060 12 GB, RTX 4060 8 GB) deberia caber en contexto 4096 Q4_K_M, aunque no lo afirma el autor.
- Cabe en GPU de consumo: si, segun las estimaciones del autor; tambien en CPU pura con ~4,5 GB de RAM libre para contexto 2048.
- Opciones de despliegue soportadas: llama.cpp, Ollama, LM Studio, KoboldCpp y llama-cpp-python.
- Latencia y throughput: no disponibles (el autor no publica numeros medidos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Heretic-GGUF | ~4,2B | 4096 recomendado | Apache-2.0 | GGUF Q4_K_M (2,74 GB) | Variante con negativas reducidas (14/100) |
| Qwen/Qwen3.5-4B (original) | ~4,2B | No disponible en esta ficha | Apache-2.0 (heredada) | BF16 | 99/100 negativas; sin abliteration |
| codeninja88/Qwen3.5-4B-heretic | ~4,2B | No disponible en esta ficha | Apache-2.0 | Pesos sin cuantizar (~9,1 GB) | Version origen del GGUF |
| Otras variantes GGUF Q4_K_M de Qwen3.5-4B | ~4,2B | No disponible | Apache-2.0 | GGUF | No disponibles en la informacion proporcionada |

## Limitaciones y advertencias

- **Sesgos y comportamiento**: la abliteration elimina la direccion de rechazo pero no neutraliza sesgos subyacentes del modelo base; puede producir respuestas inapropiadas o inseguras en dominios sensibles.
- **Riesgo de alucinacion**: inherente a modelos de ~4B; no se han publicado evaluaciones de fidelidad factual.
- **Calidad tras cuantizacion**: las metricas (14/100 negativas, KL 0,0207) se midieron sobre el modelo BF16, no sobre el GGUF Q4_K_M; la perdida por cuantizacion no esta documentada.
- **Idiomas**: soporte declarado solo en ingles y vietnamita; el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- **Contexto**: el limite recomendado es 4096 tokens; ampliar a 8192+ exige Flash Attention y cuantizacion de KV y aumenta el consumo de memoria a ~6,5-9+ GB.
- **Licencia**: Apache-2.0 permite uso comercial, pero el usuario asume la responsabilidad por las salidas generadas por un modelo explicitamente "uncensored".
- **Formato**: solo se publica Q4_K_M; no hay GGUF de mayor o menor precision en este repositorio.
- **Procedencia**: `codeninja88` es un autor comunitario, no el equipo de Qwen; el modelo no esta validado oficialmente por Alibaba.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/codeninja88/Qwen3.5-4B-Heretic-GGUF
- Modelo base sin cuantizar: https://huggingface.co/codeninja88/Qwen3.5-4B-heretic
- Modelo origen de Qwen (referenciado en la model card): `Qwen/Qwen3.5-4B` y `Qwen/Qwen3.5-4B-Base` en Hugging Face
- No se han encontrado papers, blogs, repos adicionales ni demos en la informacion disponible.
