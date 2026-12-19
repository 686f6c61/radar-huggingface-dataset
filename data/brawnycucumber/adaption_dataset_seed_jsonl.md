# BrawnyCucumber/adaption_dataset_seed_jsonl

## Resumen

`adaption_dataset_seed_jsonl` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `Qwen/Qwen3-4B-Base`, un transformer denso de 4.000 millones de parametros con soporte de contexto largo. Lo publica el usuario BrawnyCucumber y ha sido producido con la plataforma AutoScientist de Adaption Labs, que automatiza el ajuste fino supervisado sobre un conjunto de datos semilla en formato JSONL de 953 filas.

El adaptador esta especializado en dominios corporativos y de negocio (77% de los datos de entrenamiento), con una proporcion menor de datos legales, tecnicos y financieros. Su interes practico es limitado pero claro: demuestra un flujo reproducible de personalizacion ligera de un modelo Qwen3 de 4B mediante LoRA con rango 16, sin necesidad de reentrenar el modelo completo, y publica una tasa de victoria del 83% frente al modelo base en el dominio corporate-business.

Es relevante como ejemplo de adaptador de bajo coste (el repositorio ocupa 0,1 GB) para equipos que quieran especializar un modelo abierto en tareas de negocio concretas y desplegarlo con infraestructura modesta. No es un modelo fundacional ni un lanzamiento de gran escala: es un artefacto de ajuste fino con evaluacion acotada a un unico dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptador LoRA sobre atencion y MLP |
| Parametros totales | 4B en el modelo base; el adaptador LoRA no declara su numero de parametros entrenables (r=16, alpha=32) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen/Qwen3-4B-Base) |
| Tipos de cuantizacion | Adaptador guardado en FP32 sin cuantizar; el base admite las cuantizaciones habituales de Qwen3 (no detalladas en la ficha) |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-4B-Base`, un transformer denso de 4B parametros. El ajuste se realizo con LoRA de rango 16 y alpha 32, con dropout 0,05, sobre los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, es decir, tanto la atencion como las capas feed-forward. El entrenamiento fue SFT en precision mixta BF16, con pesos maestros FP32 y guardado final del adaptador en FP32 sin cuantizacion.

Hiperparametros declarados: 3 epocas, learning rate 1e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01, max grad norm 1, batch size "max", `train_on_inputs` desactivado, 5 evaluaciones intermedias. El dataset contiene 953 filas con distribucion: corporate-business 77%, legal 7%, how-to 2%, governance 2%, technology 2%, personal-finance 2%, writing-editing-communication 2%, code 1%, math 1%, science 1%, academic-education 1%. El formato de datos es de chat. No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto en ingles orientada a contenido corporativo y de negocio.
- Ajuste fino supervisado sobre formato de chat (pares usuario/asistente).
- Razonamiento y redaccion en contextos empresariales, legales y financieros basicos.
- Capacidad de codigo y matematicas muy limitada (1% de los datos de entrenamiento en cada dominio).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Redaccion de documentos corporativos: el adaptador esta entrenado mayoritariamente (77%) en dominio corporate-business, por lo que es adecuado para borradores de memorandos, informes internos y comunicaciones empresariales en ingles.
- Asistencia en revision de contratos y textos legales basicos: el 7% de los datos cubre dominio legal, suficiente para tareas de resumen o clasificacion sencilla, no para asesoramiento juridico.
- Generacion de guias y procedimientos internos: el dominio how-to (2%) y governance (2%) permiten producir documentacion operativa estructurada.
- Soporte a equipos financieros: el dominio personal-finance (2%) cubre explicaciones de productos y calculos basicos, siempre con revision humana.
- Base para ajuste adicional: al ser un adaptador LoRA ligero (0,1 GB), se puede fusionar con el base y seguir ajustando con datos propios sin reentrenar los 4B parametros.
- Evaluacion de pipelines de SFT automatizado: sirve como referencia reproducible del flujo AutoScientist de Adaption Labs para comparar configuraciones de LoRA en modelos Qwen3.
- Prototipado en entornos con GPU consumer: el modelo base de 4B con adaptador fusionado cabe en GPUs de 16-24 GB en cuantizacion de 8 o 4 bits, lo que permite desplegar demos locales de asistencia empresarial.

## Benchmarks y rendimiento

| Dominio | Win rate frente al modelo base |
|---|---|
| corporate-business | 83% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica reportada es la tasa de victoria en el dominio corporate-business sobre un conjunto de test held-out in-distribution y un conjunto de test de dominio mas amplio para medir generalizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-4B en BF16 requiere aproximadamente 8-9 GB de VRAM; en cuantizacion de 8 bits, unos 5 GB; en 4 bits, unos 3 GB. El adaptador LoRA en FP32 anade un sobrecoste minimo (repositorio de 0,1 GB).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para inferencia sin cuantizar con margen amplio.
- Cabe en GPU consumer: si, en RTX 3090, RTX 4090, RTX 4080 y GPUs con 16 GB o mas en BF16; en GPUs de 8 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers con peft (fusionando el adaptador con `merge_and_unload`), vLLM tras fusionar el adaptador, llama.cpp y Ollama si se convierte a GGUF, TGI tras fusionar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_dataset_seed_jsonl (LoRA sobre Qwen3-4B-Base) | 4B base + LoRA r=16 | No disponible | Win rate 83% en corporate-business vs base | other | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Base | 4B | No disponible en esta ficha | Modelo base de referencia | Qwen (no detallada aqui) | Hugging Face, ampliamente usado |
| Qwen/Qwen3-4B (instruct) | 4B | No disponible en esta ficha | Version instruct oficial de Qwen | Qwen (no detallada aqui) | Hugging Face |
| Adaptadores LoRA comunitarios sobre Qwen3-4B | 4B base + LoRA | Variable | Variable segun dataset | Variable | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamano; no se dispone de datos de benchmarks cruzados entre este adaptador y las alternativas.

## Limitaciones y advertencias

- Sesgo de dominio: el 77% de los datos es corporate-business, por lo que el rendimiento fuera de ese dominio sera inferior al del modelo base y puede degradarse en tareas generales.
- Riesgo de alucinacion: al ser un SFT sobre 953 filas, el adaptador puede sobreajustar patrones del dataset y producir respuestas plausibles pero incorrectas en temas no cubiertos.
- Cobertura idiomatica: solo ingles declarado; no hay garantia de calidad en castellano ni en otros idiomas.
- Evaluacion limitada: solo se reporta win rate en un dominio (corporate-business) y no hay benchmarks estandar ni evaluaciones de seguridad.
- Licencia "other": no se detallan los terminos; es necesario revisar la licencia del modelo base Qwen3-4B-Base y la del adaptador antes de uso comercial.
- Uso en produccion: no hay informacion sobre robustez, latencia ni comportamiento en conversaciones multi-turno largas; se recomienda validacion propia antes de desplegar.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de mantenimiento posterior.
- El adaptador se guarda en FP32, lo que puede requerir conversion o fusion antes de servir en motores optimizados.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/BrawnyCucumber/adaption_dataset_seed_jsonl
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Plataforma Adaption Labs: https://adaptionlabs.ai
