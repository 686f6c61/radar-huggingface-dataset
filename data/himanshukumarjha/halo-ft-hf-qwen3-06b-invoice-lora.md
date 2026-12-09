# HIMANSHUKUMARJHA/halo-ft-hf-qwen3-06b-invoice-lora

## Resumen

Halo invoice extractor es un adaptador LoRA de rango 16 construido sobre el modelo Qwen3-0.6B, desarrollado por el usuario HIMANSHUKUMARJHA en el marco de la competición White Circle Halo (`ft-hf`). Su proposito es acotado y monoespecifico: recibir texto de facturas o recibos en ingles y devolver un objeto JSON con cinco campos estructurados (vendor, reference, issue date, currency y total), usando `null` cuando un campo no esta presente. No es un modelo generalista, sino un ajuste fino supervisado (SFT) orientado a extraccion de informacion.

La relevancia de esta ficha no reside en el tamano del modelo, sino en el contraste medido entre el modelo base y el adaptador: sobre 96 registros sinteticos de test con plantillas y proveedores no vistos, la exactitud de registro JSON completo pasa del 17,71% al 98,96%, y la exactitud por campo del 68,19% al 99,58%. Es un ejemplo limpio de como un adaptador pequeno sobre una base de 0,6B puede resolver una tarea de extraccion estructurada con alta fidelidad, a costa de perder capacidades generales.

El repositorio contiene unicamente el adaptador (formato PEFT/safetensors), no los pesos del modelo base, y debe combinarse con Qwen/Qwen3-0.6B en la revision concreta `c1899de`. La licencia declarada es Apache 2.0. El autor advierte explicitamente de que el adaptador no ha sido probado con facturas reales, salida de OCR, entrada multilingue ni maquetaciones complejas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16) sobre transformer decoder-only Qwen3-0.6B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-0.6B tiene 0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no especificada en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del base) |
| Idiomas soportados | Ingles (la tarea se define sobre texto de facturas en ingles); no se declaran otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (adaptador); requiere el modelo base Qwen/Qwen3-0.6B en revision `c1899de` |

## Arquitectura y entrenamiento

El adaptador se entrena mediante SFT (supervision de instrucciones) sobre Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. El ajuste es un LoRA de rango 16, segun se indica en la rama de competicion del repositorio, que contiene la receta, el generador de datos, los comandos de evaluacion y los resultados en bruto. El dataset de entrenamiento es HIMANSHUKUMARJHA/halo-ft-hf-invoice-extraction, y la evaluacion se realiza sobre 96 registros sinteticos de test construidos con familias de plantillas y proveedores no vistos durante el entrenamiento.

La innovacion tecnica relevante no esta en la arquitectura, sino en el protocolo de evaluacion: se comparan base y adaptador con la misma plantilla de chat de Qwen3 en modo no-thinking, con tres semillas de decodificacion y medias emparejadas sobre una unica GPU H100. El scoring "standalone" elimina bloques de razonamiento iniciales y vallas JSON circundantes; el scoring "lenient" extrae el primer objeto parseable aunque este rodeado de prosa. Ambas variantes aceptan las dos lecturas ISO de fechas ambiguas con barra (por ejemplo, `11/09/2024`), regla que, segun el autor, no altero ninguna puntuacion en la reevaluacion emparejada. No se documentan detalles sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Extraccion de informacion estructurada: a partir de texto de factura o recibo en ingles, devuelve un objeto JSON con los campos vendor, reference, issue date, currency y total.
- Manejo de campos ausentes: utiliza `null` de forma consistente cuando un campo no aparece en el documento.
- Salida JSON valida: tanto el base como el adaptador alcanzan el 100% de validez JSON tras normalizacion; el adaptador lo hace sin necesidad de eliminar vallas de codigo.
- Modo no-thinking: el adaptador se evalua con la plantilla de chat de Qwen3 en modo no-thinking, y el scoring elimina bloques de razonamiento iniciales si aparecen.
- Capacidad residual de respuesta corta: en una prueba de 12 preguntas de respuesta corta no relacionadas, la exactitud sube del 41,67% (base) al 55,56% (adaptador), aunque el autor advierte que no es un benchmark de capacidad general.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni multilingueismo.

## Casos de uso

- Digitalizacion de facturas en pipelines contables: el adaptador recibe el texto extraido de una factura y devuelve vendor, reference, fecha, divisa y total listos para insertar en un ERP o base de datos, con la ventaja de que el 98,96% de los registros de test coinciden exactamente con la referencia.
- Preprocesado para conciliacion de pagos: al normalizar referencia, fecha y total en JSON, permite cruzar facturas con movimientos bancarios de forma automatica, usando `null` para señalar campos que requieren revision manual.
- Enriquecimiento de archivos documentales: integrado tras un extractor de texto (PDF a texto), convierte lotes de recibos en registros estructurados para busqueda y analitica, aprovechando la alta exactitud por campo (99,58%).
- Clasificacion y validacion en ingesta documental: como primer paso de un pipeline, marca registros con campos nulos o divisas no reconocidas para escalado a revision humana, reduciendo el volumen de documentos que llegan a un operador.
- Prototipado rapido en entornos con recursos limitados: al ser un adaptador sobre un modelo de 0,6B, puede desplegarse en una sola GPU consumer para pruebas de concepto de extraccion de facturas antes de invertir en modelos mayores.
- Generacion de datos sinteticos de entrenamiento: el generador de datos y la receta publicados en la rama de competicion permiten reproducir el pipeline y crear variantes del adaptador para otros dominios documentales con plantillas controladas.
- Evaluacion comparativa de adaptadores: sirve como caso de referencia metodologica (medias emparejadas, tres semillas, scoring standalone y lenient) para medir el efecto real de un LoRA frente a su base en tareas de extraccion.

## Benchmarks y rendimiento

Resultados publicados en la model card: medias emparejadas de tres semillas de decodificacion sobre una H100, con 96 registros sinteticos de test de familias de plantillas y proveedores no vistos.

| Metrica | Base Qwen3-0.6B | Adaptador LoRA |
|---|---:|---:|
| Exactitud de registro JSON standalone (exact match) | 17,71% | 98,96% |
| Tasa de objeto JSON standalone | 100% | 100% |
| Exactitud por campo standalone | 68,19% | 99,58% |
| Exactitud por campo lenient | 68,19% | 99,58% |
| Exactitud en respuestas cortas no relacionadas (12 preguntas) | 41,67% | 55,56% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La prueba de 12 preguntas de respuesta corta no constituye un benchmark de capacidad general, segun el propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo de 0,6B, la huella es reducida y cabe holgadamente en GPUs consumer, aunque no se publican cifras concretas.
- GPU recomendadas: la evaluacion se realizo en una H100; para inferencia del base de 0,6B con el adaptador son suficientes GPUs consumer, si bien no se documentan modelos concretos.
- Cabe en GPU consumer: si, por el tamano del modelo base (0,6B), aunque no se especifican modelos ni cuantizaciones probadas.
- Opciones de despliegue: PEFT con el modelo base Qwen/Qwen3-0.6B en revision `c1899de` y el tokenizador base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros adaptadores o modelos de extraccion de facturas en la informacion proporcionada. La unica comparacion documentada es contra el propio modelo base, recogida en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Exactitud de registro JSON | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo invoice extractor (LoRA sobre Qwen3-0.6B) | 0,6B (base) | No disponible | 98,96% | Apache 2.0 | Hugging Face |
| Qwen3-0.6B (base) | 0,6B | No disponible | 17,71% | Apache 2.0 | Hugging Face |
| Otros adaptadores de extraccion de facturas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No probado con facturas reales: el autor indica explicitamente que el adaptador no se ha testeado con facturas reales, salida de OCR, entrada multilingue ni maquetaciones complejas.
- Evaluacion sobre datos sinteticos: los 96 registros de test son sinteticos, generados con familias de plantillas controladas; el rendimiento en documentos del mundo real puede diferir.
- Solo ingles: la tarea se define sobre texto de facturas en ingles; no se declaran otros idiomas soportados.
- Ambito restringido a cinco campos: vendor, reference, issue date, currency y total; no cubre lineas de detalle, impuestos desglosados ni otros campos de factura.
- Riesgo de alucinacion en campos ausentes: aunque el modelo usa `null`, no se documenta una evaluacion especifica de falsos positivos en campos inexistentes.
- Dependencia de revision concreta: requiere el modelo base Qwen/Qwen3-0.6B en la revision `c1899de`; usar otra revision puede alterar el comportamiento.
- Perdida de capacidades generales: la prueba de respuesta corta sugiere un modelo muy especializado; no debe emplearse como modelo conversacional general.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre el cumplimiento normativo en el tratamiento de datos de facturas.
- Sin datos de sesgo: no se documentan sesgos conocidos ni evaluaciones de robustez frente a entradas adversarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HIMANSHUKUMARJHA/halo-ft-hf-qwen3-06b-invoice-lora
- Modelo base Qwen/Qwen3-0.6B (revision `c1899de`): https://huggingface.co/Qwen/Qwen3-0.6B/tree/c1899de289a04d12100db370d81485cdf75e47ca
- Dataset de entrenamiento: https://huggingface.co/datasets/HIMANSHUKUMARJHA/halo-ft-hf-invoice-extraction
- Rama de competicion con receta, generador de datos y resultados: https://github.com/himanshu748/halo/tree/ft-hf/competition/ft_hf
