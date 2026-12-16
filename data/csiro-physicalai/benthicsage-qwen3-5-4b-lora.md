# CSIRO-PhysicalAI/BenthicSage-Qwen3.5-4B-LoRA

## Resumen

BenthicSage Qwen3.5-4B es un adaptador LoRA sobre el modelo vision-language Qwen/Qwen3.5-4B, desarrollado por CSIRO-PhysicalAI, especializado en analisis de imagenes bentonicas marinas (arrecifes de coral y fondos marinos). Resuelve un problema muy concreto: los modelos vision-language generalistas no conocen el esquema de clasificacion CATAMI v1.4, el estandar usado en ecologia marina australiana para etiquetar habitat, cobertura bentonica, organismos y salud de corales. Sin ajuste, el modelo base practicamente no devuelve rutas CATAMI validas (accuracy cercana a 0 en varias tareas).

El adaptador se entrena sobre el split de entrenamiento de Benthic-VLBench, un benchmark de seis tareas de monitorizacion bentonica alineadas con CATAMI (42.526 peticiones). Este repositorio contiene unicamente el adaptador LoRA (0,2 GB); los pesos fusionados solo se publican para la variante Qwen3.5-9B. La relevancia actual reside en que demuestra que un ajuste LoRA de rango bajo sobre un VLM de 4B puede llevar el rendimiento en tareas ecologicas especializadas de ~0 a 0,80-0,88 de accuracy, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base Qwen/Qwen3.5-4B) con adaptador LoRA |
| Parametros totales | No disponible (adaptador LoRA de rango 16 sobre el modelo base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 10.240 tokens en entrenamiento; contexto del modelo base no disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base fusionado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere fusion con el modelo base |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32, con dropout 0,05, aplicado a todas las capas lineales del modelo de lenguaje y del codificador de vision; el proyector multimodal permanece congelado. El entrenamiento se realizo con LLaMA-Factory durante 3 epocas, con tasa de aprendizaje 1e-4, schedule coseno, 3% de warm-up, batch global de 32 en 2 GPU, precision bf16 y semilla 42. Las imagenes se reducen a un maximo de 524.288 pixeles y las secuencias llegan hasta 10.240 tokens, con el modo de razonamiento (etiquetas think) desactivado.

Los datos provienen del split de entrenamiento de Benthic-VLBench: 42.526 peticiones que cubren seis tareas de monitorizacion bentonica (identificacion de habitat, cobertura bentonica, presencia de organismos, deteccion de fauna, salud coralina e identificacion de corales), con respuestas etiquetadas segun CATAMI v1.4. El entrenamiento es multi-tarea sobre un unico adaptador, lo que permite que un solo modelo responda a los seis tipos de consulta sin cabeceras especificas por tarea.

## Capacidades

- Analisis de imagenes bentonicas marinas con respuestas estructuradas en el esquema CATAMI v1.4.
- Identificacion de habitat bentonico (accuracy 0,818 en test).
- Estimacion de cobertura bentonica a nivel mayor y fino (accuracy 0,801 y 0,457 respectivamente).
- Deteccion de presencia de organismos (balanced accuracy 0,876).
- Deteccion de fauna con localizacion (F1 a IoU 0,5 de 0,353) y conteo (MAE de 0,578).
- Evaluacion de salud coralina (macro-F1 de estado 0,864; accuracy de forma 0,873).
- Identificacion de genero de coral (accuracy 0,646; macro-F1 0,565).
- Entrada multimodal imagen-texto en un unico turno de usuario, con la imagen primero.
- Decodificacion greedy con modo de razonamiento desactivado (etiquetas think off).
- Capacidad conversacional heredada del modelo base Qwen3.5-4B, aunque el ajuste esta orientado a consultas de un turno.
- No se documentan capacidades de tool calling, agentes o multi-step reasoning en la informacion disponible.

## Casos de uso

- Monitorizacion de arrecifes de coral a partir de transectos fotograficos: el modelo clasifica cada imagen en categorias CATAMI de habitat y cobertura, sustituyendo el etiquetado manual de miles de fotos por un pipeline automatizado con precision superior al 80% en nivel mayor.
- Evaluacion de salud coralina en programas de conservacion: la macro-F1 de 0,864 en estado de salud permite priorizar zonas con blanqueamiento o enfermedad para inspeccion humana.
- Inventario de fauna bentonica: la deteccion con cajas (F1 0,353 a IoU 0,5) y el conteo (MAE 0,578) sirven como pre-filtro para censos de peces e invertebrados en estudios de biodiversidad.
- Identificacion taxonomica asistida de corales: la accuracy de genero del 0,646 ayuda a tecnicos a proponer genero antes de la verificacion experta, reduciendo el tiempo de revision.
- Generacion de informes de cobertura bentonica: la salida estructurada en CATAMI v1.4 se puede agregar directamente en bases de datos de monitorizacion sin post-procesado de texto libre.
- Investigacion reproducibles con modelos abiertos: al ser LoRA sobre Qwen3.5-4B con licencia Apache-2.0, un laboratorio puede fusionar el adaptador, servir con vLLM y desplegar en su propia infraestructura sin dependencias de API.
- Comparativa metodologica en papers de vision-language: Benthic-VLBench y BenthicSage sirven como referencia para evaluar si un VLM generalista conoce un esquema taxonomico concreto.

## Benchmarks y rendimiento

Resultados en el split de test de Benthic-VLBench, con intervalos de confianza bootstrap al 95% (10.000 remuestreos). Z0 es el modelo base sin ajuste con las mismas peticiones.

| Tarea | Metrica | BenthicSage | Base zero-shot (Z0) |
|---|---|---|---|
| Identificacion de habitat | accuracy | 0,818 [0,783, 0,852] | 0,009 [0,002, 0,018] |
| Identificacion de habitat | macro-F1 | 0,820 [0,775, 0,859] | 0,013 [0,003, 0,027] |
| Cobertura bentonica | accuracy, nivel mayor | 0,801 [0,767, 0,835] | 0,000 [0,000, 0,000] |
| Cobertura bentonica | accuracy, nivel fino | 0,457 [0,388, 0,536] | 0,000 [0,000, 0,000] |
| Cobertura bentonica | macro-F1, nivel mayor | 0,518 [0,475, 0,555] | 0,000 [0,000, 0,000] |
| Cobertura bentonica | macro-F1, nivel fino | 0,320 [0,287, 0,361] | 0,000 [0,000, 0,000] |
| Presencia de organismos | balanced accuracy | 0,876 [0,843, 0,907] | 0,698 [0,657, 0,737] |
| Presencia de organismos | macro-F1 | 0,873 [0,813, 0,903] | 0,659 [0,585, 0,710] |
| Deteccion de fauna | F1 a IoU 0,5 | 0,353 [0,285, 0,431] | 0,196 [0,136, 0,271] |
| Deteccion de fauna | MAE de conteo (menor es mejor) | 0,578 [0,435, 0,745] | 0,967 [0,761, 1,210] |
| Salud coralina | macro-F1 de estado | 0,864 [0,829, 0,893] | 0,228 [0,193, 0,261] |
| Salud coralina | accuracy de forma | 0,873 [0,824, 0,917] | 0,009 [0,000, 0,023] |
| Identificacion de corales | accuracy de genero | 0,646 [0,565, 0,725] | 0,208 [0,142, 0,279] |
| Identificacion de corales | macro-F1 de genero | 0,565 [0,472, 0,654] | 0,156 [0,101, 0,208] |

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; el modelo base Qwen3.5-4B fusionado requiere la VRAM propia de un VLM de 4B (no se publican cifras exactas en la informacion disponible).
- En precision bf16, un modelo de 4B suele necesitar del orden de 8-10 GB de VRAM para pesos, mas overhead de vision y KV cache; en cuantizaciones de 4-8 bits puede reducirse a ~3-6 GB, aunque los valores exactos no estan documentados.
- GPU recomendadas: no disponibles en la documentacion; por tamano, una RTX 4090 (24 GB) o A100/H100 son suficientes para inferencia en bf16, y GPUs consumer de 8-12 GB podrian servir con cuantizacion.
- Opciones de despliegue documentadas: fusion del adaptador con LLaMA-Factory (version fijada) y servicio con vLLM mediante `scripts/serve_vllm.sh`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- El entrenamiento se realizo en 2 GPU con batch global 32, bf16 y 3 epocas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BenthicSage Qwen3.5-4B (LoRA) | Base 4B + LoRA r16 | Hasta 10.240 tokens en entrenamiento | VLM especializado en bentos/CATAMI | Apache-2.0 | Adaptador en HF; fusion manual |
| BenthicSage Qwen3.5-9B | Base 9B | No disponible | VLM especializado en bentos/CATAMI | Apache-2.0 (segun modelo base) | Pesos fusionados en HF |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | VLM generalista | Apache-2.0 | HF |
| Otros VLM generalistas (p. ej. familia Qwen-VL) | Variable | No disponible | VLM generalista | Variable | HF |

La comparativa directa con otros modelos especializados en ecologia marina no esta disponible en la informacion proporcionada. Frente al modelo base Qwen3.5-4B, la mejora es sustancial en todas las tareas (de ~0 a 0,80-0,88 en las tareas de clasificacion principales).

## Limitaciones y advertencias

- El modelo solo esta ajustado para el esquema CATAMI v1.4 y para las seis tareas de Benthic-VLBench; fuera de ese dominio su comportamiento es el del modelo base y puede degradarse.
- Idioma: solo ingles. Las consultas en castellano no estan cubiertas por el entrenamiento.
- Riesgo de alucinacion: el modelo puede devolver rutas CATAMI plausibles pero incorrectas, especialmente en cobertura a nivel fino (accuracy 0,457, macro-F1 0,320) y en deteccion de fauna (F1 0,353). No debe usarse sin verificacion humana en decisiones criticas de conservacion.
- La deteccion de fauna con localizacion (cajas) tiene rendimiento modesto; para conteos precisos conviene combinarla con detectores especializados.
- El adaptador no incluye pesos fusionados para la variante 4B; es obligatorio fusionarlo con Qwen/Qwen3.5-4B usando el repositorio de codigo con la version fijada de LLaMA-Factory.
- La licencia Apache-2.0 cubre el modelo, pero los datos de entrenamiento conservan sus propias licencias (ver la dataset card de Benthic-VLBench); revisar antes de uso comercial.
- El modo de razonamiento (etiquetas think) debe permanecer desactivado y la decodificacion es greedy; otros ajustes de decodificacion no estan validados.
- Las imagenes se entrenaron con un maximo de 524.288 pixeles; imagenes mucho mayores pueden requerir redimensionado para mantener el rendimiento.
- El repositorio tiene muy pocas descargas (53) y 0 likes en el momento de la consulta; el ecosistema de soporte es limitado.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/CSIRO-PhysicalAI/BenthicSage-Qwen3.5-4B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Pesos fusionados 9B: https://huggingface.co/CSIRO-PhysicalAI/BenthicSage-Qwen3.5-9B
- Dataset Benthic-VLBench: https://huggingface.co/datasets/CSIRO-PhysicalAI/Benthic-VLBench
- Coleccion de modelos BenthicSage: https://huggingface.co/collections/CSIRO-PhysicalAI/benthicsage-6b1f75e509012bdd9f60c03d
- Paper (arXiv:2612.23650): https://arxiv.org/abs/2612.23650
- Pagina del proyecto: https://bingqingzhang.github.io/BenthicSage/
- Repositorio de codigo: https://github.com/bingqingzhang/BenthicSage
