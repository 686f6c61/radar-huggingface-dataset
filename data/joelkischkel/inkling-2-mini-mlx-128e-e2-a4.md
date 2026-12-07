# joelkischkel/Inkling-2-Mini-MLX-128E-e2-a4

## Resumen

Inkling-2-Mini-MLX-128E-e2-a4 es una re-cuantizacion del modelo multimodal Inkling 2 Mini de Thinking Machines Lab, publicada por el usuario joelkischkel. El objetivo concreto es que el modelo completo, con sus 128 expertos, quepa en la memoria unificada de un Mac Apple Silicon de 16 GB. Para lograrlo, los expertos pasan de 3 bits a 2 bits (grupo de 64) y las capas de atencion de texto y el lm_head pasan de 8 bits a 4 bits, aplicando un ajuste por minimos cuadrados por grupo en lugar de min/max.

El modelo base es VisualInference/Inkling-2-Mini-MLX-3bit, a su vez derivado de Inkling 2 Mini (licencia Apache 2.0). Se distribuye en formato MLX safetensors, con 26.388.641.280 parametros totales y un repositorio de 9,2 GB. Esta pensado para ejecutarse con mlx-vlm 0.8.1 y con la app Inkling, que anade kernels Metal personalizados y una API compatible con OpenAI en localhost.

La relevancia de esta build es practica: demuestra que un MoE de ~26B con vision y tool calling puede correr a unos 18 tok/s en un portatil de 16 GB, a costa de una perdida medible de calidad (perplejidad 2,64 frente a 2,21 de la build de 3 bits con expertos en streaming desde SSD). Esta ficha documenta exclusivamente lo que declara la model card y los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con vision, familia inkling2_loop, ejecutada con mlx-vlm |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible (la model card indica 5 expertos por token, ampliable a 6) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos 2 bits (grupo 64); atencion de texto y lm_head 4 bits; resto igual que la build de 3 bits; etiqueta 8-bit en metadatos |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 9,2 GB en repositorio |

## Arquitectura y entrenamiento

La model card describe un MoE de la familia inkling2_loop con 128 expertos y capacidad multimodal (etiqueta mlx-vlm, base Inkling 2 Mini de Thinking Machines Lab). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La build original incluye una cabeza de decodificacion especulativa (mtp.safetensors) que esta re-cuantizacion deja fuera deliberadamente.

La innovacion tecnica de esta publicacion es el esquema de cuantizacion: los expertos bajan a 2 bits con grupo de 64 mediante un ajuste por minimos cuadrados por grupo en lugar de min/max, y la atencion de texto y el lm_head bajan a 4 bits con el mismo metodo. Segun el autor, el resultado pasa los mismos tests que la build de 3 bits (30/30 en evaluacion de respuesta exacta, 12/12 en tool calling de OpenAI, 6/6 en tareas de codigo con el harness pi). La app Inkling anade kernels Metal personalizados que elevan la decodificacion de 14,5 a 18+ tok/s en un M1.

## Capacidades

- Generacion de texto y razonamiento conversacional en ingles.
- Procesamiento multimodal (vision) por la integracion con mlx-vlm.
- Tool calling / function calling: 12/12 casos de OpenAI tool-calling superados segun la model card.
- Uso como agente: 6/6 tareas de codigo a traves del harness pi.
- Ejecucion local en Apple Silicon con memoria unificada de 16 GB.
- API compatible con OpenAI servida en http://127.0.0.1:8090/v1 mediante la app Inkling.
- Ajuste de numero de expertos por token (5 por defecto; 6 con un coste de +4 % de velocidad).
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Asistente local en portatil: ejecutar el modelo en un MacBook de 16 GB con mlx-vlm o la app Inkling para tareas de chat y razonamiento sin conexion, aprovechando los ~9,4 GB en RAM y los ~18,3 tok/s de decodificacion.
- Automatizacion de agentes con tool calling: integrar el endpoint compatible con OpenAI en flujos que requieran llamadas a funciones, dado que la build supera los 12 casos de tool calling declarados.
- Generacion y revision de codigo en local: usar el modelo dentro del harness pi u otro orquestador para tareas de codigo en un entorno de desarrollo sin GPU dedicada.
- Prototipado de pipelines multimodales: emplear la ruta mlx-vlm para experimentar con entrada de imagen y texto en un equipo de sobremesa Apple.
- Evaluacion de cuantizacion extrema: servir como referencia para medir el impacto de bajar expertos a 2 bits frente a la build de 3 bits (perplejidad 2,64 frente a 2,21) en tareas de respuesta exacta.
- Despliegue de bajo consumo en investigacion: montar un servidor local de inferencia para pruebas de agentes multi-paso con presupuesto de memoria ajustado.
- Demos y entornos educativos: ejecutar un MoE de ~26B en hardware de consumo para explicar arquitecturas MoE y tecnicas de cuantizacion.

## Benchmarks y rendimiento

Datos medidos por el autor en un MacBook Pro M1 de 16 GB, con 5 expertos por token:

| Metrica | Esta build (en RAM) | Build 3 bits (expertos desde SSD) |
|---|---|---|
| Memoria | ~9,4 GB | ~7,5 GB |
| Decodificacion | ~18,3 tok/s | ~7 tok/s |
| Perplejidad en texto neutro | 2,64 | 2,21 |
| Evaluacion de 30 preguntas con respuesta exacta | 30/30 | 30/30 |

Pruebas de agente declaradas: 12/12 en tool calling de OpenAI y 6/6 en tareas de codigo con el harness pi. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: ~9,4 GB en RAM para cargar el modelo completo con los 128 expertos; la build de 3 bits con streaming desde SSD requiere ~7,5 GB pero decodifica a ~7 tok/s.
- Hardware objetivo: Apple Silicon con 16 GB de memoria unificada (medido en M1 MacBook Pro).
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por el formato MLX; no disponible su rendimiento en esas plataformas.
- Cabe en GPU de consumo: no aplica en el sentido habitual; el destino es memoria unificada de Mac. No hay datos para GPUs NVIDIA o AMD.
- Despliegue: mlx-vlm 0.8.1 (`mlx_vlm.server --model <repo>`) y la app Inkling, que expone una API compatible con OpenAI en http://127.0.0.1:8090/v1.
- Latencia y throughput: ~18,3 tok/s en M1 con 5 expertos por token; 6 expertos cuesta un +4 % de velocidad. Los kernels Metal de la app Inkling elevan la decodificacion de 14,5 a 18+ tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (Inkling-2-Mini-MLX-128E-e2-a4) | 26,4B | no disponible | Expertos 2 bits, atencion 4 bits | Apache 2.0 | MLX, 74 descargas |
| VisualInference/Inkling-2-Mini-MLX-3bit | no disponible | no disponible | Expertos 3 bits, atencion 8 bits | Apache 2.0 (heredada) | MLX, base de esta build |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Original | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otras familias de modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad medible: la perplejidad sube de 2,21 (3 bits) a 2,64 (2 bits en expertos), aunque los tests de respuesta exacta y agente se mantienen.
- Solo ingles segun los metadatos del modelo; no se declaran otros idiomas.
- La cabeza de decodificacion especulativa (mtp.safetensors) se omite, por lo que no se aprovecha esa aceleracion.
- Dependencia del ecosistema MLX y Apple Silicon; no es portable a CUDA sin conversion adicional, no documentada.
- No se especifican sesgos conocidos ni tasas de alucinacion; al ser una re-cuantizacion agresiva, conviene validar en produccion.
- La longitud de contexto no esta documentada; la app Inkling menciona ajustes de memoria para contexto largo en 16 GB, pero sin cifras.
- Uso comercial permitido por Apache 2.0, sujeto a las condiciones de la licencia y a la licencia del modelo base.
- Repositorio con muy poca traccion (74 descargas, 1 like) y sin pipeline declarado; menor soporte comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joelkischkel/Inkling-2-Mini-MLX-128E-e2-a4
- Modelo base de la cuantizacion: https://huggingface.co/VisualInference/Inkling-2-Mini-MLX-3bit
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
