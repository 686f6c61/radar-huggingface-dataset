# MubitLabs/Mubit-Edge-Qwen3.5-2B-Orchestrator

## Resumen

Mubit-Edge-Qwen3.5-2B-Orchestrator es un modelo multimodal de tipo image-text-to-text derivado de Qwen/Qwen3.5-2B mediante una tecnica que su autor, MubitLabs, denomina "weight-space programming": en lugar de aplicar un fine-tuning convencional, se compilan directamente en los pesos del modelo base politicas de enrutamiento, habilidades de dominio y guardarrailes. El resultado es un orquestador de borde (edge) especializado en planificar y delegar tareas a especialistas mediante grafos aciclicos dirigidos (DAG), en lugar de responder directamente.

El modelo resuelve un problema concreto: convertir un LLM pequeno (2.213.241.664 parametros, ~2,27B) en un planificador fiable de llamadas a herramientas y especialistas. Segun la model card, sobre 62 tareas estrictamente reservadas, la precision de enrutamiento a especialistas pasa del 0,0% del base al 88,7%, la validez de DAG aciclicos del 30,6% al 98,4% y la tasa de JSON valido alcanza el 100%. Ademas incorpora "FastThink-CoT Complexity Gating", que omite el razonamiento explicito en rutas faciles y lo preserva en las dificiles.

Es relevante ahora porque demuestra que un modelo de 2B puede actuar como coordinador de agentes con un footprint de aproximadamente 1.380 MB en Q4, apto para despliegue local y exportacion a ONNX/WebGPU via Transformers.js. Se distribuye como checkpoint merged BF16 estandar de tipo Qwen3_5ForConditionalGeneration, sin necesidad de trust_remote_code ni hooks personalizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3_5ForConditionalGeneration (image-text-to-text) |
| Parametros totales | 2.213.241.664 (~2,27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; exportacion ONNX/WebGPU con scripts de cuantizacion de Transformers.js (footprint Q4 ~1.380 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); exportable a ONNX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer multimodal de la familia Qwen3.5 que procesa entradas de imagen y texto. Sobre esa base, MubitLabs aplica su metodologia de weight-space programming, que compila directamente en los pesos comportamientos de orquestacion (enrutamiento a especialistas, construccion de DAG, abstencion y formato JSON) en lugar de superponer adaptadores. La model card afirma que esta tecnica ofrece "zero forgetting" matematicamente acotado, aunque no se detalla el procedimiento exacto ni el volumen de tokens de entrenamiento.

Los datos de construccion y evaluacion son exclusivamente de licencia permisiva: Team-ACE/ToolACE (Apache-2.0), nvidia/When2Call (CC-BY-4.0), ibm-research/nestful (Apache-2.0) y trazas DAG originales de 7 especialistas (Apache-2.0). No se especifica si hubo RLHF o DPO, ni la composicion exacta del dataset. La innovacion destacable es FastThink-CoT Complexity Gating: el modelo decide dinamicamente si emitir planificacion estructurada con etiquetas think (rutas dificiles multi-paso) u omitirla (rutas faciles de 1 salto), reduciendo el consumo de tokens en un 49,9% en las faciles.

## Capacidades

- Orquestacion y delegacion: enruta peticiones a especialistas y construye DAG aciclicos de ejecucion.
- Planificacion multi-paso: genera planes estructurados con etiquetas think en tareas dificiles.
- Tool calling / function calling: soportado, con salida en JSON validado contra esquema.
- Modo de abstencion y aclaracion (When2Call): detecta cuando no debe actuar y pide aclaracion (100% de precision reportada).
- FastThink-CoT gating: omite razonamiento explicito en rutas faciles y lo preserva en las dificiles.
- Multimodal: entrada de imagen y texto (pipeline image-text-to-text).
- Generacion de JSON estructurado: 100% de tasa de esquema valido en la evaluacion.
- Exportacion a ONNX/WebGPU para inferencia en navegador via Transformers.js.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Coordinacion de agentes en local: usar el modelo como router que decide que especialista (herramienta, submodelo o API) debe atender cada peticion, aprovechando su alta precision de enrutamiento (88,7%) y su bajo footprint Q4 para ejecutarse en el propio dispositivo.
- Pipelines de automatizacion con herramientas: integrar el modelo en flujos donde debe emitir llamadas a funciones en JSON valido y encadenar pasos en un DAG, gracias a su 100% de esquema JSON valido y 98,4% de validez de DAG.
- Asistentes de borde en navegador: desplegar via ONNX/WebGPU con Transformers.js para un asistente que planifica acciones sin salir del cliente, reduciendo latencia y coste de servidor.
- Atencion al cliente con derivacion inteligente: el modelo clasifica la consulta y decide si responde, deriva a un especialista o pide aclaracion (modo When2Call), evitando respuestas erroneas en casos ambiguos.
- Enrutamiento en sistemas RAG multi-fuente: dado un conjunto de indices o bases de conocimiento, el modelo selecciona que fuentes consultar y en que orden, construyendo el plan de recuperacion como DAG.
- Control de coste en inferencia: aplicar el gating FastThink-CoT para omitir razonamiento en peticiones simples (ahorro del 49,9% de tokens) y reservarlo para las complejas, reduciendo coste en produccion.
- Automatizacion de flujos con imagenes: al ser multimodal, puede recibir capturas o documentos escaneados y decidir la secuencia de herramientas a invocar.

## Benchmarks y rendimiento

Resultados de la evaluacion held-out (N=62 tareas) publicados en la model card:

| Metrica | Base (Qwen3.5-2B) | Mubit-Edge-Orchestrator | Delta |
|---|---|---|---|
| Precision global de enrutamiento a especialistas | 0,0% | 88,7% | +88,7 pp |
| Tasa de validez de DAG aciclico | 30,6% | 98,4% | +67,7 pp |
| Precision de DAG paralelo de 7 especialistas | 0,0% | 50,0% | +50,0 pp |
| Precision de modo abstenccion/aclaracion (When2Call) | 0,0% | 100,0% | +100,0 pp |
| Tasa de esquema JSON valido | 95,2% | 100,0% | +4,8 pp |
| Tasa de violacion de codigo en linea (menor es mejor) | 1,6% | 0,0% | -1,6 pp |
| Tokens medios FastThink-CoT en rutas faciles | 137,4 | 68,8 | -49,9% |
| Tokens gating faciles vs. dificiles | Dificil: 158,9 | Facil: 68,8 | -56,7% en faciles |
| Tasa de omision de etiquetas think en rutas faciles | 100,0% | 100,0% | 0,0 pp |
| Tasa de preservacion de etiquetas think en rutas dificiles | 0,0% | 100,0% | +100,0 pp |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores son especificas de la tarea de orquestacion definida por el autor y no son directamente comparables con benchmarks generales.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 4,4 GB de pesos (coincide con el tamano del repo), mas overhead de activaciones y cache KV; en la practica requiere una GPU con 6-8 GB o mas.
- Footprint Q4 reportado: ~1.380 MB, lo que permite ejecucion en hardware muy limitado.
- GPU consumer: cabe en GPUs de 8 GB o mas en BF16 (RTX 3060 Ti, RTX 4060, RTX 4070); en Q4 puede ejecutarse en GPUs de 4 GB y en algunos iGPU.
- GPU profesional: A100, H100 y L40S sobredimensionadas para este tamano; utiles para servir muchas instancias en paralelo.
- Despliegue: vLLM (`vllm serve ... --dtype bfloat16`), Transformers (>=5.0), y exportacion ONNX/WebGPU via Transformers.js para navegador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Edge-Qwen3.5-2B-Orchestrator | ~2,27B | no disponible | Orquestador multimodal compilado en pesos | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2,27B | no disponible | LLM multimodal generalista | Apache-2.0 | Hugging Face |
| Orquestadores basados en modelos mayores | no disponible | no disponible | Enrutamiento con LLM grande | variable | variable |

La comparacion directa con otros orquestadores especializados no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia medida es la reportada en la tabla de benchmarks (enrutamiento 0,0% vs. 88,7%, DAG 30,6% vs. 98,4%).

## Limitaciones y advertencias

- La evaluacion se realizo sobre solo 62 tareas reservadas, un tamano de muestra reducido que limita la significancia estadistica de las metricas.
- La precision en DAG paralelos de 7 especialistas es del 50,0%, lo que indica que las planificaciones complejas siguen siendo un punto debil.
- El modelo esta disenado como delegador/orquestador; no se ha validado como generador de contenido general ni como modelo conversacional de proposito general.
- No se dispone de informacion sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de orquestacion.
- Riesgo de alucinacion en la seleccion de especialistas o en la construccion de planes no cubiertos por el conjunto de evaluacion.
- Los benchmarks son autoinformados por el autor y especificos de su propia tarea; no equivalen a evaluaciones independientes.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar la atribucion al modelo base Qwen y las condiciones de los datasets empleados.
- Requiere transformers >= 5.0 para soporte nativo de Qwen3_5ForConditionalGeneration; versiones anteriores pueden no cargar el modelo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Edge-Qwen3.5-2B-Orchestrator
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Plataforma Mubit (beta): https://beta.mubit.ai
- Transformers.js: https://github.com/huggingface/transformers.js
- Dataset Team-ACE/ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Dataset nvidia/When2Call: https://huggingface.co/datasets/nvidia/When2Call
- Dataset ibm-research/nestful: https://huggingface.co/datasets/ibm-research/nestful
