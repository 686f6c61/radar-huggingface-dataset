# bingqingzhang/BenthicSage-Qwen3.5-4B-LoRA

## Resumen

BenthicSage Qwen3.5-4B es un adaptador LoRA sobre el modelo vision-lenguaje Qwen/Qwen3.5-4B, desarrollado por bingqingzhang y ajustado especificamente para el analisis de imagenes bentonicas de arrecifes de coral. El modelo resuelve el problema de que los modelos vision-lenguaje generalistas no han aprendido el esquema de clasificacion CATAMI v1.4, el estandar australiano para monitorizacion bentonica, y por tanto rara vez devuelven rutas CATAMI validas sin entrenamiento especifico.

El adaptador se entrena sobre el split de entrenamiento de Benthic-VLBench, un benchmark alineado con CATAMI compuesto por seis tareas de monitorizacion: identificacion de habitat, cobertura bentonica, ocurrencia de organismos, deteccion de fauna, salud de corales e identificacion de corales. El repositorio contiene unicamente el adaptador LoRA (0,2 GB); los pesos fusionados solo se publican para la variante de 9B.

Es relevante para investigadores en ecologia marina y para quienes construyen pipelines de analisis de imagenes de transectos submarinos, ya que sustituye anotacion manual especializada por inferencia automatizada con etiquetas estandarizadas. La licencia es Apache-2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer vision-lenguaje (base Qwen/Qwen3.5-4B) |
| Parametros totales | 4B en el modelo base; el adaptador LoRA es de rango 16 (tamano de repo 0,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | secuencias de entrenamiento de hasta 10.240 tokens |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del modelo fusionado) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un modelo vision-lenguaje con encoder visual y modelo de lenguaje. El ajuste emplea LoRA de rango 16, alpha 32 y dropout 0,05, aplicado a todas las capas lineales del modelo de lenguaje y del encoder visual, manteniendo congelado el proyector. El entrenamiento se realizo con LLaMA-Factory (configuracion `configs/train/vlb_q35_4b.yaml`), durante 3 epocas, con learning rate 1e-4, schedule coseno, 3% de warm-up, batch global de 32 sobre 2 GPUs, precision bf16 y semilla 42.

Los datos de entrenamiento son el split de entrenamiento de Benthic-VLBench: 42.526 peticiones que incluyen peticiones de cobertura bentonica y peticiones agrupadas de multiples preguntas. Las imagenes se reducen a un maximo de 524.288 pixeles y las secuencias llegan hasta 10.240 tokens, con el modo de razonamiento (thinking) desactivado. Las respuestas son etiquetas del esquema CATAMI v1.4. No se documenta en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Generacion de texto e inferencia vision-lenguaje sobre imagenes de transectos bentonicos.
- Identificacion de habitat con etiquetas CATAMI.
- Estimacion de cobertura bentonica a nivel mayor y fino.
- Deteccion de ocurrencia de organismos y deteccion de fauna con localizacion (F1 a IoU 0,5 y MAE de conteo).
- Evaluacion de salud de corales (estado de salud y forma).
- Identificacion de genero de coral.
- Respuesta a peticiones de un unico turno de usuario con la imagen primero y el texto de la peticion despues.
- Decodificacion greedy con modo thinking desactivado.
- No se documenta soporte de tool calling, function calling ni capacidades de agente multi-paso en la informacion disponible.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Monitorizacion de arrecifes a escala: procesar lotes de imagenes de transectos y obtener etiquetas CATAMI de habitat y cobertura sin anotacion manual, reduciendo el coste de campanas de muestreo repetidas.
- Evaluacion de cobertura bentonica: estimar la proporcion de sustrato y categorias mayores y finas para informes de estado de salud del arrecife, con la ventaja de devolver rutas CATAMI validas frente al modelo base.
- Deteccion y conteo de fauna bentonica: localizar organismos en la imagen y obtener conteos, util para indices de abundancia en estudios de biodiversidad.
- Diagnostico de salud coralina: clasificar estados de salud y forma de colonias para detectar signos de blanqueamiento o enfermedad en programas de seguimiento.
- Identificacion taxonomica asistida: sugerir genero de coral para priorizar la revision de expertos, acelerando el triaje de imagenes en laboratorio.
- Investigacion reproducible en ecologia marina: servir como linea base alineada con CATAMI en experimentos de vision-lenguaje, dado que el benchmark y el codigo son publicos.
- Integracion en pipelines de analisis: desplegar el modelo fusionado con vLLM y encadenar la inferencia con herramientas de gestion de datos de imagenes submarinas.

## Benchmarks y rendimiento

Resultados en el split de test de Benthic-VLBench (estimaciones puntuales con intervalos bootstrap del 95%; Z0 es el modelo base sin ajuste con las mismas peticiones y sin la lista de etiquetas CATAMI):

| Tarea | Metrica | BenthicSage | Base zero-shot (Z0) |
|---|---|---|---|
| Identificacion de habitat | accuracy | 0,818 [0,783; 0,852] | 0,009 [0,002; 0,018] |
| Identificacion de habitat | macro-F1 | 0,820 [0,775; 0,859] | 0,013 [0,003; 0,027] |
| Cobertura bentonica | accuracy, nivel mayor | 0,801 [0,767; 0,835] | 0,000 [0,000; 0,000] |
| Cobertura bentonica | accuracy, nivel fino | 0,457 [0,388; 0,536] | 0,000 [0,000; 0,000] |
| Cobertura bentonica | macro-F1, nivel mayor | 0,518 [0,475; 0,555] | 0,000 [0,000; 0,000] |
| Cobertura bentonica | macro-F1, nivel fino | 0,320 [0,287; 0,361] | 0,000 [0,000; 0,000] |
| Ocurrencia de organismos | balanced accuracy | 0,876 [0,843; 0,907] | 0,698 [0,657; 0,737] |
| Ocurrencia de organismos | macro-F1 | 0,873 [0,813; 0,903] | 0,659 [0,585; 0,710] |
| Deteccion de fauna | F1 a IoU 0,5 | 0,353 [0,285; 0,431] | 0,196 [0,136; 0,271] |
| Deteccion de fauna | MAE de conteo (menor es mejor) | 0,578 [0,435; 0,745] | 0,967 [0,761; 1,210] |
| Salud de corales | macro-F1 de estado de salud | 0,864 [0,829; 0,893] | 0,228 [0,193; 0,261] |
| Salud de corales | accuracy de forma | 0,873 [0,824; 0,917] | 0,009 [0,000; 0,023] |
| Identificacion de corales | accuracy de genero | 0,646 [0,565; 0,725] | 0,208 [0,142; 0,279] |
| Identificacion de corales | macro-F1 de genero | 0,565 [0,472; 0,654] | 0,156 [0,101; 0,208] |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base de 4B en bf16 requiere del orden de 8-10 GB de VRAM, y en cuantizacion de 4 bits puede situarse en torno a 3-4 GB, aunque estas cifras son estimaciones y no estan publicadas en la informacion disponible.
- GPU recomendadas: el entrenamiento se realizo sobre 2 GPUs con bf16; para inferencia se recomienda una GPU con al menos 16 GB de VRAM (por ejemplo, RTX 4090, A100 o H100) para servir el modelo fusionado con vLLM.
- Cabe en GPU de consumo: si, en tarjetas con suficiente VRAM para el modelo base de 4B; no se detalla el minimo exacto.
- Opciones de despliegue: vLLM (documentado en el repositorio mediante `scripts/serve_vllm.sh`); el adaptador debe fusionarse primero en el modelo base con LLaMA-Factory (version fijada en el repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BenthicSage Qwen3.5-4B (LoRA) | 4B base | hasta 10.240 tokens en entrenamiento | Vision-lenguaje ajustado a CATAMI | Apache-2.0 | Adaptador LoRA; pesos fusionados solo para la variante de 9B |
| BenthicSage Qwen3.5-9B | 9B base | no disponible | Vision-lenguaje ajustado a CATAMI | Apache-2.0 | Pesos fusionados publicados |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Vision-lenguaje generalista | Apache-2.0 | Publico |

No se dispone de datos comparativos con otros modelos especializados en analisis bentonico en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta ajustado exclusivamente al esquema CATAMI v1.4 y al dominio de imagenes bentonicas; su uso fuera de ese dominio no esta validado.
- Riesgo de alucinacion de etiquetas: aunque el ajuste reduce drasticamente las respuestas fuera de CATAMI, no se garantiza que toda salida sea una ruta valida.
- Rendimiento limitado en tareas finas: la cobertura bentonica a nivel fino alcanza solo 0,457 de accuracy y 0,320 de macro-F1, y la deteccion de fauna obtiene un F1 de 0,353 a IoU 0,5, lo que indica margen de mejora en localizacion.
- Idioma: solo se documenta soporte de ingles.
- Contexto: las secuencias de entrenamiento llegan a 10.240 tokens; no se especifica la ventana de contexto maxima efectiva del modelo fusionado.
- El adaptador requiere fusion con el modelo base antes de servir; no es desplegable de forma autonoma.
- La licencia Apache-2.0 cubre el modelo, pero los datos de entrenamiento conservan sus propias licencias, que deben revisarse en la ficha del dataset antes de uso comercial.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera del benchmark.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/bingqingzhang/BenthicSage-Qwen3.5-4B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Version fusionada de 9B: https://huggingface.co/bingqingzhang/BenthicSage-Qwen3.5-9B
- Dataset Benthic-VLBench: https://huggingface.co/datasets/bingqingzhang/Benthic-VLBench
- Codigo: https://github.com/bingqingzhang/BenthicSage
- Coleccion de modelos BenthicSage: https://huggingface.co/collections/bingqingzhang/benthicsage-6b13726ddf931a582625944a
- Paper: pendiente de publicacion (enlace por confirmar)
