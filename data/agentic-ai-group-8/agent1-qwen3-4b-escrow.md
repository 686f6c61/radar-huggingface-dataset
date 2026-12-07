# Agentic-AI-Group-8/agent1-qwen3-4b-escrow

## Resumen

Agent 1 (Qwen3-4B fine-tuned) es un modelo derivado de Qwen/Qwen3-4B-Instruct-2507, desarrollado por el grupo Agentic-AI-Group-8 en el marco del curso IEOR 4011 de la Universidad de Columbia. Su funcion es leer acuerdos de pago en lenguaje natural (solicitudes cotidianas o contratos de servicios) y devolver los terminos de pago por hitos estructurados en JSON, para alimentar una aplicacion de tres agentes que genera contratos de escrow con pagos por hitos sobre Ethereum (testnet Sepolia).

El modelo resuelve un problema de extraccion de informacion muy acotado: convertir texto libre en un esquema JSON con nombre del proyecto, importe total, hitos con sus importes tal como aparecen escritos, periodo de revision, limite de solicitudes de cambio, preguntas de aclaracion y terminos no ejecutables por un contrato inteligente. No firma ni envia transacciones: solo lee y estructura. La aplicacion convierte los importes a wei con un tipo de cambio en vivo y valida que las cuotas sumen.

Tecnicamente es un transformer denso de 4.022 millones de parametros, afinado mediante destilacion con LoRA (rank 16) y fusionado en los pesos base en bf16. El entrenamiento fue muy ligero: unos 21 minutos en una NVIDIA L40S en Modal, con un coste inferior a un dolar. Es relevante como ejemplo de destilacion de un profesor propietario hacia un modelo pequeno de 4B para una tarea de extraccion estructurada, con evaluacion honesta sobre conjuntos sinteticos y contratos reales retenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (recomendado en el ejemplo de despliegue con vLLM; la base Qwen3-4B-Instruct-2507 soporta contexto nativo mayor, no confirmado en esta ficha) |
| Tipos de cuantizacion | bf16 en este repositorio; existe una copia MLX de 4 bits para Apple silicon |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); variante MLX aparte |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4B parametros, y se afina mediante destilacion con LoRA de rango 16, learning rate 1e-4, 3 epocas y calculo de la perdida solo sobre la respuesta. Posteriormente el adaptador se fusiona en los pesos base, dando lugar a los pesos bf16 publicados. El entrenamiento se ejecuto en una NVIDIA L40S en Modal en aproximadamente 21 minutos, con un coste inferior a un dolar. La perdida de validacion evoluciono de 0,0318 a 0,0264 y finalmente a 0,0256.

El profesor fue gpt-6.1-sol actuando como Agent 1 dentro de la aplicacion, sobre dos fuentes: 270 solicitudes sinteticas cotidianas en ingles y chino (el codigo fijaba la moneda, el reparto y los importes, un modelo redactaba el texto y el codigo verificaba que cada importe apareciera citado) y 16 contratos de servicios reales procedentes de CUAD v1 y de exhibits de SEC EDGAR. Solo se conservaron las conversaciones que alcanzaron la respuesta correcta conocida: 275 ejemplos de entrenamiento y 21 de validacion, con un ejemplo por turno en conversaciones multiturno. Quedaron fuera los 30 casos sinteticos de test, los 14 casos cotidianos y los 6 contratos reales retenidos para evaluacion.

## Capacidades

- Extraccion de informacion estructurada: convierte acuerdos de pago en lenguaje natural en JSON con nombre de proyecto, importe total y lista de hitos con titulo e importe tal como aparece escrito.
- Deteccion de periodo de revision y limite de solicitudes de cambio, citando el texto original.
- Generacion de una pregunta de aclaracion cuando falta informacion necesaria para completar el esquema.
- Listado separado de terminos que un contrato inteligente no puede ejecutar.
- Soporte de conversacion multiturno con un borrador (`draftSpec`) que se va completando.
- Salida en modo JSON, pensada para integrarse en pipelines de extraccion.
- Capacidades multilingues limitadas a ingles y chino.
- No realiza tool calling, function calling ni razonamiento agentico multi-paso mas alla de la tarea de extraccion; no tiene vision ni audio.

## Casos de uso

- Generacion de contratos de escrow por hitos: el modelo lee la solicitud del usuario y devuelve los hitos con importes, que el codigo de la aplicacion convierte a wei y despliega en Ethereum Sepolia; encaja porque su salida es un JSON validable y no ejecuta acciones por si mismo.
- Extraccion de terminos de pago en contratos de servicios reales: procesa exhibits de SEC EDGAR y documentos CUAD para obtener hitos y periodos de revision; es adecuado por su entrenamiento especifico en ese dominio.
- Asistente de incorporacion de acuerdos en ingles y chino: gestiona solicitudes cotidianas redactadas de forma informal ("pago 2400 dolares por un logo: la mitad por adelantado") y las normaliza a un esquema comun.
- Deteccion de terminos no automatizables: separa clausulas que un contrato inteligente no puede hacer cumplir, lo que permite al equipo legal revisarlas antes de desplegar.
- Formularios conversacionales con preguntas de aclaracion: cuando falta un importe o un hito, el modelo genera una pregunta concreta en lugar de inventar datos, util para interfaces de captura guiada.
- Pruebas de regresion de pipelines de extraccion: al ser un modelo pequeno y determinista con `do_sample=False`, sirve como referencia barata para comparar cambios de prompt o de esquema en CI.
- Prototipado academico de sistemas multiagente: su bajo coste de entrenamiento (menos de un dolar) y su licencia Apache 2.0 lo hacen util para experimentos de destilacion en cursos e investigacion.

## Benchmarks y rendimiento

Evaluacion del autor: una ejecucion por item; un item se considera correcto solo si los terminos finales (importes, hitos, preguntas o rechazo) coinciden con la hoja de respuestas.

| Modelo | Test sintetico (30) | Contratos reales retenidos (6) | Casos cotidianos (14) |
|---|---|---|---|
| Qwen3-4B-Instruct-2507 sin afinar | 24 | 2 | 7 |
| Este modelo | 28 | 5 | 10 |
| gpt-5.4-mini (hosted, opcion anterior de la app) | 25 | 4 | 14 |

El test sintetico usa el mismo generador que el entrenamiento pero sin ejemplos vistos. Los contratos reales retenidos nunca se mostraron ni al profesor ni al alumno. Los casos cotidianos fueron escritos a mano por el equipo como pruebas de regresion mientras se ajustaba el prompt de Agent 1 sobre gpt-5.4-mini, por lo que favorecen a ese modelo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en bf16, unos 8 GB de pesos mas overhead de activaciones y KV cache; con contexto de 16.384 tokens conviene reservar 12-16 GB. En cuantizacion de 4 bits (variante MLX) baja a unos 2,5-3 GB.
- GPU recomendadas: NVIDIA L40S (usada en el entrenamiento), A100, H100 para servicio con vLLM; RTX 4090 o RTX 3090 suficientes para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y similares con 16 GB o mas; en Apple silicon mediante la copia MLX de 4 bits.
- Opciones de despliegue: vLLM con API compatible con OpenAI (`vllm serve ... --max-model-len 16384`), transformers con `AutoModelForCausalLM`, text-generation-inference (tag `text-generation-inference` en el repo) y MLX en Apple silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo documenta el coste y tiempo de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Agent 1) | 4,02B | 16.384 (configurado) | 28/30 sintetico, 5/6 contratos reales, 10/14 cotidianos | Apache 2.0 | Hugging Face, pesos bf16 y MLX 4 bits |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | mayor que 16.384 (no confirmado) | 24/30, 2/6, 7/14 | Apache 2.0 | Hugging Face |
| gpt-5.4-mini (hosted) | no disponible | no disponible | 25/30, 4/6, 14/14 | propietaria | API de OpenAI |

La comparacion se limita a la tarea de extraccion de terminos de pago evaluada por el autor; no hay datos de benchmarks generales para situar el modelo frente a otras alternativas de 4B.

## Limitaciones y advertencias

- Falla en patrones raros o ausentes en el entrenamiento: repartos iguales ("总价2万…平均付"), precio unitario por cantidad ("20节课每节300块") y, a veces, deja "X% del total" sin importe asociado.
- Una solicitud de facturacion por horas puede llegar a la confirmacion en lugar de generar una pregunta o un rechazo.
- Interpreta "¥" como CNY, lo que puede ser incorrecto en contextos con yenes japoneses.
- Espera el system prompt y el formato de entrada JSON del proyecto Agent 1; no es un modelo general de contratos.
- Solo soporta ingles y chino; no hay capacidades multilingues adicionales.
- Riesgo de alucinacion en importes o hitos no citados explicitamente; el diseno de la aplicacion mitiga esto validando que las cuotas sumen y citando el texto del usuario.
- Es un proyecto de curso, no asesoria legal ni financiera.
- Entrenado sobre salidas de un modelo de OpenAI (gpt-6.1-sol); conviene revisar los terminos de OpenAI antes de cualquier uso mas alla de la investigacion.
- Licencia Apache 2.0 para los pesos, pero las restricciones derivadas del profesor pueden condicionar el uso comercial.
- Con solo 2 descargas y 0 likes en el momento de la consulta, no hay evidencia de uso en produccion ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Agentic-AI-Group-8/agent1-qwen3-4b-escrow
- Copia MLX de 4 bits: https://huggingface.co/Agentic-AI-Group-8/agent1-qwen3-4b-escrow-mlx-4bit
- Repositorio del proyecto: https://github.com/qiaoyan11/Plain-language-to-smart-contracts
- System prompt de Agent 1: https://github.com/qiaoyan11/Plain-language-to-smart-contracts/blob/main/agent1/prompts.py
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
