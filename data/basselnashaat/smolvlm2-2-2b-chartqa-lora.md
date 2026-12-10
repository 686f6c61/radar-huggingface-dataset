# BasselNashaat/SmolVLM2-2.2B-chartqa-lora

## Resumen

SmolVLM2-2.2B-chartqa-lora es un adaptador LoRA que ajusta el modelo vision-lenguaje HuggingFaceTB/SmolVLM2-2.2B-Instruct para responder preguntas sobre graficos (chart question answering). Lo desarrolla BasselNashaat como ejercicio practico del modulo 3 (vision-language models) del curso smol-course de Hugging Face, entrenado en una instancia gratuita de Colab con GPU T4. No es un modelo de proposito general, sino un experimento de ajuste fino supervisado sobre un modelo base ya publicado.

El adaptador anade 2.568.192 parametros entrenables sobre la arquitectura del modelo base (un transformer vision-lenguaje de 2.2B parametros con contexto de 16.384 tokens en su variante Instruct). El entrenamiento usa el dataset HuggingFaceM4/ChartQA con formato prompt+completion, de modo que solo la respuesta contribuye a la perdida, y emplea TRL con PEFT, r=8 y alpha=16 restringido a las proyecciones q_proj y v_proj.

Su relevancia es limitada y de caracter didactico: el propio autor reporta una mejora de 3 puntos porcentuales (del 51% al 54%) sobre 100 graficos de test, y advierte que la ganancia podria ser ruido estadistico. Resulta util como referencia de como plantear un ajuste LoRA de bajo coste sobre un VLM pequeno, y como ejemplo de las trampas metodologicas (sobreajuste leve, conjuntos de validacion pequenos, formato de datos que infla la perdida) que aparecen en este tipo de experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer vision-lenguaje SmolVLM2-2.2B-Instruct |
| Parametros totales | 2.2B en el modelo base; 2.568.192 parametros entrenables en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible; el adaptador se distribuye en safetensors y se uso fp16 en entrenamiento |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base por separado |
| Tamano del adaptador | 10,3 MB |
| LoRA | r=8, alpha=16, dropout 0.05, modulos q_proj y v_proj |
| Dataset de entrenamiento | HuggingFaceM4/ChartQA |
| Hardware de entrenamiento | Colab T4, fp16, 20,1 minutos, 5,11 GB de pico de memoria GPU |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolVLM2-2.2B-Instruct, un modelo vision-lenguaje que combina un codificador visual con un modelo de lenguaje transformer para tareas image-text-to-text. El ajuste es un SFT (supervised fine-tuning) con LoRA mediante TRL y PEFT, con r=8, alpha=16, dropout 0.05 y solo las proyecciones q_proj y v_proj adaptadas. Se entrena con formato images + prompt + completion, de forma que unicamente los tokens de la respuesta contribuyen a la perdida; las imagenes se redimensionan a 768 px en el lado mas largo (frente a los 1536 px por defecto). El regimen es de 100 actualizaciones con batch efectivo de 8 (1 x 8 de acumulacion), learning rate 1e-4 con schedule coseno, sobre 800 ejemplos y 50 de validacion.

La model card documenta cuatro correcciones necesarias respecto a la receta del curso: uso de fp16 en lugar de bf16 porque la T4 no soporta bf16; paso de un objeto Dataset en lugar de listas de Python para evitar un TypeError de TRL; uso del formato prompt+completion para no incluir 1.166 tokens de contexto frente a solo 3 de respuesta en el computo de la perdida; y evitar aplicar LoRA dos veces al no combinar get_peft_model con peft_config. Durante el entrenamiento la perdida de validacion sube en cada checkpoint (0.813, 0.845, 0.875, 0.881) mientras la de entrenamiento oscila entre 0.225 y 0.400, lo que el autor interpreta como posible sobreajuste leve, sin poder confirmarlo por el tamano y la seleccion no aleatoria del conjunto de validacion.

## Capacidades

- Respuesta a preguntas sobre graficos (chart question answering) en ingles: lectura de valores y comparaciones si/no.
- Procesamiento conjunto de imagen y texto en tareas image-text-to-text, heredado del modelo base.
- Generacion de respuestas cortas y conversacionales mediante plantilla de chat.
- Capacidad limitada de conteo y aritmetica sobre valores del grafico: el autor confirma que falla tanto antes como despues del ajuste.
- Soporte de tool calling, agentes, vision avanzada, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de valores puntuales de graficos en informes: el adaptador responde preguntas del tipo "cual fue el valor maximo mostrado" sobre una imagen de grafico, util para prototipos de automatizacion documental con volumen bajo.
- Comparaciones binarias entre series: preguntas de si/no sobre que categoria es mayor o menor, tarea en la que el autor observa respuestas correctas en la inspeccion manual de 10 casos.
- Base para experimentos docentes de fine-tuning de VLMs: sirve como plantilla reproducible de SFT con LoRA sobre ChartQA en hardware consumer, con el codigo y los hiperparametros documentados.
- Punto de partida para ajustes especializados en dominios concretos de visualizacion de datos, reutilizando el adaptador como inicializacion y ampliando el dataset.
- Evaluacion comparativa de pipelines de VQA sobre graficos: permite medir el efecto marginal de un ajuste LoRA de 10 MB frente al modelo base en un benchmark pequeno.
- Generacion de respuestas normalizadas en formato corto para sistemas de extraccion de datos tabulares a partir de imagenes, siempre con validacion humana posterior.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 100 graficos de test no vistos en entrenamiento. Se considera correcta una respuesta numerica dentro del 5% y una respuesta textual si coincide exactamente.

| Modelo | Respuestas correctas | Respuestas que cambiaron |
|---|---|---|
| Modelo base (SmolVLM2-2.2B-Instruct) | 51% | no aplica |
| Este adaptador | 54% | 60 de 100 |

| Paso | Perdida de entrenamiento | Perdida de validacion | Precision de tokens en validacion |
|---|---|---|---|
| 25 | 0.230 | 0.813 | 76,7% |
| 50 | 0.260 | 0.845 | 77,1% |
| 75 | 0.400 | 0.875 | 78,1% |
| 100 | 0.225 | 0.881 | 78,1% |

El autor advierte que la mejora de 3 puntos equivale a 3 graficos de 100 y podria deberse al azar, que la precision de tokens incluye tokens triviales como el marcador de fin y no refleja el porcentaje de graficos acertados, y que no se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en fp16: el entrenamiento con el modelo base completo consumio 5,11 GB de pico en una T4, por lo que la inferencia en fp16 requiere del orden de 5-6 GB de VRAM.
- GPU compatibles: T4 (16 GB), RTX 3060/4060/4090, A100, H100; cualquier GPU con al menos 6 GB de VRAM en fp16.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas en fp16; con cuantizacion de 8 o 4 bits el margen aumenta, aunque el adaptador no documenta recetas de cuantizacion.
- Despliegue: transformers con PEFT (PeftModel.from_pretrained), AutoModelForImageTextToText y AutoProcessor; no se documentan opciones con vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles; el unico dato temporal es el entrenamiento (20,1 minutos para 100 actualizaciones en T4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ChartQA (test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLM2-2.2B-chartqa-lora (este) | 2.2B base + 2,57M adaptador | no disponible | 54% en 100 graficos | apache-2.0 | Hugging Face (18 descargas) |
| SmolVLM2-2.2B-Instruct (base) | 2.2B | no disponible en la informacion | 51% en 100 graficos | apache-2.0 | Hugging Face |
| Otros adaptadores ChartQA sobre VLMs pequenos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Muestra de evaluacion muy pequena (100 graficos de test, 50 de validacion) y una sola ejecucion por configuracion; la mejora de 3 puntos no es estadisticamente concluyente.
- Perdida de validacion creciente en todos los checkpoints, compatible con sobreajuste leve; el autor no lo confirma por el tamano y la seleccion no aleatoria del conjunto de validacion.
- Debilidad en conteo y aritmetica sobre valores de graficos, tanto en el modelo base como en el adaptador.
- Entrenado con imagenes de 768 px en el lado mas largo; graficos muy detallados pueden perder texto pequeno.
- Solo documenta ingles; no hay informacion sobre otros idiomas.
- Riesgo de alucinacion en la lectura de valores y etiquetas del grafico, no cuantificado en la model card.
- Licencia apache-2.0 para el adaptador, pero la licencia de los datos de entrenamiento remite a la pagina del dataset ChartQA y debe revisarse antes de uso comercial.
- Requiere descargar y cargar el modelo base por separado; el repositorio del adaptador ocupa 0,0 GB.
- No hay informacion sobre sesgos, tool calling ni despliegue en produccion; no recomendado como componente critico sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BasselNashaat/SmolVLM2-2.2B-chartqa-lora
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-2.2B-Instruct
- Dataset ChartQA: https://huggingface.co/datasets/HuggingFaceM4/ChartQA
- Curso smol-course de Hugging Face: no disponible en la informacion proporcionada
- Paper de SmolVLM2: no disponible en la informacion proporcionada
- Repositorio o demo adicional: no disponible en la informacion proporcionada
