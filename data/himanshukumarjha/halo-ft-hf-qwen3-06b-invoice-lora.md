# HIMANSHUKUMARJHA/halo-ft-hf-qwen3-06b-invoice-lora

## Resumen

Halo invoice extractor es un adaptador LoRA de rango 16 entrenado sobre el modelo base Qwen/Qwen3-0.6B para una tarea muy concreta: la extraccion de informacion estructurada a partir de texto de facturas y recibos en ingles. Dado un texto de factura, el adaptador devuelve un objeto JSON con los campos vendor, reference, issue date, currency y total, usando `null` cuando un campo no aparece. El adaptador fue desarrollado por HIMANSHUKUMARJHA en el marco de la competicion White Circle Halo (`ft-hf`) y se publica bajo licencia Apache 2.0.

El modelo no es un modelo completo, sino un adaptador PEFT que debe combinarse con el modelo base Qwen3-0.6B en la revision `c1899de`. El interes practico esta en la mejora medida sobre la tarea: el adaptador eleva el exact match del registro JSON del 17,71 % al 98,96 % y la precision por campo del 68,19 % al 99,58 % respecto al modelo base, segun la evaluacion del autor sobre 96 registros sinteticos de prueba.

Se trata de una pieza muy especializada y de tamano minimo (0,6 mil millones de parametros en el base), pensada para integrarse en pipelines de extraccion documental donde el coste de inferencia y el determinismo del formato de salida importan mas que la capacidad general del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA de rango 16 |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B); parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-0.6B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponible (entrenado y evaluado solo con texto de facturas en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3-0.6B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. El entrenamiento se realizo con Halo SFT (supervised fine-tuning) usando un adaptador LoRA de rango 16, segun la receta publicada en la rama de competicion del repositorio del autor. El conjunto de datos de entrenamiento es `HIMANSHUKUMARJHA/halo-ft-hf-invoice-extraction`, generado de forma sintetica; la model card indica que la evaluacion se hizo sobre 96 registros sinteticos de prueba procedentes de familias de plantillas y proveedores no vistos durante el entrenamiento.

La inferencia utiliza la plantilla de chat de Qwen3 en modo no-thinking. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO; al tratarse de un adaptador de extraccion, lo esperable es un ajuste supervisado puro sobre pares entrada-salida JSON.

## Capacidades

- Extraccion de informacion estructurada: convierte texto de facturas o recibos en ingles en un objeto JSON con los campos vendor, reference, issue date, currency y total.
- Manejo de campos ausentes: devuelve `null` cuando un campo no esta presente en el texto.
- Salida JSON consistente: el 100 % de las respuestas fueron JSON valido tras normalizacion en la evaluacion del autor.
- Generacion de texto: hereda la capacidad de generacion del modelo base Qwen3-0.6B, aunque el ajuste esta orientado a la tarea de extraccion.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking especifico para este adaptador.
- Capacidades multilingues: no disponibles; solo se ha evaluado con entradas en ingles.

## Casos de uso

- Automatizacion de cuentas a pagar: procesar el texto extraido por OCR de facturas y obtener un JSON con proveedor, referencia, fecha, divisa e importe para volcar directamente en el ERP, gracias al 98,96 % de exact match medido en la tarea.
- Enriquecimiento de registros contables: normalizar lotes de recibos en ingles hacia un esquema fijo, usando `null` para los campos no encontrados y evitando post-procesado manual.
- Pipeline de validacion documental: ejecutar el adaptador como primer paso de extraccion y comparar la salida con reglas de negocio (por ejemplo, importe positivo o fecha valida) antes de la revision humana.
- Prototipado rapido en local: al apoyarse en un base de 0,6 mil millones de parametros, puede desplegarse en una GPU de consumo para pruebas de concepto de extraccion sin depender de APIs externas.
- Generacion de datasets etiquetados: usar el adaptador para pre-anotar facturas sinteticas o reales y revisar manualmente solo las discrepancias, reduciendo el coste de anotacion.
- Integracion en servicios de back office: exponer el adaptador detras de un endpoint de texto a JSON para digitalizar recibos en ingles con un formato de salida estable y facil de parsear.
- Evaluacion comparativa de tecnicas de fine-tuning: servir como referencia reproducible (receta, datos y resultados publicados) para medir el efecto de un LoRA de rango 16 sobre un modelo pequeno en una tarea de extraccion.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 96 registros sinteticos de prueba (medias emparejadas de tres semillas de decodificacion en una H100, plantilla de chat Qwen3 no-thinking):

| Metrica | Base Qwen3-0.6B | Adaptador LoRA |
|---|---:|---:|
| Exact match del registro JSON standalone | 17,71 % | 98,96 % |
| Tasa de objeto JSON standalone | 100 % | 100 % |
| Precision por campo standalone | 68,19 % | 99,58 % |
| Precision por campo laxa | 68,19 % | 99,58 % |
| Precision en 12 preguntas cortas no relacionadas | 41,67 % | 55,56 % |

El autor advierte que la prueba de 12 preguntas cortas no es un benchmark de capacidad general. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un base de 0,6 mil millones de parametros, la inferencia en FP16 requiere del orden de 1,2-1,5 GB solo para pesos, mas overhead de contexto y activaciones. En cuantizacion de 8 o 4 bits el consumo baja a menos de 1 GB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente en la practica; el autor realizo la evaluacion en una NVIDIA H100, pero no es un requisito.
- GPU de consumo: si, cabe holgadamente en tarjetas como RTX 3060, RTX 4060, RTX 4090 o equivalentes, e incluso en CPU para volumentes bajos.
- Opciones de despliegue: PEFT con Transformers (cargando el adaptador sobre Qwen/Qwen3-0.6B), llama.cpp u Ollama tras fusionar el adaptador con el base y convertir a GGUF, y vLLM o TGI si se fusionan los pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros adaptadores o modelos de extraccion de facturas en la informacion proporcionada. La unica comparacion publicada es contra el propio modelo base Qwen3-0.6B (ver seccion de benchmarks). Como referencia estructural:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo invoice extractor (este) | 0,6 mil millones (base) + LoRA | no disponible | Extraccion de facturas en ingles a JSON | Apache 2.0 | Hugging Face |
| Qwen3-0.6B (base) | 0,6 mil millones | no disponible | Generacion de texto general | Apache 2.0 | Hugging Face |
| Alternativas especializadas de extraccion | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador no ha sido probado con facturas reales, salida de OCR, entrada multilingue ni disenos complejos; la evaluacion se limita a 96 registros sinteticos de plantillas y proveedores no vistos.
- Solo se ha entrenado y evaluado con texto de facturas en ingles; el rendimiento fuera de ese dominio o idioma es desconocido.
- Riesgo de alucinacion: como cualquier modelo generativo, puede inventar valores para campos ausentes en lugar de devolver `null`, especialmente con entradas fuera de distribucion.
- La salida puede incluir bloques de razonamiento o vallas de codigo JSON; el autor aplica normalizacion (eliminacion de bloques de pensamiento y de la valla JSON) para el scoring, por lo que en produccion conviene parsear y validar la respuesta.
- El repositorio contiene solo el adaptador, no el modelo base; es imprescindible cargar Qwen/Qwen3-0.6B en la revision `c1899de` para reproducir los resultados.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre la exactitud en dominios reales.
- El modelo es de 0,6 mil millones de parametros: su capacidad general es limitada y no debe usarse como sustituto de un modelo mayor para tareas abiertas.
- No se documentan sesgos especificos ni evaluaciones de robustez frente a entradas adversarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HIMANSHUKUMARJHA/halo-ft-hf-qwen3-06b-invoice-lora
- Modelo base Qwen/Qwen3-0.6B (revision c1899de): https://huggingface.co/Qwen/Qwen3-0.6B/tree/c1899de289a04d12100db370d81485cdf75e47ca
- Dataset de entrenamiento: https://huggingface.co/datasets/HIMANSHUKUMARJHA/halo-ft-hf-invoice-extraction
- Rama de competicion con la receta, generador de datos y resultados: https://github.com/himanshu748/halo/tree/ft-hf/competition/ft_hf
