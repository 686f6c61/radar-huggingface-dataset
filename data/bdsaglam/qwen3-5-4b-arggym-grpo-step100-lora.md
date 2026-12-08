# bdsaglam/Qwen3.5-4B-ArgGYM-GRPO-step100-LoRA

## Resumen

Qwen3.5-4B-ArgGYM-GRPO-step100-LoRA es un adaptador LoRA de bajo rango entrenado mediante aprendizaje por refuerzo (GRPO) sobre el modelo base Qwen3.5-4B, desarrollado por el usuario bdsaglam. El adaptador especializa al modelo base en tareas de argumentacion formal, concretamente en teorias ASPIC+ bajo semantica grounded, e incluye tareas como ataque, defensa, contraargumentacion, cadenas de afirmaciones, construccion de preferencias, consultas de estado y semantica, diagnostico de derrotas, formalizacion y perturbacion.

El entrenamiento se realizo con la libreria verl v0.9.1 y el algoritmo GRPO, con un LoRA de rango 64 y alpha 32 aplicado exclusivamente a las 32 capas del modelo de lenguaje (248 modulos: proyecciones de atencion, atencion lineal y MLP). La torre de vision no se adapta. El adaptador parte de la revision `851bf6e` de Qwen3.5-4B y corresponde al paso 100, el ultimo de una ejecucion de 100 pasos.

Su relevancia radica en que demuestra como el RL con recompensas verificables puede mejorar de forma sustancial el razonamiento argumentativo estructurado de un modelo de 4B parametros: la tasa de exito en el conjunto de desarrollo pasa de 0,309 en el modelo base a 0,539 en este checkpoint, con mejoras especialmente marcadas en tareas de ataque (0,25 a 0,91) y ataque/defensa (0,33 a 0,86). El adaptador ocupa unos 0,5 GB y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 64, alpha 32, fp32) sobre transformer Qwen3.5-4B con atencion lineal hibrida |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; el entrenamiento usa un tope de 40.960 tokens y la evaluacion permite hasta 65.536 tokens de salida |
| Tipos de cuantizacion | No disponible (adaptador en safetensors fp32; el base soporta cuantizacion estandar de transformers/vLLM) |
| Idiomas soportados | No disponible (heredados del modelo base Qwen3.5-4B) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Modulos adaptados | 248 modulos: atencion, atencion lineal y proyecciones MLP de las 32 capas del modelo de lenguaje |
| Torre de vision | No adaptada |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un modelo multimodal (`AutoModelForImageTextToText`) con 32 capas de lenguaje que combina atencion estandar y atencion lineal. El LoRA de rango 64 y alpha 32 cubre todas las proyecciones de atencion, atencion lineal y MLP del modelo de lenguaje, pero no la torre de vision. El entrenamiento se realizo con GRPO implementado en verl v0.9.1, con el modo thinking activado en el modelo base.

Los datos provienen de ArgGYM, un benchmark de tareas de argumentacion formal (teorias ASPIC+ bajo semantica grounded) con niveles de dificultad 1 a 12. El entrenamiento muestrea de 82 celdas tarea/nivel (8.200 problemas) mediante un curriculo que favorece las celdas que el modelo resuelve aproximadamente la mitad de las veces. La recompensa es binaria (1 si la respuesta es correcta, 0 si no), salvo en cuatro tareas (status_query, defeat_diagnosis, formalization y perturbation) donde se anade 0,3 multiplicado por la fraccion correcta de la respuesta. Una completion truncada en el tope de 40.960 tokens obtiene recompensa 0.

La optimizacion usa 18 problemas con 16 muestras por paso, learning rate 3e-5 con decaimiento coseno hasta 3e-6 en 100 pasos, warmup de 3 pasos y sin penalizacion KL. Un detalle tecnico destacable: las rollouts se muestrean con temperatura 1.0, top-p 0.95, top-k 20 y presence penalty 1.5, y el entrenador calcula sus log-probabilidades tras aplicar la misma mascara de top-k/top-p y presence penalty. Sin esa coincidencia, la entropia derivaba al alza en todas las ejecuciones y el entrenamiento se volvia inestable; con ella, la entropia se mantuvo plana durante los 100 pasos.

## Capacidades

- Razonamiento argumentativo formal sobre teorias ASPIC+ bajo semantica grounded.
- Tareas de ataque, defensa y ataque/defensa entre argumentos.
- Contraargumentacion simple y estricta.
- Cadenas de afirmaciones (claim chains).
- Construccion de preferencias entre argumentos.
- Consultas de estado y semantica de argumentos.
- Diagnostico de derrotas (defeat diagnosis).
- Formalizacion de teorias de argumentacion y perturbacion de las mismas.
- Modo thinking (heredado del modelo base, activado durante el entrenamiento).
- Capacidades multimodales del modelo base (la torre de vision no se modifica, pero permanece disponible).
- Generacion de respuestas largas: media de unos 28.000 tokens en el conjunto de desarrollo.

## Casos de uso

- Investigacion en argumentacion computacional: el adaptador permite evaluar como el RL con recompensas verificables mejora el razonamiento estructurado sobre teorias ASPIC+, sirviendo como referencia para experimentos comparativos con el modelo base.
- Generacion de explicaciones argumentativas: dado un conjunto de argumentos y ataques, el modelo puede producir cadenas de razonamiento que justifiquen si un argumento esta justificado o derrotado bajo semantica grounded, util en sistemas de argumentacion asistida.
- Formacion en logica y derecho: el modelo puede ayudar a formalizar teorias de argumentacion a partir de descripciones en lenguaje natural y a diagnosticar por que un argumento resulta derrotado, con aplicaciones en docencia de razonamiento juridico.
- Construccion de sistemas de debate automatizado: el adaptador puede generar contraargumentos y evaluar defensas en entornos de debate estructurado, aprovechando sus mejoras en tareas de contraargumentacion (de 0,29 a 0,72-0,78).
- Verificacion de formalizaciones: la tarea de formalizacion y perturbacion permite comprobar si una teoria ASPIC+ esta bien construida, con recompensa parcial por fraccion correcta que orienta la correccion.
- Pipeline de evaluacion de agentes argumentativos: el adaptador puede integrarse en un banco de pruebas que mida la robustez de agentes ante ataques y defensas, usando el conjunto de desarrollo de 96 problemas como referencia.
- Servicio de inferencia con vLLM: al ser un adaptador LoRA, puede servirse junto al modelo base con `--enable-lora --max-lora-rank 64`, permitiendo comparar el modelo base y el adaptado en el mismo despliegue.

## Benchmarks y rendimiento

Tasa de exito en un conjunto de desarrollo reservado de 96 problemas ArgGYM (8 por tarea, niveles 1-8), con 8 muestras por problema y hasta 65.536 tokens de salida:

| Checkpoint | Exito en desarrollo |
|---|---|
| Qwen3.5-4B (base) | 0,309 |
| Paso 20 | 0,418 |
| Paso 40 | 0,447 |
| Paso 60 | 0,527 |
| Paso 80 | 0,569 |
| Paso 100 (este checkpoint) | 0,539 |

La mejora sobre el modelo base es de +0,23 (intervalo de confianza del 95% por bootstrap pareado: +0,18 a +0,29). El maximo en desarrollo se alcanzo en el paso 80; la caida del paso 80 al 100 (-0,03; IC -0,07 a +0,00) esta dentro del ruido. Por tarea, las mayores ganancias en el paso 80 se dan en ataque (0,25 a 0,91), ataque/defensa (0,33 a 0,86), defensa (0,30 a 0,78) y ambas tareas de contraargumentacion (aproximadamente 0,29 a 0,72-0,78). Las consultas de semantica (0,14 a 0,34) y la formalizacion (0,12 a 0,28) mejoran; la construccion de preferencias, el diagnostico de derrotas y las cadenas de afirmaciones no se mueven, y la perturbacion se mantiene baja (0,12).

No se han publicado resultados en el conjunto de test en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa unos 0,5 GB en fp32; el modelo base de 4B en bfloat16 requiere aproximadamente 8 GB, y en cuantizacion de 4 bits unos 2,5-3 GB. La VRAM total debe sumar base y adaptador.
- GPU recomendadas: A100, H100 o L40S para servir con vLLM y soporte de LoRA; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para el base en bf16 con margen para el adaptador y contexto largo.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso GPUs de 12 GB si se cuantiza el base a 4 bits, aunque el presupuesto de salida de 40k-65k tokens exige gestionar cuidadosamente la memoria de la cache KV.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 64`; transformers con `PeftModel.from_pretrained`; llama.cpp y Ollama requeririan fusionar el adaptador en el base antes de convertir a GGUF, ya que no cargan adaptadores PEFT directamente.
- Latencia y throughput: no disponibles. La generacion es intensiva en tokens (media de unos 28.000 tokens de salida en desarrollo), por lo que el throughput efectivo sera bajo en terminos de peticiones por segundo y conviene planificar presupuesto de tokens amplio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ArgGYM (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-ArgGYM-GRPO-step100-LoRA | 4B (base) + LoRA | No disponible | 0,539 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4B | No disponible | 0,309 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-ArgGYM-GRPO-step60-LoRA | 4B (base) + LoRA | No disponible | 0,527 | Apache 2.0 | Hugging Face |

No se dispone de datos de otros adaptadores o modelos comparables en la misma tarea de argumentacion formal en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado resultados en el conjunto de test; todas las cifras son de desarrollo.
- El entrenamiento continua desde este checkpoint, por lo que un checkpoint posterior puede reemplazarlo.
- El conjunto de desarrollo es pequeno (96 problemas), por lo que las cifras por tarea tienen ruido de aproximadamente ±0,1.
- El modelo se entreno unicamente en ArgGYM; su comportamiento en otras tareas no se ha evaluado y no debe asumirse transferencia fuera de la argumentacion formal.
- Las respuestas son largas (media de unos 28.000 tokens en desarrollo), por lo que se debe reservar un presupuesto de salida de al menos 40.000-65.000 tokens; un truncamiento en el tope de entrenamiento produce recompensa cero.
- Es imprescindible muestrear con los ajustes recomendados (temperatura 1.0, top-p 0.95, top-k 20, presence penalty 1.5 y thinking activado); otros ajustes pueden degradar el rendimiento.
- Riesgo de alucinacion en la formalizacion y en el diagnostico de derrotas, tareas con tasas de exito bajas (0,28 y sin mejora respectivamente).
- La licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base Qwen3.5-4B debe verificarse por separado para confirmar compatibilidad.
- El adaptador no modifica la torre de vision; las capacidades multimodales no se han entrenado ni evaluado en esta especializacion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/bdsaglam/Qwen3.5-4B-ArgGYM-GRPO-step100-LoRA
- Checkpoint anterior (paso 60): https://huggingface.co/bdsaglam/Qwen3.5-4B-ArgGYM-GRPO-step60-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Libreria verl: https://github.com/volcengine/verl
