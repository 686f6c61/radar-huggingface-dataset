# mangaba-ai/Mangaba-Leve-Ferramentas-1.7B

## Resumen

Mangaba-Leve-Ferramentas-1.7B es un adaptador LoRA desarrollado por Mangaba AI sobre el modelo base Qwen/Qwen3-1.7B, especializado en llamada de herramientas (tool calling) y function calling para agentes, con soporte principal de portugues de Brasil e ingles. Su objetivo es mejorar la precision del modelo base a la hora de seleccionar la funcion correcta, rellenar los argumentos y abstenerse de invocar herramientas cuando la peticion no lo requiere.

El adaptador se entrena mediante SFT con LoRA (r=16, alpha=32, learning rate 1e-4) durante una epoca sobre dos GPU L40S, a partir de datos abiertos de function calling (Hermes function-calling v1, xLAM function-calling 60k y xLAM irrelevance). Segun la model card, el ajuste eleva la precision de seleccion de herramienta del 78% al 99% y la exactitud de la llamada del 74% al 89%, manteniendo un 100% de abstención correcta en casos sin herramienta adecuada.

Su relevancia actual radica en que demuestra que un adaptador ligero de ~0,1 GB sobre un modelo de 1.7B puede especializarse de forma fiable en tool calling para flujos de agentes, con licencia Apache-2.0 y despliegue viable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (base: Qwen/Qwen3-1.7B) |
| Parametros totales | No disponible (modelo base de 1.7B; adaptador LoRA con r=16, alpha=32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugues (pt, pt-br) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) acoplado a Qwen/Qwen3-1.7B, un transformer decoder-only de 1.7B parametros. El adaptador se configura con rango 16 y alpha 32, y se entrena con SFT y learning rate 1e-4 durante una epoca en dos GPU NVIDIA L40S.

Los datos de entrenamiento provienen de conjuntos abiertos: Hermes function-calling v1 (Apache-2.0), xLAM function-calling 60k y xLAM irrelevance (CC-BY-4.0). La model card indica que no se emplearon datos de clientes. El dataset de entrenamiento publicado por el autor es mangaba-ai/mangaba-ferramentas-sft.

La innovacion principal es el enfoque en tres comportamientos: elegir la funcion correcta, generar la llamada exacta con argumentos validos y no invocar ninguna herramienta cuando el caso no lo requiere, lo que reduce llamadas espurias en pipelines de agentes.

## Capacidades

- Generacion de texto conversacional en portugues de Brasil e ingles.
- Tool calling y function calling: seleccion de funcion, generacion de argumentos y formato de llamada.
- Deteccion de irrelevancia: abstenerse de llamar a una herramienta cuando la peticion no lo necesita.
- Soporte para flujos de agentes y razonamiento multi-paso sobre herramientas.
- Capacidad multilingue limitada a portugues e ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Agentes de atencion al cliente en portugues: el adaptador permite que un asistente decida cuando consultar una base de datos, abrir un ticket o responder directamente, con un 100% de absteccion correcta en casos sin herramienta segun la model card.
- Automatizacion de back-office con APIs: el modelo rellena argumentos de funciones (crear factura, consultar pedido) con un 89% de llamadas exactas, lo que lo hace util para prototipos de agentes integrados con servicios REST.
- Asistentes de desarrollo en ingles: soporta function calling para invocar herramientas de un IDE o de un pipeline de CI/CD, aunque conviene validar la salida antes de ejecutar acciones.
- Enrutamiento de consultas en chatbots: decide si una pregunta requiere llamar a una herramienta o responder en lenguaje natural, reduciendo llamadas innecesarias.
- Prototipado rapido de agentes en local: al ser un adaptador de 0,1 GB sobre un modelo de 1.7B, se puede cargar en GPU consumer para experimentar con flujos de tool calling sin infraestructura grande.
- Evaluacion de pipelines de function calling: sirve como baseline ligero para comparar estrategias de prompting frente a fine-tuning en tareas de seleccion de herramienta.

## Benchmarks y rendimiento

Resultados publicados en la model card (100 casos con llamada y 50 casos sin herramienta adecuada, fuera del conjunto de entrenamiento):

| Metrica | Modelo original | Modelo ajustado |
|---|---|---|
| Ferramenta certa (funcion correcta) | 78% | 99% |
| Chamada exata (llamada exacta) | 74% | 89% |
| Nao chamou quando nao devia (abstencion correcta) | 100% | 100% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo base (1.7B) y el adaptador (0,1 GB), es previsible que quepa en GPU consumer, aunque no se documentan cifras.
- GPU recomendadas: el entrenamiento se realizo en 2x NVIDIA L40S; para inferencia no se especifican GPU concretas.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo base, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: no se documentan; al ser un adaptador PEFT sobre Qwen3-1.7B, seria compatible con frameworks que soporten LoRA/PEFT, pero no se indica ninguno en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Leve-Ferramentas-1.7B | Adaptador LoRA sobre 1.7B | No disponible | Tool calling pt-br/en | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1.7B | No disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Alternativas especializadas en function calling de tamano similar | No disponible | No disponible | Tool calling | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos concretos de la misma categoria mas alla del modelo base.

## Limitaciones y advertencias

- El adaptador esta orientado a portugues de Brasil e ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion en argumentos de llamada: aunque la exactitud de llamada es del 89%, un 11% de llamadas no son exactas, por lo que conviene validar la salida antes de ejecutar acciones.
- La evaluacion se basa en 150 casos propios del autor; no hay benchmarks publicos independientes.
- La titularidad del ajuste y los pesos se atribuye a Mangaba AI, con titularidad provisional en nombre del fundador hasta la constitucion de la empresa; la licencia declarada es Apache-2.0, pero conviene revisar los terminos para uso comercial.
- No se documentan la longitud de contexto, las cuantizaciones soportadas ni el rendimiento en produccion.
- El modelo base Qwen/Qwen3-1.7B mantiene su propia licencia Apache-2.0 y sus limitaciones conocidas.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Leve-Ferramentas-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Coleccion de agentes y llamada de herramientas: https://huggingface.co/collections/mangaba-ai/mangaba-ai-agentes-e-chamada-de-ferramentas-6b0c19ce2cbcb3cea9a42efc
- Todos los modelos de Mangaba AI: https://huggingface.co/mangaba-ai
- Web de Mangaba AI: https://www.mangaba.ia.br
- Dataset de entrenamiento: mangaba-ai/mangaba-ferramentas-sft (referenciado en la model card)
