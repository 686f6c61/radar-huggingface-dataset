# luisandrademe/nevera-vision-4b-lora

## Resumen

Nevera vision 4b lora es un adaptador LoRA desarrollado por luisandrademe sobre el modelo vision-lenguaje Qwen/Qwen3-VL-4B-Instruct (4.400 millones de parametros). Su proposito es leer fotografias de neveras, despensas o platos y devolver en JSON los ingredientes detectados con nombres en castellano, incluyendo cantidad estimada y un nivel de confianza. Es la etapa de vision del proyecto Nevera AI, que encadena foto, listado de ingredientes y sugerencia de recetas, servido localmente mediante Ollama sin coste de API.

El adaptador entrena 33 millones de parametros (solo en el modelo de lenguaje, con el codificador visual y el proyector congelados) y se distribuye bajo licencia Apache 2.0. La motivacion del ajuste es concreta: el modelo base es preciso pero conservador en fotos reales y omite aproximadamente un tercio de los ingredientes verificados por humanos. El objetivo es aumentar la exhaustividad (recall) sin degradar la precision, manteniendo la capacidad del modelo de nombrar alimentos fuera de cualquier conjunto cerrado de etiquetas.

La relevancia actual reside en su enfoque de destilacion automatica con correccion de etiquetas: se usan las propias respuestas del modelo base como objetivo de entrenamiento, corregidas unicamente donde existen etiquetas verificadas de Open Images V7. El adaptador se publica tanto en safetensors (via PEFT) como en GGUF Q4_K_M para Ollama, lo que permite desplegarlo en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer vision-lenguaje Qwen3-VL-4B-Instruct |
| Parametros totales | 4.400 millones (modelo base); adaptador de 33,0 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (pesos de texto) + proyector visual f16 (mmproj); adaptador en safetensors (fp16/fp32) |
| Idiomas soportados | es (nombres de ingredientes en castellano; claves JSON en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (para Ollama) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 y alpha 32 con dropout 0,05 sobre las proyecciones q, k, v, o, gate, up y down del modelo de lenguaje de Qwen3-VL-4B-Instruct. El codificador visual y el proyector permanecen congelados; la perdida se calcula unicamente sobre los tokens de respuesta. El entrenamiento se realizo en una sola GPU Tesla T4 (nivel gratuito de Kaggle) durante 62 minutos, con precision fp16 y pesos LoRA en fp32, AdamW con learning rate 1e-4, warmup del 5 %, decaimiento coseno y recorte de gradiente de 1,0. Se usaron 2 epocas y 146 pasos de optimizador con tamano de lote 1 y acumulacion de gradiente de 8, sobre imagenes de hasta 589.824 pixeles (768 x 768).

Los datos proceden del dataset luisandrademe/nevera-ingredients: fotografias con licencia CC BY de Open Images V7 con etiquetas verificadas por humanos para 34 clases de alimentos mapeadas a nombres en castellano. Las fotos de entrenamiento provienen del split de test de Open Images y el benchmark del split de validacion, sin solapamiento. Los objetivos se construyeron por destilacion automatica con correccion de etiquetas: el modelo base etiqueta cada foto con el prompt de produccion exacto, y su respuesta se corrige solo donde Open Images tiene etiquetas verificadas (se eliminan elementos verificados como ausentes, se anaden los verificados que omitio y se conservan con confianza alta los que acerto); todo lo no verificable se mantiene tal cual para preservar el vocabulario y el estilo del modelo base. Sobre 578 fotos de entrenamiento se conservaron 421 elementos verificados y 737 no verificables, se eliminaron 17 alucinaciones y se anadieron 190 elementos omitidos; en validacion (96 fotos) se conservaron 74 verificados y 133 no verificables, con 1 alucinacion eliminada y 27 elementos anadidos. La perdida de validacion paso de 0,7435 a 0,1041 (mejor valor en el paso 146).

## Capacidades

- Generacion de texto estructurado en JSON a partir de imagen y texto (pipeline image-text-to-text).
- Deteccion y listado de ingredientes en fotografias de neveras, despensas y platos.
- Estimacion de cantidad en texto libre (por ejemplo "4 unidades", "1 botella") y nivel de confianza (alta, media, baja).
- Nombres de alimentos en castellano con claves JSON en ingles.
- Reconocimiento de alimentos fuera del conjunto cerrado de 34 clases, gracias a la estrategia de destilacion que preserva el vocabulario del modelo base.
- Capacidades heredadas del modelo base Qwen3-VL-4B-Instruct (razonamiento visual y comprension de imagen), aunque el adaptador esta optimizado para la tarea de inventario de ingredientes.
- Soporte de tool calling y function calling: no documentado especificamente para este adaptador.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Capacidades multilingues: limitadas al castellano en la salida de ingredientes segun la model card.

## Casos de uso

- Inventario de nevera por foto: el usuario fotografia el interior de su nevera y el modelo devuelve un JSON con ingredientes, cantidades estimadas y confianza, que alimenta un motor de recetas. Es el caso de uso principal del proyecto Nevera AI y para el que fue entrenado.
- Sugerencia de recetas personalizadas: a partir del JSON de ingredientes, un sistema posterior cruza el inventario con una base de recetas y propone platos; el modelo aporta la etapa de percepcion con salida estructurada lista para consumir.
- Gestion de despensa y reduccion de desperdicio: fotografias periodicas de la despensa permiten detectar existencias y planificar la compra; la salida JSON con cantidades en texto libre facilita el post-procesado y la normalizacion (acentos, plurales, alias, duplicados).
- Aplicaciones de cocina sin coste de API: al ejecutarse localmente con Ollama y pesos GGUF Q4_K_M, permite desplegar la funcion de vision en un servidor propio o en un portatil sin depender de servicios en la nube.
- Prototipado rapido de asistentes culinarios: el adaptador se carga con PEFT sobre el modelo base en safetensors para experimentacion en Python, o como GGUF para integracion directa en Ollama con el renderer y parser qwen3-vl-instruct.
- Etiquetado asistido de imagenes de alimentos: la salida con niveles de confianza permite priorizar revision humana en flujos de anotacion; los elementos marcados como confianza baja o media pueden enviarse a validacion manual.
- Demostraciones educativas de destilacion automatica: el repositorio incluye notebook de entrenamiento en Kaggle y Colab, logs por paso y curvas de perdida, lo que lo convierte en un ejemplo reproducible de ajuste fino de un modelo vision-lenguaje con recursos gratuitos.

## Benchmarks y rendimiento

La model card indica que el GGUF servido se evalua con el mismo pipeline que el modelo base sobre 85 fotos de validacion de Open Images, con el prompt de produccion y el mismo post-procesado, y remite a la pagina /evals de la aplicacion para consultar los resultados. Sin embargo, los valores numericos concretos de esa evaluacion no estan incluidos en la informacion proporcionada.

No se han publicado resultados de benchmarks numericos (MMLU, HumanEval, GSM8K ni metricas de deteccion de ingredientes como precision o recall) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 4.400 millones de parametros; en GGUF Q4_K_M los pesos de texto ocupan aproximadamente 2,5-3 GB, mas el proyector visual f16 (mmproj) y el contexto. Se estima un consumo total en torno a 3,5-4,5 GB de VRAM, aunque la cifra exacta no esta publicada.
- GPU recomendadas: Tesla T4 (usada para el entrenamiento del adaptador), RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 6 GB o mas de VRAM en cuantizacion Q4_K_M; la cifra exacta no esta verificada en la informacion disponible.
- Opciones de despliegue: Ollama (ruta recomendada por el autor, con GGUF y Modelfile con renderer y parser qwen3-vl-instruct), llama.cpp para la conversion, y PEFT sobre safetensors para cargar el adaptador junto al modelo base en Python.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota de compatibilidad: Ollama no puede cargar un ajuste fino de Qwen3-VL desde safetensors en macOS, por lo que el autor distribuye la ruta GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| nevera-vision-4b-lora (este) | 4.400 M base + 33 M adaptador | no disponible | Apache 2.0 | Hugging Face (safetensors y GGUF) | Especializado en ingredientes en castellano con salida JSON |
| Qwen/Qwen3-VL-4B-Instruct | 4.400 M | no disponible | no disponible en la informacion | Hugging Face | Modelo base; preciso pero conservador, omite aproximadamente un tercio de los ingredientes verificados |
| Alternativas de vision-lenguaje de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El adaptador solo modifica el modelo de lenguaje; el codificador visual queda congelado, por lo que la calidad de percepcion depende del modelo base.
- Entrenado con solo 578 fotos de entrenamiento y 96 de validacion, y con 34 clases de alimentos verificadas; la cobertura de alimentos fuera de ese conjunto depende de la preservacion del vocabulario del modelo base y no esta garantizada.
- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar de Open Images V7, puede heredar sesgos de composicion y etiquetado de ese dataset.
- Riesgo de alucinacion: la propia model card documenta alucinaciones del modelo base (17 eliminadas en entrenamiento, 1 en validacion); persiste el riesgo de inventar ingredientes no presentes, mitigado parcialmente por el campo de confianza.
- Limitacion de idioma: la salida de ingredientes esta en castellano y las claves JSON en ingles; no se documenta soporte multilingue adicional.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-4B-Instruct tiene su propia licencia que debe verificarse por separado antes de un despliegue en produccion.
- Las cantidades son texto libre y estimaciones visuales, no medidas exactas; requieren normalizacion posterior (el autor aplica normalizacion de acentos, plurales, alias y duplicados en la aplicacion).
- La ruta de despliegue en macOS esta limitada a GGUF, ya que Ollama no carga el ajuste fino desde safetensors en ese sistema.
- No hay resultados de benchmarks publicados en la informacion disponible, por lo que el rendimiento real frente al modelo base no puede verificarse numericamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luisandrademe/nevera-vision-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset: https://huggingface.co/datasets/luisandrademe/nevera-ingredients
- GGUF para Ollama: https://huggingface.co/luisandrademe/nevera-vision-4b-GGUF
- Aplicacion en vivo: https://neveraai.ownlab.cloud
- Resultados de evaluacion: https://neveraai.ownlab.cloud/evals
- Codigo: https://github.com/Drakezair/nevera-ai
- Notebook de entrenamiento en Kaggle: https://kaggle.com/kernels/welcome?src=https://github.com/Drakezair/nevera-ai/blob/main/training/finetune.ipynb
- Notebook de entrenamiento en Colab: https://colab.research.google.com/github/Drakezair/nevera-ai/blob/main/training/finetune.ipynb
- Open Images V7: https://storage.googleapis.com/openimages/web/index.html
