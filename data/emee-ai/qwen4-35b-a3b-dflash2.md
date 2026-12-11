# emee-ai/Qwen4-35B-A3B-Dflash2

## Resumen

Qwen4-35B-A3B-Dflash2 es un modelo borrador (draft model) de decodificacion especulativa desarrollado por Inco AI y publicado en Hugging Face bajo el identificador `emee-ai/Qwen4-35B-A3B-Dflash2`. No es un modelo de lenguaje autonomo: se ejecuta dentro de un servidor de decodificacion especulativa y propone tokens que el modelo objetivo `Qwen/Qwen4-35B-A3B` verifica. Su funcion es acelerar la inferencia del modelo grande sin alterar la distribucion de salida.

Tecnicamente implementa DFlash 2, un enfoque de block diffusion que predice un bloque completo de tokens en una sola pasada y conserva los mejores candidatos en cada posicion, tras lo cual un selector ligero traza una ruta coherente entre ellos. La columna vertebral incorpora convoluciones dinamicas de dos tomas (two-tap dynamic convolutions) que evitan la degradacion de la propuesta hacia el final del bloque.

El modelo es un finetune de `RadixArk/Qwen4-35B-A3B-Dflash2` sobre datos de contexto largo. A pesar de la nomenclatura "35B-A3B" heredada del modelo objetivo, los pesos reales de este repositorio suman 395.158.784 parametros (aproximadamente 0,4 mil millones) y ocupan 0,8 GB, lo que refleja su naturaleza de borrador compacto. Su relevancia actual radica en que permite reducir la latencia de un modelo MoE grande manteniendo decodificacion sin perdida (lossless).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block diffusion drafter con selector de ruta candidata y convoluciones dinamicas de dos tomas |
| Parametros totales | 395.158.784 |
| Parametros activos | no disponible (el modelo no es MoE; la etiqueta A3B procede del modelo objetivo) |
| Longitud de contexto | no disponible (entrenado sobre datos de contexto largo, sin cifra publicada) |
| Tipos de cuantizacion | no disponible; el ejemplo de servicio usa KV cache del borrador en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | RadixArk/Qwen4-35B-A3B-Dflash2 (finetune) |
| Modelo objetivo | Qwen/Qwen4-35B-A3B |
| Tamano del repositorio | 0,8 GB |
| Inferencia standalone | no (requiere servidor de decodificacion especulativa) |

## Arquitectura y entrenamiento

DFlash 2 es un borrador de difusion por bloques para decodificacion especulativa. En lugar de generar tokens de uno en uno, predice un bloque entero en una unica pasada y mantiene los mejores candidatos en cada posicion del bloque. Un selector ligero posterior traza una trayectoria coherente a traves de esos candidatos, de modo que el resultado es una secuencia de propuestas que el modelo objetivo puede verificar en paralelo. La columna vertebral emplea convoluciones dinamicas de dos tomas para que la calidad de la propuesta no decaiga hacia el final del bloque, un problema habitual en los borradores de difusion por bloques.

El modelo se ha afinado a partir de `RadixArk/Qwen4-35B-A3B-Dflash2` sobre datos de contexto largo, segun la model card. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esa informacion no esta disponible. La innovacion clave es que la decodificacion es sin perdida: la salida greedy coincide exactamente con la del modelo objetivo y el muestreo preserva su distribucion, de forma que la aceleracion no introduce degradacion de calidad. El tamano de bloque empleado en el ejemplo de servicio es de 8 tokens.

## Capacidades

- Generacion de tokens borrador para decodificacion especulativa sobre `Qwen/Qwen4-35B-A3B`.
- Prediccion paralela de bloques de tokens con retencion de multiples candidatos por posicion.
- Seleccion de ruta coherente mediante un selector ligero entrenado junto al borrador.
- Decodificacion sin perdida: la salida greedy es identica a la del modelo objetivo y el muestreo conserva la distribucion.
- Verificacion por bloques (`--speculative-use-block-verification`) en el servidor SGLang.
- Soporte de contexto largo gracias al finetune sobre datos de esa naturaleza.
- Integracion con SGLang mediante el algoritmo especulativo `DFLASH`.
- No soporta por si mismo tool calling, agentes, vision, audio ni modo de razonamiento: esas capacidades residen en el modelo objetivo que verifica las propuestas.

## Casos de uso

- Aceleracion de inferencia en produccion: desplegar `Qwen/Qwen4-35B-A3B` con SGLang y este borrador reduce la latencia por token al verificar varios tokens propuestos en cada paso del modelo objetivo.
- Servicio de chat interactivo de baja latencia: al mantener la distribucion del modelo objetivo, se puede usar en atencion al cliente o asistentes conversacionales sin cambiar la calidad de las respuestas.
- Procesamiento de documentos largos: el finetune sobre contexto largo hace que el borrador sea adecuado para cargas con prompts extensos, donde la decodificacion especulativa aporta mas beneficio.
- Generacion de codigo en pipelines: integrado en un servidor SGLang detras de una API compatible con OpenAI, acelera tareas de autocompletado y generacion de codigo sin alterar la salida del modelo base.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como referencia reproducible para medir tasas de aceptacion y speedup frente a otros borradores.
- Despliegue con cuantizacion FP4 del objetivo: el ejemplo oficial combina el objetivo `RadixArk/Qwen4-35B-A3B-NVFP4` con este borrador, lo que permite servir el modelo grande en FP4 manteniendo el borrador en bf16.
- Investigacion sobre difusion por bloques: util como implementacion de referencia de DFlash 2 para estudiar selectores de ruta y convoluciones dinamicas en borradores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de aceptacion, speedup ni comparaciones numericas con otros borradores.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 0,8 GB en bf16 segun el tamano del repositorio; el espacio adicional depende del modelo objetivo.
- El requisito dominante es el del modelo objetivo `Qwen/Qwen4-35B-A3B`, no el del borrador, que es comparativamente minusculo.
- GPU recomendadas: no disponibles de forma especifica; el ejemplo oficial usa el build de SGLang para Qwen4 y el objetivo en NVFP4, lo que sugiere GPUs con soporte de FP4 (familia Blackwell o superior) para esa configuracion concreta.
- Cabe en GPU de consumo en lo que respecta al borrador; el modelo objetivo determina si el conjunto completo es viable en una GPU consumer.
- Opciones de despliegue: SGLang con `--speculative-algorithm DFLASH`, `--speculative-dflash-block-size 8`, `--speculative-draft-kv-cache-dtype bf16` y `--speculative-use-block-verification`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Advertencia de despliegue: mantener la KV cache del borrador en bf16; con la KV cache FP4 por defecto del objetivo, el borrador falla durante la captura de CUDA graphs.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| emee-ai/Qwen4-35B-A3B-Dflash2 | Borrador DFlash 2 para Qwen4-35B-A3B | 395 M | no disponible | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Borrador DFlash 2 original del que deriva | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | Modelo objetivo MoE | 35B totales, 3B activos (segun nomenclatura) | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje autonomo: la model card marca `inference: false` y requiere un servidor de decodificacion especulativa con el modelo objetivo.
- Solo es compatible con `Qwen/Qwen4-35B-A3B` y variantes derivadas; no funciona como borrador de otros modelos.
- Requiere un build especifico de SGLang para Qwen4; otras versiones o frameworks no estan soportados segun la documentacion.
- La KV cache del borrador debe mantenerse en bf16; usar FP4 provoca fallos en la captura de CUDA graphs.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones idiomaticas propias; al preservar la distribucion del objetivo, hereda las caracteristicas de este.
- No hay informacion publicada sobre el dataset de entrenamiento ni sobre procesos de alineacion, lo que limita la evaluacion de riesgos.
- Licencia Apache 2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo objetivo y del repositorio del que deriva.
- El numero de descargas (83) y de likes (0) es bajo, lo que sugiere poca validacion comunitaria hasta la fecha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emee-ai/Qwen4-35B-A3B-Dflash2
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Objetivo en NVFP4 usado en el ejemplo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Blog de DFlash 2: https://inco.ai/blog/dflash2/
- Repositorio GitHub: https://github.com/z-lab/dflash
- Notas de servicio de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2#serving-with-sglang
