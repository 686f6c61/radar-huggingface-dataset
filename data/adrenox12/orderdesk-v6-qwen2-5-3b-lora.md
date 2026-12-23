# adrenox12/OrderDesk-v6-Qwen2.5-3B-LoRA

## Resumen

OrderDesk v6 es un adaptador LoRA publicado por el usuario adrenox12 sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Su funcion es clasificar el ultimo mensaje en ingles de un cliente en una de seis intenciones de soporte: tracking, returns, policy, handoff, greetings y unsupported. La aplicacion asociada usa esa etiqueta para pedir el numero de pedido y consultarlo.

El adaptador pesa 1,64 MB y contiene unicamente los cambios aprendidos, por lo que requiere descargar el modelo base por separado. No es un modelo generativo de proposito general: es un clasificador de intenciones de seis clases implementado como adaptador PEFT sobre un transformer de 3.000 millones de parametros, con un contexto heredado del base de 32.768 tokens.

Es relevante como ejemplo de ajuste fino de bajo coste: se entreno en una Colab T4 con 409.600 parametros entrenables (rango 8, alpha 16) y mejoro la precision del clasificador bruto del 79,6 % al 84,4 % sobre 500 mensajes retenidos, con resultados agregados publicados y limitaciones documentadas de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct) con adaptador LoRA/PEFT |
| Parametros totales | 3.000 millones (modelo base); 409.600 parametros entrenables en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-3B-Instruct; no se indica en la model card) |
| Tipos de cuantizacion | 4 bits en la demo web (base de aproximadamente 1,74 GB en la primera descarga); FP32 en CPU segun el script de inferencia |
| Idiomas soportados | Ingles (en) |
| Licencia | qwen-research (Qwen Research License), uso no comercial |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only. El LoRA tiene rango 8, alpha 16, dropout 0,05 y afecta a las proyecciones query y value de las capas 28 a 35, con 409.600 parametros entrenables. El entrenamiento parte del adaptador v4 usado en v5 y se ejecuto en una Colab T4 con AdamW durante tres epocas, learning rate 0,000045 y tamano de lote 12. La metrica de seleccion ponderaba el doble las dos clases de foco (handoff y unsupported) sobre el conjunto de desarrollo de v5; la epoca 3 obtuvo la mejor puntuacion de esa metrica, aunque la epoca 2 acerto tres predicciones mas en total.

Los datos proceden del dataset Customer Support on Twitter (twcs). El conjunto de entrenamiento tiene 2.140 ejemplos: 750 de handoff, 750 de unsupported y 160 de cada una de las cuatro clases restantes. Las reglas de etiquetado combinaban senales de dominio y de accion. En inferencia, el script puntua los siguientes tokens A a F correspondientes a las seis intenciones, aplica temperatura 0,95 y recomienda pedir aclaracion cuando la confianza es inferior a 0,45; las puntuaciones son relativas a las seis opciones.

## Capacidades

- Clasificacion de intenciones en ingles en seis clases: tracking, returns, policy, handoff, greetings y unsupported.
- Deteccion de solicitudes que requieren derivacion a un agente humano (handoff) y de peticiones fuera de alcance (unsupported).
- Decision de aclaracion ante baja confianza (umbral de 0,45).
- Salida restringida a las seis etiquetas, lo que facilita el enrutamiento determinista en una aplicacion.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento extendido; el modelo base podria tenerlas, pero el adaptador esta entrenado solo para la tarea de clasificacion.
- Capacidad multilingue limitada al ingles: la model card declara unicamente en.

## Casos de uso

- Enrutamiento de tickets de soporte: el adaptador asigna cada mensaje entrante a una de las seis intenciones para dirigirlo al flujo adecuado (consulta de pedido, devolucion, politica, agente humano o respuesta automatica), con una tasa bruta del 84,4 % sobre 500 mensajes retenidos.
- Triaje previo a la consulta de pedido: cuando la intencion es tracking, la aplicacion pide el numero de pedido y lo busca en la base de datos, evitando que el modelo generativo improvise sobre datos de clientes.
- Escalado a agentes humanos: la clase handoff permite derivar consultas complejas; en la evaluacion, los aciertos de primera respuesta en esta clase subieron de 112 a 136 sobre 163 mensajes.
- Filtrado de peticiones fuera de alcance: la clase unsupported descarta solicitudes no cubiertas por el soporte (de 110 a 121 aciertos sobre 139 mensajes), reduciendo respuestas irrelevantes.
- Clasificacion por lotes para analitica: procesar historicos de conversaciones y medir la distribucion de intenciones por periodo o producto, dado el bajo coste del adaptador (1,64 MB) y su ejecucion sobre un base de 3B.
- Demo o prototipo web: la version en navegador carga el base en 4 bits (aproximadamente 1,74 GB en la primera descarga) y permite probar el clasificador sin infraestructura propia, aunque los resultados pueden diferir de la inferencia en precision completa.
- Investigacion sobre ajuste fino eficiente: servir como referencia reproducible de LoRA de rango 8 sobre un modelo de 3B, con conjunto de evaluacion congelado y resultados agregados publicados.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 500 mensajes retenidos en ingles:

| Medicion | Aciertos | Tasa |
|---|---:|---:|
| Clasificador bruto anterior | 398/500 | 79,6 % |
| Clasificador bruto v6 | 422/500 | 84,4 % |
| Aplicacion anterior (v5) | 396/500 | 79,2 % |
| Pesos nuevos con enrutado v5 | 414/500 | 82,8 % |
| Aplicacion v6 completa | 426/500 | 85,2 % |

Desglose por intencion (primeras respuestas correctas en v5 frente a v6):

| Intencion | Mensajes | v5 | v6 |
|---|---:|---:|---:|
| Handoff | 163 | 112 | 136 |
| Unsupported | 139 | 110 | 121 |
| Tracking | 65 | 54 | 50 |
| Returns | 53 | 42 | 41 |
| Greetings | 59 | 58 | 58 |
| Policy | 21 | 20 | 20 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores corresponden a la evaluacion original en Colab, antes de correcciones posteriores de reglas, y no estiman satisfaccion del cliente ni el rendimiento de la demo alojada en navegador.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 a 7 GB en FP16/BF16 para el base de 3B mas el adaptador; alrededor de 2 a 3 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU con 8 GB o mas para FP16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); A100 o H100 no son necesarias para esta carga.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores en FP16 y en tarjetas de 6 GB o superiores en 4 bits.
- El script predict.py admite CPU en FP32, aunque requiere memoria suficiente para el modelo base completo.
- Opciones de despliegue: la libreria PEFT con transformers (flujo documentado en predict.py); tambien es compatible con vLLM, TGI, llama.cpp u Ollama tras convertir el adaptador a GGUF, aunque no se documenta en la model card.
- Latencia y throughput: no disponible. El adaptador solo anade 409.600 parametros, por lo que el coste de inferencia lo domina el modelo base de 3B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OrderDesk v6 (Qwen2.5-3B-LoRA) | 3B base + 409.600 entrenables | 32.768 tokens (base) | Clasificacion de 6 intenciones en ingles | qwen-research (no comercial) | Hugging Face, 30 descargas |
| Qwen2.5-3B-Instruct (base) | 3B | 32.768 tokens | Generacion general | qwen-research | Hugging Face |
| Modelos de clasificacion de intenciones basados en BERT (p. ej. bert-base) | 110M | 512 tokens | Clasificacion de intenciones | Apache 2.0 / MIT segun variante | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa. Frente a un clasificador BERT, el enfoque LoRA sobre 3B aprovecha el contexto largo del base (32.768 tokens) y su comprension del lenguaje, a cambio de mayor coste de inferencia y una licencia no comercial.

## Limitaciones y advertencias

- Licencia qwen-research: uso permitido solo para investigacion y evaluacion no comercial. Cualquier uso comercial requiere revisar la Qwen Research License y el Notice.txt del repositorio.
- El adaptador no accede a registros de clientes ni ejecuta acciones; las predicciones deben tratarse como sugerencias y cualquier escritura en base de datos exige autorizacion independiente, comprobacion y confirmacion explicita.
- Sesgo de datos: 302 de los 500 ejemplos de evaluacion son de handoff y unsupported, y el entrenamiento esta fuertemente desbalanceado hacia esas dos clases (750 y 750 frente a 160 por clase restante). El rendimiento en tracking y returns empeoro en v6 (de 54 a 50 y de 42 a 41 aciertos).
- La escalada innecesaria a agente humano sigue siendo un fallo frecuente.
- Las etiquetas de evaluacion se generaron con asistencia de IA y revision de conflictos, sin verificacion humana independiente; las reglas de seleccion se solapan con parte de las reglas de enrutado.
- Riesgo de alucinacion en la aplicacion completa si se usa el modelo base para generar respuestas: el adaptador solo clasifica, no valida hechos ni datos de pedidos.
- Solo ingles: los mensajes en otros idiomas no estan cubiertos.
- Solicitudes mixtas y mensajes de elogio pueden etiquetarse de forma incorrecta.
- Se desconoce si los mensajes de evaluacion estuvieron expuestos en el preentrenamiento del modelo base.
- Los resultados de la demo en navegador (base en 4 bits) pueden diferir de los de precision completa, y las cifras publicadas corresponden a una evaluacion anterior a correcciones de reglas.
- El repositorio no incluye los mensajes crudos de soporte, solo resultados agregados, lo que limita la reproducibilidad completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adrenox12/OrderDesk-v6-Qwen2.5-3B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Demo web: https://orderdesk-adrenox20.vercel.app/
- Dataset de origen: https://huggingface.co/datasets/abhip1710/twcs/tree/fd9caf0d5e4b7851b93d21b24cfed06df477a4b3
- Archivos del repositorio citados en la model card: results.json, predict.py, Notice.txt, LICENSE (en la raiz del repositorio del adaptador)
