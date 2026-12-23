# bingqingzhang/BenthicSage-InternVL3.5-8B-LoRA

## Resumen

BenthicSage InternVL3.5-8B es un adaptador LoRA sobre el modelo vision-language OpenGVLab/InternVL3_5-8B-HF, especializado en analisis de imagenes bentonicas de arrecifes de coral. Lo desarrolla bingqingzhang en el marco del proyecto BenthicSage (vinculado a CSIRO-PhysicalAI), y resuelve un problema muy concreto: los modelos vision-language generales no conocen el esquema de clasificacion CATAMI v1.4, por lo que sus respuestas sobre habitats, cobertura bentonica o salud coralina son practicamente invalidas sin ajuste previo.

El adaptador se entrena sobre el split de entrenamiento de Benthic-VLBench (42.526 peticiones) para seis tareas alineadas con CATAMI: identificacion de habitat, cobertura bentonica, presencia de organismos, deteccion de fauna, salud coralina e identificacion de corales. El repositorio contiene solo el adaptador LoRA (0,2 GB); los pesos fusionados solo se publican para la variante Qwen3.5-9B. Su relevancia actual radica en que demuestra que un ajuste LoRA de rango 16 sobre un VLM de 8B puede pasar de precisiones cercanas a cero a valores de 0,66-0,85 en varias tareas de ecologia marina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base InternVL3.5-8B) con adaptador LoRA |
| Parametros totales | No disponible (adaptador LoRA de rango 16; el modelo base es de 8B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 10.240 tokens en entrenamiento; contexto del modelo base no disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del modelo fusionado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre InternVL3.5-8B, un modelo vision-language de tipo transformer con codificador visual y modelo de lenguaje. El ajuste LoRA usa rango 16, alpha 32 y dropout 0,05 sobre todas las capas lineales del modelo de lenguaje y del codificador visual, manteniendo congelado el proyector. El entrenamiento se realizo con LLaMA-Factory durante 3 epocas, con tasa de aprendizaje 1e-4, schedule coseno, 3% de warm-up, batch global de 32 en 2 GPU, precision bf16 y semilla 42. Las imagenes se reducen a un maximo de 524.288 pixeles y las secuencias llegan hasta 10.240 tokens, con el modo de razonamiento desactivado (thinking off).

Los datos provienen del split de entrenamiento de Benthic-VLBench, con 42.526 peticiones que incluyen peticiones de cobertura bentonica y peticiones agrupadas de multiples preguntas. Las respuestas son etiquetas del esquema CATAMI v1.4. En despliegue, el modelo base se sirve con la plantilla de chat `intern_vl_nosystem` (sin system prompt por defecto), sin tiling de imagen (`crop_to_patches: false`) y con embeddings no atados; la decodificacion recomendada es greedy.

## Capacidades

- Analisis de imagenes bentonicas con respuestas etiquetadas segun CATAMI v1.4.
- Identificacion de habitat bentonico.
- Estimacion de cobertura bentonica a nivel mayor y fino.
- Deteccion de presencia de organismos.
- Deteccion y conteo de fauna.
- Evaluacion de salud coralina (estado de salud y forma).
- Identificacion de genero de coral.
- Entrada imagen-texto a texto (pipeline image-text-to-text), con una unica turno de usuario: imagen primero y texto de peticion despues.
- Modo thinking desactivado en entrenamiento y en la decodificacion recomendada.
- Sin soporte documentado de tool calling, function calling ni agentes multi-paso.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Monitorizacion de arrecifes de coral: el modelo clasifica imagenes submarinas en categorias CATAMI, lo que permite sustituir o asistir el etiquetado manual en campanas de muestreo con cientos o miles de imagenes.
- Estimacion de cobertura bentonica: a partir de fotogramas de transectos, el adaptador devuelve etiquetas de cobertura a nivel mayor y fino, utiles para calcular porcentajes de sustrato en informes de seguimiento.
- Evaluacion de salud coralina: clasifica el estado de salud y la forma de las colonias, lo que facilita la deteccion temprana de blanqueamiento o enfermedad en programas de vigilancia.
- Identificacion taxonomica de corales: devuelve el genero de coral en imagenes, como apoyo a biologos marinos que necesitan pre-etiquetar conjuntos de datos antes de la revision experta.
- Deteccion de fauna bentonica: localiza y cuenta organismos en imagenes, con un MAE de conteo de 0,870, util para estudios de biodiversidad y abundancia.
- Control de calidad en pipelines de anotacion: el modelo puede actuar como primera pasada sobre imagenes nuevas y marcar casos dudosos para revision humana, aprovechando que el adaptador es ligero (0,2 GB) y se fusiona con el modelo base.
- Investigacion reproducible en ecologia marina: el adaptador y el benchmark Benthic-VLBench permiten comparar modelos vision-language sobre las mismas seis tareas con intervalos bootstrap publicados.

## Benchmarks y rendimiento

Resultados en el split de test de Benthic-VLBench (estimaciones puntuales con intervalos bootstrap del 95%, 10.000 remuestreos). Z0 es el modelo base sin ajuste con las mismas peticiones y sin la lista de etiquetas CATAMI.

| Tarea | Metrica | BenthicSage | Base zero-shot (Z0) |
|---|---|---|---|
| Identificacion de habitat | accuracy | 0,792 [0,755; 0,828] | 0,002 [0,000; 0,007] |
| Identificacion de habitat | macro-F1 | 0,768 [0,710; 0,817] | 0,003 [0,000; 0,011] |
| Cobertura bentonica | accuracy, nivel mayor | 0,740 [0,690; 0,792] | 0,000 [0,000; 0,000] |
| Cobertura bentonica | accuracy, nivel fino | 0,442 [0,378; 0,516] | 0,000 [0,000; 0,000] |
| Cobertura bentonica | macro-F1, nivel mayor | 0,447 [0,399; 0,486] | 0,000 [0,000; 0,000] |
| Cobertura bentonica | macro-F1, nivel fino | 0,270 [0,236; 0,294] | 0,000 [0,000; 0,000] |
| Presencia de organismos | balanced accuracy | 0,842 [0,806; 0,875] | 0,650 [0,608; 0,691] |
| Presencia de organismos | macro-F1 | 0,817 [0,756; 0,849] | 0,622 [0,547; 0,677] |
| Deteccion de fauna | F1 a IoU 0,5 | 0,179 [0,127; 0,238] | 0,067 [0,034; 0,108] |
| Deteccion de fauna | MAE de conteo (menor es mejor) | 0,870 [0,672; 1,104] | 1,046 [0,843; 1,283] |
| Salud coralina | macro-F1 de estado de salud | 0,824 [0,786; 0,855] | 0,161 [0,131; 0,194] |
| Salud coralina | accuracy de forma | 0,846 [0,793; 0,894] | 0,000 [0,000; 0,000] |
| Identificacion de coral | accuracy de genero | 0,660 [0,581; 0,736] | 0,104 [0,057; 0,155] |
| Identificacion de coral | macro-F1 de genero | 0,606 [0,509; 0,689] | 0,101 [0,056; 0,146] |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador ocupa 0,2 GB, pero la inferencia requiere cargar el modelo base InternVL3.5-8B fusionado; en bf16 se situa en el orden de 16-20 GB, aunque el dato no esta publicado en la informacion disponible.
- GPU recomendadas: no disponible. El entrenamiento se realizo con 2 GPU y batch global 32, pero no se especifica el modelo de GPU.
- Cabe en GPU de consumo: no disponible; depende de la cuantizacion del modelo base fusionado.
- Opciones de despliegue: vLLM con el script `scripts/serve_vllm.sh` del repositorio, tras fusionar el adaptador mediante `python -m benthicsage.train export`. El modelo base usa la plantilla `intern_vl_nosystem`, sin tiling de imagen y con embeddings no atados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Benthic-VLBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BenthicSage InternVL3.5-8B (LoRA) | 8B (base) + LoRA r16 | Hasta 10.240 tokens en entrenamiento | Ver tabla de benchmarks | Apache-2.0 | Adaptador LoRA en Hugging Face |
| InternVL3_5-8B-HF (base, zero-shot) | 8B | No disponible | 0,000-0,650 en las tareas evaluadas | Apache-2.0 | Pesos completos en Hugging Face |
| BenthicSage Qwen3.5-9B | 9B (base) | No disponible | No disponible en la informacion proporcionada | No disponible | Pesos fusionados en CSIRO-PhysicalAI/BenthicSage-Qwen3.5-9B |

El resto de modelos de la coleccion BenthicSage y sus resultados comparativos no se detallan en la informacion disponible.

## Limitaciones y advertencias

- El adaptador solo esta entrenado para ingles y para las seis tareas de Benthic-VLBench; fuera de ese dominio no hay garantia de comportamiento.
- La deteccion de fauna tiene un rendimiento bajo (F1 a IoU 0,5 de 0,179), por lo que no es fiable para conteo o localizacion automatica sin revision humana.
- La cobertura bentonica a nivel fino es debil (accuracy 0,442, macro-F1 0,270); debe usarse con cautela en informes de alta resolucion taxonomica.
- Riesgo de alucinacion: el modelo base zero-shot apenas devuelve rutas CATAMI validas, lo que indica que fuera de la distribucion de entrenamiento puede generar etiquetas plausibles pero incorrectas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0, compatible con uso comercial, pero el adaptador depende del modelo base OpenGVLab/InternVL3_5-8B-HF, cuya licencia tambien es Apache-2.0.
- El repositorio solo contiene el adaptador; es obligatorio fusionarlo con el modelo base antes de servir. Los pesos fusionados solo se publican para Qwen3.5-9B.
- El despliegue requiere configuracion especifica: plantilla `intern_vl_nosystem`, `crop_to_patches: false`, embeddings no atados y decodificacion greedy con thinking off.
- Las imagenes se reducen a un maximo de 524.288 pixeles, lo que puede perder detalle en organismos pequenos.
- Los intervalos de confianza son amplios en varias tareas (por ejemplo, F1 de fauna entre 0,127 y 0,238), lo que refleja incertidumbre considerable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bingqingzhang/BenthicSage-InternVL3.5-8B-LoRA
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-8B-HF
- Paper (arXiv:2612.23650): https://arxiv.org/abs/2612.23650
- Pagina del proyecto: https://bingqingzhang.github.io/BenthicSage/
- Repositorio de codigo: https://github.com/bingqingzhang/BenthicSage
- Dataset Benthic-VLBench: https://huggingface.co/datasets/CSIRO-PhysicalAI/Benthic-VLBench
- Coleccion de modelos BenthicSage: https://huggingface.co/collections/CSIRO-PhysicalAI/benthicsage-6b1f75e509012bdd9f60c03d
- Pesos fusionados Qwen3.5-9B: https://huggingface.co/CSIRO-PhysicalAI/BenthicSage-Qwen3.5-9B
