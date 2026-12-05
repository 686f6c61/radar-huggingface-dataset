# enricocaliolo/tcc-verificacao-ncm-tucano2-completo

## Resumen

`enricocaliolo/tcc-verificacao-ncm-tucano2-completo` es un adaptador LoRA (entrenado con SFT mediante TRL) sobre el modelo base `Polygl0t/Tucano2-qwen-3.7B-Instruct`, un modelo de 3.700 millones de parametros derivado de la familia Qwen. El adaptador lo publica el usuario enricocaliolo y su nombre sugiere que forma parte de un trabajo de fin de carrera (TCC, en portugues "trabalho de conclusao de curso") centrado en la verificacao de la NCM (Nomenclatura Comum do Mercosul, el codigo aduanero usado en Brasil). Se trata, por tanto, de un ajuste fino orientado a una tarea concreta de clasificacion o verificacion de codigos aduaneros en portugues.

El repositorio pesa 0,6 GB y contiene unicamente los pesos del adaptador en formato safetensors, no el modelo completo. Para utilizarlo es necesario descargar por separado el modelo base `Polygl0t/Tucano2-qwen-3.7B-Instruct` y cargar el adaptador con PEFT. Es relevante ahora porque el modelo base Tucano2 forma parte del esfuerzo de la comunidad por desarrollar modelos en portugues de alta calidad, y este adaptador muestra como un ajuste fino pequeño puede especializar ese modelo para un dominio regulatorio muy concreto.

La informacion publicada es escasa: la model card apenas incluye la plantilla de TRL, la lista de versiones de las librerias y un ejemplo de uso generico. No se documentan datos de entrenamiento, hiperparametros, licencia, idiomas ni resultados de evaluacion. Por tanto, esta ficha refleja solo lo que se puede inferir de los metadatos y del modelo base, marcando explicitamente lo que no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (base Qwen) |
| Parametros totales | Adaptador: no disponible; modelo base: 3.700 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors sin cuantizar) |
| Idiomas soportados | No disponibles en la model card; el nombre sugiere portugues |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `Polygl0t/Tucano2-qwen-3.7B-Instruct`, un modelo de 3.700 millones de parametros de arquitectura transformer decoder-only derivada de Qwen (segun el nombre del modelo base). El adaptador en si es un LoRA de bajo rango gestionado con PEFT 0.20.0, entrenado mediante SFT con TRL 1.9.2 sobre Transformers 5.14.1 y PyTorch 2.5.1. El nombre tecnico interno del modelo es `tucano2-qwen-3b7-inst-v3unif-qlora`, lo que sugiere un entrenamiento con QLoRA (cuantizacion de 4 bits durante el ajuste) sobre una version unificada del dataset.

No se documenta el numero de tokens de entrenamiento, la composicion del dataset, si hubo etapas de RLHF o DPO, ni los hiperparametros del LoRA (rango, alpha, capas objetivo). La model card no incluye ninguna innovacion tecnica destacable mas alla del uso estandar de PEFT y TRL. El ejemplo de codigo de la model card contiene un error evidente (`model="None"`), por lo que no es directamente ejecutable sin sustituir el identificador del modelo.

## Capacidades

- Generacion de texto conversacional heredada del modelo base Qwen de 3.700 millones de parametros.
- Especializacion probable en verificacion de codigos NCM (nomenclatura aduanera del Mercosur), segun el nombre del repositorio.
- Soporte de conversaciones multi-turno mediante el formato de chat (`role`/`content`) que aparece en el ejemplo de la model card.
- Capacidades multilingues: no documentadas; el modelo base Tucano2 esta orientado al portugues, pero la model card no lo confirma.
- Tool calling / function calling: no documentado.
- Modo de razonamiento extendido (etiquetas think): no documentado.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Verificacion de codigos NCM en facturacion electronica: el adaptador puede recibir la descripcion de un producto y sugerir o validar el codigo NCM correspondiente, integrandose en un pipeline de validacion previo a la emision de la nota fiscal.
- Asistencia a despachantes aduaneros: consulta conversacional para comprobar si un codigo NCM declarado es coherente con la descripcion del bien, reduciendo errores de clasificacion.
- Auditoria de catalogos de productos: procesamiento por lotes de descripciones de SKU para detectar codigos NCM mal asignados antes de una importacion o exportacion.
- Formacion interna: chatbot de apoyo para equipos de comercio exterior que necesitan repasar la logica de clasificacion aduanera en portugues.
- Prototipado de asistentes regulatorios: al ser un adaptador pequeno (0,6 GB) sobre un modelo de 3.700 millones, permite iterar rapidamente en entornos con recursos limitados.
- Investigacion academica: base reproducible para trabajos de fin de carrera que comparan tecnicas de ajuste fino (QLoRA, SFT) en tareas de clasificacion regulatoria en portugues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,6 GB; el modelo base de 3.700 millones requiere aproximadamente 7-8 GB en FP16, unos 4-5 GB en cuantizacion de 8 bits y unos 2,5-3 GB en 4 bits (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); A100 o H100 solo si se necesita alto throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16 y en tarjetas de 6 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers + PEFT (metodo nativo para adaptadores LoRA), vLLM con soporte de adaptadores, TGI y llama.cpp/Ollama tras fusionar el adaptador con el modelo base y convertirlo a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tcc-verificacao-ncm-tucano2-completo (este) | 3.700 M (base) + LoRA | No disponible | No disponible | Hugging Face |
| Polygl0t/Tucano2-qwen-3.7B-Instruct (base) | 3.700 M | No disponible | No disponible | Hugging Face |
| Qwen2.5-3B-Instruct (referencia de la familia) | 3.000 M | 32.768 tokens (segun ficha publica de Qwen) | Apache 2.0 (segun ficha publica de Qwen) | Hugging Face |
| Llama 3.2 3B Instruct | 3.000 M | 128.000 tokens (segun ficha publica de Meta) | Llama 3.2 Community License | Hugging Face |

La comparacion con Qwen2.5-3B-Instruct y Llama 3.2 3B se ofrece solo como referencia de categoria; no hay datos de rendimiento del adaptador que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card no especifica licencia, lo que impide confirmar si el uso comercial esta permitido; es imprescindible contactar con el autor antes de usarlo en produccion.
- No se documentan los datos de entrenamiento, por lo que se desconoce el sesgo introducido y la cobertura real de codigos NCM.
- Riesgo de alucinacion en la asignacion de codigos aduaneros: cualquier sugerencia del modelo debe validarse contra la normativa oficial vigente.
- El ejemplo de codigo de la model card no es ejecutable tal cual (`model="None"`), lo que sugiere que la documentacion no fue revisada.
- El adaptador depende del modelo base `Polygl0t/Tucano2-qwen-3.7B-Instruct`, cuya licencia y condiciones tambien deben verificarse por separado.
- El nombre del repositorio mezcla portugues y convenciones de nomenclatura, y no hay garantia de mantenimiento o actualizacion posterior.
- Al ser un ajuste SFT sobre una tarea muy especifica, es probable que degrade capacidades generales del modelo base fuera del dominio NCM.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/enricocaliolo/tcc-verificacao-ncm-tucano2-completo
- Modelo base: https://huggingface.co/Polygl0t/Tucano2-qwen-3.7B-Instruct
- Repositorio de TRL: https://github.com/huggingface/trl
- Documentacion de PEFT: https://huggingface.co/docs/peft
