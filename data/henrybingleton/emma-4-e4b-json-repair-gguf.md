# HenryBingleton/emma-4-E4B-json-repair-GGUF

## Resumen

Emma 4 E4B JSON Repair es un ajuste fino del modelo Google Gemma 4 E4B orientado a una tarea muy concreta: recuperar JSON estricto y conforme a RFC 8259 a partir de flujos truncados, cadenas sin cerrar, volcados de diccionarios en Python o JavaScript, logs ruidosos de contenedores y texto conversacional de LLM que envuelve el payload. Lo publica el usuario HenryBingleton bajo el paraguas del proyecto Signal Refinery, con licencia Apache 2.0 y pesos en formato GGUF.

El modelo parte de una base de aproximadamente 7.518 millones de parametros y se ha entrenado sobre el dataset Signal Refinery V2, con 2.250 filas de entrenamiento y un conjunto de validacion de 250 filas que cubre ocho categorias de fallo. La propuesta es relevante para pipelines de agentes y function calling donde la salida estructurada debe ser parseable sin intervencion humana: el ajuste reduce los fallos de sintaxis a cero en el holdout reportado y mejora la recuperacion de cortes de stream.

La distribucion en GGUF y su naturaleza especializada lo convierten en una pieza de infraestructura mas que en un modelo generalista: se usa como capa de reparacion o de validacion dentro de sistemas MCP, herramientas de extraccion y orquestadores que necesitan JSON limpio antes de llamar a `json.loads()`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Google Gemma 4 E4B); detalles de atencion no disponibles |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer Gemma 4 E4B de Google, del que no se detallan en la informacion disponible ni el esquema de atencion ni la ventana de contexto nativa. Sobre esa base se aplica un ajuste fino supervisado con el dataset Signal Refinery V2, compuesto por 2.250 filas de entrenamiento y 250 filas de holdout estratificadas en ocho categorias de fallo: cortes de stream con comillas sin cerrar, volcados de diccionarios Python/JS, payloads truncados con comas colgantes, logs de contenedores ruidosos y prosa envolvente de LLM, entre otras.

El dataset incluye, segun la model card, una via comercial con pistas de razonamiento mediante etiquetas think, aunque el modelo publicado en este repositorio es la variante GGUF de reparacion directa. No se especifican el numero de tokens de entrenamiento, la composicion exacta del corpus ni si hubo etapas de RLHF o DPO; la informacion disponible solo confirma el ajuste supervisado sobre el dataset citado y la evaluacion determinista con temperatura 0.0.

## Capacidades

- Reparacion de JSON: reconstruye payloads validos a partir de texto truncado, comillas sin cerrar y comas colgantes.
- Coercion de estructuras: convierte volcados de diccionarios Python y objetos JavaScript en JSON estricto.
- Extraccion desde logs: localiza y aisla el payload de configuracion en logs de contenedores ruidosos.
- Limpieza de prosa: elimina el texto envolvente que anaden los LLM alrededor del JSON.
- Salida estructurada: pensado para integrarse en pipelines de function calling y servidores MCP.
- Cumplimiento RFC 8259: el objetivo declarado es producir JSON parseable de forma estricta.
- Idioma: entrenado y evaluado en ingles.

## Casos de uso

- Reparacion en pipelines de agentes: antes de invocar `json.loads()`, el modelo repara la salida de otro LLM que ha devuelto JSON malformado, evitando excepciones en produccion.
- Servidores MCP y function calling: se usa como capa intermedia que normaliza los argumentos de herramientas antes de ejecutarlas, con la ventaja de que el holdout reporta cero fallos de sintaxis.
- Extraccion de configuracion desde logs: en sistemas de observabilidad, el modelo aísla el payload JSON de logs de contenedores con ruido y lo devuelve limpio para su validacion.
- Migracion de codigo legacy: convierte volcados de diccionarios Python o literales JavaScript en JSON estandar, util en procesos de modernizacion de configuraciones.
- Recuperacion de streams cortados: cuando un proveedor de LLM corta la respuesta a mitad de una cadena, el modelo reconstruye el JSON completo a partir del fragmento disponible.
- Validacion en CI/CD: se integra como paso de verificacion que repara y normaliza fixtures JSON antes de compararlos en tests automatizados.
- Enriquecimiento de datasets: limpia grandes volumenes de registros estructurados defectuosos antes de cargarlos en un almacen analitico.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el holdout de 250 filas no vistas, con temperatura 0.0:

| Metrica | Gemma 4 E4B base | Signal Refinery V2 fine-tune | Delta |
|---|---|---|---|
| JSON valido parseable | 96,8 % (242/250) | 100,0 % (250/250) | +3,2 % |
| Coincidencia exacta de esquema y valores | 93,2 % (233/250) | 98,0 % (245/250) | +4,8 % |
| Recuperacion de stream cortado (`unclosed_quote_stream_cut`) | 76,7 % (23/30) | 90,0 % (27/30) | +13,3 % |
| Coercion de dict Python/JS (`python_js_dict_dump`) | 93,9 % (31/33) | 100,0 % (33/33) | +6,1 % |
| Payloads truncados (`truncation_and_commas`) | 89,7 % (26/29) | 96,6 % (28/29) | +6,9 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 7.518 millones de parametros, una cuantizacion Q4 requiere aproximadamente 4,5-5 GB de VRAM; Q8 en torno a 8 GB; FP16 alrededor de 15 GB. Las variantes GGUF concretas del repositorio no estan detalladas.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 y A100/H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM segun la cuantizacion elegida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio; la model card menciona explicitamente LM Studio y llama.cpp con enforcement de gramatica o esquema JSON. vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Emma 4 E4B JSON Repair (este) | 7.518 M | no disponible | Reparacion de JSON y salida estructurada | Apache 2.0 | GGUF en Hugging Face |
| Google Gemma 4 E4B-it | 7.518 M | no disponible | Modelo generalista instruct | Gemma (terminos propios) | Pesos originales en Hugging Face |
| Modelos especializados en JSON repair de la comunidad | no disponible | no disponible | Reparacion de JSON | variable | variable |

La comparacion con alternativas especializadas concretas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta validado.
- El ajuste es estrecho: fuera de tareas de reparacion y extraccion de JSON puede degradar el comportamiento generalista del modelo base.
- La model card advierte de que hay que eliminar los bloques de codigo Markdown antes de llamar a `json.loads()` o activar el enforcement de gramatica en LM Studio o llama.cpp.
- Riesgo de alucinacion: al reconstruir payloads truncados, el modelo puede inventar valores o claves ausentes; conviene validar contra un esquema.
- Los benchmarks son del propio autor (250 filas, temperatura 0.0) y no han sido replicados de forma independiente; el repositorio registra 0 descargas y 0 likes en el momento de la consulta.
- La licencia declarada es Apache 2.0, pero el modelo base es Gemma 4 E4B de Google, cuyos terminos pueden imponer condiciones adicionales al uso comercial; conviene revisarlos.
- El dataset completo de entrenamiento es de pago en Gumroad; solo hay una muestra gratuita de 100 filas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HenryBingleton/emma-4-E4B-json-repair-GGUF
- Dataset de muestra (100 filas): https://huggingface.co/datasets/HenryBingleton/signal-refinery-json-sample
- Dataset comercial completo (Signal Refinery V2): https://powerstream.gumroad.com
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
