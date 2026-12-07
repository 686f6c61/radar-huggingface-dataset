# FuxiangZhai/FoLA

## Resumen

FoLA (Forethought with Latent Actions) es un modelo multimodal unificado orientado a la generacion de imagenes a partir de texto, desarrollado por Fuxiang Zhai y colaboradores (Sixiang Chen, Tengjun Huang, Yingjin Li y Lei Zhu). Se construye sobre el backbone BAGEL-7B-MoT de ByteDance-Seed y anade un LoRA de generacion de rango 32, una politica latente de 26,2 millones de parametros y un embedding de fin, lo que permite generar imagenes en una sola pasada sin necesidad de decodificar texto intermedio explicito.

La propuesta central es internalizar el efecto de checklists derivadas del prompt en una guia latente, en lugar de generar razonamiento textual visible antes de la imagen. Esto se traduce en mejoras medibles en fidelidad al prompt y composicion frente al BAGEL original, con un coste computacional menor que los enfoques de razonamiento explicito. El modelo se distribuye con licencia Apache 2.0 y pesos en safetensors, con un total de 14.267.045.952 parametros reportados en el repositorio.

Es relevante ahora porque combina dos lineas activas de investigacion: los modelos multimodales unificados y el razonamiento latente aplicado a generacion visual. Al publicarse como adaptador sobre BAGEL-7B-MoT, permite reutilizar infraestructura existente y evaluar la mejora de forma aislada, lo que facilita su adopcion en pipelines de investigacion y prototipado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal unificado (Mixture-of-Transformers, BAGEL-7B-MoT) con LoRA de generacion y politica latente |
| Parametros totales | 14.267.045.952 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32 y BF16; sin GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, fola_adapter.safetensors, fola_sft_adapter.safetensors, ae.safetensors) |

## Arquitectura y entrenamiento

FoLA parte de BAGEL-7B-MoT, un modelo multimodal unificado basado en Mixture-of-Transformers que comparte representaciones entre comprension de texto e imagen y generacion visual. Sobre ese backbone, FoLA incorpora tres componentes: un LoRA de generacion de rango 32 (en FP32 y sin fusionar en los pesos base), una politica latente de 26,2 millones de parametros que transforma la informacion derivada del prompt en guia latente, y un embedding de fin en BF16 que marca la transicion a la generacion. El resultado es un proceso de una sola pasada en el que la "reflexion" ocurre en el espacio latente en lugar de en texto decodificado.

El entrenamiento se articula en dos etapas segun los artefactos publicados: una etapa de ajuste supervisado (FoLA-SFT), cuyo LoRA EMA se distribuye como adaptador opcional, y una etapa posterior que produce el modelo FoLA final. El repositorio incluye el dataset FoLA-14K, lo que sugiere un corpus de aproximadamente 14.000 ejemplos para el ajuste. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es precisamente el razonamiento latente: evitar la decodificacion de cadenas de texto explicitas para reducir latencia y coste manteniendo la mejora en fidelidad al prompt.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en resolucion 1024x1024 segun el protocolo de evaluacion.
- Razonamiento latente previo a la generacion: la guia derivada del prompt se internaliza sin emitir texto intermedio.
- Modelo multimodal unificado heredado de BAGEL-7B-MoT, con capacidad de comprension de texto e imagen ademas de generacion.
- Soporte de checklists implicitas derivadas del prompt para mejorar composicion y atributos.
- Compatibilidad con el ecosistema BAGEL: puede cargarse como adaptador sobre el modelo base.
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes, audio ni modo thinking explicito con etiquetas think.

## Casos de uso

- Generacion de ilustraciones para publicaciones: el modelo produce imagenes 1024x1024 fieles a prompts detallados, adecuado para portadas y material editorial donde la composicion importa.
- Prototipado de conceptos visuales en diseno: permite iterar rapidamente sobre descripciones complejas aprovechando la guia latente para respetar atributos multiples.
- Investigacion en generacion visual condicionada: sirve como base reproducible (adaptador sobre BAGEL-7B-MoT) para estudiar razonamiento latente frente a razonamiento explicito.
- Evaluacion comparativa de modelos unificados: su integracion con GenEval, DPG-Bench, GenEval 2 y T2I-CompBench++ facilita benchmarks estandarizados en laboratorio.
- Generacion de imagenes en pipelines de investigacion con recursos limitados: al ser un adaptador de 388 MB sobre BAGEL, se reutiliza infraestructura ya desplegada sin reentrenar el backbone.
- Creacion de datasets sinteticos de imagen: util para aumentar corpus de entrenamiento en tareas de vision con control fino sobre atributos del prompt.
- Demostraciones y articulos tecnicos: la pagina de proyecto y el codigo publico permiten reproducir resultados y mostrar ejemplos en publicaciones.

## Benchmarks y rendimiento

Resultados bajo protocolo comun (49 pasos Euler, timestep shift 3.0, text guidance 4.0, 1024x1024). En negrita el mejor; subrayado el segundo mejor.

| Modelo | GenEval | DPG-Bench | GenEval 2 | T2I-CompBench++ |
|---|---|---|---|---|
| GPT Image 2 (cerrado) | 89.0 | 85.98 | no disponible | no disponible |
| Nano Banana 2 (cerrado) | 83.0 | 86.90 | no disponible | no disponible |
| Janus-Pro-7B | 80.0 | 84.19 | no disponible | no disponible |
| OmniGen2 | 80.0 | 83.57 | no disponible | no disponible |
| IRG | 85.0 | no disponible | no disponible | no disponible |
| Uni-CoT | 83.0 | no disponible | no disponible | no disponible |
| BAGEL (reproducido) | 77.40 | 85.54 | 22.07 | 51.02 |
| FoLA-SFT | 79.79 | 86.87 | 25.25 | 52.99 |
| FoLA | 86.36 | 88.05 | 31.21 | 55.04 |

FoLA supera a BAGEL reproducido en las cuatro metricas y mejora a FoLA-SFT en todas ellas, con un salto especialmente marcado en GenEval 2 (31,21 frente a 22,07 del base) y en GenEval (86,36 frente a 77,40). En DPG-Bench queda por delante de Nano Banana 2 (88,05 frente a 86,90) y en GenEval se situa por debajo de GPT Image 2 (89,0) pero por encima del resto de modelos comparados.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 29,7 GB, con model.safetensors de 28,7 GB; se recomienda al menos 32 GB de VRAM para cargar el modelo completo en BF16/FP32, y en torno a 16-24 GB si se usa solo el adaptador sobre BAGEL-7B-MoT con precision reducida.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) y L40S para produccion; RTX 4090 (24 GB) puede ser suficiente con el adaptador y precision BF16, aunque el modelo completo requerira offload.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 (24 GB) usando el adaptador fola_adapter.safetensors sobre BAGEL-7B-MoT y tecnicas de offload; el modelo completo de 28,7 GB no cabe en una sola GPU de 24 GB sin cuantizacion u offload.
- Opciones de despliegue: el repositorio solo documenta uso via PyTorch y huggingface_hub; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI. El codigo de inferencia, evaluacion y entrenamiento esta en el repositorio de GitHub del proyecto.
- Latencia y throughput: no disponibles en la informacion proporcionada. La generacion se realiza en una sola pasada con 49 pasos Euler, lo que reduce el coste frente a enfoques de razonamiento explicito, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GenEval | DPG-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FoLA | 14.267 M (total) | no disponible | 86.36 | 88.05 | Apache 2.0 | Hugging Face (pesos abiertos) |
| BAGEL-7B-MoT | ~7B (MoE) | no disponible | 77.40 | 85.54 | Apache 2.0 | Hugging Face |
| Janus-Pro-7B | 7B | no disponible | 80.0 | 84.19 | no disponible | Hugging Face |
| OmniGen2 | no disponible | no disponible | 80.0 | 83.57 | no disponible | Hugging Face |
| Uni-CoT | no disponible | no disponible | 83.0 | no disponible | no disponible | no disponible |

FoLA ofrece la mejor puntuacion en GenEval y DPG-Bench entre los modelos abiertos comparados, con licencia Apache 2.0 y pesos publicos. Frente a BAGEL-7B-MoT, la mejora es sustancial en GenEval (+8,96 puntos) y GenEval 2 (+9,14 puntos). Los modelos cerrados GPT Image 2 y Nano Banana 2 mantienen ventaja en GenEval (89,0) o en DPG-Bench (86,90), pero no son reproducibles ni desplegables localmente.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al heredar el backbone BAGEL-7B-MoT, puede arrastrar sesgos del dataset original de ByteDance.
- Riesgo de alucinacion visual: como todo modelo generativo, puede producir imagenes que no correspondan fielmente al prompt en escenarios complejos o con atributos contradictorios, aunque los benchmarks muestran mejora frente al base.
- Limitaciones de contexto e idioma: no se especifican la longitud de contexto ni los idiomas soportados; la evaluacion se centra en prompts en ingles segun los benchmarks estandar.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe mantener el aviso de copyright de ByteDance Ltd. y del autor original, y cumplir las condiciones del modelo base BAGEL-7B-MoT.
- Caveat de produccion: el LoRA se distribuye sin fusionar en FP32, lo que incrementa el uso de memoria; para despliegue conviene fusionar o usar el adaptador sobre BAGEL con precision reducida.
- Dependencia del codigo externo: la inferencia requiere el repositorio de GitHub del proyecto, ya que no hay integracion documentada con frameworks de serving estandar.
- Madurez: el modelo es reciente (creado en noviembre de 2026) y cuenta con pocas descargas (70) y un like, por lo que la validacion comunitaria es limitada.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/FuxiangZhai/FoLA
- Modelo base: https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT
- Pagina del proyecto: https://fuxiangzhai.github.io/FoLA/
- Codigo en GitHub: https://github.com/fuxiangzhai/FoLA
- Dataset FoLA-14K: https://huggingface.co/datasets/FuxiangZhai/FoLA-14K
- Paper en arXiv: https://arxiv.org/abs/2611.36426
