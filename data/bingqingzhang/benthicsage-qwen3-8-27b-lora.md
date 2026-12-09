# bingqingzhang/BenthicSage-Qwen3.8-27B-LoRA

## Resumen

BenthicSage Qwen3.8-27B es un adaptador LoRA de tipo vision-language desarrollado por bingqingzhang que especializa el modelo base Qwen/Qwen3.8-27B en el analisis de imagenes bentonicas de arrecifes de coral. Resuelve un problema concreto: los modelos vision-language de proposito general no han aprendido el esquema de clasificacion CATAMI v1.4, el estandar utilizado en monitorizacion marina, por lo que sin entrenamiento especifico apenas devuelven rutas de etiquetas validas en tareas como cobertura bentonica, identificacion de habitat o forma coralina.

El adaptador se entrena sobre el split de entrenamiento de Benthic-VLBench, un benchmark alineado con CATAMI que cubre seis tareas de monitorizacion bentonica: identificacion de habitat, cobertura bentonica, ocurrencia de organismos, deteccion de fauna, salud coralina e identificacion de corales. El repositorio contiene unicamente el adaptador LoRA (0,3 GB); los pesos fusionados solo se publican para la variante Qwen3.5-9B.

Es relevante para investigadores en ecologia marina y para equipos que construyen pipelines de analisis de imagenes de transectos submarinos, porque demuestra que un ajuste LoRA de rango 16 sobre un modelo de 27B puede elevar la precision en tareas CATAMI desde valores cercanos a cero (modelo base zero-shot) hasta el 80 % en identificacion de habitat o el 84 % de macro-F1 en estado de salud coralina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer vision-language Qwen/Qwen3.8-27B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 10.240 tokens en entrenamiento (secuencias de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); fusionables a safetensors del modelo base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.8-27B, un modelo vision-language con encoder de vision y modelo de lenguaje. El entrenamiento usa LoRA de rango 16, alpha 32 y dropout 0,05, aplicado a todas las capas lineales del modelo de lenguaje y del encoder de vision, manteniendo el proyector congelado. Se realizan 3 epocas con tasa de aprendizaje 1e-4, schedule coseno, 3 % de warm-up, batch global de 32 sobre 4 GPUs, precision bf16 y semilla 42, usando el framework LLaMA-Factory con la configuracion `configs/train/vlb_q38_27b.yaml`.

Los datos de entrenamiento son el split de entrenamiento de Benthic-VLBench: 42.526 peticiones que incluyen solicitudes de cobertura bentonica y peticiones agrupadas de multiples preguntas. Las imagenes se reducen a un maximo de 524.288 pixeles y las secuencias llegan hasta 10.240 tokens, con el modo de razonamiento (thinking) desactivado. No se menciona en la informacion disponible el uso de RLHF o DPO; el ajuste es supervisado sobre pares imagen-pregunta-respuesta con etiquetas CATAMI.

## Capacidades

- Generacion de texto e imagen-texto a texto (pipeline image-text-to-text) sobre imagenes de fondo marino.
- Identificacion de habitat bentonico segun el esquema CATAMI v1.4.
- Estimacion de cobertura bentonica a nivel mayor y fino.
- Deteccion de ocurrencia de organismos y deteccion de fauna con recuento.
- Evaluacion de salud coralina (estado de salud y forma coralina).
- Identificacion de genero de coral.
- Respuesta a peticiones de un solo turno de usuario con la imagen primero y el texto de la peticion despues.
- Decodificacion greedy con thinking desactivado en el uso recomendado.
- Capacidades generales heredadas del modelo base Qwen3.8-27B (no detalladas en la informacion disponible).
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Monitorizacion de arrecifes a escala: procesar lotes de imagenes de transectos submarinos y obtener etiquetas CATAMI de habitat y cobertura bentonica de forma automatica, reduciendo el trabajo manual de anotacion.
- Evaluacion de salud coralina: clasificar el estado de salud y la forma de colonias de coral en imagenes de campo para detectar episodios de blanqueamiento o enfermedad con macro-F1 de 0,839 en estado de salud.
- Inventario de biodiversidad bentonica: detectar ocurrencia de organismos y contar fauna en cuadrantes, con un MAE de recuento de 0,621, para estudios de abundancia relativa.
- Identificacion taxonomica asistida: preidentificar generos de coral (precision de 0,674) como paso previo a la revision por taxonomos expertos.
- Construccion de datasets etiquetados: usar el modelo para preanotar imagenes nuevas y acelerar la creacion de conjuntos de entrenamiento alineados con CATAMI.
- Investigacion reproducible en ecologia marina: servir el modelo fusionado con vLLM (segun el repositorio de codigo) para replicar los resultados del benchmark Benthic-VLBench en entornos de laboratorio.
- Integracion en pipelines de ciencia ciudadana: clasificar imagenes aportadas por voluntarios y filtrar las que requieren revision experta.

## Benchmarks y rendimiento

Resultados en el split de test de Benthic-VLBench (estimaciones puntuales con intervalos bootstrap del 95 %, 10.000 remuestreos). Z0 es el modelo base sin ajustar con las mismas peticiones y sin la lista de etiquetas CATAMI.

| Tarea | Metrica | BenthicSage | Base zero-shot (Z0) |
|---|---|---|---|
| Identificacion de habitat | accuracy | 0,803 [0,767; 0,839] | 0,021 [0,009; 0,035] |
| Identificacion de habitat | macro-F1 | 0,815 [0,770; 0,854] | 0,049 [0,016; 0,093] |
| Cobertura bentonica | accuracy nivel mayor | 0,795 [0,766; 0,825] | 0,004 [0,000; 0,013] |
| Cobertura bentonica | accuracy nivel fino | 0,488 [0,412; 0,566] | 0,000 [0,000; 0,000] |
| Cobertura bentonica | macro-F1 nivel mayor | 0,482 [0,442; 0,518] | 0,002 [0,000; 0,007] |
| Cobertura bentonica | macro-F1 nivel fino | 0,324 [0,276; 0,365] | 0,000 [0,000; 0,000] |
| Ocurrencia de organismos | balanced accuracy | 0,842 [0,805; 0,877] | 0,714 [0,677; 0,750] |
| Ocurrencia de organismos | macro-F1 | 0,831 [0,773; 0,862] | 0,641 [0,576; 0,698] |
| Deteccion de fauna | F1 a IoU 0,5 | 0,239 [0,180; 0,311] | 0,148 [0,093; 0,210] |
| Deteccion de fauna | MAE de recuento (menor es mejor) | 0,621 [0,479; 0,787] | 0,940 [0,742; 1,179] |
| Salud coralina | macro-F1 estado de salud | 0,839 [0,802; 0,868] | 0,243 [0,210; 0,273] |
| Salud coralina | accuracy de forma | 0,846 [0,792; 0,895] | 0,027 [0,005; 0,055] |
| Identificacion de coral | accuracy de genero | 0,674 [0,597; 0,748] | 0,306 [0,230; 0,386] |
| Identificacion de coral | macro-F1 de genero | 0,579 [0,491; 0,662] | 0,178 [0,116; 0,242] |

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB, pero la inferencia requiere el modelo base Qwen3.8-27B fusionado con el adaptador.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende de la cuantizacion del modelo base de 27B.
- GPU recomendadas: no disponible en la informacion proporcionada. El entrenamiento se realizo con 4 GPUs en bf16.
- Cabe en GPU de consumo: no disponible; no se especifica cuantizacion soportada.
- Despliegue: vLLM, segun el script `scripts/serve_vllm.sh` del repositorio de codigo, con 2 GPUs como ejemplo de invocacion. La fusion del adaptador se realiza con LLaMA-Factory en una version fijada.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Nota: los pesos fusionados solo se publican para la variante Qwen3.5-9B (bingqingzhang/BenthicSage-Qwen3.5-9B).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BenthicSage Qwen3.8-27B (este) | 27B (base) + LoRA r16 | 10.240 tokens en entrenamiento | Vision-language bentonico CATAMI | apache-2.0 | Adaptador LoRA en HF |
| BenthicSage Qwen3.5-9B | 9B (base) | no disponible | Vision-language bentonico CATAMI | apache-2.0 | Pesos fusionados en HF |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | Vision-language general | apache-2.0 | Pesos completos en HF |
| Otros modelos de la coleccion BenthicSage | no disponible | no disponible | Vision-language bentonico CATAMI | apache-2.0 | En la coleccion de HF |

La model card menciona cuatro modelos BenthicSage y sus bases zero-shot en la figura de resultados, pero no detalla sus nombres ni especificaciones en el texto disponible.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en imagenes bentonicas y el esquema CATAMI v1.4; su rendimiento fuera de ese dominio no esta documentado.
- Solo soporta ingles segun la model card.
- La deteccion de fauna es la tarea mas debil: F1 de 0,239 a IoU 0,5, lo que limita su uso para recuento fiable sin revision humana.
- La cobertura bentonica a nivel fino tiene una precision de 0,488 y un macro-F1 de 0,324; no es adecuada para clasificacion fina sin supervision experta.
- El modelo base zero-shot apenas devuelve rutas CATAMI validas, lo que confirma que el conocimiento del esquema proviene del ajuste y no debe asumirse en modelos genericos.
- Riesgo de alucinacion de etiquetas CATAMI fuera de la distribucion de entrenamiento; no se documentan tasas de error especificas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia apache-2.0 para el adaptador y el modelo base, pero los datos de entrenamiento conservan sus propias licencias (ver la dataset card); conviene revisarlas antes de uso comercial.
- El uso recomendado es de un solo turno con decodificacion greedy y thinking desactivado; no se documenta comportamiento en conversaciones multi-turno.
- Para servir el modelo es necesario fusionar el adaptador con LLaMA-Factory en una version fijada, lo que anade complejidad al despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bingqingzhang/BenthicSage-Qwen3.8-27B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Pesos fusionados Qwen3.5-9B: https://huggingface.co/bingqingzhang/BenthicSage-Qwen3.5-9B
- Dataset Benthic-VLBench: https://huggingface.co/datasets/bingqingzhang/Benthic-VLBench
- Codigo: https://github.com/bingqingzhang/BenthicSage
- Coleccion BenthicSage: https://huggingface.co/collections/bingqingzhang/benthicsage-6b13726ddf931a582625944a
- Paper: pendiente de enlace (titulo: *CATAMI-aligned benchmark and vision-language foundation models for benthic image analysis*)
