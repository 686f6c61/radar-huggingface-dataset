# chandranarvind/qwen3-1.7b-receipt-extractor-GGUF

## Resumen

Qwen3-1.7B receipt extractor es un ajuste fino del modelo Qwen3-1.7B de Alibaba, especializado en la extraccion estructurada de datos de recibos y tickets de compra en formato JSON. Lo desarrolla el usuario independiente chandranarvind y se distribuye en cuantizaciones GGUF para su uso en hardware de consumo. El modelo base subyacente es un transformer denso de 1.720.574.976 parametros, y este repositorio contiene exclusivamente las versiones cuantizadas del adaptador ya fusionado, pensadas para Ollama y llama.cpp.

La relevancia de esta ficha radica en que ejemplifica el patron de especializacion de modelos pequenos para tareas de extraccion documental (document AI) con coste de inferencia practicamente nulo en local. El autor compara el coste de procesar un millon de recibos con Claude Haiku (unos 84 dolares) frente a ejecucion en un portatil, lo que ilustra el atractivo economico del enfoque.

El modelo fue entrenado sobre el dataset CORD v2 (recibos de restaurante indonesios, en rupias) mediante LoRA con la libreria Unsloth, y se evalua con metricas F1 sobre los campos extraidos. La model card reporta resultados detallados por cuantizacion en un MacBook Pro con Apple Silicon, incluyendo tiempos por recibo y throughput.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino con LoRA sobre el modelo base |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q2_K (GGUF) |
| Idiomas soportados | en, id (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 3,7 GB); el adaptador original se distribuye por separado |
| Tamano de los ficheros | Q8_0: 1,83 GB; Q4_K_M: 1,11 GB; Q2_K: 0,78 GB |
| Dataset de entrenamiento | naver-clova-ix/cord-v2 |
| Modelo base | chandranarvind/qwen3-1.7b-receipt-extractor |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso de la familia Qwen3, y se especializa mediante un ajuste LoRA entrenado con Unsloth sobre el dataset CORD v2, compuesto por recibos de restaurante indonesios con anotaciones estructuradas. La tarea aprendida es de extraccion a JSON con un esquema fijo: una lista de items (nombre, cantidad y precio) mas los campos subtotal, tax y total, con valores nulos cuando el dato no aparece en el recibo.

Un detalle tecnico relevante que reporta el autor es que el adaptador se entreno sobre una base cuantizada a 4 bits (QLoRA) y posteriormente se fusiono en pesos completos de 16 bits para la exportacion. El autor sugiere que esta discrepancia explica la brecha de rendimiento observada entre el adaptador original (0,97 de F1 en GPU) y todas las versiones GGUF (en torno a 0,90). No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Extraccion de entidades de recibos a JSON estructurado con un esquema fijo de claves.
- Normalizacion de precios a numeros planos en la divisa del recibo (por ejemplo, 60.000 se interpreta como 60000).
- Manejo de campos ausentes devolviendo null.
- Copia literal de los nombres de los items tal como aparecen escritos.
- Generacion de texto conversacional heredada del modelo base Qwen3.
- Soporte de modo thinking del modelo base, que en este caso debe desactivarse para la tarea de extraccion.
- Idiomas: ingles e indonesio segun la model card; el entrenamiento se realizo sobre recibos en indonesio.
- No se documenta soporte de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Digitalizacion masiva de tickets de restaurante: procesar lotes de recibos escaneados u OCRizados y obtener JSON estructurado listo para ingestar en una base de datos contable, con un coste marginal nulo en hardware local.
- Automatizacion de gastos en pequenos negocios: extraer subtotal, impuestos y total de cada ticket para conciliacion de caja sin depender de APIs de pago.
- Procesamiento en el borde (edge): ejecucion en un portatil o mini-PC sin conexion a internet, util en entornos con requisitos de privacidad o conectividad limitada.
- Pipeline de OCR mas extraccion: encadenar un motor de OCR con este modelo para convertir texto de recibos en registros estructurados verificables.
- Prototipado rapido de soluciones de document AI: gracias al formato GGUF y a la compatibilidad con Ollama, permite validar un flujo de extraccion en minutos.
- Filtrado y validacion de datos: usar el modelo para enriquecer o contrastar etiquetas existentes en un corpus de recibos antes de un entrenamiento mayor.
- Generacion de datos sinteticos de prueba: producir JSON de ejemplo a partir de recibos de muestra para pruebas de integracion de sistemas de contabilidad.

## Benchmarks y rendimiento

Resultados reportados por el autor en un MacBook Pro con Apple Silicon usando Ollama, sobre 100 recibos:

| Fichero | Tamano | Total (score) | F1 de nombres de item | Segundos por recibo | Tokens/s | Veredicto |
|---|---|---|---|---|---|---|
| Q8_0 | 1,83 GB | 0,90 | 0,852 | 1,84 | 65 | Funciona |
| Q4_K_M | 1,11 GB | 0,91 | 0,832 | 1,28 | 96 | Recomendado |
| Q2_K | 0,78 GB | 0,00 | 0,000 | 5,23 | 101 | Roto: 0/100 JSON validos, 12 bucles infinitos |

El autor indica que Q8 y Q4 puntuan practicamente igual y que a 2 bits el modelo no produce JSON valido. Tambien senala que el adaptador original alcanzo 0,97 en GPU, mientras que todas las versiones GGUF se quedan en torno a 0,90. La evaluacion se hizo sobre 100 recibos, de modo que cada recibo equivale a un punto porcentual y las diferencias inferiores a unos 3 puntos quedan dentro del ruido. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2 GB para Q4_K_M, unos 2 GB para Q8_0 y menos de 1 GB para Q2_K, aunque esta ultima cuantizacion no es funcional.
- Cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en equipos sin GPU dedicada mediante CPU.
- Validado por el autor en un MacBook Pro con Apple Silicon, lo que confirma su viabilidad en portatiles.
- Opciones de despliegue: Ollama (comando documentado), llama.cpp y cualquier runtime compatible con GGUF.
- Throughput reportado: 96 tokens/s con Q4_K_M y 65 tokens/s con Q8_0 en Apple Silicon; latencia de 1,28 s y 1,84 s por recibo respectivamente.
- Recomendacion del autor: usar Q4_K_M, con thinking desactivado y temperatura 0 (decodificacion greedy).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B receipt extractor (este) | 1,72 B | no disponible | Extraccion de recibos a JSON | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-1.7B base | 1,72 B | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Claude Haiku (API) | no disponible | no disponible | Modelo generalista en la nube | Propietaria | API de pago |

La comparacion con Claude Haiku procede de la propia model card, que cifra en unos 84 dolares el coste de procesar un millon de recibos frente a coste cero en local. No se dispone de datos de benchmarks comparativos con otros modelos especializados en extraccion documental en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y probado exclusivamente con recibos de restaurante indonesios (CORD v2, rupias); otros paises, divisas y disenos no estan validados.
- La mayoria de los errores restantes se concentran en las lineas de pago: el efectivo entregado o el cambio se confunden con el total.
- Aproximadamente el 3 % de las etiquetas de CORD parecen incorrectas (27 de 800 totales de entrenamiento discreparon con un modelo profesor fuerte), lo que impone un techo de ruido cercano a 1,0.
- Brecha de rendimiento entre el adaptador original (0,97) y las versiones GGUF (en torno a 0,90), probablemente por el entrenamiento QLoRA fusionado en 16 bits; el autor recomienda re-evaluar cualquier despliegue.
- La cuantizacion Q2_K esta rota: no genera JSON valido y entra en bucles infinitos.
- Riesgo de alucinacion en campos ausentes si no se usa el prompt exacto de entrenamiento y la decodificacion greedy.
- La evaluacion se limita a 100 recibos, por lo que la significancia estadistica es baja.
- No se documentan sesgos especificos ni limitaciones de contexto en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3 y del dataset CORD v2.

## Enlaces

- Repositorio GGUF: https://huggingface.co/chandranarvind/qwen3-1.7b-receipt-extractor-GGUF
- Modelo base (adaptador): https://huggingface.co/chandranarvind/qwen3-1.7b-receipt-extractor
- Dataset CORD v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
- Unsloth: https://github.com/unslothai/unsloth
- Ollama: https://ollama.com
- llama.cpp: https://github.com/ggerganov/llama.cpp
