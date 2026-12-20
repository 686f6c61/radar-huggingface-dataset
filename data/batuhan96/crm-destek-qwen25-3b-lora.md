# batuhan96/crm-destek-qwen25-3b-lora

## Resumen

`batuhan96/crm-destek-qwen25-3b-lora` es un adaptador LoRA (entrenado con QLoRA en 4 bits) sobre el modelo base `Qwen/Qwen2.5-3B-Instruct`, desarrollado por Batuhan Ozdemir (Dokuz Eylul University) como proyecto academico de master en Sistemas de Informacion de Gestion. Su proposito es el triaje de tickets de soporte al cliente en entornos CRM: dada una consulta entrante, el modelo genera una cabecera estructurada de enrutamiento con el formato `[CATEGORY: <CATEGORIA> | INTENT: <INTENT>]` seguida de una respuesta de atencion al cliente en ingles.

El adaptador cubre 11 categorias de soporte (`ACCOUNT`, `CANCEL`, `CONTACT`, `DELIVERY`, `FEEDBACK`, `INVOICE`, `ORDER`, `PAYMENT`, `REFUND`, `SHIPPING`, `SUBSCRIPTION`) y 27 intenciones, y se entreno sobre un subconjunto de 350 muestras del dataset Bitext de soporte al cliente (26.872 registros totales). Es relevante como demostracion reproducible de fine-tuning QLoRA de bajo coste en GPU de consumo o de nivel gratuito en la nube, y como ejemplo de adaptador pequeno (0,1 GB de repositorio) que anade una tarea estructurada concreta sobre un modelo generalista de 3.000 millones de parametros.

Su ambito es estrictamente academico y de prototipado: el propio autor desaconseja el despliegue directo sin supervision humana, sin resolucion programatica de marcadores de plantilla y sin cumplimiento de la licencia Qwen Research del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model (transformer decoder-only) con adaptador LoRA sobre Qwen2.5-3B-Instruct; entrenamiento QLoRA en 4 bits |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen2.5-3B-Instruct tiene 3.000 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | QLoRA 4 bits con `nf4`, doble cuantizacion y `compute_dtype` float16 en el ejemplo de carga |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `qwen-research` (hereda la Qwen Research License Agreement del modelo base); datos derivados de Bitext bajo `CDLA-Sharing-1.0` |
| Formato de pesos | Safetensors (adaptador PEFT); el modelo base se carga aparte |
| Libreria | `peft` |
| Tamano del repositorio | 0,1 GB |
| Modelo base | `Qwen/Qwen2.5-3B-Instruct` |
| Pipeline | `text-generation` |
| Dataset de entrenamiento | `bitext/Bitext-customer-support-llm-chatbot-training-dataset` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango acoplado a `Qwen2.5-3B-Instruct`, un transformer causal decoder-only de 3.000 millones de parametros. El adaptador se entreno con QLoRA en 4 bits (`nf4` con doble cuantizacion), lo que permite realizar el ajuste fino sobre GPU de consumo o instancias gratuitas de nube. El repositorio solo almacena los pesos del adaptador (0,1 GB), no el modelo base completo.

Los datos de entrenamiento proceden del dataset Bitext de soporte al cliente (26.872 registros), del que se muestreo un subconjunto de 350 muestras, con 40 para validacion y 30 para test (mezcla con `seed=4`). Cada ejemplo de entrenamiento asocia un mensaje de cliente con una cabecera estructurada de categoria e intencion seguida de una respuesta de soporte. No se documentan en la informacion disponible detalles sobre numero de tokens de entrenamiento, hiperparametros de LoRA (rango, alpha), epocas, tasa de aprendizaje ni si hubo etapas de RLHF o DPO; el adaptador hereda el alineamiento del modelo base. La innovacion tecnica destacable es el propio formato de salida: el modelo emite la etiqueta de enrutamiento y la respuesta en una sola generacion, sin necesidad de system prompt, lo que simplifica el parseo con expresiones regulares en un flujo CRM.

## Capacidades

- Generacion de texto en ingles orientada a conversaciones de soporte al cliente.
- Clasificacion estructurada de tickets: prediccion de categoria (11 clases) e intencion (27 clases) mediante una cabecera con formato fijo `[CATEGORY: ... | INTENT: ...]`.
- Generacion de respuestas de primer borrador de atencion al cliente sin system prompt.
- Enrutamiento de colas CRM: la cabecera generada es parseable con regex para dirigir el ticket a la cola adecuada.
- Reproduccion de marcadores de plantilla del dataset Bitext (por ejemplo `{{Order Number}}`, `{{Account Type}}`) que deben resolverse aguas abajo.
- Capacidades heredadas del modelo base Qwen2.5-3B-Instruct (generacion general, instrucciones), aunque el adaptador esta especializado en la tarea de soporte.
- No se documentan en la informacion disponible capacidades de tool calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje automatico de tickets en un CRM: el modelo recibe el mensaje del cliente y devuelve la cabecera `[CATEGORY: ... | INTENT: ...]`; un regex extrae ambos campos y el sistema enruta el ticket a la cola y al agente correspondiente. Es adecuado porque el formato de salida es fijo y facil de parsear.
- Generacion de borradores de respuesta para agentes humanos: el modelo produce una primera respuesta en ingles que el agente revisa antes de enviar, reduciendo el tiempo de redaccion en consultas frecuentes de pedidos, envios o facturacion.
- Clasificacion de intenciones en pipelines de analitica: las etiquetas de intencion generadas pueden agregarse para medir volumen de consultas por tipo (por ejemplo, `payment_issue` o `refund`) y priorizar mejoras de producto o documentacion.
- Prototipado academico y pruebas de concepto de QLoRA: sirve como ejemplo reproducible de ajuste fino en 4 bits sobre GPU de consumo, util para cursos y proyectos de investigacion aplicada en sistemas de informacion.
- Asistente de soporte con RAG: combinado con recuperacion sobre politicas y base de conocimiento de la empresa, el modelo puede generar respuestas mas fundamentadas; el autor recomienda explicitamente este patron para produccion.
- Validacion de marcadores de plantilla: en un flujo donde la respuesta contiene `{{Order Number}}` o `{{Account Type}}`, un paso posterior del pipeline sustituye esos campos desde la base de datos empresarial antes de enviar el mensaje.
- Filtrado previo de consultas no inglesas o fuera de alcance: al estar entrenado solo en ingles, puede usarse como primer filtro en un sistema multilingue que derive las consultas no inglesas a otro componente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica documentada es la evaluacion sobre un conjunto de test de 30 muestras, donde se alcanzo un 100 % de precision en formato de etiquetas, categoria e intencion. El propio autor advierte que ese tamano de evaluacion es insuficiente para establecer intervalos de confianza estrechos en las 27 intenciones. La calidad del texto libre, el tono y la fundamentacion factual se inspeccionaron cualitativamente, sin metricas NLG automatizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,1 GB; el modelo base Qwen2.5-3B-Instruct en 4 bits (nf4) ocupa del orden de 2 a 2,5 GB de VRAM, mas el overhead de activaciones y contexto. En float16 el modelo base requiere aproximadamente 6 GB de VRAM.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM puede ejecutar el modelo base en 4 bits con holgura; en float16 se recomienda 12 GB o mas. El entrenamiento QLoRA del adaptador se realizo, segun la model card, en GPU de consumo o de nivel gratuito en la nube, si bien no se especifica el modelo exacto.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores, cargando el modelo base en 4 bits.
- Opciones de despliegue: el ejemplo oficial usa `transformers` con `BitsAndBytesConfig` (4 bits nf4) y `peft.PeftModel`. No se documentan configuraciones para vLLM, llama.cpp, Ollama o TGI en la informacion disponible; al ser un adaptador LoRA sobre un modelo base estandar, seria necesario fusionar el adaptador o usar soporte de adaptadores LoRA del servidor de inferencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de rendimiento de modelos comparables en la informacion disponible, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `batuhan96/crm-destek-qwen25-3b-lora` | Adaptador sobre base de 3.000 M | No disponible | Triaje CRM e intenciones en ingles | `qwen-research` | Hugging Face (23 descargas, 1 like) |
| `Qwen/Qwen2.5-3B-Instruct` (modelo base) | 3.000 M | No disponible en esta ficha | Instrucciones generales, multilingue | `qwen-research` | Hugging Face |
| Adaptadores LoRA similares sobre Qwen2.5-3B para soporte al cliente | No disponible | No disponible | Soportes de dominio | Variable | No disponible |

La ventaja diferencial del adaptador frente al modelo base es la salida estructurada con cabecera de categoria e intencion y su especializacion en el dominio de soporte; su desventaja es la perdida de cobertura multilingue y la dependencia de la licencia del modelo base.

## Limitaciones y advertencias

- Conjunto de entrenamiento y evaluacion muy pequeno: 350 muestras de entrenamiento, 40 de validacion y 30 de test; el 100 % de precision reportado no permite conclusiones robustas sobre las 27 intenciones.
- Sesgos y cobertura: entrenado exclusivamente con datos en ingles del dataset Bitext, por lo que no cubre consultas en otros idiomas ni dominios fuera de las 11 categorias definidas.
- Marcadores de plantilla: las respuestas reproducen placeholders como `{{Order Number}}` y `{{Account Type}}` que deben resolverse programaticamente; enviarlos sin resolver a un cliente seria un fallo de produccion.
- Riesgo de alucinacion y deriva de politicas: el modelo no tiene acceso a bases de datos de pedidos, facturacion ni politicas de empresa, y puede generar procedimientos operativos genericos o incorrectos si se usa sin RAG ni supervision humana.
- Evaluacion cualitativa del texto libre: no hay metricas automatizadas de calidad, tono ni fundamentacion factual de las respuestas.
- Restricciones de licencia: hereda la Qwen Research License del modelo base; el uso comercial requiere revisar y cumplir sus terminos. Los datos de Bitext estan bajo `CDLA-Sharing-1.0`.
- Uso fuera de alcance segun el autor: despliegue directo a clientes sin revision humana, dominios de alto riesgo (legal, medico, financiero) y ejecucion autonoma de pagos o reembolsos.
- Madurez del repositorio: 23 descargas y 1 like, creado en diciembre de 2026, sin senales de mantenimiento continuado.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/batuhan96/crm-destek-qwen25-3b-lora
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base (Qwen Research License): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset Bitext de soporte al cliente: https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
