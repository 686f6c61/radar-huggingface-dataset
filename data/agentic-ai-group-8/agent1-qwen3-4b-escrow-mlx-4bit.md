# Agentic-AI-Group-8/agent1-qwen3-4b-escrow-mlx-4bit

## Resumen

Agent 1 (Qwen3-4B fine-tuned, MLX 4-bit) es un modelo especializado en extraccion de informacion contractual, desarrollado por Agentic-AI-Group-8. Parte de Qwen/Qwen3-4B-Instruct-2507 y se ha afinado mediante destilacion con LoRA para una tarea muy concreta: leer un acuerdo de pago en lenguaje natural (en ingles o chino) y devolver los hitos de pago como JSON estructurado. Forma parte de una aplicacion de tres agentes que convierte un acuerdo cotidiano en un contrato de escrow con pagos por hitos sobre Ethereum (testnet Sepolia).

El modelo solo lee y estructura; nunca firma ni envia transacciones. El codigo de la aplicacion se encarga de convertir importes a wei con un tipo de cambio en vivo, validar que las cuotas suman y pedir confirmacion al usuario. Esta version concreta es la conversion a 4-bit en formato MLX (group size 64, unos 2,3 GB) pensada para Macs con Apple Silicon; los pesos bf16 para GPU estan en el repositorio base.

Su relevancia es acotada pero clara: demuestra que un modelo de 4.000 millones de parametros, afinado con unas pocas horas de GPU (21 minutos en una L40S, menos de 1 dolar) sobre 275 ejemplos filtrados, supera en su tarea especifica a un modelo hosted de referencia (gpt-5.4-mini) en contratos sinteticos y reales retenidos, aunque queda por detras en los casos cotidianos escritos a mano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), pesos fusionados tras LoRA |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (group size 64); existen pesos bf16 en el repo base |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), ~2,3 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B-Instruct-2507, un transformer decoder-only denso de 4.000 millones de parametros. Sobre el se aplico un LoRA de rango 16 con learning rate 1e-4 durante 3 epochs, calculando la perdida solo sobre la respuesta, y posteriormente se fusionaron los adaptadores en los pesos base. El entrenamiento se ejecuto en una NVIDIA L40S en Modal, con un coste inferior a 1 dolar y una duracion de unos 21 minutos. La perdida de validacion evoluciono de 0,0318 a 0,0264 y finalmente 0,0256.

La metodologia es destilacion desde un profesor (gpt-6.1-sol actuando como Agent 1 dentro de la aplicacion) sobre dos fuentes: 270 peticiones sinteticas cotidianas en ingles y chino, con moneda, reparto e importes fijados por codigo y redaccion generada por un modelo, y 16 acuerdos de servicio reales procedentes de CUAD v1 y exhibits de SEC EDGAR. Solo se conservaron las conversaciones que alcanzaron la respuesta correcta conocida, resultando en 275 ejemplos de entrenamiento y 21 de validacion (cada turno de una conversacion multiturno cuenta como un ejemplo). Quedaron fuera del entrenamiento las 30 peticiones sinteticas de test, los 14 casos cotidianos y los 6 contratos reales retenidos usados en evaluacion.

## Capacidades

- Extraccion de terminos de pago en JSON: nombre del proyecto, importe total y hitos, cada uno con titulo e importe tal como aparece escrito.
- Cita textual del periodo de revision y del limite de solicitudes de cambio cuando estan presentes en el texto.
- Formulacion de una unica pregunta cuando falta informacion necesaria para completar los terminos.
- Listado separado de clausulas que un contrato inteligente no puede hacer cumplir.
- Entrada en formato JSON con mensaje del usuario y borrador actual (draftSpec), con salida en modo JSON.
- Conversaciones multiturno para refinar los terminos de forma iterativa.
- Capacidades multilingues limitadas a ingles y chino.
- No realiza tool calling ni function calling de proposito general; su unica funcion es la extraccion estructurada.
- No tiene vision, audio ni modo de razonamiento extendido documentado.

## Casos de uso

- Generacion de contratos de escrow por hitos: el modelo lee la peticion del usuario y produce el JSON de hitos que la aplicacion convierte despues en un contrato sobre Ethereum Sepolia, con validacion de sumas y confirmacion humana antes de firmar.
- Extraccion de hitos de acuerdos de servicio reales: sobre exhibits de SEC EDGAR y contratos de CUAD, identifica los pagos por fases y los cita, util para revision preliminar de documentacion contractual.
- Asistente de presupuestos para freelancers: un profesional describe "cobro 2.400 dolares por un logo, mitad al inicio y mitad a la entrega" y obtiene la estructura de pagos lista para su herramienta de facturacion.
- Prototipado local en Apple Silicon: con MLX y unos 2,3 GB de pesos, permite probar el flujo completo en un Mac sin GPU dedicada ni coste de API.
- Validacion de borradores conversacionales: el campo changedFields con citas del usuario permite construir interfaces que resaltan que fragmento del texto origino cada campo del contrato.
- Deteccion de terminos no automatizables: el listado unsupportedTerms ayuda a un revisor humano a identificar clausulas que requieren tratamiento fuera del contrato inteligente.
- Pipeline de normalizacion documental: integrado via API compatible con OpenAI (mlx_lm.server), puede alimentar un servicio interno que convierta acuerdos en lenguaje natural a un esquema JSON fijo.

## Benchmarks y rendimiento

Evaluacion con una ejecucion por item; un item se considera correcto solo si los terminos finales (importes, hitos, preguntas o rechazo) coinciden con la hoja de respuestas.

| Modelo | Test sintetico (30) | Contratos reales retenidos (6) | Casos cotidianos (14) |
|---|---|---|---|
| Qwen3-4B-Instruct-2507 sin afinar | 24 | 2 | 7 |
| Este modelo | 28 | 5 | 10 |
| gpt-5.4-mini (hosted, antiguo default de la app) | 25 | 4 | 14 |

Los casos cotidianos fueron escritos a mano por el equipo como pruebas de regresion mientras se ajustaba el prompt de Agent 1 sobre gpt-5.4-mini, por lo que favorecen a ese modelo. El test sintetico usa el mismo generador que el entrenamiento pero nunca se entreno sobre el, y los contratos reales retenidos no se mostraron ni al profesor ni al alumno.

## Requisitos de hardware

- VRAM estimada: unos 2,3 GB para los pesos 4-bit MLX; el repo bf16 requiere aproximadamente 8 GB.
- GPU recomendadas: cualquier Apple Silicon con memoria unificada suficiente para MLX; para los pesos bf16, NVIDIA L40S, A100 o H100.
- Cabe en GPU de consumo: si, en Macs con Apple Silicon; en el ecosistema CUDA seria necesario convertir los pesos o usar el repo bf16.
- Opciones de despliegue: mlx-lm (mlx_lm.server con API compatible con OpenAI), integracion directa en la aplicacion del proyecto mediante AGENT1_HF_REPO y npm run models:get / demo:local.
- Latencia y throughput: no disponibles; la model card advierte que los contratos largos son lentos en un portatil y recomienda subir AGENT1_TIMEOUT_SECONDS.
- Nota operativa: el limite de salida por defecto de 512 tokens trunca el JSON, por lo que hay que elevarlo (por ejemplo, a 4096).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Agent 1) | 4B | no disponible | Extraccion de terminos de pago en JSON | apache-2.0 | Hugging Face (MLX 4-bit y bf16) |
| Qwen3-4B-Instruct-2507 | 4B | no disponible | Modelo generalista de instrucciones | apache-2.0 | Hugging Face |
| gpt-5.4-mini | no disponible | no disponible | Modelo hosted generalista | propietaria | API de pago |

Frente al Qwen3-4B sin afinar, este modelo mejora de 24 a 28 en el test sintetico y de 2 a 5 en contratos reales retenidos, a costa de quedar por detras en los casos cotidianos (10 frente a 7 del base, pero 14 del hosted). Frente a gpt-5.4-mini, gana en test sintetico y contratos reales, pero pierde en los casos cotidianos que favorecen al hosted. No se dispone de datos de contexto ni de otros benchmarks publicos para una comparacion mas amplia.

## Limitaciones y advertencias

- Falla en patrones raros o ausentes en el entrenamiento: repartos iguales ("总价2万…平均付"), precio unitario por cantidad ("20节课每节300块") y expresiones "X% del total" que a veces quedan sin importe asociado.
- Una peticion de facturacion por horas puede llegar a la confirmacion en lugar de generar una pregunta o un rechazo.
- El simbolo "¥" se interpreta siempre como CNY.
- Requiere el system prompt y el formato de entrada JSON del proyecto; no es un modelo general de contratos.
- Riesgo de alucinacion en clausulas o citas no presentes en el texto, aunque el diseno de la aplicacion exige confirmacion humana y validacion de sumas.
- Idiomas limitados a ingles y chino; no se ha evaluado su comportamiento en castellano.
- No se han documentado sesgos especificos, pero al entrenarse sobre contratos de CUAD y SEC EDGAR puede heredar sesgos de ese corpus (jurisdiccion estadounidense, terminologia anglosajona).
- Licencia apache-2.0, que permite uso comercial, pero la responsabilidad legal del contrato final recae en la aplicacion y el usuario, no en el modelo.
- El modelo solo lee y estructura; no firma, no envia transacciones y no debe usarse como unica fuente de verdad en produccion sin revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Agentic-AI-Group-8/agent1-qwen3-4b-escrow-mlx-4bit
- Repositorio base bf16: https://huggingface.co/Agentic-AI-Group-8/agent1-qwen3-4b-escrow
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio del proyecto: https://github.com/qiaoyan11/Plain-language-to-smart-contracts
- System prompt de Agent 1: https://github.com/qiaoyan11/Plain-language-to-smart-contracts/blob/main/agent1/prompts.py
- Documentacion de modelos locales: https://github.com/qiaoyan11/Plain-language-to-smart-contracts/blob/main/docs/LOCAL_MODELS.md
- Dataset CUAD v1: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
