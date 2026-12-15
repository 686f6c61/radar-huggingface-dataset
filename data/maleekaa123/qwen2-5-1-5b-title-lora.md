# maleekaa123/qwen2.5-1.5b-title-lora

## Resumen

`maleekaa123/qwen2.5-1.5b-title-lora` es un adaptador LoRA (entrenado con QLoRA en 4 bits NF4) sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`, especializado en una tarea muy concreta: generar el titulo de un articulo cientifico a partir de su resumen (abstract). Lo publica el usuario de Hugging Face maleekaa123 y el codigo y los resultados completos estan enlazados desde la model card.

El adaptador no modifica la arquitectura del modelo base: se aplica como un modulo PEFT sobre las proyecciones de atencion y MLP, con rango r=16, alpha=32 y dropout 0.05, sumando 18.464.768 parametros entrenables (1,18 % del total). El entrenamiento se hizo sobre 2.000 ejemplos del dataset `CShorten/ML-ArXiv-Papers` durante 2 epocas (250 pasos) en una unica GPU T4 de Colab, con un pico de memoria de 5,86 GB.

Su relevancia es acotada pero clara: demuestra un flujo completo de ajuste fino eficiente en recursos (QLoRA sobre un modelo de 1,5B) para una tarea de generacion de texto cientifico, con evaluacion ROUGE frente al modelo base. El repositorio ocupa 0,1 GB y solo contiene los pesos del adaptador, por lo que requiere descargar el modelo base para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-1.5B-Instruct) |
| Parametros totales | 18.464.768 parametros entrenables en el adaptador (1,18 % del modelo base); total del base no disponible en la informacion proporcionada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion y computo en fp16 (configuracion de entrenamiento e inferencia indicada en la model card) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de la familia Qwen2.5. El ajuste se realizo con QLoRA: cuantizacion 4-bit NF4 con doble cuantizacion y computo en fp16, LoRA con r=16, alpha=32 y dropout 0.05 sobre todas las proyecciones de atencion y MLP. El optimizador fue `paged_adamw_8bit` con learning rate 2e-4 y planificador coseno, batch efectivo de 16 (4 x 4 de acumulacion de gradientes) y 2 epocas (250 pasos) sobre 2.000 ejemplos de entrenamiento del dataset `CShorten/ML-ArXiv-Papers`. Todo el entrenamiento cupo en una GPU T4 de Colab con un pico de 5,86 GB de memoria.

La tarea modelada es abstract -> titulo para articulos de machine learning. El prompt de uso emplea un mensaje de sistema que pide un titulo conciso y preciso, seguido del abstract y la marca "Title:". No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; la generacion de ejemplo usa decodificacion greedy con `max_new_tokens=40`.

## Capacidades

- Generacion de titulos de articulos cientificos de machine learning a partir de su abstract.
- Generacion de texto conversacional heredada del modelo base Qwen2.5-1.5B-Instruct (pipeline `text-generation`).
- Seguimiento de instrucciones mediante plantilla de chat (`apply_chat_template`) con mensaje de sistema y de usuario.
- Inferencia en 4 bits NF4 con `BitsAndBytesConfig` y carga del adaptador mediante `PeftModel`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion automatica de titulos en un pipeline de gestion de preprints: al recibir un abstract nuevo, el adaptador produce un titulo candidato en una sola pasada greedy, util como borrador para revisores o autores.
- Indexacion y catalogacion de articulos: generar titulos normalizados a partir de abstracts para bases de datos internas de literatura cientifica, donde el campo titulo falta o esta incompleto.
- Asistente de redaccion para investigadores: integrado en un editor, sugiere titulos alternativos mientras el autor escribe el abstract, con la ventaja de que el modelo base de 1,5B cabe en GPUs de consumo.
- Prototipado academico de QLoRA: sirve como referencia reproducible de un flujo completo de ajuste fino (dataset, hiperparametros, evaluacion ROUGE) para quien quiera replicar el proceso en una T4 gratuita.
- Clasificacion y resumen ligero en entornos con recursos limitados: al cargarse en 4 bits, puede desplegarse en una unica GPU pequena para tareas de generacion de texto corto sobre abstracts.
- Filtrado de articulos por tematica inferida del titulo generado: el titulo producido puede alimentar un clasificador o un motor de busqueda para agrupar preprints por area.

## Benchmarks y rendimiento

Evaluacion ROUGE sobre 100 abstracts reservados, con el mismo prompt y decodificacion greedy para ambos modelos:

| Metrica | Modelo base | Este adaptador |
|---|---|---|
| ROUGE-1 | 0.4121 | 0.4236 |
| ROUGE-2 | 0.2057 | 0.2445 |
| ROUGE-L | 0.3585 | 0.3868 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento completo con QLoRA 4-bit NF4 alcanzo un pico de 5,86 GB en una T4, por lo que la inferencia en 4 bits deberia situarse por debajo de esa cifra.
- GPU recomendadas: el entrenamiento se realizo en una unica NVIDIA T4 de Colab; no se documentan otras GPU.
- Cabe en GPU de consumo: si, en tarjetas con al menos ~6 GB de VRAM usando cuantizacion 4-bit NF4 (el dato concreto de VRAM de inferencia no esta publicado).
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `bitsandbytes` + `peft`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-1.5B-Instruct) | 18,46M entrenables (1,18 %) | no disponible | ROUGE-1 0.4236, ROUGE-2 0.2445, ROUGE-L 0.3868 | apache-2.0 | Hugging Face, 24 descargas |
| Qwen/Qwen2.5-1.5B-Instruct (base) | no disponible en la informacion | no disponible | ROUGE-1 0.4121, ROUGE-2 0.2057, ROUGE-L 0.3585 | apache-2.0 (segun la model card) | Hugging Face |
| Otros modelos de generacion de titulos | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es frente al modelo base, con mejoras de +0.0115 en ROUGE-1, +0.0388 en ROUGE-2 y +0.0283 en ROUGE-L. No se han encontrado en la informacion proporcionada otros adaptadores o modelos comparables de generacion de titulos de articulos.

## Limitaciones y advertencias

- Evaluacion sobre solo 100 ejemplos y una unica ejecucion: las diferencias pequenas, especialmente en ROUGE-1, pueden ser ruido estadistico.
- ROUGE mide solapamiento de palabras, no calidad del titulo; no se realizo evaluacion humana.
- Entrenado solo con abstracts de machine learning; puede no generalizar a otras disciplinas cientificas.
- Presupuesto de entrenamiento reducido (2.000 ejemplos, 2 epocas) y sin busqueda de hiperparametros.
- La model card advierte de revisar los terminos del dataset (`CShorten/ML-ArXiv-Papers`) antes de cualquier uso comercial.
- El adaptador no es autonomo: requiere descargar el modelo base `Qwen/Qwen2.5-1.5B-Instruct` y aplicar PEFT, con la dependencia adicional de `bitsandbytes` para la carga en 4 bits.
- Riesgo de alucinacion heredado del modelo base en generacion de texto libre; en esta tarea concreta el riesgo se limita a titulos plausibles pero inexactos respecto al abstract.
- Idiomas soportados no disponibles en la informacion proporcionada; el dataset de entrenamiento es en ingles.

## Enlaces

- Hugging Face: https://huggingface.co/maleekaa123/qwen2.5-1.5b-title-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Codigo y resultados completos: https://github.com/smalikazainab/qwen-qlora-title-generation
- Dataset: https://huggingface.co/datasets/CShorten/ML-ArXiv-Papers
