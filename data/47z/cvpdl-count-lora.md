# 47z/cvpdl-count-lora

## Resumen

cvpdl-count-lora es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario 47z sobre el modelo base Qwen/Qwen2.5-VL-3B-Instruct. Se trata de un ajuste fino supervisado orientado a una tarea muy concreta: deteccion de objetos mediante un esquema de "contar primero" (count-first), en el que el modelo emite una linea COUNT con el numero de instancias por clase antes de generar las cajas delimitadoras. El adaptador se entrena unicamente sobre las proyecciones del transformer de lenguaje (q/k/v/o/gate/up/down) con rango 64 y alpha 128, dejando el codificador visual congelado.

El modelo procede de un proyecto de fin de curso (CVPDL) y se distribuye como adaptador PEFT en formato safetensors, con un tamano de repositorio de aproximadamente 0,5 GB. No es un modelo de proposito general: su utilidad esta acotada a la deteccion de objetos guiada por categorias en texto, con resultados reportados sobre COCO, LVIS y VisDrone.

Su relevancia es principalmente metodologica: demuestra que un esquema de razonamiento explicito de conteo previo mejora la deteccion en el modelo base, con incrementos notables de F1@IoU 0.5 frente a la misma receta sin la linea COUNT (por ejemplo, 51,2 frente a 38,2 en VisDrone). No obstante, se trata de un artefacto de investigacion con cero descargas y sin licencia declarada, lo que limita seriamente su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal Qwen2.5-VL-3B-Instruct (vision-language) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-VL-3B-Instruct; no declarada en la model card) |
| Tipos de cuantizacion | No disponible (entrenado y evaluado en bf16; el adaptador se distribuye en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA / alpha | r 64 / alpha 128 |
| Modulos adaptados | q, k, v, o, gate, up, down (transformer de lenguaje); codificador visual congelado |
| Modelo base | Qwen/Qwen2.5-VL-3B-Instruct (bf16) |
| Libreria | peft |
| Tamano del repositorio | ~0,5 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-3B-Instruct, un modelo vision-language que combina un codificador visual con un transformer de lenguaje. El ajuste LoRA congela el codificador visual y entrena matrices de bajo rango (r 64, alpha 128) insertadas en las proyecciones de atencion y en las capas feed-forward (q/k/v/o/gate/up/down) del transformer de lenguaje. El entrenamiento consiste en un unico estadio de SFT (Supervised Fine-Tuning) de 4.000 pasos con batch efectivo de 32; el checkpoint publicado corresponde al paso 4.000.

La innovacion tecnica principal es el esquema count-first: el modelo se entrena para producir primero una linea `COUNT {"clase": n, ...}` con el recuento de instancias por categoria y, a continuacion, las cajas delimitadoras en coordenadas de la imagen de entrada escalada. El autor reporta que este esquema supera a la misma receta sin salida COUNT en las tres metricas evaluadas. No se detalla la composicion del dataset de entrenamiento ni si se emplearon tecnicas de RLHF o DPO; la informacion disponible solo indica SFT.

## Capacidades

- Deteccion de objetos guiada por categorias en texto: el usuario pasa una lista de clases separadas por comas en el prompt y el modelo devuelve cajas delimitadoras por instancia.
- Conteo explicito por clase previo a la deteccion (linea COUNT), lo que actua como paso intermedio de razonamiento.
- Generacion de coordenadas en pixeles de la imagen de entrada escalada, con conversion a pixeles de la imagen original realizada por el script `infer.py`.
- Capacidades heredadas del modelo base Qwen2.5-VL-3B-Instruct: comprension image-text-to-text, segun el pipeline declarado.
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingues: no disponibles (no declaradas).
- Capacidades especiales adicionales (thinking mode, audio, etc.): no disponibles; la unica capacidad especial documentada es el esquema count-first.

## Casos de uso

- Deteccion de objetos en imagenes de dominio general: dado un prompt con las clases de interes, el modelo devuelve el conteo y las cajas; adecuado para prototipos de anotacion asistida sobre COCO o LVIS, donde el autor reporta F1@IoU 0.5 de 65,9 y 59,7 respectivamente.
- Conteo de instancias en imagenes aereas o de dron: con la estrategia de ampliacion 2x2 descrita en el repositorio, el autor reporta F1 de 54,3 en VisDrone, lo que lo hace util para tareas de recuento en escenas densas.
- Preetiquetado para pipelines de anotacion: el modelo puede generar cajas iniciales que un revisor humano corrige, reduciendo el coste de etiquetado en datasets nuevos.
- Verificacion de inventario visual: el conteo explicito por clase permite contrastar el numero de objetos detectados con un recuento esperado, util en inspeccion o control de stock sobre imagenes.
- Investigacion en razonamiento visual: sirve como referencia reproducible para estudiar el efecto de pasos intermedios explicitos (count-first) en tareas de deteccion con modelos vision-language.
- Evaluacion comparativa de adaptadores LoRA: al publicarse el checkpoint final y el codigo de evaluacion, puede emplearse como linea base en experimentos de ajuste eficiente de Qwen2.5-VL-3B.

## Benchmarks y rendimiento

Resultados reportados por el autor (F1@IoU 0.5, media por clase):

| Dataset | Con COUNT (este modelo) | Sin COUNT (control) | Diferencia |
|---|---|---|---|
| COCO | 65,9 | 60,1 | +5,8 |
| LVIS | 59,7 | 58,4 | +1,3 |
| VisDrone | 51,2 | 38,2 | +13,0 |
| VisDrone (ampliacion 2x2) | 54,3 | No disponible | No disponible |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparaciones con modelos de deteccion especializados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10 GB de VRAM, segun la model card, en bf16 con el modelo base de 3B y el adaptador.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU con al menos 10 GB de VRAM. Encajan A100, H100, L40S, RTX 4090 (24 GB), RTX 4080 (16 GB) y RTX 3090 (24 GB).
- Cabe en GPU de consumo: si, en tarjetas con 12-16 GB o mas (RTX 4080, RTX 4090, RTX 3090), siempre que se disponga de suficiente memoria para el modelo base mas el adaptador.
- Opciones de despliegue: transformers + peft + accelerate para inferencia directa mediante `infer.py`; vLLM para evaluacion a gran escala (usado por el autor en `code/infer_vllm.py`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificacion es greedy, sin muestreo, con `max_new_tokens` de 10.000, lo que implica generaciones largas y coste de inferencia elevado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cvpdl-count-lora (este) | Adaptador sobre 3B | No disponible | Deteccion count-first | No disponible | Hugging Face, 0 descargas |
| Qwen2.5-VL-3B-Instruct (base) | 3B | No disponible en esta ficha | Vision-language general | Segun el modelo base | Ampliamente disponible |
| Adaptadores de deteccion sobre modelos VLM de 3B | ~3B | Variable | Deteccion de objetos | Variable | No disponible comparativa concreta |

No se dispone en la informacion proporcionada de comparaciones con modelos de deteccion especializados (por ejemplo, DETR, YOLO o Grounding DINO). La comparativa mas directa disponible es contra el propio modelo base sin el adaptador y contra la variante de entrenamiento sin salida COUNT, cuyos resultados se recogen en la seccion de benchmarks.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican condiciones de uso, incluido el uso comercial; debe tratarse como no apto para produccion hasta que el autor aclare la licencia.
- Artefacto de investigacion: cero descargas y cero likes en el momento de la consulta, sin mantenimiento ni soporte documentado.
- Dependencia estricta del prompt: la model card indica que es obligatorio incluir el fragmento `COUNT_THINK` de `infer.py`; sin el, el modelo no emite la linea COUNT y el comportamiento esperado no se garantiza.
- Coordenadas relativas a la imagen escalada: el modelo devuelve pixeles de la imagen de entrada escalada; es necesario reconvertirlas a la imagen original (lo hace `infer.py`), lo que introduce riesgo de error si se integra fuera de ese script.
- Ambito limitado: solo deteccion de objetos por clases dadas en texto; no se documentan otras capacidades del modelo base que puedan haberse degradado con el ajuste.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el conteo explicito puede producir recuentos incorrectos en escenas densas u objetos ocluidos.
- Idiomas no declarados: no se especifica el rendimiento en castellano ni en otras lenguas distintas de las usadas en el entrenamiento.
- Sesgos: no documentados; al entrenarse sobre COCO, LVIS y VisDrone, es probable que herede los sesgos de esas distribuciones (clases frecuentes, sesgo geografico y de dominio de las imagenes aereas).
- Coste de inferencia: decodificacion greedy con hasta 10.000 tokens nuevos, lo que puede implicar latencias altas en produccion.
- Contexto: no se declara la longitud de contexto efectiva del adaptador; debe asumirse la del modelo base, sin garantias adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/47z/cvpdl-count-lora
- Repositorio de codigo y datos del proyecto: https://github.com/47zzz/cvpdl-final
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
