# conanWinner/vku-schedule-qwen2.5-0.5b-GGUF

## Resumen

VKU Schedule Qwen2.5-0.5B (GGUF Q8_0) es una cuantizacion en formato GGUF de 8 bits del modelo conanWinner/vku-schedule-qwen2.5-0.5b, un ajuste fino de Qwen2.5-0.5B orientado a una tarea muy concreta: convertir peticiones de horario academico de estudiantes, escritas en vietnamita, en objetos JSON v2 estructurados. El modelo base Qwen2.5-0.5B es un transformer decoder-only de aproximadamente 494 millones de parametros, y este repositorio unicamente redistribuye sus pesos en Q8_0 para su uso con llama-cpp-python sin necesidad de PyTorch y con ejecucion viable en CPU.

La relevancia de esta ficha es acotada y conviene subrayarla: no se trata de un modelo de proposito general, sino de un componente especializado de extraccion de intencion y generacion de JSON para un dominio cerrado (planificacion de horarios en el contexto de la VKU). Su interes practico reside en el empaquetado GGUF, que reduce la barrera de despliegue a un fichero de 506 MB ejecutable en cualquier maquina, y en la documentacion de evaluacion que aporta el autor sobre 80 casos de referencia.

El modelo se publica bajo licencia Apache 2.0, declara unicamente el idioma vietnamita y no registra descargas ni interacciones en el momento de la consulta. Los datos de rendimiento disponibles son los de la model card y se limitan a esa muestra reducida de 80 frases, por lo que deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (n_ctx recomendado en la model card) |
| Tipos de cuantizacion | Q8_0 (506 MB); existe tambien F16 (942 MB) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en transformers se distribuye en safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-0.5B, un transformer decoder-only denso con atencion causal estandar y aproximadamente 494 millones de parametros. El autor no documenta en la informacion disponible los detalles del ajuste fino que produce vku-schedule-qwen2.5-0.5b (composicion del dataset, numero de tokens, uso de RLHF o DPO), por lo que esos datos deben considerarse no disponibles. La model card si menciona que el ajuste corresponde a una "vuelta R4" y que el objetivo es la conversion de frases en vietnamita a JSON v2.

La innovacion tecnica relevante de este repositorio no esta en la arquitectura sino en el empaquetado: la cuantizacion Q8_0 permite ejecutar el modelo con llama-cpp-python en CPU, sin dependencia de PyTorch, con un consumo medido de 0,7 GB de RAM para n_ctx=4096. El autor documenta que el prompt de sistema recomendado coincide con la plantilla de chat del modelo cuando el modo de razonamiento esta desactivado, de modo que se evita la generacion de etiquetas think y se reproduce el comportamiento evaluado. Se recomienda decodificacion greedy (temperature=0, top_k=1) y detencion explicita en los tokens de fin de turno.

## Capacidades

- Generacion de JSON estructurado (JSON v2) a partir de peticiones de horario en vietnamita.
- Extraccion de restricciones de planificacion: franjas horarias preferidas, dias excluidos y condiciones expresadas en lenguaje natural.
- Generacion de texto condicionada por plantilla de chat tipo Qwen (system/user/assistant).
- Ejecucion en CPU mediante llama-cpp-python, sin PyTorch.
- Ejecucion en GPU NVIDIA con compilacion CUDA de llama-cpp-python (n_gpu_layers=-1).
- No se documenta soporte de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidad multilingue limitada al vietnamita segun la declaracion del autor.

## Casos de uso

- Asistente de autoservicio para planificacion de horarios: el modelo recibe la frase del estudiante y devuelve un JSON v2 que un backend valida contra un esquema antes de persistirlo. Es adecuado por su tamano reducido y su ejecucion en CPU.
- Preprocesado de lenguaje natural en un chatbot academico: se situa como primera etapa que transforma texto libre en parametros estructurados, delegando la logica de negocio a un servicio determinista.
- Despliegue en entornos sin GPU: gracias al fichero GGUF de 506 MB y a los 0,7 GB de RAM medidos, puede ejecutarse en portatiles y servidores modestos.
- Prototipado rapido de interfaces de planificacion: permite validar el flujo completo texto a JSON sin infraestructura de inferencia pesada.
- Integracion en pipelines de validacion: combinado con un validador de esquema JSON, sirve para detectar y corregir salidas malformadas antes de su uso.
- Procesamiento por lotes de solicitudes de horario: con decodificacion greedy y contexto de 4096 tokens, puede procesar colas de peticiones en CPU a un ritmo medido de aproximadamente 3,60 segundos por frase en un i5-11400H con 6 hilos.

## Benchmarks y rendimiento

Los unicos datos disponibles proceden de la model card y corresponden a una muestra de 80 frases de referencia (30 de desarrollo y 50 de test). Comparan la version fp16 con transformers en GPU frente a esta version Q8_0 con llama-cpp-python en CPU.

| Metrica | fp16 + transformers + GPU | Q8_0 + llama-cpp-python + CPU |
|---|---:|---:|
| Acierto en dev (30 frases) | 87% | 90% |
| Acierto en test (50 frases) | 76% | 80% |
| Atom F1 en test | 0,962 | 0,966 |
| Salidas identicas al modelo original | 80/80 | 74/80 |

El autor advierte que la muestra de 80 frases es pequena y que las diferencias observadas se deben principalmente al redondeo numerico de llama.cpp en CPU, no a la cuantizacion de 8 bits: la version GGUF F16 difiere del original en esas mismas frases, mientras que Q8_0 y F16 coinciden en 79 de 80 casos. No se han publicado resultados sobre el conjunto de test completo de 2.867 frases, ni benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU no se han publicado mediciones para esta version GGUF.
- RAM medida en CPU con n_ctx=4096: 0,7 GB.
- Tamano en disco: 506 MB para el fichero Q8_0; 942 MB para la variante F16.
- GPU recomendadas: no documentadas para la version GGUF; el autor cita una GTX 1650 para la version fp16 con transformers (2,0 s por frase).
- Cabe en cualquier GPU de consumo y en CPU sin aceleracion dedicada.
- Opciones de despliegue: llama-cpp-python (CPU o compilacion CUDA), y por extension cualquier runtime compatible con GGUF.
- Latencia medida en CPU: 3,60 segundos por frase en un i5-11400H con 6 hilos sobre las 80 frases de referencia.
- Throughput en GPU: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| vku-schedule-qwen2.5-0.5b-GGUF (este) | 494 M | 4096 | GGUF Q8_0 | Apache 2.0 | Extraccion de horarios a JSON en vietnamita |
| Qwen2.5-0.5B (base) | 494 M | 32.768 (segun especificacion de Qwen2.5) | safetensors, GGUF | Apache 2.0 | Proposito general, multilingue |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 (segun especificacion de Qwen2.5) | safetensors, GGUF | Apache 2.0 | Instrucciones generales, multilingue |

La comparacion con alternativas especializadas en la misma tarea no esta disponible: no se han identificado en la informacion proporcionada otros modelos de conversion de horarios academicos a JSON para el contexto VKU. Frente a Qwen2.5-0.5B base e Instruct, este modelo sacrifica cobertura general y multilingue a cambio de una especializacion estrecha en vietnamita y una salida JSON v2 concreta.

## Limitaciones y advertencias

- Modelo de dominio muy estrecho: no es adecuado para generacion de texto general, codigo, matematicas ni conversacion abierta.
- Idioma limitado al vietnamita; no se garantiza comportamiento en castellano ni en otras lenguas.
- Riesgo de salida JSON invalida: la model card recomienda validar con esquema y disponer de un plan de contingencia ante JSON malformado.
- Sin token de parada explicito, el modelo puede continuar generando texto despues del JSON.
- Evaluacion sobre solo 80 frases; el autor advierte que la mejora aparente frente a la version fp16 no es concluyente.
- No se ha evaluado el conjunto de test completo de 2.867 frases con esta version GGUF.
- Sin datos publicados sobre sesgos, alucinacion en dominio abierto ni comportamiento fuera de distribucion.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre la calidad de las salidas y su validacion recae en el integrador.
- Modelo sin descargas ni validacion comunitaria en el momento de la consulta; madurez y mantenimiento no verificables.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/conanWinner/vku-schedule-qwen2.5-0.5b-GGUF
- Modelo base en transformers (fp16): https://huggingface.co/conanWinner/vku-schedule-qwen2.5-0.5b
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
