# Kaushalb11/qwen2.5-vl-3b-drivelm-qlora

## Resumen

El modelo `Kaushalb11/qwen2.5-vl-3b-drivelm-qlora` es un adaptador LoRA (entrenado con QLoRA en 4 bits) sobre el modelo base `Qwen/Qwen2.5-VL-3B-Instruct`, un modelo de vision-lenguaje de 3.000 millones de parametros desarrollado por Alibaba Qwen. El adaptador ha sido entrenado por el usuario Kaushalb11, en el marco del proyecto DriveSense, para responder preguntas sobre escenas de conduccion del dataset DriveLM-nuScenes (percepcion, prediccion, planificacion y comportamiento).

El problema que resuelve es la adaptacion de un VLM generalista a un dominio muy especifico (conduccion autonoma con seis camaras de nuScenes empaquetadas en una rejilla de 1344x504 pixeles) con un coste computacional minimo: 800 frames de entrenamiento, una epoca y dos GPU T4 de Kaggle. Su relevancia es metodologica: demuestra que un ajuste QLoRA ligero (r=16, alpha=32) puede elevar la precision de respuestas si/no del 34,67 % en zero-shot al 79,33 % en escenas retenidas, y ROUGE-L de 5,37 a 63,39 en respuestas abiertas.

El repositorio ocupa 0,1 GB y contiene unicamente los pesos del adaptador en formato safetensors, no los pesos completos del modelo base. Es un prototipo de investigacion, no un modelo listo para produccion ni para uso en vehiculos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer vision-lenguaje Qwen2.5-VL-3B-Instruct |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 3.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-VL-3B-Instruct) |
| Tipos de cuantizacion | Entrenado en QLoRA 4-bit NF4; el adaptador se distribuye en safetensors (pesos LoRA) |
| Idiomas soportados | No disponibles (el modelo base soporta multiples idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-VL-3B-Instruct`, un transformer vision-lenguaje de 3.000 millones de parametros. El entrenamiento emplea QLoRA en 4 bits con cuantizacion NF4, rango r=16, alpha=32 y dropout de 0,05, aplicado a las proyecciones q/k/v/o y gate/up/down del modelo de lenguaje. No se modifican las capas del encoder visual ni se indica que se hayan entrenado.

Los datos de entrenamiento son 800 frames de DriveLM-nuScenes con hasta 6 turnos de pregunta-respuesta cada uno, durante 1 epoca, en 2 GPU T4 de Kaggle. La particion reserva el 10 % de las escenas de entrenamiento de DriveLM como conjunto de validacion, dado que el split oficial de validacion no tiene respuestas publicas. La entrada empaqueta las seis camaras de nuScenes en una unica rejilla de 1344x504 pixeles (fila superior: front-left, front, front-right; fila inferior: back-left, back, back-right), construida mediante el codigo `vlm/common.py` del proyecto. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento visual sobre escenas de conduccion representadas como rejilla de seis camaras.
- Respuesta a preguntas de percepcion, prediccion, planificacion y comportamiento (formato QA de DriveLM).
- Clasificacion binaria si/no sobre escenas de conduccion.
- Generacion de respuestas abiertas en lenguaje natural sobre la escena.
- Capacidades heredadas del modelo base Qwen2.5-VL-3B-Instruct (no verificadas en este adaptador): tool calling, agentes, multilingue, thinking mode y vision general.
- No se documenta soporte especifico de audio ni de video.

## Casos de uso

- Evaluacion academica de VLM en conduccion autonoma: el adaptador permite reproducir el protocolo de DriveLM-nuScenes con un coste de entrenamiento de dos T4 y 800 frames, util para comparar estrategias de adaptacion (LoRA frente a fine-tuning completo) en escenas retenidas.
- Investigacion en percepcion multi-camara: sirve como punto de partida para experimentar con el empaquetado en rejilla 1344x504 de las seis camaras de nuScenes y medir su impacto en tareas de QA visual.
- Prototipado de asistentes de explicacion de escena: el adaptador puede generar descripciones y respuestas abiertas (ROUGE-L 63,39 en el conjunto retenido) que ayuden a inspeccionar cualitativamente predicciones de un sistema de conduccion en laboratorio.
- Generacion de datos sinteticos de QA para conduccion: a partir de frames de nuScenes, el adaptador puede producir pares pregunta-respuesta etiquetados que sirvan para aumentar datasets de entrenamiento de otros modelos.
- Benchmark de cuantizacion y PEFT: al ser un adaptador de 0,1 GB, es adecuado para estudiar el impacto de QLoRA 4-bit NF4 en tareas de dominio especifico sin necesidad de infraestructura de gran escala.
- Docencia y formacion: como ejemplo completo y reproducible de entrenamiento QLoRA de un VLM con codigo de construccion de rejilla multi-camara incluido.

## Benchmarks y rendimiento

Resultados publicados por el autor en escenas retenidas (300 preguntas, las mismas para ambos modelos):

| Metrica | Zero-shot | Fine-tuned |
|---|---|---|
| Precision si/no | 34,67 % | 79,33 % |
| ROUGE-L en respuestas abiertas | 5,37 | 63,39 |
| BLEU en respuestas abiertas | 2,52 | 36,56 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base Qwen2.5-VL-3B-Instruct en precision bf16 requiere del orden de 6-8 GB de VRAM; en cuantizacion 4-bit puede caber en 4-6 GB, pero el autor no publica cifras.
- GPU recomendadas: el entrenamiento se realizo en 2x T4 (16 GB cada una) en Kaggle. Para inferencia, cualquier GPU con al menos 8 GB de VRAM deberia ser suficiente en bf16, aunque no se documenta.
- Cabe en GPU de consumo: previsiblemente si en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, segun el modelo base; no verificado por el autor.
- Opciones de despliegue: al ser un adaptador PEFT, debe cargarse junto con el modelo base mediante la libreria `peft` y `transformers`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en DriveLM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kaushalb11/qwen2.5-vl-3b-drivelm-qlora | Adaptador LoRA sobre 3B | No disponible | Precision si/no 79,33 %; ROUGE-L 63,39 (300 preguntas retenidas) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-VL-3B-Instruct (zero-shot) | 3B | No disponible | Precision si/no 34,67 %; ROUGE-L 5,37 | Apache 2.0 | Hugging Face |
| Otros adaptadores DriveLM | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Prototipo de investigacion: el autor indica explicitamente que no debe usarse en un vehiculo real.
- Entrenado sobre un subconjunto pequeno de nuScenes (800 frames, escenas de Boston y Singapur), por lo que la generalizacion a otras ciudades, condiciones meteorologicas o sensores no esta validada.
- Sesgos conocidos: no documentados, pero hereda los sesgos del modelo base y los del dataset nuScenes.
- Riesgo de alucinacion: presente como en cualquier VLM; las respuestas abiertas pueden contener descripciones no fieles a la escena.
- Limitaciones de contexto e idioma: no se documentan; el adaptador se entreno con preguntas en ingles del dataset DriveLM.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el dataset DriveLM-nuScenes tienen sus propias condiciones que deben verificarse antes de cualquier uso en produccion.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.
- Requiere cargar el modelo base Qwen2.5-VL-3B-Instruct junto con el adaptador; no es un modelo autonomo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Kaushalb11/qwen2.5-vl-3b-drivelm-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Dataset DriveLM-nuScenes: https://huggingface.co/datasets/OpenDriveLab/DriveLM
- Codigo de construccion de la rejilla multi-camara: `vlm/common.py` (referenciado en la model card, sin URL directa disponible)
