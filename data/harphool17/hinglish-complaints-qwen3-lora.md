# harphool17/hinglish-complaints-qwen3-lora

## Resumen

hinglish-complaints-qwen3-lora es un adaptador LoRA entrenado sobre Qwen/Qwen3-0.6B para extraer informacion estructurada de mensajes de reclamacion de clientes escritos en ingles o en hinglish (hindi romanizado). El modelo recibe un mensaje de queja y devuelve un objeto JSON con seis campos fijos: intent, sentiment, order_id, product_name, city y amount_inr, usando null cuando un dato no aparece en el texto. Lo desarrolla el usuario harphool17 y se publica como adaptador PEFT, no como modelo completo.

Su relevancia es practica: demuestra que un modelo base de apenas 0,6 mil millones de parametros, con un ajuste fino ligero (LoRA de rango 16), puede pasar de un 54,93% de F1 por campo y un 1,50% de coincidencia exacta a un 92,77% de F1 y un 70,00% de coincidencia exacta en la tarea concreta de extraccion. Es un ejemplo de especializacion barata para automatizacion de soporte en mercados donde el hinglish es la lengua franca de la atencion al cliente.

El repositorio ocupa 0,1 GB, esta etiquetado como text-generation y information-extraction, y declara soporte de ingles e hindi. La licencia no esta disponible, lo que condiciona cualquier uso comercial hasta que el autor la explicite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-0.6B |
| Parametros totales | 0,6 mil millones en el modelo base; el adaptador LoRA anade un subconjunto no cuantificado en la ficha (rango 16, alpha 32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; heredada de Qwen3-0.6B (no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base admite las cuantizaciones habituales de Qwen3) |
| Idiomas soportados | en, hi (incluye hinglish en escritura latina) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar Qwen/Qwen3-0.6B como base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-0.6B, un transformer decoder-only de la familia Qwen3 con modo de razonamiento desactivable mediante la opcion enable_thinking del chat template. El LoRA usa rango 16, alpha 32 y dropout 0,05, y se inyecta en las proyecciones query, key, value, output, gate, up y down. El entrenamiento se hizo con Transformers 4.56.2 y PEFT 0.17.1.

Los datos son 1.600 mensajes sinteticos de clientes con una particion de validacion separada de 200 mensajes; el 40% de cada split es hinglish. Los splits usan plantillas de queja distintas pero comparten parte del lenguaje de detalles de pedido y preferencias de contacto. Se ejecutaron dos epocas en una sola Tesla T4 con precision mixta FP16, AdamW, learning rate 0,0002 y tamano de lote efectivo 16; la epoca 2 registro la menor perdida de validacion (0,03240). No se menciona RLHF ni DPO: es un ajuste supervisado sobre pares entrada-salida JSON.

## Capacidades

- Extraccion de informacion estructurada: genera un unico objeto JSON con las claves intent, sentiment, order_id, product_name, city y amount_inr en ese orden.
- Clasificacion de intencion en ocho categorias: late_delivery, missing_item, damaged_item, wrong_item, refund_status, payment_issue, cancel_order y other.
- Clasificacion de sentimiento en tres valores: positive, neutral y negative, con reglas explicitas (elogio explicito a la ayuda es positivo, frustracion es negativo, peticion factual es neutral).
- Normalizacion de entidades: copia order_id como cadena sin el prefijo #, conserva el nombre de producto y la ciudad tal como aparecen y convierte importes en rupias a numero JSON.
- Manejo de ausencias: usa null para campos no presentes y prohibe inventar detalles.
- Procesamiento bilingue ingles-hinglish en escritura latina dentro del mismo prompt.
- Generacion determinista recomendada (greedy, do_sample=False) para reproducir los resultados de evaluacion.
- No soporta tool calling, agentes, vision ni audio segun la informacion disponible.

## Casos de uso

- Triaje automatico de reclamaciones en soporte: cada mensaje entrante se convierte en un registro JSON con intent y sentiment, lo que permite enrutar late_delivery a logistica y payment_issue a pagos sin lectura manual.
- Extraccion de identificadores de pedido en bandejas de correo: el modelo copia order_id y product_name para enlazar el ticket con el sistema de pedidos, reduciendo errores de transcripcion manual.
- Analisis de sentimiento a escala en mercados indios: al reconocer hinglish, captura frustracion que un clasificador solo en ingles perderia, alimentando paneles de calidad percibida.
- Normalizacion de importes para reclamaciones de reembolso: convierte cantidades en rupias escritas en texto a numeros JSON listos para validacion contable.
- Preprocesado para agentes de resolucion: el JSON extraido se pasa como entrada estructurada a un sistema posterior que consulta el estado del pedido, evitando que el LLM grande tenga que parsear texto libre.
- Etiquetado asistido de datasets de soporte: el adaptador propone campos que un humano revisa, acelerando la creacion de corpus anotados en ingles y hinglish.
- Enrutamiento por ciudad o producto: agregar city y product_name permite detectar incidencias concentradas por region o referencia antes de escalar a operaciones.

## Benchmarks y rendimiento

Evaluacion sobre 200 mensajes sinteticos retenidos, con el mismo prompt y decodificacion greedy para el modelo base y el adaptador recargado; 25 ejemplos por cada una de las ocho intenciones.

| Modelo | JSON valido | Esquema valido | F1 por campo | Coincidencia exacta |
|---|---:|---:|---:|---:|
| Qwen3-0.6B | 100,00% | 100,00% | 54,93% | 1,50% |
| Qwen3-0.6B con LoRA | 100,00% | 97,50% | 92,77% | 70,00% |

El F1 por campo agrega pares campo-valor poblados en todos los mensajes y no cuenta los null coincidentes. La coincidencia exacta exige esquema valido y valores correctos en los seis campos; el adaptador acerto 140 de 200 registros. Cinco salidas se parsearon como JSON pero fallaron la validacion de esquema.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,6 mil millones de parametros ocupa aproximadamente 1,2 GB en FP16 y en torno a 0,4-0,6 GB en cuantizacion de 4 bits; el adaptador anade una cantidad marginal.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; una Tesla T4 (16 GB) fue suficiente para el entrenamiento y sobra para inferencia.
- Cabe en GPU de consumo: si, en practicamente cualquier tarjeta moderna, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores; tambien puede ejecutarse en CPU en FP32 con latencia mayor.
- Opciones de despliegue: transformers con peft (ruta documentada por el autor), vLLM con soporte de adaptadores LoRA, TGI con adaptadores y llama.cpp/Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; la generacion esta limitada a max_new_tokens=128 en el ejemplo del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hinglish-complaints-qwen3-lora | 0,6 mil millones (base) + LoRA | no disponible | Extraccion JSON de reclamaciones en ingles y hinglish | no disponible | Hugging Face, adaptador PEFT |
| Qwen/Qwen3-0.6B | 0,6 mil millones | no disponible en la informacion | Modelo generalista multilingue | no disponible en la informacion | Hugging Face |
| Modelos de extraccion con LLM grandes (por ejemplo, Qwen3 de mayor tamano) | varios miles de millones | mayor | Extraccion generica mediante prompt | variable | Hugging Face |

La comparacion cuantitativa disponible es la del propio autor frente al modelo base: el adaptador mejora el F1 por campo de 54,93% a 92,77% y la coincidencia exacta de 1,50% a 70,00%, con una ligera perdida de validez de esquema (100% a 97,50%). No se han publicado comparaciones con otros adaptadores de extraccion en hinglish en la informacion disponible.

## Limitaciones y advertencias

- Los resultados proceden de mensajes sinteticos; el rendimiento en reclamaciones reales, con ruido, abreviaturas y errores ortograficos, no esta medido.
- Errores documentados por el autor: confundir una frase en hinglish con un nombre de producto, invertir el sentimiento negativo y confundir reembolsos retrasados con fallos de pago.
- El 2,50% de las salidas del adaptador no superaron la validacion de esquema, por lo que es obligatorio validar el JSON antes de usarlo en produccion.
- Los splits comparten parte del lenguaje de detalles de pedido y preferencias de contacto, lo que puede inflar ligeramente las metricas frente a datos completamente nuevos.
- El alcance linguistico se limita a ingles e hindi romanizado; no cubre hindi en devanagari ni otras lenguas de la India.
- Licencia no disponible: no hay autorizacion explicita para uso comercial hasta que el autor la publique.
- El modelo base es de 0,6 mil millones de parametros, por lo que su capacidad de razonamiento general es limitada y no debe usarse como asistente conversacional abierto.
- El adaptador esta disenado para una unica tarea y un unico esquema de seis campos; cambiar las claves o el prompt puede degradar la salida.
- Se recomienda decodificacion greedy y desactivar el modo de razonamiento (enable_thinking=False) para reproducir el comportamiento evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harphool17/hinglish-complaints-qwen3-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria Transformers: https://github.com/huggingface/transformers
