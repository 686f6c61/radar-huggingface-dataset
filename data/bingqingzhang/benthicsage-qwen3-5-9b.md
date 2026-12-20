# bingqingzhang/BenthicSage-Qwen3.5-9B

## Resumen

BenthicSage Qwen3.5-9B es un modelo de vision-lenguaje (image-text-to-text) desarrollado por bingqingzhang y publicado en el marco del proyecto BenthicSage, orientado al analisis de imagenes de fondos marinos. Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-9B sobre el split de entrenamiento de Benthic-VLBench, un benchmark alineado con el esquema de clasificacion CATAMI v1.4 que cubre seis tareas de monitorizacion bentonica: identificacion de habitat, cobertura bentonica, presencia de organismos, deteccion de fauna, salud de corales e identificacion de corales.

El modelo tiene 9.409.813.744 parametros en pesos completos y se distribuye como pesos fusionados en bf16 (repositorio de 18,8 GB) bajo licencia Apache 2.0. Su relevancia radica en que los modelos de vision-lenguaje generalistas actuales apenas manejan las etiquetas CATAMI: el modelo base sin ajuste obtiene puntuaciones cercanas a cero en varias tareas, mientras que BenthicSage alcanza 0,818 de exactitud en identificacion de habitat o 0,860 de balanced accuracy en presencia de organismos.

El ajuste se realizo con LoRA multi-tarea sobre el split de entrenamiento de Benthic-VLBench (42.526 peticiones), con el objetivo de ofrecer un modelo especializado para ecologia marina y monitorizacion de arrecifes de coral, ambito en el que la anotacion manual de imagenes resulta costosa y dificil de escalar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5 (transformers, pipeline image-text-to-text) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 10.240 tokens en entrenamiento; servido con `--max-model-len 20480` en vLLM |
| Tipos de cuantizacion | No disponible (el repositorio contiene pesos fusionados en bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, pesos fusionados) |

## Arquitectura y entrenamiento

BenthicSage Qwen3.5-9B parte de Qwen/Qwen3.5-9B, un modelo multimodal de tipo vision-lenguaje con encoder de vision y modelo de lenguaje. El ajuste fino se realizo mediante LoRA de rango 16 y alpha 32, con dropout de 0,05, aplicado a todas las capas lineales del modelo de lenguaje y del encoder de vision, manteniendo congelado el proyector. La optimizacion se llevo a cabo durante 3 epocas con tasa de aprendizaje 1e-4, schedule coseno, 3% de warm-up, batch global de 32 sobre 2 GPU, precision bf16 y semilla 42, usando el framework LLaMA-Factory (configuracion `configs/train/vlb_q35_9b.yaml` en el repositorio de codigo).

Los datos de entrenamiento proceden del split de entrenamiento de Benthic-VLBench, con 42.526 peticiones que incluyen solicitudes de cobertura bentonica y solicitudes agrupadas con multiples preguntas. Las imagenes se reducen a un maximo de 524.288 pixeles y las secuencias llegan hasta 10.240 tokens, con el modo de razonamiento (thinking) desactivado durante el entrenamiento. No se indica en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de una imagen y una instruccion textual.
- Clasificacion de imagenes bentonicas segun el esquema CATAMI v1.4: identificacion de habitat, cobertura bentonica (niveles mayor y fino), presencia de organismos, deteccion de fauna, salud de corales e identificacion de corales.
- Respuestas estructuradas en JSON cuando la peticion lo solicita (por ejemplo, `{"present": true}` o `{"present": false}`).
- Soporte de conversacion de un turno de usuario con la imagen primero y el texto de la peticion despues, segun el formato documentado.
- Capacidad de modo thinking del modelo base, aunque el uso recomendado es con thinking desactivado (`enable_thinking: False`).
- Servido mediante API compatible con OpenAI a traves de vLLM.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Monitorizacion de arrecifes de coral: el modelo permite clasificar imagenes subacuaticas en las seis tareas CATAMI, sustituyendo o asistiendo la anotacion manual de transectos y reduciendo el coste de campanas de seguimiento.
- Identificacion de habitat bentonico: con 0,818 de exactitud y 0,828 de macro-F1 en la tarea de habitat, es adecuado para etiquetar automaticamente imagenes de fondo marino en estudios de caracterizacion de habitats.
- Estimacion de cobertura bentonica: la tarea de cobertura (0,792 de exactitud en nivel mayor) permite generar estimaciones preliminares de porcentajes de sustrato y organismos en imagenes de cuadrantes.
- Deteccion y conteo de fauna marina: con un F1 a IoU 0,5 de 0,303 y un MAE de conteo de 0,651, puede usarse como primera pasada para localizar y contar organismos, con revision humana posterior.
- Evaluacion de salud de corales: la tarea de salud de corales permite clasificar estados de salud en imagenes de arrecife, util en programas de vigilancia de blanqueamiento y enfermedades.
- Integracion en pipelines de analisis de datos marinos: al servirse con vLLM con API compatible con OpenAI, puede conectarse a flujos automatizados que procesen lotes de imagenes y generen salidas JSON estructuradas para bases de datos.
- Investigacion en vision-lenguaje aplicada: el modelo y el benchmark Benthic-VLBench sirven como linea base para comparar modelos generalistas frente a modelos especializados en dominios cientificos.

## Benchmarks y rendimiento

Resultados en el split de test de Benthic-VLBench (estimaciones puntuales con intervalos bootstrap del 95%, 10.000 remuestreos):

| Tarea | Metrica | BenthicSage | Base zero-shot (Z0) |
|---|---|---|---|
| Identificacion de habitat | accuracy | 0,818 [0,782; 0,852] | 0,006 [0,000; 0,015] |
| Identificacion de habitat | macro-F1 | 0,828 [0,786; 0,866] | 0,027 [0,000; 0,069] |
| Cobertura bentonica | accuracy, nivel mayor | 0,792 [0,750; 0,828] | 0,000 [0,000; 0,000] |
| Cobertura bentonica | accuracy, nivel fino | 0,480 [0,404; 0,559] | 0,000 [0,000; 0,000] |
| Cobertura bentonica | macro-F1, nivel mayor | 0,507 [0,467; 0,543] | 0,000 [0,000; 0,000] |
| Cobertura bentonica | macro-F1, nivel fino | 0,321 [0,285; 0,352] | 0,000 [0,000; 0,000] |
| Presencia de organismos | balanced accuracy | 0,860 [0,828; 0,891] | 0,696 [0,661; 0,729] |
| Presencia de organismos | macro-F1 | 0,852 [0,795; 0,880] | 0,621 [0,549; 0,670] |
| Deteccion de fauna | F1 a IoU 0,5 | 0,303 [0,236; 0,381] | 0,225 [0,165; 0,293] |
| Deteccion de fauna | MAE de conteo (menor es mejor) | 0,651 [0,509; 0,818] | 0,970 [0,776; 1,202] |

Los resultados de las tareas de salud de corales e identificacion de corales no aparecen completos en la informacion disponible. El modelo base sin ajuste rara vez devuelve rutas CATAMI validas, por lo que sus puntuaciones en cobertura bentonica, identificacion de habitat y forma de coral se mantienen cerca de cero.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9.409.813.744 parametros en bf16, los pesos ocupan aproximadamente 18,8 GB, por lo que se necesita una GPU con al menos 24 GB de VRAM para cargar el modelo completo en bf16.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, encaja en A100 40/80 GB, H100 y GPUs consumer de gama alta con 24 GB o mas (por ejemplo, RTX 4090).
- Cabe en GPU consumer: si, en GPUs con 24 GB o mas en bf16; con cuantizacion a 8 o 4 bits cabria en GPUs de menor VRAM, aunque no se documentan pesos cuantizados en el repositorio.
- Opciones de despliegue: vLLM 0.27.1 es el servidor usado en el paper (script `scripts/serve_vllm.sh`), con `--max-model-len 20480`, `--limit-mm-per-prompt '{"image":1}'` y `--trust-remote-code`. El modelo tambien es compatible con transformers. No se documentan opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Benthic-VLBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BenthicSage Qwen3.5-9B | 9,41 B | Hasta 10.240 tokens en entrenamiento; servido con 20.480 | 0,818 accuracy en habitat; 0,792 accuracy mayor en cobertura | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base zero-shot) | 9,41 B (modelo base) | No disponible | 0,006 accuracy en habitat; 0,000 en cobertura | No disponible en la informacion | Hugging Face |
| Otros modelos BenthicSage | No disponible | No disponible | No disponible | No disponible | Coleccion CSIRO-PhysicalAI/benthicsage |

La model card menciona cuatro modelos BenthicSage y sus modelos base zero-shot evaluados en el paper, pero no se detallan sus nombres ni resultados en la informacion proporcionada. No se dispone de comparativas con otros modelos de vision-lenguaje de proposito general en las mismas tareas.

## Limitaciones y advertencias

- El modelo esta especializado en imagenes bentonicas y etiquetas CATAMI; su uso fuera de ese dominio no esta validado.
- El rendimiento en tareas de grano fino es limitado: la cobertura bentonica en nivel fino obtiene 0,480 de exactitud y 0,321 de macro-F1, y la deteccion de fauna un F1 a IoU 0,5 de 0,303.
- El idioma soportado es unicamente ingles segun los metadatos; no se garantiza un comportamiento correcto en castellano.
- Riesgo de alucinacion en etiquetas CATAMI: el modelo base sin ajuste rara vez devuelve rutas validas, y aunque el ajuste mejora sustancialmente este aspecto, no se documentan tasas de error especificas para etiquetas inventadas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que debe verificarse antes de desplegar en produccion.
- El uso recomendado es con decodificacion greedy, thinking desactivado y una sola imagen por peticion; otros regimenes de inferencia no estan documentados.
- No se documentan sesgos conocidos ni evaluaciones de robustez fuera del benchmark Benthic-VLBench.
- El repositorio contiene unicamente pesos fusionados en bf16; no se ofrecen versiones cuantizadas oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bingqingzhang/BenthicSage-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Pagina del proyecto: https://bingqingzhang.github.io/BenthicSage/
- Repositorio de codigo: https://github.com/bingqingzhang/BenthicSage
- Dataset Benthic-VLBench: https://huggingface.co/datasets/CSIRO-PhysicalAI/Benthic-VLBench
- Paper (arXiv:2612.23650): https://arxiv.org/abs/2612.23650
- Coleccion de modelos BenthicSage: https://huggingface.co/collections/CSIRO-PhysicalAI/benthicsage-6b1f75e509012bdd9f60c03d
