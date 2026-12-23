# bingqingzhang/BenthicSage-Qwen3.5-4B-LoRA

## Resumen

BenthicSage Qwen3.5-4B es un adaptador LoRA sobre el modelo vision-language Qwen/Qwen3.5-4B, publicado por bingqingzhang en colaboración con CSIRO-PhysicalAI. Está especializado en análisis de imágenes bentónicas marinas (arrecifes de coral y fondos marinos) siguiendo el esquema de clasificación CATAMI v1.4, y se entrena sobre el split de entrenamiento del benchmark Benthic-VLBench, que cubre seis tareas de monitorización: identificación de hábitat, cobertura bentónica, presencia de organismos, detección de fauna, salud coralina e identificación de corales.

El problema que resuelve es concreto: los modelos vision-language generalistas actuales no han aprendido CATAMI y, sin ajuste, devuelven rutas de etiquetas válidas en muy rara ocasión (accuracy de 0,009 en identificación de hábitat y 0,000 en cobertura bentónica en modo zero-shot). El adaptador eleva esas cifras a 0,818 y 0,801 respectivamente, lo que lo convierte en una herramienta práctica para ecología marina y monitorización de arrecifes.

El repositorio contiene únicamente el adaptador LoRA (0,2 GB), no los pesos fusionados; para Qwen3.5-9B sí se publican pesos fusionados en el repositorio CSIRO-PhysicalAI/BenthicSage-Qwen3.5-9B. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen/Qwen3.5-4B (vision-language transformer) con adaptador LoRA (rank 16, alpha 32, dropout 0,05) sobre todas las capas lineales del LM y del codificador visual; proyector congelado |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0,2 GB; los parametros del modelo base no se detallan en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Secuencias de entrenamiento de hasta 10.240 tokens; la ventana de contexto del modelo base no se especifica en la informacion disponible |
| Tipos de cuantizacion | No disponible (el autor no documenta cuantizaciones; al ser un adaptador PEFT en safetensors, la cuantizacion depende del despliegue del modelo fusionado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un modelo vision-language que procesa una imagen y una peticion de texto en un unico turno de usuario (imagen primero, texto despues). El entrenamiento se realizo con LLaMA-Factory (configuracion `configs/train/vlb_q35_4b.yaml`), aplicando LoRA de rank 16, alpha 32 y dropout 0,05 sobre todas las capas lineales del modelo de lenguaje y del codificador visual, manteniendo congelado el proyector multimodal.

Los datos de entrenamiento son el split de entrenamiento de Benthic-VLBench: 42.526 peticiones que incluyen peticiones de cobertura bentonica y peticiones agrupadas con multiples preguntas. Se optimizo durante 3 epocas con learning rate 1e-4, schedule coseno, 3% de warm-up, batch global de 32 en 2 GPU, precision bf16 y semilla 42. Las imagenes se reducen a un maximo de 524.288 pixeles y las secuencias llegan hasta 10.240 tokens, con el modo de razonamiento (thinking) desactivado. La decodificacion recomendada es greedy y con thinking off. No se documenta el uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto e interpretacion de imagenes en un pipeline image-text-to-text.
- Clasificacion de habitat bentonico segun el esquema CATAMI v1.4.
- Estimacion de cobertura bentonica en dos niveles de granularidad (mayor y fino).
- Deteccion de presencia de organismos (occurrence) con balanced accuracy de 0,876.
- Deteccion de fauna con localizacion (F1 a IoU 0,5 de 0,353) y recuento (MAE de 0,578).
- Evaluacion de salud coralina (estado de salud y forma) con macro-F1 de 0,864 en estado de salud.
- Identificacion de genero de coral con accuracy de 0,646.
- Respuestas estructuradas como rutas de etiquetas CATAMI.
- Soporte de conversacion de un turno con imagen y texto; no se documenta tool calling, function calling ni capacidades de agente multi-paso.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Monitorizacion de arrecifes de coral a gran escala: el modelo clasifica imagenes de transectos y devuelve etiquetas CATAMI de habitat y cobertura, lo que permite procesar lotes de imagenes de campanas de buceo o vehiculos submarinos sin anotacion manual.
- Evaluacion de salud coralina en programas de conservacion: con macro-F1 de 0,864 en estado de salud y accuracy de 0,873 en forma, sirve para priorizar zonas con signos de blanqueamiento o enfermedad a partir de fotografias de campo.
- Inventario de fauna bentonica: la deteccion con F1 de 0,353 y MAE de recuento de 0,578 permite generar recuentos preliminares de organismos en imagenes, utiles como primera pasada antes de revision humana.
- Identificacion taxonomica asistida de corales: la accuracy de 0,646 en genero permite preetiquetar imagenes en bases de datos de biodiversidad y reducir el tiempo de taxonomos en la revision.
- Analisis de cobertura bentonica para informes de impacto ambiental: la accuracy de 0,801 en nivel mayor y 0,457 en nivel fino ofrece estimaciones cuantitativas de cobertura que alimentan informes regulatorios, con revision humana en el nivel fino.
- Generacion de datasets etiquetados para entrenamiento: el modelo puede usarse para preanotar grandes volumenes de imagenes bentonicas con etiquetas CATAMI, acelerando la creacion de conjuntos de datos supervisados.
- Integracion en pipelines de investigacion reproducibles: al servirse con vLLM tras fusionar el adaptador, puede desplegarse como servicio de inferencia en estaciones de trabajo con GPU para procesar archivos de imagen de campanas oceanograficas.

## Benchmarks y rendimiento

Resultados en el split de test de Benthic-VLBench (estimaciones puntuales con intervalos bootstrap del 95%, 10.000 remuestreos; Z0 es el modelo base sin ajuste con las mismas peticiones y sin la lista de etiquetas CATAMI):

| Tarea | Metrica | BenthicSage | Base zero-shot (Z0) |
|---|---|---|---|
| Identificacion de habitat | accuracy | 0,818 [0,783; 0,852] | 0,009 [0,002; 0,018] |
| Identificacion de habitat | macro-F1 | 0,820 [0,775; 0,859] | 0,013 [0,003; 0,027] |
| Cobertura bentonica | accuracy, nivel mayor | 0,801 [0,767; 0,835] | 0,000 [0,000; 0,000] |
| Cobertura bentonica | accuracy, nivel fino | 0,457 [0,388; 0,536] | 0,000 [0,000; 0,000] |
| Cobertura bentonica | macro-F1, nivel mayor | 0,518 [0,475; 0,555] | 0,000 [0,000; 0,000] |
| Cobertura bentonica | macro-F1, nivel fino | 0,320 [0,287; 0,361] | 0,000 [0,000; 0,000] |
| Presencia de organismos | balanced accuracy | 0,876 [0,843; 0,907] | 0,698 [0,657; 0,737] |
| Presencia de organismos | macro-F1 | 0,873 [0,813; 0,903] | 0,659 [0,585; 0,710] |
| Deteccion de fauna | F1 a IoU 0,5 | 0,353 [0,285; 0,431] | 0,196 [0,136; 0,271] |
| Deteccion de fauna | count MAE (menor es mejor) | 0,578 [0,435; 0,745] | 0,967 [0,761; 1,210] |
| Salud coralina | macro-F1 estado de salud | 0,864 [0,829; 0,893] | 0,228 [0,193; 0,261] |
| Salud coralina | accuracy de forma | 0,873 [0,824; 0,917] | 0,009 [0,000; 0,023] |
| Identificacion de corales | accuracy de genero | 0,646 [0,565; 0,725] | 0,208 [0,142; 0,279] |
| Identificacion de corales | macro-F1 de genero | 0,565 [0,472; 0,654] | 0,156 [0,101; 0,208] |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador LoRA ocupa 0,2 GB, pero la inferencia requiere fusionarlo con Qwen/Qwen3.5-4B; el consumo dependera del modelo base y de la precision/cuantizacion empleada.
- GPU recomendadas: no especificadas por el autor. El entrenamiento se realizo con 2 GPU en bf16 (modelo no indicado).
- Cabe en GPU de consumo: no confirmado en la informacion disponible; depende del modelo base fusionado.
- Opciones de despliegue: el autor documenta fusion del adaptador con LLaMA-Factory (version fijada) y servicio con vLLM (`scripts/serve_vllm.sh`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Restricciones de entrada: imagenes reducidas a un maximo de 524.288 pixeles, secuencias de hasta 10.240 tokens, decodificacion greedy y thinking desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BenthicSage Qwen3.5-4B LoRA (este) | Adaptador sobre Qwen3.5-4B | Secuencias de hasta 10.240 tokens en entrenamiento | Vision-language especializado en CATAMI | Apache-2.0 | Adaptador en Hugging Face; pesos fusionados solo para la variante de 9B |
| CSIRO-PhysicalAI/BenthicSage-Qwen3.5-9B | Base de 9B con fusion | No disponible | Vision-language especializado en CATAMI | Apache-2.0 (segun modelo base) | Pesos fusionados publicados |
| Qwen/Qwen3.5-4B (zero-shot) | 4B (segun nombre) | No disponible | Vision-language generalista | Apache-2.0 | Publico en Hugging Face |
| Otros modelos CATAMI | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo base zero-shot obtiene puntuaciones cercanas a cero en las tareas que requieren rutas CATAMI validas, lo que demuestra que el ajuste LoRA aporta la mayor parte de la capacidad especifica de dominio.

## Limitaciones y advertencias

- Riesgo de alucinacion en rutas CATAMI: aunque el ajuste reduce drasticamente las respuestas invalidas, el modelo puede generar etiquetas plausibles pero incorrectas, especialmente en el nivel fino de cobertura bentonica (accuracy de 0,457).
- Rendimiento moderado en deteccion de fauna (F1 de 0,353 a IoU 0,5) e identificacion de genero de coral (accuracy de 0,646): no es adecuado como unica fuente de verdad en estas tareas sin revision humana.
- Sesgos conocidos: no documentados en la informacion proporcionada; el rendimiento depende de la distribucion de sitios e imagenes de Benthic-VLBench.
- Limitacion de idioma: solo ingles.
- Restriccion de licencia: el adaptador es Apache-2.0, pero los datos de entrenamiento conservan sus propias licencias (ver la dataset card); el uso comercial debe verificar ambas.
- Caveats de produccion: requiere fusionar el adaptador con el modelo base mediante LLaMA-Factory (version fijada) antes de servir con vLLM; la decodificacion debe ser greedy y con thinking desactivado; las imagenes deben reducirse a 524.288 pixeles y las secuencias no deben superar 10.240 tokens.
- No hay soporte documentado de tool calling, agentes multi-paso ni otros idiomas.
- Los pesos fusionados para la variante de 4B no estan publicados en este repositorio; solo se ofrece el adaptador LoRA.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/bingqingzhang/BenthicSage-Qwen3.5-4B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (arXiv:2612.23650): https://arxiv.org/abs/2612.23650
- Pagina del proyecto: https://bingqingzhang.github.io/BenthicSage/
- Repositorio de codigo: https://github.com/bingqingzhang/BenthicSage
- Dataset Benthic-VLBench: https://huggingface.co/datasets/CSIRO-PhysicalAI/Benthic-VLBench
- Coleccion de modelos BenthicSage: https://huggingface.co/collections/CSIRO-PhysicalAI/benthicsage-6b1f75e509012bdd9f60c03d
- Pesos fusionados Qwen3.5-9B: https://huggingface.co/CSIRO-PhysicalAI/BenthicSage-Qwen3.5-9B
