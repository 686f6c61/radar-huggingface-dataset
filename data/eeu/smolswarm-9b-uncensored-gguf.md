# EEU/SmolSwarm-9B-Uncensored-GGUF

## Resumen

SmolSwarm-9B-Uncensored-GGUF es una coleccion de cuantizaciones GGUF de SmolSwarm-9B Uncensored, una edicion abliterada de `HuggingFaceSwarms/SmolSwarm-9B` con 9,41 mil millones de parametros. El paquete lo publica el usuario EEU y se distribuye bajo licencia Apache-2.0, con pesos en formato GGUF listos para `llama.cpp`, Ollama y otros motores compatibles.

El modelo base emplea una arquitectura hibrida de atencion lineal y atencion completa (`Qwen3_5ForConditionalGeneration`) orientada a tareas conversacionales y de orquestacion multiagente. La edicion "Uncensored" aplica una ablacion direccional biproyectada con preservacion de normas sobre las capas 4 a 29, reduciendo la tasa de rechazo del 100,0% al 12,5% en el conjunto de evaluacion con una divergencia KL de 0,0464 sobre tareas benignas.

Su relevancia practica radica en que ofrece un modelo de ~9,4B con cuantizaciones desde IQ2_XXS (4 GB de VRAM) hasta Q8_0 (12 GB o mas), un adaptador LoRA de 2,5 MB que replica exactamente el delta de abliteracion sobre cualquier GGUF estandar de SmolSwarm-9B, y un proyector multimodal opcional en F16. El repositorio ocupa 0,8 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida de atencion lineal y atencion completa (`Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 9,41 mil millones (segun la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma oficial; los ejemplos de la model card usan `-c 16384` |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0, todas con imatrix |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (incluye LoRA GGUF de rango 2 en F16 y proyector multimodal `mmproj` en F16) |

## Arquitectura y entrenamiento

El modelo base es `HuggingFaceSwarms/SmolSwarm-9B`, un `Qwen3_5ForConditionalGeneration` de 9,41B con arquitectura hibrida que combina capas de atencion lineal y de atencion completa. Esta disenado para generacion de texto conversacional y para tareas de enjambre multiagente, segun las etiquetas del repositorio.

La edicion Uncensored se obtiene mediante ablacion direccional biproyectada con preservacion de normas, calibrada tanto con prompts de modo "thinking" como sin el. La mayor separacion de rechazo se detecto en la capa 13 con una d de Cohen de 4,33. Se modificaron las capas 4 a 29 (52 proyecciones que escriben en el flujo residual: `o_proj`, `out_proj` y `down_proj`) con alpha = 1,0 y preservacion de la norma de columna. El resultado reduce la tasa de rechazo del 100,0% al 12,5% en el conjunto de evaluacion, con una divergencia KL de 0,0464 en tareas benignas de razonamiento, matematicas y multiagente.

Todas las cuantizaciones se generaron con `llama.cpp` upstream usando una matriz de importancia (`imatrix.dat`) calibrada sobre 100 fragmentos de `calibration_datav3.txt`. La matriz se incluye en el repositorio para reproducibilidad. El adaptador `SmolSwarm-9B-Uncensored-LoRA.gguf` (2,5 MB) es una extraccion SVD de rango 2 del delta exacto de pesos de la abliteracion y puede aplicarse sobre cualquier GGUF estandar de SmolSwarm-9B. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en modo interactivo o mediante servidor compatible con la API de OpenAI.
- Razonamiento y tareas de enjambre multiagente, segun la orientacion declarada del modelo base.
- Soporte de modo "thinking" y modo no-thinking, ya que la calibracion de la abliteracion cubrio ambos tipos de prompt.
- Capacidad multimodal opcional mediante el proyector `mmproj-SmolSwarm-9B-F16.gguf`.
- Aplicacion selectiva del comportamiento sin censura mediante un LoRA de rango 2 sobre pesos GGUF estandar.
- Ejecucion local en `llama.cpp` (CLI y servidor) y en Ollama.

## Casos de uso

- Orquestacion multiagente local: el modelo puede actuar como agente coordinador o como nodo de un enjambre en tareas de planificacion y descomposicion, aprovechando su orientacion a flujos multiagente y su ventana configurable a 16 384 tokens en los ejemplos de la model card.
- Asistente conversacional autoalojado: con Q4_K_M en 8 GB de VRAM se puede desplegar un chatbot de uso interno con `llama-server`, exponiendo un endpoint compatible con OpenAI sin salida a servicios externos.
- Investigacion sobre seguridad y alineacion: el repositorio permite reproducir la ablacion gracias a `imatrix.dat`, el LoRA exacto de rango 2 y las metricas de separacion (d = 4,33 en la capa 13) y de divergencia KL (0,0464), lo que facilita estudiar el efecto de la ablacion sobre el rechazo.
- Evaluacion comparativa de cuantizaciones: al ofrecer desde IQ2_XXS hasta Q8_0 con la misma matriz de importancia, sirve para medir el impacto de la precision en tareas de razonamiento y codigo en un modelo de ~9,4B.
- Procesamiento de documentos con componente visual: combinando un GGUF con `mmproj-SmolSwarm-9B-F16.gguf` se puede extraer informacion de imagenes o capturas en un pipeline local con un sobrecoste de aproximadamente 1 GB de VRAM.
- Despliegue en hardware modesto: las variantes IQ2 e IQ3 permiten ejecutar un modelo de 9,41B en GPU de 4 a 6 GB, util para prototipado en portatiles o equipos con RTX de gama media.
- Ajuste fino ligero: el LoRA de 2,5 MB demuestra que el delta de comportamiento puede transportarse como adaptador, lo que abre la puerta a combinar capas de personalizacion sobre el modelo base sin redistribuir pesos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas del proceso de abliteracion:

| Metrica | Valor |
|---|---|
| Tasa de rechazo antes de la abliteracion | 100,0% |
| Tasa de rechazo despues de la abliteracion | 12,5% |
| Separacion maxima de rechazo (capa 13, d de Cohen) | 4,33 |
| Divergencia KL en tareas benignas | 0,0464 |
| Capas modificadas | 4 a 29 (52 proyecciones) |

No hay datos de MMLU, HumanEval, GSM8K ni de comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada segun la tabla del autor: 4 GB para IQ2_XXS e IQ2_XS; 4-6 GB para IQ2_S y Q2_K; 6 GB para IQ3_XXS, IQ3_S y Q3_K_M; 6-8 GB para IQ4_XS; 8 GB para Q4_K_M (recomendado por defecto); 8-10 GB para Q5_K_M; 10-12 GB para Q6_K; y 12 GB o mas para Q8_0.
- El proyector multimodal `mmproj-SmolSwarm-9B-F16.gguf` anade aproximadamente 1 GB de VRAM.
- Cabe en GPU de consumo: RTX 3060 de 12 GB o RTX 4070 de 12 GB con Q8_0; RTX 4060 Ti de 8 GB con Q4_K_M; GPUs de 4 GB solo con variantes IQ2.
- Opciones de despliegue documentadas: `llama-cli`, `llama-server` (API compatible con OpenAI) y Ollama (`ollama run hf.co/EEU/SmolSwarm-9B-Uncensored-GGUF:Q4_K_M`).
- No se proporcionan datos de latencia ni de throughput. El autor sugiere `-ngl 99 -c 16384 --temp 0.6 --top-p 0.95` como parametros de arranque.
- El repositorio ocupa 0,8 GB en total, por lo que conviene descargar solo el archivo de cuantizacion necesario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SmolSwarm-9B-Uncensored-GGUF (este) | 9,41B | No disponible (ejemplos a 16 384) | Apache-2.0 | Abliterado, GGUF con imatrix, LoRA de 2,5 MB, proyector multimodal opcional |
| HuggingFaceSwarms/SmolSwarm-9B | 9,41B | No disponible | Apache-2.0 | Modelo base sin abliterar; tasa de rechazo del 100% en el conjunto de evaluacion del autor |
| Alternativas de ~9B con cuantizacion GGUF | No disponible | No disponible | No disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteracion altera el comportamiento de rechazo de forma deliberada: el modelo puede producir contenido que el modelo base rechazaria, lo que exige filtros y politicas de uso en produccion.
- El autor reporta una tasa de rechazo residual del 12,5% en su conjunto de evaluacion, asi que la eliminacion de rechazos no es total.
- La divergencia KL de 0,0464 indica un desplazamiento medido pequeno en tareas benignas, pero no sustituye una evaluacion propia sobre el dominio de uso.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que lo midan.
- No se especifican los idiomas soportados; no se debe asumir un buen rendimiento en castellano sin probarlo.
- La longitud de contexto oficial no esta declarada; los 16 384 tokens proceden de los ejemplos de la model card y dependen de la configuracion de `llama.cpp`.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y la responsabilidad sobre las salidas abliteradas recaen en el usuario.
- El repositorio no registra descargas ni "likes" en el momento de la consulta, por lo que no hay validacion de la comunidad.
- El recuento de parametros no esta verificado por la plataforma y no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria; para ello, atender a la tabla de cuantizaciones del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EEU/SmolSwarm-9B-Uncensored-GGUF
- LoRA de abliteracion: https://huggingface.co/EEU/SmolSwarm-9B-Uncensored-GGUF/blob/main/SmolSwarm-9B-Uncensored-LoRA.gguf
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
