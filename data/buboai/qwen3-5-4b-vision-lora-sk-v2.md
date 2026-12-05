# BuboAI/qwen3.5-4b-vision-lora-sk-v2

## Resumen

BuboAI/qwen3.5-4b-vision-lora-sk-v2 es un adaptador LoRA de FP16 publicado por BuboAI sobre el modelo base Qwen/Qwen3.5-4B. No se trata de un modelo completo, sino de un conjunto de pesos de ajuste fino (496 tensores FP16 distribuidos en 32 capas, con rango r=32, alpha=32.0 y rsLoRA activado) empaquetado para su uso en entornos Apple mediante dos runtimes distintos: mlx-swift-lm (a traves de LoRAContainer) y BuboCoreMLRunner (mediante lora_pack). Su tamano en disco es de aproximadamente 129,9 MB.

El adaptador esta especializado en el idioma eslovaco (etiqueta sk) y anade capacidades de vision sobre el modelo base, segun indica el propio nombre del repositorio. El objetivo declarado es permitir el intercambio en tiempo de ejecucion del adaptador dentro de aplicaciones iOS y macOS, lo que lo hace relevante para desarrolladores que necesiten desplegar ajustes de idioma o dominio sobre un modelo multimodal de 4.000 millones de parametros en silicio de Apple, aprovechando la Neural Engine a traves de CoreML.

La relevancia actual del artefacto radica en su enfoque de despliegue: no se distribuye como un checkpoint completo, sino como un complemento ligero y conmutables en caliente para el modelo base Qwen3.5-4B. La informacion publica disponible es muy limitada (cero descargas, cero likes, sin pipeline declarado ni idiomas listados en los metadatos de Hugging Face), por lo que esta ficha se limita a lo que el autor documenta en la model card y en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Qwen3.5-4B; compatible con MLX y CoreML (ANE) |
| Parametros totales | No disponible (adaptador de 129,9 MB; el modelo base Qwen3.5-4B tiene 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en FP16) |
| Idiomas soportados | Eslovaco (sk) segun la model card; metadatos de Hugging Face sin idiomas declarados |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensores FP16 para MLX (LoRAContainer) y paquete CoreML (lora_pack) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA con rango r=32, alpha=32.0 y rsLoRA habilitado, lo que da una escala efectiva de 5,6569. Contiene 496 tensores en FP16 repartidos en 32 capas del modelo base Qwen/Qwen3.5-4B. El uso de rsLoRA (rank-stabilized LoRA) implica que la escala se normaliza por la raiz del rango, un diseno habitual para estabilizar el entrenamiento en rangos relativamente altos como el empleado aqui.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card tampoco detalla la innovacion tecnica del entrenamiento mas alla del propio empaquetado dual: el mismo adaptador se puede cargar tanto en mlx-swift-lm como en BuboCoreMLRunner, lo que permite ejecutarlo en GPU unificada (MLX) o en la Neural Engine (CoreML) sin reentrenar. La orientacion a vision y a eslovaco se deduce del nombre del repositorio y de la etiqueta de idioma, no de una descripcion tecnica detallada.

## Capacidades

- Ajuste fino de bajo rango sobre Qwen3.5-4B para el idioma eslovaco (etiqueta sk).
- Capacidades de vision heredadas del modelo base, segun el nombre del repositorio (vision-lora).
- Intercambio en tiempo de ejecucion del adaptador dentro de aplicaciones iOS y macOS.
- Compatibilidad con dos runtimes: mlx-swift-lm (LoRAContainer) y BuboCoreMLRunner (lora_pack).
- Ejecucion en Apple Silicon, con opcion de aceleracion por Neural Engine via CoreML.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo thinking ni audio.

## Casos de uso

- Aplicaciones iOS con soporte de eslovaco: el adaptador se carga sobre Qwen3.5-4B en mlx-swift-lm para ofrecer generacion de texto en eslovaco dentro de una app nativa, con un incremento de tamano de solo 129,9 MB sobre el modelo base.
- Procesamiento de imagenes con descripcion en eslovaco: al tratarse de un adaptador de vision, puede emplearse para tareas de captioning o respuesta a preguntas sobre imagenes en eslovaco en dispositivos Apple.
- Despliegue en la Neural Engine: mediante BuboCoreMLRunner y el paquete lora_pack, el adaptador puede ejecutarse en la ANE de iPhone o Mac, reduciendo el consumo energetico frente a la GPU.
- Conmutacion de adaptadores por idioma o dominio: el diseno runtime-swappable permite cargar y descargar el adaptador en caliente segun la locale del usuario, sin reiniciar la aplicacion.
- Asistentes locales sin conexion: al ejecutarse sobre Apple Silicon con MLX, es adecuado para asistentes de texto o vision que deban funcionar sin enviar datos a la nube.
- Prototipado de ajustes de idioma de bajo coste: investigadores que quieran evaluar el efecto de un LoRA eslovaco sobre Qwen3.5-4B pueden cargar este adaptador sin disponer de infraestructura de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; depende del modelo base Qwen3.5-4B. El adaptador anade 129,9 MB en FP16.
- GPU recomendadas: hardware Apple Silicon (serie M de macOS y chips A de iOS) por el soporte de MLX y CoreML; no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon, al ser el adaptador un complemento ligero del modelo base de 4.000 millones de parametros.
- Opciones de despliegue: mlx-swift-lm (LoRAContainer) y BuboCoreMLRunner (lora_pack). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| BuboAI/qwen3.5-4b-vision-lora-sk-v2 | Adaptador LoRA (base 4B) | No disponible | Apache 2.0 | FP16 MLX/CoreML | Ajuste eslovaco + vision sobre Qwen3.5-4B |
| Qwen/Qwen3.5-4B (modelo base) | 4.000 millones | No disponible | No disponible | Safetensors y otros | Modelo multimodal completo |
| Adaptadores LoRA genericos sobre Qwen | Variable | No disponible | Segun autor | Safetensors, MLX | Ajuste de dominio o idioma |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada. El unico punto de referencia documentado es el modelo base Qwen/Qwen3.5-4B, sobre el que este adaptador se aplica.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar el modelo base Qwen/Qwen3.5-4B para funcionar.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni evaluaciones de calidad; no hay evidencia publicada de su rendimiento real.
- El soporte de idiomas se limita, segun la documentacion, al eslovaco; no se declaran otros idiomas en los metadatos de Hugging Face.
- No se especifica la longitud de contexto soportada ni el comportamiento del adaptador en contextos largos.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion de la comunidad ni casos de uso reportados.
- La licencia Apache 2.0 permite uso comercial, pero el autor no detalla restricciones adicionales sobre el modelo base ni sobre los datos de entrenamiento del adaptador.
- El despliegue esta orientado exclusivamente a Apple Silicon (MLX y CoreML); no se documenta compatibilidad con CUDA, ROCm ni otras plataformas.
- No se documenta el proceso de entrenamiento (datos, tokens, tecnicas de alineacion), lo que dificulta auditar su comportamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuboAI/qwen3.5-4b-vision-lora-sk-v2
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este adaptador.
