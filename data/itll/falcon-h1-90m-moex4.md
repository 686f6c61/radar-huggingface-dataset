# ITLL/Falcon.H1.90M.MoEx4

## Resumen

Falcon.H1.90M.MoEx4 es un experimento de mezcla de expertos (MoE) densa construido por ITLL a partir de los modelos Falcon-H1-Tiny de 90M de parametros de TII (Technology Innovation Institute). El autor combina cuatro especializaciones del mismo modelo base (instruct, coder, tool calling y razonamiento) en una arquitectura con un router que, en lugar de seleccionar un subconjunto de expertos, activa los cuatro en cada token con un peso del 25% cada uno. El backbone del router es la variante Base de 90M.

El modelo resuelve un problema de investigacion: explorar si una mezcla densa de especializaciones de un mismo modelo pequeno puede ofrecer un comportamiento mas equilibrado que cualquiera de las variantes por separado. Es relevante ahora porque los modelos Falcon-H1 combinan atencion transformer con capas Mamba (arquitectura hibrida) y porque este tipo de fusiones permiten reutilizar checkpoints ya entrenados sin coste adicional de entrenamiento conjunto.

La ficha refleja el estado publicado: el router esta inicializado a cero (sin entrenar), de modo que la ponderacion es uniforme, y el modelo no conserva cache KV ni de Mamba, por lo que la generacion recalcula la secuencia completa en cada paso. El checkpoint pesa 1,0 GB y declara 522.766.272 parametros totales en safetensors, coherente con cuatro copias de un modelo de 90M mas el router.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos densa sobre backbone Falcon-H1-Tiny (hibrida transformer + Mamba), cuatro expertos activos por token |
| Parametros totales | 522.766.272 |
| Parametros activos | 522.766.272 (todos los expertos se activan en cada token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Falcon LLM License (other), terminos en falconllm.tii.ae |
| Formato de pesos | safetensors |
| Libreria | transformers (requiere trust_remote_code=True y transformers==4.57.3) |
| Tipo de modelo | text-generation, conversational |
| Tamano del repositorio | 1,0 GB |
| Modelos base | tiiuae/Falcon-H1-Tiny-90M-Base, -Instruct, -Coder-90M, -Tool-Calling-90M, -R-90m |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos densa: cuatro checkpoints derivados de Falcon-H1-Tiny-90M (instruct, coder, tool calling y razonamiento) se combinan mediante un router cuyo backbone es la variante Base de 90M. A diferencia de un MoE disperso convencional, aqui los cuatro expertos se ejecutan en cada token con un peso inicial del 25% cada uno, porque el router esta inicializado a cero y no ha sido entrenado. El resultado es una media ponderada uniforme de las salidas de los cuatro especialistas.

No se documenta en la model card ningun proceso de entrenamiento adicional: no hay datos sobre tokens de entrenamiento, composicion del dataset, RLHF, DPO ni fases de ajuste del router. La innovacion tecnica declarada es la propia construccion de la mezcla a partir de checkpoints existentes y la herencia de la arquitectura hibrida de Falcon-H1 (atencion transformer combinada con capas Mamba). Una consecuencia practica relevante es que el modelo no implementa cache KV ni cache de Mamba: en cada paso de generacion se recalcula la secuencia completa, lo que penaliza la latencia en contextos largos.

## Capacidades

- Generacion de texto conversacional, heredada del experto instruct.
- Generacion de codigo, heredada del experto coder.
- Tool calling y function calling, heredado del experto tool calling.
- Razonamiento multi-paso, heredado del experto de razonamiento (variante R).
- Al ser una mezcla uniforme sin router entrenado, las capacidades de los cuatro especialistas se combinan de forma ponderada, sin seleccion dinamica por token.
- Capacidades multilingues: no disponibles en la informacion publicada.
- No se documentan modos especiales (thinking mode, vision, audio) en la model card.
- No se documenta soporte de agentes mas alla de lo que aporte el experto de tool calling.

## Casos de uso

- Investigacion sobre fusion de modelos: sirve como banco de pruebas para estudiar como se comporta una mezcla densa de especializaciones de un mismo modelo pequeno antes de entrenar el router, comparando la salida uniforme con la de cada experto por separado.
- Prototipado de asistentes conversacionales con capacidades mixtas: al combinar instruct, coder y tool calling, puede emplearse en demos donde se necesita un unico checkpoint que cubra conversacion, generacion de codigo y llamadas a funciones, con la advertencia de que la ponderacion es fija.
- Experimentos de tool calling en entornos controlados: el experto de tool calling aporta el comportamiento de function calling, util para validar pipelines de agentes en laboratorio antes de pasar a un modelo mayor.
- Generacion de codigo en tareas auxiliares: adecuado para scripts, fragmentos y tareas de autocompletado de baja exigencia, dado el tamano de 90M por experto.
- Razonamiento de juguete y evaluacion academica: util para medir el efecto de mezclar un experto de razonamiento con otros especialistas en tareas tipo GSM8K o similares a pequena escala.
- Despliegue en entornos con recursos muy limitados: con 522M de parametros totales y pesos en safetensors de 1,0 GB, cabe en GPUs de consumo para inferencia de pruebas, aunque sin cache la generacion es mas lenta de lo habitual.
- Educacion y divulgacion: ejemplo didactico de como se construye un MoE denso a partir de checkpoints existentes y de las limitaciones de un router sin entrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,0-1,1 GB solo para pesos, mas memoria para activaciones y la recomputacion de la secuencia en cada paso.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,6 GB de pesos; en 4 bits, alrededor de 0,3 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para pruebas; RTX 3060, RTX 4060, RTX 4090 o superiores son suficientes. Para produccion con concurrencia, A100 o H100 no aportan ventaja significativa dado el tamano del modelo.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 4 GB o mas, siempre que se gestione la ausencia de cache.
- Opciones de despliegue: transformers con trust_remote_code=True y version 4.57.3; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y la ausencia de cache KV/Mamba complica su integracion en servidores de inferencia optimizados.
- Latencia y throughput: no disponibles; la model card advierte que la generacion recalcula la secuencia completa en cada paso, lo que implica un coste cuadratico en la longitud de la secuencia y hace desaconsejable su uso en contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Falcon.H1.90M.MoEx4 (ITLL) | 522,8M totales, todos activos | no disponible | MoE densa sobre Falcon-H1-Tiny hibrido | Falcon LLM License | Hugging Face, 0 descargas |
| tiiuae/Falcon-H1-Tiny-90M-Instruct | ~90M | no disponible | Hibrida transformer + Mamba | Falcon LLM License | Hugging Face, oficial de TII |
| tiiuae/Falcon-H1-Tiny-Coder-90M | ~90M | no disponible | Hibrida transformer + Mamba | Falcon LLM License | Hugging Face, oficial de TII |
| tiiuae/Falcon-H1-Tiny-Tool-Calling-90M | ~90M | no disponible | Hibrida transformer + Mamba | Falcon LLM License | Hugging Face, oficial de TII |

La comparativa se limita a los modelos de origen porque no se dispone de datos de rendimiento del checkpoint fusionado. Frente a cada especialista individual, el MoEx4 multiplica por aproximadamente cuatro el numero de parametros y ejecuta los cuatro expertos en cada token, con la contrapartida de no tener router entrenado ni cache de inferencia.

## Limitaciones y advertencias

- El router esta inicializado a cero y no ha sido entrenado: la ponderacion es uniforme (25% por experto) y no hay seleccion dinamica por token, por lo que el modelo no aprovecha la especializacion de forma adaptativa.
- Ausencia de cache KV y de cache Mamba: la generacion recalcula la secuencia completa en cada paso, lo que incrementa la latencia de forma cuadratica con la longitud y desaconseja su uso en produccion con contextos largos.
- Riesgo de alucinacion heredado de los modelos base de 90M, acentuado por la mezcla de salidas de cuatro especialistas sin ajuste conjunto.
- Sesgos conocidos: no documentados en la model card; al derivar de Falcon-H1-Tiny, hereda los sesgos de los datos de entrenamiento de TII, no disponibles en esta ficha.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue solido.
- Licencia Falcon LLM License: es necesario revisar los terminos en falconllm.tii.ae antes de cualquier uso comercial, ya que no es una licencia de codigo abierto permisiva.
- Requiere trust_remote_code=True y una version concreta de transformers (4.57.3); otras versiones pueden fallar al cargar el codigo personalizado.
- Modelo experimental con 0 descargas y 0 likes: no hay validacion de la comunidad ni informes de uso en produccion.
- No se documentan cuantizaciones GGUF ni soporte en motores de inferencia optimizados, lo que limita las opciones de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ITLL/Falcon.H1.90M.MoEx4
- Terminos de licencia Falcon LLM: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Modelo base Falcon-H1-Tiny-90M-Base: https://huggingface.co/tiiuae/Falcon-H1-Tiny-90M-Base
- Modelo base Falcon-H1-Tiny-90M-Instruct: https://huggingface.co/tiiuae/Falcon-H1-Tiny-90M-Instruct
- Modelo base Falcon-H1-Tiny-Coder-90M: https://huggingface.co/tiiuae/Falcon-H1-Tiny-Coder-90M
- Modelo base Falcon-H1-Tiny-Tool-Calling-90M: https://huggingface.co/tiiuae/Falcon-H1-Tiny-Tool-Calling-90M
- Modelo base Falcon-H1-Tiny-R-90m: https://huggingface.co/tiiuae/Falcon-H1-Tiny-R-90m
