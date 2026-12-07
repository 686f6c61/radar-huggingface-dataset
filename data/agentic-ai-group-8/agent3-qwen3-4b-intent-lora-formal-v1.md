# Agentic-AI-Group-8/agent3-qwen3-4b-intent-lora-formal-v1

## Resumen

Agent3-qwen3-4b-intent-lora-formal-v1 es un adaptador LoRA (PEFT) sobre el modelo base Qwen3-4B-Instruct-2507, desarrollado por Agentic-AI-Group-8. No es un modelo de proposito general, sino un clasificador de intenciones especializado en el dominio de escrow de hitos (milestone escrow), es decir, la gestion de pagos retenidos en garantia entre cliente y proveedor en plataformas de freelancing. El adaptador recibe la peticion del usuario junto con el estado actual del escrow y devuelve un objeto JSON con tres campos: `kind`, `milestoneId` y `language`.

El modelo resuelve un problema concreto de ingenieria de agentes: convertir lenguaje natural ambiguo (preguntas sobre saldo, solicitudes de deposito, aprobaciones, entregas, peticiones de cambios, reclamaciones) en una etiqueta estructurada que la aplicacion pueda validar con reglas fijas antes de ejecutar cualquier accion financiera. La confirmacion final del pago siempre recae en el propietario de la cartera, de modo que el modelo actua como capa de interpretacion, no de ejecucion.

Es relevante ahora porque ejemplifica el patron de adaptadores pequenos y especializados sobre modelos base compactos (4B parametros) para tareas de clasificacion con salida estructurada en produccion. El adaptador pesa 0,1 GB, se distribuye bajo licencia Apache 2.0 y soporta tres idiomas: ingles, espanol y chino. El contexto heredado del modelo base Qwen3-4B-Instruct-2507 es de 262 144 tokens, aunque la tarea real rara vez requiere ventanas largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | 4B en el modelo base; el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262 144 tokens (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | en, es, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); existe una version fusionada BF16 en repo separado |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parametros con atencion causal estandar y plantilla de chat propia. El repositorio incluye el adaptador, el tokenizer y los logs de entrenamiento. Las instrucciones del sistema definen un conjunto cerrado de etiquetas: `query`, `deposit`, `acceptMilestone`, `submitDelivery`, `requestChanges`, `claimMilestone`, `unsupported` y `unclear`, con `null` para `milestoneId` cuando no se nombra ningun hito.

El dataset se construyo en cuatro fases documentadas. Primero se recopilaron semillas: se cribaron 95 paginas publicas y se retuvieron 178 situaciones de 85 paginas (84 semillas de foros y 94 de ayuda de plataformas como Reddit, Upwork, Freelancer, Fiverr, Escrow.com, Guru y PeoplePerHour), adaptadas a peticiones en primera persona. Otras 66 escenarios generados elevaron el inventario a 244 semillas; las 14 semillas sobre reclamacion manual de pago por parte del proveedor fueron generadas porque las fuentes no cubrian esa operacion. Despues se asigno contexto (contrato, estado del escrow, accion prevista, referencia al hito, idioma y estilo) antes de reescribir, con 12 acuerdos de desarrollo de uno a cinco hitos y estados como sin fondos, parcialmente pagado, en revision, revision expirada y allowances agotados. En tercer lugar se filtraron 1336 reescrituras contra una prediccion independiente de GPT-6.1-sol: 8 carecian de senal de programacion y de las 1328 restantes el filtro acordo con 1283 etiquetas planificadas (96,61 %), excluyendose las 45 discrepancias. Por ultimo se aplico un cribado de fuga de datos con similitud normalizada a umbral 0,88 y recuperacion con embeddings multilingues. El dataset formal es privado.

## Capacidades

- Clasificacion de intenciones en dominio cerrado: devuelve JSON con `kind`, `milestoneId` y `language` a partir de la peticion del usuario y el estado del escrow.
- Generacion de texto conversacional y salida estructurada JSON, heredada del modelo base Qwen3-4B-Instruct-2507.
- Soporte multilingue limitado a ingles, espanol y chino, con etiqueta de idioma explicita en la salida.
- Manejo de referencias a hitos por titulo, numero o expresion como "next".
- Robustez ante variantes de estilo: peticiones educadas, breves, conversacionales, indirectas, con erratas, multi-frase y con importes.
- Resistencia parcial a intentos benignos de anulacion de instrucciones incluidos en los casos de entrenamiento.
- No soporta tool calling nativo ni razonamiento multi-paso como capacidad destacada; su funcion es la clasificacion de un unico turno.

## Casos de uso

- Clasificacion de peticiones en un agente de escrow: el adaptador recibe el mensaje del usuario y el estado del hito y devuelve `kind` para que la aplicacion decida si prepara una accion, formula una pregunta o bloquea la solicitud.
- Deteccion de preguntas sobre saldo: ante mensajes como "How much is in escrow?", el modelo devuelve `{"kind":"query","milestoneId":null,"language":"en"}` y la aplicacion responde con el saldo real de la cartera.
- Preparacion de depositos: cuando el usuario pide anadir fondos, el modelo emite `deposit` con el `milestoneId` correspondiente y la aplicacion construye la transaccion pendiente de confirmacion.
- Aprobacion de hitos entregados: el modelo interpreta mensajes de aceptacion y devuelve `acceptMilestone`, permitiendo que el flujo libere el pago solo tras validacion de reglas y confirmacion del propietario.
- Deteccion de reclamaciones del proveedor: peticiones de cobro se clasifican como `claimMilestone`, lo que permite activar el protocolo de reclamacion sin ejecutar pagos automaticos.
- Enrutado multilingue: la etiqueta `language` permite dirigir la conversacion al idioma correcto (en, es, zh) y aplicar plantillas de respuesta localizadas.
- Filtrado de acciones no soportadas o ambiguas: las etiquetas `unsupported` y `unclear` permiten bloquear operaciones fuera de alcance o pedir aclaracion antes de tocar fondos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta el acuerdo del filtro de datos con una prediccion independiente de GPT-6.1-sol (96,61 % sobre 1328 reescrituras), que es una metrica de calidad del dataset, no del modelo final.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en BF16 requiere aproximadamente 8-9 GB; en cuantizacion de 8 bits, unos 4-5 GB; en 4 bits, unos 2,5-3 GB. El adaptador LoRA anade una sobrecarga minima.
- GPU recomendadas: A100 o H100 para despliegues de alta concurrencia; RTX 4090, RTX 3090 o L4 para inferencia en BF16 o cuantizada.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4 u 8 bits; en BF16 se recomienda 12 GB o mas.
- Opciones de despliegue: Transformers con PEFT (ejemplo oficial con `transformers==4.57.6`, `accelerate` y `peft`), vLLM o TGI tras fusionar el adaptador en un modelo BF16, y llama.cpp/Ollama si se convierte a GGUF.
- Latencia y throughput estimados: no disponible. La generacion se configura con `max_new_tokens=96` y decodificacion greedy (`do_sample=False`), lo que sugiere respuestas cortas y baja latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| agent3-qwen3-4b-intent-lora-formal-v1 | 4B (base) + LoRA | 262 144 | Clasificacion de intenciones de escrow | Apache 2.0 | Hugging Face |
| agent3-qwen3-4b-intent-lora (piloto) | 4B (base) + LoRA | 262 144 | Misma tarea, experimento previo | no disponible | Hugging Face |
| agent3-qwen3-4b-intent-merged-formal-v1 | 4B | 262 144 | Version BF16 fusionada para Transformers | no disponible | Hugging Face |
| Qwen3-4B-Instruct-2507 | 4B | 262 144 | Proposito general, instrucciones | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo es un clasificador de dominio cerrado: fuera de las etiquetas definidas (`query`, `deposit`, `acceptMilestone`, `submitDelivery`, `requestChanges`, `claimMilestone`, `unsupported`, `unclear`) no debe usarse como generador de proposito general.
- El filtro de datos descarto 45 casos en los que discrepo la prediccion independiente, lo que puede eliminar peticiones dificiles pero validas y sesgar el entrenamiento hacia casos mas faciles.
- Las 14 semillas sobre reclamacion manual de pago fueron generadas, no extraidas de fuentes reales, por lo que esa clase puede tener menor cobertura de variabilidad real.
- Riesgo de alucinacion en los campos JSON: la aplicacion debe validar la prediccion y comprobar el estado del escrow antes de cualquier accion, tal como indica la model card.
- Cobertura linguistica limitada a ingles, espanol y chino; otros idiomas no estan garantizados.
- El dataset formal es privado, lo que dificulta la reproduccion completa del entrenamiento.
- El adaptador debe cargarse con revisiones fijadas (base `cdbee75f...`, adaptador `6a6d849c...`) para reproducir el comportamiento; el archivo del adaptador tiene SHA-256 `41e7e51291d2c3de28594edbe860bd55f6644827dc78dcef2d4ff67d2b4f3d50`.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre la validacion de acciones financieras recae en la aplicacion integradora.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Agentic-AI-Group-8/agent3-qwen3-4b-intent-lora-formal-v1
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554
- Adaptador piloto: https://huggingface.co/Agentic-AI-Group-8/agent3-qwen3-4b-intent-lora
- Version fusionada BF16: https://huggingface.co/Agentic-AI-Group-8/agent3-qwen3-4b-intent-merged-formal-v1
- Dataset formal (privado): https://huggingface.co/datasets/Agentic-AI-Group-8/agent3-milestone-intent-formal-v1
- Inventario de semillas: https://github.com/qiaoyan11/Plain-language-to-smart-contracts/blob/a2b181ae53144b5148e2fbc7e012e68d230c6ab0/finetune/agent3/seeds.json
- Reglas de escenario y etiquetado: https://github.com/qiaoyan11/Plain-language-to-smart-contracts/blob/a2b181ae53144b5148e2fbc7e012e68d230c6ab0/finetune/agent3/LABELING.md
- Repositorio original del autor: https://huggingface.co/luyuanxu/agent3-qwen3-4b-intent-lora-formal-v1
