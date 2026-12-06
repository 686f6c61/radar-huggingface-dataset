# chintanjv/BatLM-v3-qwen05-r2

## Resumen

BatLM-v3-qwen05-r2 es un ajuste fino (fine-tune) del modelo Qwen2.5-0.5B-Instruct orientado a responder preguntas sobre el universo de Batman a partir de pasajes recuperados (RAG). Lo desarrolla el autor independiente chintanjv como proyecto educativo y de demostracion, y su rasgo diferencial es que esta disenado para ejecutarse integramente en el navegador mediante transformers.js, ONNX y WebGPU. El modelo parte de una base de 0,5 mil millones de parametros, por lo que su huella es pequena y su despliegue en cliente resulta viable.

El ajuste se realizo con LoRA (r=16 sobre todas las capas lineales, 2 epocas) y se fusiono en los pesos finales. El autor publica ademas el adaptador en la carpeta `lora/`. El entrenamiento emplea aproximadamente 20.000 ejemplos construidos a partir de 286 hechos verificados y de preguntas generadas por Qwen2.5-14B-Instruct, siempre con los pasajes recuperados incluidos en el prompt.

Es relevante ahora porque ejemplifica el patron de modelos pequenos especializados que combinan recuperacion de informacion y ejecucion local en el navegador, sin depender de servidores. No es un modelo de proposito general: esta pensado para usarse con recuperacion y su calidad fuera de ese dominio es limitada. La licencia es CC BY-SA 4.0, derivada del corpus de Wikipedia utilizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 0,5 mil millones (base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B-Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | ONNX de 8 bits: `model_q4f16.onnx` (WebGPU, 591 MB) y `model_q4.onnx` (CPU/WASM, 1,2 GB); todas las matrices son de 8 bits pese al nombre |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY-SA 4.0 (base Apache-2.0) |
| Formato de pesos | safetensors, ONNX (transformers.js) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-0.5B-Instruct: un transformer decoder-only de 0,5 mil millones de parametros. Sobre el se aplico un ajuste LoRA con rango 16 en todas las capas lineales durante 2 epocas, y el adaptador resultante se fusiono en los pesos. El adaptador sin fusionar se distribuye en la carpeta `lora/` del repositorio.

Los datos de entrenamiento suman unos 20.000 ejemplos: preguntas plantilla derivadas de 286 hechos escritos a mano y verificados con fuentes, mas 17.019 preguntas y conversaciones cortas generadas por Qwen2.5-14B-Instruct (preguntas de si/no, afirmaciones falsas, replicas, seguimientos, comparaciones, listas, erratas y temas fuera de dominio). Cada prompt incluye los pasajes que devuelve el buscador del propio proyecto y cada respuesta se redacto y verifico a partir de esos pasajes. El prompt sigue el formato de chat de Qwen (etiquetas im_start/im_end) e incorpora hasta dos intercambios previos antes de los CASE FILES. La decodificacion recomendada es codiciosa con parada en la etiqueta de fin de turno. No se documenta en la model card el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles orientada a responder preguntas sobre el universo de Batman a partir de pasajes recuperados.
- Respuestas de consulta directa, preguntas de si/no, listas cortas y comparaciones.
- Manejo de seguimientos conversacionales (hasta dos intercambios previos de contexto en el prompt).
- Gestion de erratas en las preguntas (90% de acierto en la evaluacion).
- Rechazo de preguntas fuera de dominio o sin respuesta en los pasajes (100% en la categoria "should decline").
- Resistencia parcial a afirmaciones falsas y replicas del tipo "estas seguro?".
- Ejecucion en navegador mediante transformers.js, ONNX y WebGPU, o en CPU/WASM.
- No dispone de tool calling, function calling, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Demostracion educativa de RAG en el navegador: el modelo ilustra como combinar un buscador local, pasajes recuperados y un LLM pequeno para responder preguntas sin backend. Es adecuado por su tamano reducido y su formato ONNX listo para WebGPU.
- Asistente de consulta de un corpus cerrado: dado un conjunto de documentos verificados (aqui, hechos sobre Batman), el modelo responde citando los pasajes y declina cuando la respuesta no esta en ellos.
- Prototipado de chatbots de nicho: sirve para validar rapidamente un flujo de preguntas y respuestas sobre un dominio acotado antes de invertir en un modelo mayor.
- Evaluacion de tecnicas de ajuste LoRA: el repositorio incluye el adaptador y una evaluacion detallada por tipo de pregunta, util para estudiar el efecto del fine-tune sobre una base pequena.
- Aplicaciones offline o de bajo coste: al ejecutarse en cliente, evita costes de inferencia en servidor y funciona sin conexion una vez descargados los pesos.
- Filtrado y rechazo de consultas fuera de alcance: su comportamiento de declinar preguntas sin respaldo en los pasajes lo hace util como capa de control en sistemas de preguntas y respuestas.
- Banco de pruebas de cuantizacion: las dos variantes ONNX (WebGPU y CPU/WASM) permiten comparar latencia y calidad entre despliegues.

## Benchmarks y rendimiento

Evaluacion sobre 221 turnos escritos a mano en 171 conversaciones no vistas en entrenamiento, con la build de 8 bits:

| Tipo de pregunta | Acierto |
|---|---|
| Consultas directas | 96% |
| Si/no | 81% |
| "Estas seguro?" y afirmaciones falsas | 78% |
| Seguimientos | 76% |
| Listas | 89% |
| Comparaciones | 60% |
| Preguntas de dos partes | 50% |
| Erratas | 90% |
| Deberia declinar | 100% |
| **Total** | **83,7%** |

En precision completa el modelo alcanza el 85,1%. El modelo anterior, BatLM-360M, obtiene el 75,6% en las mismas preguntas. En la evaluacion completa (1.261 turnos, incluidos temas retenidos fuera del entrenamiento) el resultado es del 76,3%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por tamano, la variante WebGPU de 591 MB y la de CPU/WASM de 1,2 GB caben holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la variante WebGPU; la variante CPU/WASM funciona sin GPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas e incluso en el navegador.
- Opciones de despliegue: transformers.js (WebGPU o WASM), ONNX Runtime GenAI; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BatLM-v3-qwen05-r2 | 0,5B | no disponible | RAG de dominio (Batman), navegador | CC BY-SA 4.0 | Hugging Face, ONNX |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible | Proposito general, instrucciones | Apache-2.0 | Hugging Face |
| BatLM-360M (version anterior) | 0,36B | no disponible | RAG de dominio (Batman) | no disponible | Hugging Face |

La comparacion con la base Qwen2.5-0.5B-Instruct es directa: BatLM hereda su arquitectura y anade especializacion en el dominio con recuperacion. Frente a BatLM-360M, la version v3 mejora el acierto del 75,6% al 83,7% en el mismo conjunto de evaluacion. No se dispone de datos para comparar con otros modelos especializados en RAG de dominio.

## Limitaciones y advertencias

- Modelo de 0,5B: suele responder de forma incompleta a comparaciones y preguntas de dos partes (60% y 50% de acierto respectivamente).
- Pierde aproximadamente uno de cada cuatro seguimientos conversacionales.
- Puede aceptar como cierta una afirmacion falsa formulada con seguridad.
- Esta disenado exclusivamente para usarse con recuperacion; sin pasajes en el prompt su fiabilidad cae.
- Solo soporta ingles.
- La licencia CC BY-SA 4.0 obliga a compartir las obras derivadas bajo la misma licencia y a atribuir; conviene revisar las implicaciones para uso comercial.
- El corpus procede de Wikipedia (CC BY-SA 4.0); el proyecto es no oficial y Batman es una marca de DC Comics, sin afiliacion con DC ni Warner Bros.
- Riesgo de alucinacion fuera del dominio cubierto por los pasajes; el autor recomienda verificar los pasajes citados.
- No se documentan sesgos especificos mas alla de los derivados del corpus y del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chintanjv/BatLM-v3-qwen05-r2
- Demo: https://batlm.vercel.app
- Codigo fuente: https://github.com/chintanjv/BatLM
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
