# Lucasgitguy-co/Xiaomi-OCR-0-CORD-LoRA-GGUF

## Resumen

Xiaomi-OCR-0-CORD-LoRA-GGUF es un adaptador LoRA en formato GGUF para llama.cpp que especializa el modelo de OCR multimodal Xiaomi-OCR-0 (desarrollado por Xiaomi Research) en la extraccion de datos estructurados de recibos y tickets siguiendo el esquema del dataset CORD v2 de NAVER CLOVA. El adaptador, publicado por el usuario Lucasgitguy-co, convierte las respuestas del modelo base en JSON con claves del esquema CORD (menu, nm, cnt, price, subtotal_price, tax_price, total_price), lo que facilita su integracion en pipelines de digitalizacion de facturas.

Se trata de un LoRA de rango 8 con alpha 16 que cubre las 186 capas del modelo de lenguaje, con un tamano de fichero de apenas 0,011 GB. No es un modelo autonomo: requiere el modelo base Xiaomi-OCR-0 en cuantizacion GGUF (probado con la version Q4_K_M de prithivMLmods) junto con el proyector multimodal mmproj correspondiente. El adaptador se entrena en MLX sobre una base cuantizada a 4 bits y se convierte posteriormente a PEFT y a GGUF.

La relevancia de esta ficha es acotada: se trata de un experimento comunitario con 186 descargas y cero likes, sin benchmarks publicados, cuyo propio autor advierte de que el JSON generado suele estar malformado y de que el modelo mezcla claves en chino en respuestas a prompts solo de texto. Es util como referencia de como adaptar modelos OCR multimodales a esquemas de extraccion concretos, pero no como solucion lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer multimodal Xiaomi-OCR-0 |
| Parametros totales | 5.411.328 (adaptador); el modelo base completo no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 para el adaptador (fichero unico); el base probado en Q4_K_M |
| Idiomas soportados | no disponible (el autor reporta mezcla de claves en chino en salidas de texto) |
| Licencia | Apache-2.0 (adaptador y modelo base); datos CORD v2 en CC BY 4.0 |
| Formato de pesos | GGUF (adaptador LoRA); requiere base GGUF y mmproj-bf16 GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 y alpha 16 aplicado sobre las 186 capas del modelo de lenguaje de Xiaomi-OCR-0. Se entreno originalmente en MLX sobre una version del modelo base cuantizada a 4 bits, usando el dataset CORD v2 (naver-clova-ix/cord-v2) como datos de supervision para la tarea de extraccion de recibos. Posteriormente, el script `mlx_lora_to_peft.py` transpone las matrices A y B y fija alpha como 2,0 x rango 8 = 16, generando un adaptador PEFT que despues se convierte a GGUF con `convert_lora_to_gguf.py` de llama.cpp (checkout `1b6935b`) contra la revision `bbd8cf8` del modelo base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset mas alla de CORD v2, ni si se aplicaron tecnicas de RLHF o DPO. La validacion reportada por el autor se limita a comprobaciones de equivalencia: con base F16 y este LoRA se obtiene exactamente el mismo texto greedy que con un modelo fusionado a mano en 3 prompts de texto de 80 tokens, y el adaptador cambia la salida hacia claves CORD en dos prompts de recibos. No hay metricas cuantitativas de precision de extraccion.

## Capacidades

- Extraccion de campos de recibos en JSON siguiendo el esquema CORD (menu, nm, cnt, price, subtotal_price, tax_price, total_price).
- Procesamiento de imagen y texto conjuntamente (pipeline image-text-to-text) heredado del modelo base Xiaomi-OCR-0.
- Generacion de texto OCR a partir de imagenes de tickets, con preservacion de valores impresos como cadenas.
- Omision de campos ausentes en la salida JSON cuando el modelo lo respeta.
- Carga como adaptador LoRA en llama.cpp mediante `llama-mtmd-cli` con `--lora`.
- Compatibilidad con el modelo base cuantizado Q4_K_M de prithivMLmods sin errores de carga.
- No se ha documentado soporte de tool calling, function calling, agentes, modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Digitalizacion de tickets de compra en entornos de prototipado: el adaptador transforma la salida del OCR en claves CORD, lo que permite mapear directamente a un esquema de base de datos de gastos, aunque requiere validacion posterior por la tasa de JSON malformado.
- Prueba de concepto de extraccion estructurada con llama.cpp: sirve para evaluar el flujo completo (base GGUF + mmproj + LoRA) en local antes de invertir en un modelo mayor o en un servicio en la nube.
- Investigacion sobre adaptacion de modelos OCR multimodales: el repositorio documenta el pipeline MLX a PEFT a GGUF, util como referencia metodologica para otros experimentos de LoRA sobre modelos vision-lenguaje.
- Automatizacion de contabilidad personal o de pequenos negocios: con un postprocesado que repare el JSON, puede alimentar hojas de calculo o sistemas de gestion de gastos a partir de fotos de recibos.
- Evaluacion comparativa de esquemas de extraccion: permite contrastar las claves nativas del modelo base frente a las claves CORD impuestas por el adaptador en el mismo conjunto de imagenes.
- Entornos con recursos muy limitados: al ser un adaptador de 0,011 GB sobre una base Q4_K_M, el conjunto cabe en equipos modestos y permite experimentar con OCR multimodal sin GPUs de gama alta.
- Formacion y docencia: ejemplo practico de como un LoRA de bajo rango modifica el comportamiento de un modelo multimodal sin reentrenar los pesos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta comprobaciones cualitativas de equivalencia (mismo texto greedy que un modelo fusionado a mano en 3 prompts de texto de 80 tokens) y de cambio de comportamiento en dos prompts de recibos, sin cifras de precision, recall ni exactitud de extraccion de campos.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,011 GB en F16, por lo que el requisito real lo marca el modelo base.
- El modelo base probado es `Xiaomi-OCR-0.Q4_K_M.gguf` de prithivMLmods junto con `Xiaomi-OCR-0.mmproj-bf16.gguf`; el tamano exacto de estos ficheros no esta disponible en la informacion proporcionada.
- VRAM estimada para inferencia: no disponible de forma exacta; al tratarse de una base cuantizada a 4 bits y un adaptador minimo, es plausible que quepa en GPUs de consumo, pero no se confirma en la documentacion.
- GPU recomendadas: no disponible.
- Opciones de despliegue: llama.cpp mediante `llama-mtmd-cli` con `--lora` y `--mmproj`; no se documenta soporte en vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xiaomi-OCR-0-CORD-LoRA-GGUF (este) | 5,4 M (adaptador) | no disponible | LoRA para extraccion CORD sobre Xiaomi-OCR-0 | Apache-2.0 | Hugging Face, 186 descargas |
| Xiaomi-OCR-0 (base) | no disponible | no disponible | OCR multimodal general | Apache-2.0 | Hugging Face (xiaomi-research) |
| prithivMLmods/Xiaomi-OCR-0-GGUF | no disponible | no disponible | Cuantizaciones GGUF del base, sin LoRA | no disponible | Hugging Face |
| Xiaomi-OCR-0-Mirage-GGUF (mismo autor) | no disponible | no disponible | Base cuantizado sin LoRA | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes; la comparacion se limita a proposito, formato y licencia.

## Limitaciones y advertencias

- El propio autor advierte de que el JSON generado suele estar malformado, lo que exige un postprocesado robusto o un validador de esquema antes de cualquier uso real.
- El adaptador mezcla claves en chino en respuestas a prompts que son solo texto, lo que indica contaminacion del modelo base y riesgo de salidas incoherentes fuera del dominio de recibos.
- No hay benchmarks publicados: se desconoce la precision real de extraccion de campos y no puede compararse con alternativas especializadas.
- El adaptador no es autonomo: depende de una cuantizacion GGUF concreta del base (probada con Q4_K_M de prithivMLmods) y del mmproj correspondiente; cambios de version pueden romper la compatibilidad.
- El entrenamiento se realizo sobre una base cuantizada a 4 bits, lo que puede introducir degradacion respecto a un entrenamiento sobre pesos completos.
- Los datos CORD v2 son CC BY 4.0 y no se incluyen en el repositorio; su uso comercial requiere cumplir la atribucion de NAVER CLOVA.
- El modelo base y el adaptador son Apache-2.0, pero no se documentan restricciones adicionales ni garantias de calidad para produccion.
- Riesgo de alucinacion en campos ausentes o ilegibles: el modelo puede inventar valores numericos o claves no presentes en la imagen.
- No se documentan sesgos conocidos ni cobertura multilingue; la informacion sobre idiomas es no disponible.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/Lucasgitguy-co/Xiaomi-OCR-0-CORD-LoRA-GGUF
- Modelo base: https://huggingface.co/xiaomi-research/Xiaomi-OCR-0
- Cuantizaciones GGUF del base: https://huggingface.co/prithivMLmods/Xiaomi-OCR-0-GGUF
- Variante MLX del mismo autor: https://huggingface.co/Lucasgitguy-co/Xiaomi-OCR-0-CORD-MLX-LoRA
- Variante Mirage MLX: https://huggingface.co/Lucasgitguy-co/Xiaomi-OCR-0-Mirage-MLX
- Variante Mirage GGUF: https://huggingface.co/Lucasgitguy-co/Xiaomi-OCR-0-Mirage-GGUF
- Dataset CORD v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
