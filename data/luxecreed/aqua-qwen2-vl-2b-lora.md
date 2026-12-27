# LuxeCreed/Aqua-Qwen2-VL-2B-LoRA

## Resumen

Aqua-Qwen2-VL-2B-LoRA es un adaptador LoRA publicado por el usuario LuxeCreed sobre el modelo base Qwen2-VL-2B-Instruct, orientado a la clasificación de residuos flotantes en imágenes capturadas por drones (UAV) sobre superficies de agua. No es un modelo completo: el repositorio contiene únicamente los pesos del adaptador, la configuración de PEFT y la documentación, por lo que requiere cargar el backbone Qwen2-VL-2B-Instruct junto con el procesador para funcionar.

El adaptador resuelve una tarea muy acotada: recibe un recorte cuadrado de 384 × 384 píxeles centrado en un objeto flotante, junto con una caja delimitadora normalizada a 0–1000 en coordenadas relativas al recorte, y devuelve un JSON con la categoría del residuo (bottle, cap, foam, polythene, shoe o wrapper) y, opcionalmente, cinco atributos adicionales sobre visibilidad, relación con la vegetación, indicios de enredamiento, borde expuesto y estructuras cercanas. La interfaz está diseñada en chino, idioma único declarado en la model card.

Es relevante porque demuestra un caso de uso de ajuste fino mediante LoRA muy económico: 1.089.536 parámetros entrenables sobre un VLM de 2.000 millones de parámetros, con un pipeline reproducible (recortes de 384 × 384, cajas normalizadas, salida JSON estricta) y una evaluación publicada por el autor con métricas por clase. Su alcance es experimental y de nicho, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2-VL-2B-Instruct (transformer multimodal vision-language) |
| Parametros totales | 1.089.536 parámetros entrenables en el adaptador (el backbone Qwen2-VL-2B-Instruct no se incluye en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del backbone Qwen2-VL-2B-Instruct) |
| Tipos de cuantizacion | No disponible (la model card solo documenta inferencia en BF16) |
| Idiomas soportados | Chino (zh) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); el backbone requiere pesos safetensors de Qwen2-VL-2B-Instruct |

## Arquitectura y entrenamiento

El adaptador se inyecta sobre Qwen2-VL-2B-Instruct, un transformer multimodal de 2.000 millones de parámetros que procesa imagen y texto. El ajuste fino LoRA actúa únicamente sobre las proyecciones q_proj y v_proj de las capas de atención del modelo de lenguaje, con rango 8, alpha 16 y dropout 0,05. El resto del backbone permanece congelado en BF16. El entrenamiento se realizó durante 3 épocas, con tamaño de lote 4, acumulación de gradientes de 2, tasa de aprendizaje inicial de 0,0002 y semilla 42.

Los datos de entrenamiento suman 18.573 ejemplos: 18.477 de un solo campo (solo categoría) y 96 de seis campos. El conjunto proviene de AquaPlasticWaste 2026 (Veningston K, Ahsan Ul Haq, Shafiya Mushtaq y Dinesh Kumar R, 2026, Mendeley Data, DOI 10.17632/zshjxgfmc3.1, con datos fuente bajo CC BY 4.0) y de Aqua Mini (repositorio ostinato-labs/vlm-sft) para las muestras de seis campos. Las nuevas muestras se agruparon por número de fotograma y se aislaron los fotogramas adyacentes para evitar fugas entre particiones. El preprocesado recorta una región cuadrada de aproximadamente 3,5 veces la longitud del lado mayor del objeto y la reescala a 384 × 384; en inferencia se limita max_pixels a 392².

## Capacidades

- Clasificación de residuos flotantes en recortes de imágenes UAV en seis categorías: bottle, cap, foam, polythene, shoe y wrapper.
- Salida en JSON estricto con un vocabulario cerrado de valores, validado al 100 % en el test del autor (3.273/3.273 registros conformes en estructura y valores).
- Modo de un campo (solo category) o de seis campos (category, visibility, vegetation, wrap_sign, exposed_edge, near_structure).
- Localización condicionada a caja delimitadora: acepta coordenadas normalizadas [izquierda, arriba, derecha, abajo] en el rango 0–1000 relativas al recorte.
- Razonamiento visual de atributos contextuales: grado de visibilidad del objeto, contacto o solapamiento con vegetación, indicios de enredamiento, borde expuesto a agua abierta y proximidad de estructuras como muros, cascos o pilotes.
- Capacidad multilingüe limitada al chino; las instrucciones del sistema y del usuario están redactadas en chino.
- No soporta —según la información disponible— detección en imagen completa, rechazo de imágenes sin objetivo, ni habilidades de agente o tool calling.

## Casos de uso

- Monitorización ambiental de ríos y embalses: un pipeline de detección previa (caja del objeto) seguido de este adaptador permite categorizar residuos flotantes por tipo y generar inventarios por tramo fluvial con atributos de visibilidad y enredamiento.
- Planificación de operaciones de limpieza con drones: la salida con exposed_edge y near_structure informa de si el residuo es accesible desde agua abierta o está próximo a estructuras que complican la recogida.
- Evaluación de riesgo de enredamiento en vegetación: la etiqueta vegetation (separate/touching/overlap) y wrap_sign permiten estimar si un objeto puede quedar atrapado en vegetación acuática.
- Sistemas de vigilancia en tiempo real a bordo de UAV: el adaptador puede ejecutarse sobre recortes de 384 × 384 con generación en BF16 y hasta 96 tokens nuevos, en GPUs NVIDIA que soporten BF16.
- Análisis retrospectivo de conjuntos de imágenes aéreas: procesar lotes de recortes etiquetados previamente para categorizar residuos y comparar con anotaciones manuales.
- Investigación sobre VLM ajustados con LoRA: sirve como ejemplo reproducible de ajuste fino multimodal con PEFT (rango 8, alpha 16) y pipeline documentado con PyTorch 2.11, Transformers 4.57.3 y PEFT 0.18.
- Integración en pipelines de datos etiquetados: la salida JSON con vocabulario cerrado permite ingesta directa a bases de datos sin postprocesado complejo.

## Benchmarks y rendimiento

El autor publica evaluación propia sobre un test de 444 imágenes originales y 3.273 objetivos, con decodificación voraz, máximo de 96 tokens nuevos y último checkpoint (paso 6.966). El reparto es propio del proyecto (no un benchmark público estándar).

| Tarea | Resultado |
|---|---|
| Precisión de categoría (un campo) | 1.962 / 3.261 (60,17 %) |
| F1 macro (un campo) | 51,37 % |
| Acierto de categoría en Q&A de seis campos | 9 / 12 |
| Acierto de los seis campos completos | 4 / 12 |
| Conformidad de estructura y valores JSON | 3.273 / 3.273 |

| Categoría | Muestras | Precisión | Recuerdo | F1 |
|---|---:|---:|---:|---:|
| bottle | 290 | 72,51 % | 62,76 % | 67,28 % |
| cap | 121 | 68,97 % | 49,59 % | 57,69 % |
| foam | 1.093 | 65,28 % | 40,26 % | 49,80 % |
| polythene | 528 | 36,20 % | 66,10 % | 46,78 % |
| shoe | 25 | 22,22 % | 8,00 % | 11,76 % |
| wrapper | 1.204 | 72,81 % | 77,16 % | 74,92 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la model card; con el backbone Qwen2-VL-2B-Instruct en BF16 y un recorte de 384 × 384, la inferencia típica requiere del orden de 5–7 GB de VRAM (estimación no confirmada por el autor).
- GPU recomendadas: NVIDIA con soporte BF16; el autor ha probado con CUDA y pesos en torch.bfloat16.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas como RTX 3060 Ti/3070/4060/4090 con 8–24 GB, aunque no se documenta una lista concreta.
- Despliegue: la model card documenta exclusivamente carga vía Transformers + PEFT (Qwen2VLProcessor, Qwen2VLForConditionalGeneration y PeftModel) con attn_implementation="sdpa". No se documentan opciones tipo vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles. La decodificación configurada es voraz (do_sample=False, num_beams=1, use_cache=True) con máximo de 96 tokens nuevos, orientada a baja latencia por muestra.
- Entorno probado: Python 3.12, PyTorch 2.11.0, torchvision 0.26.0, Transformers 4.57.3, PEFT 0.18.0 y Accelerate 1.12.0.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Aqua-Qwen2-VL-2B-LoRA | LoRA sobre Qwen2-VL-2B-Instruct | 1.089.536 entrenables | No disponible | 60,17 % precisión de categoría (test propio) | No disponible | Hugging Face (LuxeCreed) |
| Qwen2-VL-2B-Instruct (base) | VLM generalista | 2.000 millones aprox. | Heredado del backbone | No documentado para esta tarea | No disponible en la información | Hugging Face (Qwen) |
| Modelos especializados de detección de residuos flotantes en UAV | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada modelos comparables directamente en la misma tarea (clasificación de residuos flotantes con atributos contextuales desde recortes UAV). La alternativa más directa es usar el backbone Qwen2-VL-2B-Instruct sin adaptar, aunque su rendimiento en esta tarea específica no está documentado.

## Limitaciones y advertencias

- El repositorio no incluye la licencia; cualquier uso comercial queda sujeto a verificación con el autor y a la licencia del backbone Qwen2-VL-2B-Instruct, que no se detalla en la model card.
- Rendimiento limitado: precisión de categoría del 60,17 % y F1 macro del 51,37 % en el test propio. La clase shoe está prácticamente sin aprender (recuerdo del 8 %, 2 aciertos de 25); foam se confunde con polythene en 436 casos.
- Las cajas delimitadoras anotadas presentan desplazamientos aparentes respecto al objeto visible; todas las muestras se puntuaron según la anotación original, lo que introduce ruido en las métricas.
- Los cinco atributos adicionales de las muestras de seis campos fueron etiquetados por IA y no pasaron revisión humana independiente; su fiabilidad es limitada.
- Varios registros pueden provenir de la misma imagen original o de escenas similares, lo que reduce la diversidad efectiva del test.
- No se evaluó detección en imagen completa, rechazo de peticiones sin objetivo, evitación de obstáculos ni rendimiento real de recogida.
- Idioma: el adaptador solo está entrenado y documentado en chino; su comportamiento con instrucciones en castellano no está verificado.
- Riesgo de alucinación en los campos categóricos: aunque la conformidad JSON alcanzó el 100 %, eso no garantiza que los valores sean correctos; el vocabulario cerrado mitiga el problema de formato, no el de contenido.
- Requiere un pipeline externo de detección para localizar el objeto y recortar la región cuadrada; no es una solución end-to-end.
- El adaptador no es un modelo autónomo: cualquier despliegue debe cargar el backbone Qwen2-VL-2B-Instruct y el procesador, lo que implica tamaño real de despliegue de 2.000 millones de parámetros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LuxeCreed/Aqua-Qwen2-VL-2B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Conjunto de datos AquaPlasticWaste 2026 (Mendeley Data, v1): https://doi.org/10.17632/zshjxgfmc3.1
- Licencia del conjunto de datos (CC BY 4.0): https://creativecommons.org/licenses/by/4.0/
- Repositorio con muestras Aqua Mini: https://github.com/ostinato-labs/vlm-sft/tree/4516dc70757c6f92dc8bf797d06759c50687cbac/data/aqua_mini
