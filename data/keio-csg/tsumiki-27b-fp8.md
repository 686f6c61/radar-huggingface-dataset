# keio-csg/tsumiki-27b-fp8

## Resumen

TSUMIKI-27B-FP8 es la version cuantizada en Block-FP8 del modelo TSUMIKI-27B, desarrollado por el grupo Keio-CSG (Universidad de Keio). Se trata de un modelo especializado en generacion de codigo para diseno de circuitos integrados analogicos, concretamente para la generacion de layouts en el nodo tecnologico SKY130 de SkyWater. El modelo parte de Qwen/Qwen3.8-27B como base, sobre el que se ha aplicado un LoRA de rango 32 fusionado en fp32 y posteriormente cuantizado a FP8 de bloque 128x128.

La relevancia de este modelo radica en su especializacion vertical: no es un modelo generalista, sino una herramienta de asistencia para flujos EDA (Electronic Design Automation) orientada a la generacion de layouts analogicos verificables. Incluye un benchmark publico de 253 tareas sobre SKY130 y un ecosistema de herramientas (compilador, verificador) publicado en GitHub.

Arquitectura transformer heredada de Qwen3.8-27B con aproximadamente 27.781 millones de parametros, distribuida como un unico artefacto FP8 listo para servir con vLLM sin necesidad de cargar adaptadores LoRA por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B), LoRA r=32 fusionado y cuantizado a Block-FP8 |
| Parametros totales | 27.781.427.952 (~27,8 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens en la configuracion de referencia (`max-model-len 16384`); contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | Block-FP8 128x128, `float8_e4m3fn`, activaciones dinamicas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento

El modelo es un transformer derivado de Qwen/Qwen3.8-27B. Sobre el modelo base se entreno un adaptador LoRA de rango 32 especializado en generacion de layouts de circuitos integrados analogicos para SKY130. Ese adaptador se fusiono en fp32 con los pesos base y el resultado se cuantizo a Block-FP8 con granularidad de bloque 128x128 y formato `float8_e4m3fn`, con activaciones dinamicas. El resultado es un artefacto autonomo que se sirve directamente con vLLM sin `--enable-lora`.

La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es la cuantizacion por bloques que preserva la paridad funcional con el adaptador BF16 original: segun el autor, el modelo FP8 alcanza 21/32 en el benchmark de circuitos post-layout RC-PEX, identico al LoRA BF16 (21/32), con una ligera redistribucion entre subcategorias (17/20 Leaf-Electrical y 4/12 Hard-12 en FP8 frente a 18/20 y 3/12 en BF16). El modelo se distribuye junto a un ecosistema de codigo, compilador y verificador en el repositorio GitHub del proyecto.

## Capacidades

- Generacion de codigo especializado en layouts de circuitos integrados analogicos para el nodo SKY130.
- Generacion de descripciones de layout asistidas por las herramientas del proyecto (compilador y verificador incluidos en el repositorio).
- Razonamiento tecnico sobre restricciones de diseno analogico (presupuestos electricos, parásitos RC post-layout).
- Generacion de texto conversacional (pipeline `text-generation`).
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Generacion asistida de layouts analogicos en SKY130: el modelo produce descripciones de layout que el compilador del proyecto TSUMIKI traduce y verifica, reduciendo el tiempo de iteracion en diseno analogico.
- Verificacion de disenos post-layout: con el verificador del ecosistema, el modelo asiste en la comprobacion de presupuestos electricos (Leaf-Electrical) y restricciones duras (Hard-12) sobre circuitos extraidos con RC-PEX.
- Prototipado rapido en flujos EDA academicos: investigadores pueden usar el modelo para explorar variantes de topologia y layout sin escribir manualmente el codigo de descripcion.
- Automatizacion de tareas repetitivas de layout: generacion de bloques estandar y celdas analogicas recurrentes en un pipeline de diseno.
- Docencia e investigacion en diseno analogico asistido por IA: el benchmark publico de 253 tareas SKY130 permite evaluar y comparar aproximaciones de forma reproducible.
- Despliegue en infraestructura de una sola GPU: con 27,64 GiB de pesos cargados, se puede servir en una GPU de 48-96 GB o en 2x 24-32 GB, lo que facilita su integracion en laboratorios con recursos limitados.

## Benchmarks y rendimiento

| Benchmark | Resultado FP8 | Resultado BF16 LoRA |
|---|---|---|
| Post-layout RC-PEX (32 circuitos, presupuesto 4x5) | 21/32 | 21/32 |
| Leaf-Electrical (20 circuitos) | 17/20 | 18/20 |
| Hard-12 (12 circuitos) | 4/12 | 3/12 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. El benchmark especifico del dominio es el conjunto de 253 tareas SKY130 publicado por el autor.

## Requisitos de hardware

- VRAM de pesos cargados: 27,64 GiB en FP8.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (medido por el autor), A100 80 GB, H100, GPUs de 48-96 GB en general.
- Cabe en consumer GPU: si, en GPUs de 48 GB o superiores; tambien en configuracion 2x 24-32 GB.
- Despliegue: vLLM (`vllm serve keio-csg/tsumiki-27b-fp8 --language-model-only --max-model-len 16384`). Otras opciones (llama.cpp, Ollama, TGI) no estan documentadas para este artefacto FP8.
- Throughput medido (1x RTX PRO 6000 Blackwell, `max-model-len 16384`): 24,7 tok/s en un solo stream; 89,6 tok/s agregados con 4 peticiones concurrentes (22,4 tok/s por stream).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TSUMIKI-27B-FP8 | ~27,8 mil M | 16.384 (config. referencia) | Layout analogico SKY130 | Apache-2.0 | Hugging Face |
| TSUMIKI-27B (LoRA BF16) | ~27,8 mil M | no disponible | Layout analogico SKY130 | Apache-2.0 | Hugging Face |
| TSUMIKI-9B (LoRA) | ~9 mil M | no disponible | Layout analogico SKY130 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | ~27,8 mil M | no disponible | Generacion de texto general | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos especializados en EDA en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: su rendimiento fuera del dominio de layout analogico SKY130 no esta documentado y probablemente sea inferior al de su modelo base generalista.
- Riesgo de alucinacion en especificaciones de diseno: como todo modelo generativo, puede producir descripciones de layout sintacticamente validas pero electricamente incorrectas; se recomienda validar siempre con el verificador del proyecto.
- Rendimiento limitado en restricciones duras: solo 4/12 en la categoria Hard-12 del benchmark post-layout, lo que indica margen de mejora en los casos mas exigentes.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue optimo.
- Contexto de referencia limitado a 16.384 tokens en la configuracion probada; el contexto maximo real del modelo base no se especifica.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre la correccion de los disenos generados recae en el usuario.
- Ecosistema dependiente del repositorio GitHub del proyecto (compilador y verificador); el modelo por si solo no garantiza layouts verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keio-csg/tsumiki-27b-fp8
- Adaptador LoRA BF16: https://huggingface.co/keio-csg/tsumiki-27b-lora
- Variante 9B: https://huggingface.co/keio-csg/tsumiki-9b-lora
- Dataset de benchmark SKY130: https://huggingface.co/datasets/keio-csg/tsumiki-sky130-bench
- Repositorio GitHub (codigo, compilador, verificador): https://github.com/Keio-CSG/tsumiki
- Release v3.0: https://github.com/Keio-CSG/tsumiki/releases/tag/v3.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper de referencia: arXiv:2612.03056
