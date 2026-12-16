# CSIRO-PhysicalAI/BenthicSage-Qwen3.5-9B-LoRA

## Resumen

BenthicSage Qwen3.5-9B (LoRA) es un adaptador LoRA de bajo rango desarrollado por CSIRO-PhysicalAI que adapta el modelo vision-language Qwen/Qwen3.5-9B a la clasificacion de imagenes bentonicas marinas segun el esquema CATAMI v1.4. El adaptador se entrena sobre el split de entrenamiento de Benthic-VLBench, un benchmark alineado con CATAMI que cubre seis tareas de monitorizacion bentonica: identificacion de habitat, cobertura bentonica, ocurrencia de organismos, deteccion de fauna, salud coralina e identificacion de corales.

La relevancia del modelo reside en que los modelos vision-language de proposito general practicamente no reconocen el esquema CATAMI: el modelo base sin ajustar obtiene precision de 0.006 en identificacion de habitat y 0.000 en cobertura bentonica a nivel mayor, mientras que el adaptador alcanza 0.818 y 0.792 respectivamente. El repositorio contiene unicamente el adaptador (0.2 GB), no los pesos fusionados; la version fusionada se publica por separado para Qwen3.5-9B.

El modelo esta pensado para flujos de analisis de imagenes submarinas y arrecifes de coral, con un pipeline de inferencia sencillo (un turno de usuario con la imagen primero, decodificacion greedy y modo de razonamiento desactivado) y licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base Qwen3.5-9B) con adaptador LoRA |
| Parametros totales | No disponible (el adaptador ocupa 0.2 GB; los parametros totales corresponden al modelo base Qwen3.5-9B, no disponibles en la ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | 10,240 tokens durante el entrenamiento (secuencias de hasta 10,240 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3.5-9B, un modelo vision-language con codificador visual y modelo de lenguaje. El ajuste emplea LoRA de rango 16, alpha 32 y dropout 0.05 aplicado a todas las capas lineales del modelo de lenguaje y del codificador visual, manteniendo el proyector congelado. El entrenamiento usa 42,526 peticiones del split de entrenamiento de Benthic-VLBench (peticiones de cobertura bentonica y peticiones agrupadas con multiples preguntas), durante 3 epocas, con tasa de aprendizaje 1e-4, programacion coseno, 3% de warm-up, batch global de 32 en 2 GPU, precision bf16 y semilla 42.

Las imagenes se reducen a un maximo de 524,288 pixeles y las secuencias llegan hasta 10,240 tokens, con el modo de razonamiento desactivado. El framework utilizado es LLaMA-Factory con la configuracion `configs/train/vlb_q35_9b.yaml` del repositorio de codigo. La inferencia recomendada es un unico turno de usuario con la imagen primero y el texto de la peticion, decodificacion greedy y razonamiento desactivado. Las respuestas son etiquetas del esquema CATAMI v1.4.

## Capacidades

- Clasificacion de imagenes bentonicas marinas en seis tareas: identificacion de habitat, cobertura bentonica (niveles mayor y fino), ocurrencia de organismos, deteccion de fauna, salud coralina (estado de salud y forma) e identificacion de corales (genero).
- Salida estructurada en forma de rutas o etiquetas del esquema CATAMI v1.4.
- Razonamiento visual sobre imagenes submarinas y de arrecife de coral.
- Entrada multimodal imagen-texto a texto (pipeline image-text-to-text).
- Procesamiento de imagenes de hasta 524,288 pixeles y secuencias de hasta 10,240 tokens.
- Modo de razonamiento desactivado durante entrenamiento e inferencia recomendada.
- Capacidades generales heredadas del modelo base Qwen3.5-9B no documentadas en la ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Monitorizacion de arrecifes de coral: el modelo permite clasificar imagenes bentonicas en las seis tareas CATAMI con una sola llamada por imagen, sustituyendo anotaciones manuales en campanas de seguimiento de salud coralina (macro-F1 de 0.854 en estado de salud).
- Cobertura bentonica a nivel mayor: con precision de 0.792 a nivel mayor, el adaptador es adecuado para informes de cobertura de sustrato en estudios de arrecifes donde el modelo base no devuelve etiquetas CATAMI validas (0.000).
- Identificacion de habitat marino: precision de 0.818 y macro-F1 de 0.828 permiten etiquetar fotogramas de transectos submarinos para clasificacion de habitats en inventarios de biodiversidad.
- Deteccion y conteo de fauna bentonica: con F1 de 0.303 a IoU 0.5 y MAE de conteo de 0.651, el modelo sirve como primera pasada de deteccion de fauna en imagenes de arrecife, reduciendo el trabajo de revision manual.
- Identificacion de genero de coral: precision de 0.701 en genero permite pre-etiquetar corales en conjuntos de imagenes para revision taxonomica posterior.
- Ocurrencia de organismos: balanced accuracy de 0.860 y macro-F1 de 0.852 lo hacen util para presencia/ausencia de organismos bentonicos en imagenes de monitorizacion.
- Integracion en pipelines de analisis: el adaptador se fusiona con el modelo base y se sirve con vLLM mediante el script `scripts/serve_vllm.sh` del repositorio, lo que permite desplegarlo como servicio de inferencia para procesar lotes de imagenes.

## Benchmarks y rendimiento

Resultados en el split de test de Benthic-VLBench (estimaciones puntuales con intervalos bootstrap del 95%, 10,000 remuestreos; Z0 es el modelo base sin ajustar con las mismas peticiones y sin la lista de etiquetas CATAMI):

| Tarea | Metrica | BenthicSage | Base zero-shot (Z0) |
|---|---|---|---|
| Identificacion de habitat | accuracy | 0.818 [0.782, 0.852] | 0.006 [0.000, 0.015] |
|  | macro-F1 | 0.828 [0.786, 0.866] | 0.027 [0.000, 0.069] |
| Cobertura bentonica | accuracy, nivel mayor | 0.792 [0.750, 0.828] | 0.000 [0.000, 0.000] |
|  | accuracy, nivel fino | 0.480 [0.404, 0.559] | 0.000 [0.000, 0.000] |
|  | macro-F1, nivel mayor | 0.507 [0.467, 0.543] | 0.000 [0.000, 0.000] |
|  | macro-F1, nivel fino | 0.321 [0.285, 0.352] | 0.000 [0.000, 0.000] |
| Ocurrencia de organismos | balanced accuracy | 0.860 [0.828, 0.891] | 0.696 [0.661, 0.729] |
|  | macro-F1 | 0.852 [0.795, 0.880] | 0.621 [0.549, 0.670] |
| Deteccion de fauna | F1 a IoU 0.5 | 0.303 [0.236, 0.381] | 0.225 [0.165, 0.293] |
|  | MAE de conteo (menor es mejor) | 0.651 [0.509, 0.818] | 0.970 [0.776, 1.202] |
| Salud coralina | macro-F1 de estado de salud | 0.854 [0.817, 0.883] | 0.210 [0.180, 0.241] |
|  | accuracy de forma | 0.873 [0.822, 0.920] | 0.004 [0.000, 0.015] |
| Identificacion de corales | accuracy de genero | 0.701 [0.626, 0.775] | 0.188 [0.126, 0.253] |
|  | macro-F1 de genero | 0.638 [0.539, 0.724] | 0.141 [0.096, 0.184] |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el adaptador pesa 0.2 GB y debe fusionarse con el modelo base Qwen3.5-9B, cuyo requisito de VRAM no se detalla.
- GPU recomendadas: no disponible. El entrenamiento se realizo con 2 GPU en bf16 con batch global de 32, pero no se especifica el modelo de GPU.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: vLLM (script `scripts/serve_vllm.sh` del repositorio) sobre el modelo fusionado; el entrenamiento y la fusion usan LLaMA-Factory en una version fijada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BenthicSage-Qwen3.5-9B-LoRA | Adaptador LoRA sobre Qwen3.5-9B | 10,240 tokens | Resultados en Benthic-VLBench (ver tabla) | Apache-2.0 | Hugging Face (adaptador y version fusionada) |
| Qwen/Qwen3.5-9B (base zero-shot) | Base Qwen3.5-9B | 10,240 tokens en entrenamiento | 0.006 accuracy en habitat; 0.000 en cobertura bentonica | Apache-2.0 | Hugging Face |
| Otros modelos BenthicSage | No disponible | No disponible | El articulo evalua cuatro modelos BenthicSage | Apache-2.0 (segun coleccion) | Coleccion CSIRO-PhysicalAI/benthicsage |
| Alternativas generales de vision-language | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; el modelo se entrena exclusivamente con datos de Benthic-VLBench y etiquetas CATAMI v1.4.
- Riesgo de alucinacion: el modelo base sin ajustar rara vez devuelve rutas CATAMI validas; el adaptador esta entrenado para emitir etiquetas del esquema, pero la ficha no documenta tasas de etiquetas invalidas en produccion.
- Limitaciones de contexto o idioma: solo ingles; secuencias de hasta 10,240 tokens e imagenes de hasta 524,288 pixeles durante el entrenamiento.
- Restricciones de licencia: Apache-2.0, igual que el modelo base; los datos de entrenamiento conservan sus propias licencias (ver la ficha del dataset Benthic-VLBench).
- El repositorio contiene solo el adaptador LoRA; para inferencia hay que fusionarlo con Qwen/Qwen3.5-9B mediante el repositorio de codigo (LLaMA-Factory en version fijada) o usar la version fusionada publicada aparte.
- La inferencia recomendada es un unico turno de usuario con la imagen primero, decodificacion greedy y razonamiento desactivado; no se documenta el comportamiento con otros ajustes de decodificacion.
- El rendimiento en deteccion de fauna (F1 de 0.303 a IoU 0.5) y en cobertura bentonica a nivel fino (accuracy de 0.480) es bajo en terminos absolutos y requiere revision humana en aplicaciones criticas.
- El modelo esta especializado en el esquema CATAMI v1.4 y en imagenes bentonicas; no se documenta su comportamiento fuera de ese dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CSIRO-PhysicalAI/BenthicSage-Qwen3.5-9B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Version fusionada: https://huggingface.co/CSIRO-PhysicalAI/BenthicSage-Qwen3.5-9B
- Dataset Benthic-VLBench: https://huggingface.co/datasets/CSIRO-PhysicalAI/Benthic-VLBench
- Coleccion de modelos BenthicSage: https://huggingface.co/collections/CSIRO-PhysicalAI/benthicsage-6b1f75e509012bdd9f60c03d
- Articulo (arXiv:2612.23650): https://arxiv.org/abs/2612.23650
- Pagina del proyecto: https://bingqingzhang.github.io/BenthicSage/
- Codigo: https://github.com/bingqingzhang/BenthicSage
