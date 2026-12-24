# hf-index-slots/lora-extraction-manifests-r03bdbf39

## Resumen

`hf-index-slots/lora-extraction-manifests-r03bdbf39` es un adaptador LoRA publicado por el usuario `hf-index-slots` sobre el modelo base `Qwen/Qwen3-0.6B`. Su funcion es convertir un manifiesto de carga en texto plano (documento de transporte maritimo) en un unico objeto JSON con nueve campos estructurados: naviera, numero de manifiesto, fechas de salida y llegada, puertos de carga y descarga, referencia de reserva, numero de bultos y peso bruto en kilogramos.

El adaptador se distribuye como un repositorio PEFT de 0,1 GB con pesos en safetensors y se aplica sobre el modelo base mediante `PeftModel.from_pretrained`, sin fusionar. El modelo base Qwen3-0.6B aporta generacion de texto en contexto conversacional; el adaptador especializa la salida a extraccion de informacion con formato fijo.

Es relevante por su enfoque muy acotado: en lugar de un modelo generalista de extraccion, se entrena un LoRA de rango 32 (unos 20,2 millones de parametros entrenables) con datos sinteticos que cubren variantes de maquetacion, OCR con caracteres confundibles y manifiestos enmendados. La model card reporta un 100 % de coincidencia exacta en los 300 manifiestos etiquetados y entre un 60 % y un 88 % en conjuntos generados retenidos, segun la familia de maquetacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder de Qwen/Qwen3-0.6B |
| Parametros totales | No disponible el total del modelo fusionado; adaptador con ~20,2 M de parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible; la model card usa bfloat16 en el ejemplo de inferencia |
| Idiomas soportados | No disponibles; la model card menciona etiquetas "non-English" en los datos de entrenamiento, pero no declara la lista de idiomas |
| Licencia | No disponible |
| Formato de pesos | safetensors (repositorio PEFT); pesos del adaptador de 81 MB |

## Arquitectura y entrenamiento

El adaptador es un LoRA clasico de rango 32 con alpha 64 y dropout 0,05, aplicado sobre las proyecciones `q/k/v/o/gate/up/down_proj` de las 28 capas de Qwen3-0.6B. No usa `modules_to_save` ni se fusiona con los pesos base. La inferencia se documenta con `PeftModel` sobre el modelo en bfloat16, generacion greedy con `max_new_tokens=256`, `padding_side="left"` y plantilla de chat con `enable_thinking=False` (es decir, se desactivan las etiquetas think del modelo base para evitar razonamiento intermedio en la salida).

El entrenamiento combina 300 manifiestos etiquetados con aproximadamente 8.000 manifiestos generados que amplian la cobertura: distintas navieras y maquetaciones (secciones numeradas, formularios, tablas, cartas, etiquetas en otros idiomas, totales situados por encima de las lineas de carga, carga sin numeros de contenedor), texto procedente de OCR con caracteres confundibles, pesos en toneladas, carga transbordada, manifiestos enmendados, notas de descarga corta y totales de bultos ausentes. La funcion de perdida se calcula unicamente sobre la respuesta JSON. No se menciona RLHF ni DPO.

## Capacidades

- Extraccion estructurada de informacion: transforma texto de manifiesto de carga en un objeto JSON de nueve campos (`carrier`, `manifest_number`, `sailing_date`, `arrival_date`, `port_of_loading`, `port_of_discharge`, `booking_ref`, `packages`, `gross_weight_kg`).
- Normalizacion de unidades: convierte pesos impresos en toneladas a kilogramos y devuelve numeros planos sin unidad ni separadores.
- Resolucion de ambiguedades documentales: distingue el puerto de descarga final de un puerto de transbordo, y el numero del manifiesto enmendado del que sustituye.
- Manejo de fechas en formato `YYYY-MM-DD` y de valores ausentes (`null` para `booking_ref`).
- Tolerancia a ruido de OCR: devuelve el valor que el documento impreso indica cuando un escaneo presenta caracteres confundibles.
- Rechazo explicito de campos no solicitados: ignora cargadores, consignatarios, agentes, contenedores, tara, nombres de buque y notas de descarga corta.
- Generacion en un unico turno de chat; no esta documentado como modelo de tool calling, agentes, vision ni audio.
- Soporte multilingue: no declarado de forma explicita, aunque los datos incluyen etiquetas no inglesas.

## Casos de uso

- Digitalizacion de manifiestos maritimos en aduanas y transitarios: el adaptador devuelve directamente un JSON con los nueve campos necesarios para alimentar un sistema de expedientes, evitando parsear documentos con maquetaciones dispares.
- Pipeline de OCR y extraccion en archivo documental: tras aplicar OCR a PDFs escaneados, el modelo normaliza pesos en toneladas a kilogramos y corrige caracteres confundibles devolviendo el valor impreso, lo que reduce la revision manual.
- Integracion en sistemas de gestion de fletes: la salida JSON fija permite validar con esquemas y volcar directamente a bases de datos o ERP, al no emitir texto adicional fuera del objeto.
- Conciliacion de manifiestos enmendados: el modelo identifica el numero del manifiesto enmendado y no el del documento que sustituye, lo que facilita el seguimiento de revisiones en logistica.
- Control de transbordos: al distinguir el puerto de descarga final del puerto de transbordo, sirve para calcular rutas y plazos de llegada en planificacion de transporte.
- Asistencia a operadores en entornos sin GPU de gran tamano: al apoyarse en un modelo base de 0,6B y un adaptador de 81 MB, puede desplegarse en una unica GPU de gama media o incluso en CPU con cuantizacion del modelo base.
- Prototipado rapido de extraccion en nuevos dominios: el patron (LoRA de bajo rango sobre un modelo pequeno y datos sinteticos) es replicable para formularios con campos fijos similares.

## Benchmarks y rendimiento

Metrica reportada: coincidencia exacta en los nueve campos (objeto completo correcto, sin claves extra).

| Conjunto | Exact match |
|---|---|
| 300 manifiestos etiquetados | 100 % |
| Manifiestos generados, semillas retenidas, familia de maquetacion principal | 88 % |
| Manifiestos generados, segunda familia de maquetacion (secciones numeradas, formularios, cartas, etiquetas no inglesas) | 60 % |

Precision por campo en datos retenidos: `carrier`, `manifest_number`, ambas fechas, ambos puertos y `booking_ref` se situan entre el 98 % y el 100 %; los errores restantes se concentran en `packages` (92-94 %) y `gross_weight_kg` (62-97 %), atribuidos a sumas de lineas de carga, conversiones de toneladas y cifras enmendadas.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-0.6B en bfloat16 ocupa aproximadamente 1,2 GB de pesos; con overhead de activaciones y cache KV, el ejemplo de la model card cabe holgadamente en GPUs con 4-8 GB de VRAM. El adaptador suma 81 MB.
- GPU recomendadas: no disponibles recomendaciones del autor; por tamano, cualquier GPU consumer con al menos 6-8 GB (por ejemplo, RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia en bfloat16.
- Cabe en GPU consumer: si, en la practica totalidad de GPU consumer recientes; tambien es viable en CPU con cuantizacion del modelo base.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` con generacion greedy. No se documentan configuraciones para vLLM, llama.cpp, Ollama o TGI; al ser un adaptador PEFT sin fusionar, requeriria carga del modelo base y del adaptador en el framework correspondiente.
- Latencia y throughput: no disponibles. La generacion se limita a `max_new_tokens=256` con decodificacion greedy, lo que acota el coste por peticion.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables en la informacion proporcionada. El adaptador pertenece a la categoria de LoRA de extraccion de informacion sobre modelos pequenos; no hay cifras de terceros en la documentacion disponible para establecer una comparativa numerica.

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen3-0.6B) | ~20,2 M entrenables (base 0,6B) | No disponible | 100 % / 88 % / 60 % exact match en sus conjuntos | No disponible | Hugging Face (PEFT) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor; la licencia del modelo base Qwen3-0.6B tambien debe verificarse por separado.
- Riesgo de alucinacion en campos numericos: `packages` y `gross_weight_kg` presentan tasas de error notables (precisión minima del 62 % en peso bruto) cuando hay que sumar lineas de carga, convertir toneladas o leer cifras enmendadas.
- Caida de precision en maquetaciones no vistas: la coincidencia exacta baja al 60 % en la segunda familia de maquetacion en datos generados retenidos.
- Evaluacion sobre datos sinteticos: los porcentajes de los conjuntos generados no garantizan el mismo rendimiento en documentos reales de produccion; conviene validar con una muestra propia.
- Dominio muy estrecho: el adaptador solo extrae los nueve campos definidos; no debe usarse para otras tareas de extraccion sin reentrenamiento.
- Idiomas no declarados oficialmente: aunque los datos incluyen etiquetas no inglesas, no hay lista de idiomas soportados ni evaluacion por idioma.
- Dependencia del modo sin razonamiento: el ejemplo oficial fuerza `enable_thinking=False`; no se documenta el comportamiento con las etiquetas think activadas.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia comunitaria de uso en produccion.
- Salida restringida a un unico objeto JSON: si el modelo base emite texto adicional, el consumidor debe aplicar un parser tolerante que extraiga el primer bloque `{...}`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hf-index-slots/lora-extraction-manifests-r03bdbf39
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Libreria PEFT: https://github.com/huggingface/peft
