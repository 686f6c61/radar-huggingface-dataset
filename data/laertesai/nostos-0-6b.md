# LaertesAI/Nostos-0.6B

## Resumen

Nostos 0.6B es un modelo de lenguaje especializado de 0,6 mil millones de parametros (596.049.920 pesos segun los metadatos del Hub) desarrollado por LaertesAI como fine-tuning de Qwen/Qwen3-0.6B. Su proposito es acotado y explicito: leer una peticion junto con esquemas de herramientas y emitir una llamada a herramienta en JSON estricto y tipado, o abstenerse cuando ninguna herramienta encaja. Forma parte del ecosistema Penelope, un agent harness escrito en Rust del mismo autor.

El modelo esta pensado para ejecutarse en menos de 2 GB de VRAM en GPUs de consumo y tambien en CPU con cuantizacion de 4 bits, lo que lo convierte en una pieza viable para enrutamiento de agentes en entornos locales o de borde. Su relevancia actual radica en que cubre una tarea muy concreta (function calling y routing) con un modelo pequeno, en lugar de intentar competir en capacidades generales de chat o generacion de codigo.

La model card reporta mejoras sustanciales frente al modelo base en suites internas de tool calling: del 35-38 % de `call_ok` en JSON estricto al 94,2-96,5 %, y del 35,4 % al 91,8 % en esquemas de herramientas no vistos de `fresh_penelope5`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16/BF16 y 4 bits (mencionados en la model card); no se detallan formatos adicionales |
| Idiomas soportados | ingles (en) y aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Nostos 0.6B parte de Qwen/Qwen3-0.6B, un transformer decoder-only de la familia Qwen3, y se ha sometido a un fine-tuning especifico para la tarea de tool calling y agent routing dentro del harness Penelope. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos figuran como no disponibles.

La innovacion tecnica declarada no esta en la arquitectura sino en la especializacion: el modelo se entrena para producir JSON estricto y tipado conforme a esquemas de herramientas, incluyendo la capacidad de abstenerse cuando ninguna herramienta resulta adecuada. La evaluacion se realiza sobre suites internas congeladas y sobre esquemas nuevos de `fresh_penelope5`, lo que indica un enfasis en generalizacion a esquemas no vistos. No se mencionan tecnicas como decodificacion especulativa, attention linear ni modos híbridos SSM.

## Capacidades

- Generacion de llamadas a herramienta en JSON estricto y tipado a partir de esquemas proporcionados.
- Function calling y tool calling orientados a enrutamiento de agentes.
- Abstencion explicita cuando ninguna herramienta del conjunto encaja con la peticion.
- Integracion con el agent harness Penelope (Rust) como capa de routing.
- Soporte multilingue limitado a ingles y aleman.
- No esta disenado como modelo de chat generalista ni como generador de codigo; la model card lo declara explicitamente fuera de su alcance.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Enrutamiento de agentes en local: el modelo recibe la peticion del usuario y el catalogo de herramientas disponibles y devuelve que herramienta invocar con que argumentos, lo que permite montar un router de bajo coste en menos de 2 GB de VRAM.
- Automatizacion de escritorio o asistentes personales: al caber en GPU de consumo y en CPU con 4 bits, puede ejecutarse junto al usuario final para decidir que accion del sistema lanzar (abrir ficheros, consultar calendario, ejecutar comandos) sin depender de la nube.
- Pipelines de agentes en CI/CD o entornos de borde: como paso previo a un modelo mayor, Nostos filtra y estructura la intencion en JSON, reduciendo el numero de llamadas al modelo grande y el coste asociado.
- Integracion con Penelope: el modelo esta fine-tuneado especificamente para el harness Rust del autor, por lo que su uso natural es como capa de routing dentro de ese ecosistema.
- Evaluacion de esquemas de herramientas: gracias a su comportamiento de abstencion, sirve para validar si un conjunto de herramientas cubre o no las peticiones de un dominio concreto.
- Prototipado rapido de function calling sin infraestructura: al cargarse con `transformers` en bfloat16 y `device_map="auto"`, permite probar disenos de esquemas y prompts en una maquina de desarrollo convencional.
- Filtrado y clasificacion de intenciones en aleman e ingles: su soporte bilingue lo hace apto para preprocesar peticiones en esos dos idiomas antes de derivarlas a un sistema mayor.

## Benchmarks y rendimiento

| Suite | Metrica | Qwen3-0.6B sin entrenar | Nostos 0.6B |
|---|---|---:|---:|
| Suites internas congeladas de tool calling | `call_ok` en JSON estricto | ~35-38 % | 94,2 - 96,5 % |
| Esquemas no vistos `fresh_penelope5` | `call_ok` en JSON estricto | 35,4 % | 91,8 % (+56,4 puntos) |
| VRAM pico (FP16 / 4 bits) | Memoria | < 2 GB | < 2 GB |

No se han publicado resultados de benchmarks publicos estandar (MMLU, HumanEval, GSM8K, BFCL v4 completo) en la informacion disponible. La model card menciona que checkpoints tempranos muestran una abstencion excesiva y conservadora en BFCL v4 de un solo turno, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada: menos de 2 GB en FP16 y en 4 bits, segun la model card.
- GPU recomendadas: cualquier GPU de consumo con al menos 2 GB de VRAM efectiva; no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Cabe en GPU de consumo: si, con margen amplio dado el tamano de 0,6B parametros.
- Ejecucion en CPU: posible en cuantizacion de 4 bits, segun la model card.
- Opciones de despliegue: `transformers` (ejemplo oficial con `AutoModelForCausalLM` y `device_map="auto"`), text-generation-inference y endpoints compatibles segun los tags del Hub. No se documentan instrucciones para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nostos 0.6B | 596 M | no disponible | Tool calling y agent routing (fine-tune de Qwen3-0.6B) | Apache 2.0 | Hugging Face (LaertesAI/Nostos-0.6B) |
| Qwen/Qwen3-0.6B | 0,6 B | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| Telemach 1.5B (LaertesAI) | 1,5 B | no disponible | Code worker local | no disponible | Hugging Face (LaertesAI/Telemach-1.5B) |
| Telemach 7B (LaertesAI) | 7 B | no disponible | Coder local flagship | no disponible | Hugging Face (LaertesAI/Telemach-7B) |

La comparativa directa con el modelo base es la mas informativa: Nostos mejora el `call_ok` en JSON estricto de ~35-38 % a 94,2-96,5 % en las suites internas, a costa de perder capacidades generalistas de chat y codigo. Frente a los Telemach del mismo autor, Nostos es el especialista en routing y los Telemach son los especialistas en codigo. No se dispone de datos para comparar con otros modelos pequenos de function calling de terceros.

## Limitaciones y advertencias

- Alcance restringido: es un modelo dedicado a tool calling y routing, no un chat general ni un generador de codigo; la model card lo advierte explicitamente.
- Sobre-abstencion en BFCL v4: los checkpoints tempranos muestran una tendencia conservadora a abstenerse en tareas de un solo turno, lo que reduce el recall; el autor indica que esta en mejora.
- Idiomas limitados a ingles y aleman; no hay soporte declarado de castellano.
- Longitud de contexto no documentada, lo que impide planificar conversaciones multi-turno largas con garantias.
- Riesgo de alucinacion en los argumentos de las llamadas a herramienta no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribucion y el aviso de cambios respecto al modelo base Qwen3-0.6B.
- Caveat de produccion: los benchmarks reportados son internos del autor (suites congeladas y `fresh_penelope5`), no evaluaciones independientes; conviene validar con esquemas propios antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LaertesAI/Nostos-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Penelope Harness (Rust): https://github.com/LaertesAI/Penelope
- Telemach 1.5B: https://huggingface.co/LaertesAI/Telemach-1.5B
- Telemach 7B: https://huggingface.co/LaertesAI/Telemach-7B
