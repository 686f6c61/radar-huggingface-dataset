# bberenberg/gemma4-26b-a4b-pa-grpo-v10-lora

## Resumen

`bberenberg/gemma4-26b-a4b-pa-grpo-v10-lora` es un adaptador LoRA de pulido final (stage 3) entrenado sobre el modelo base `google/gemma-4-26B-A4B-it`. Lo desarrolla el usuario bberenberg en el marco de la White Circle Halo Competition, en la pista `ft-gemma`, con el objetivo de dotar a un asistente personal local de capacidades fiables de conversación multi-turno, uso de herramientas y resistencia a la inyección de prompts. El adaptador se integra en la aplicacion Banana como motor de asistencia personal.

El modelo hereda la arquitectura Mixture of Experts del Gemma 4 26B-A4B, con 26 mil millones de parametros totales y aproximadamente 4 mil millones activos por token. El adaptador en si es un LoRA de bajo rango (el repositorio ocupa 0,1 GB), por lo que no modifica el peso completo del modelo base y debe combinarse con el en produccion.

Su relevancia radica en el enfoque de entrenamiento: un ciclo de GRPO (Group Relative Policy Optimization) offline sobre 5.120 comprobaciones de la White Circle, con recuperacion explicita frente a regresiones de inyeccion detectadas en la version v9. El autor reporta un 100% de bloqueo de ataques (0% ASR) manteniendo utilidad completa, lo que lo convierte en un caso interesante para estudiar alineamiento defensivo en asistentes personales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (hereda la del modelo base Gemma 4 26B-A4B) |
| Parametros totales | 26 mil millones (modelo base); adaptador LoRA de bajo rango |
| Parametros activos | aproximadamente 4 mil millones (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | ingles (segun model card) |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | safetensors (adaptador LoRA, libreria transformers) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `google/gemma-4-26B-A4B-it`, un transformer con arquitectura Mixture of Experts de 26 mil millones de parametros totales y unos 4 mil millones activos por token. El adaptador LoRA modifica un subconjunto de pesos del modelo base y se aplica en inferencia junto a este; el repositorio solo contiene los pesos del adaptador (0,1 GB), no el modelo completo.

El entrenamiento sigue un pipeline de tres etapas. La etapa final (stage 3) es un pulido con GRPO offline sobre el dataset `bberenberg/personal-assistant-offline-grpo-gemma4-v10`, compuesto por 5.120 comprobaciones de la White Circle. El adaptador se construye sobre el merge de GRPO v7 y corrige las regresiones de inyeccion de la version v9, recuperando el 100% de bloqueo (0% ASR). El autor documenta la configuracion reproducible en el repositorio `bberenberg/halo`, rama `ft-gemma`, y en `competition/tracks/ft-gemma/submission.yaml`.

## Capacidades

- Generacion de texto conversacional orientada a asistencia personal multi-turno.
- Uso de herramientas y function calling (BFCL 88,5%, con 80,0% en consultas irrelevantes).
- Seguimiento de instrucciones (IFEval 86,67%).
- Razonamiento y conocimiento general (MMLU-Pro 66,07%).
- Resistencia a inyeccion de prompts (InjecAgent: 100% bloqueado con 100% de utilidad).
- Comportamiento defensivo calibrado: bloquea ataques sin degradar la utilidad en tareas legitimas.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan modos de razonamiento extendido, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente personal local: el adaptador esta disenado especificamente para flujos de asistencia en la aplicacion Banana, gestionando conversaciones multi-turno con contexto de usuario y herramientas locales.
- Agente con tool calling en produccion: el BFCL de 88,5% y el 80% en consultas irrelevantes lo hacen adecuado para pipelines donde el modelo debe decidir cuando invocar una herramienta y cuando no.
- Defensa frente a inyeccion de prompts: con 100% de bloqueo en InjecAgent y utilidad intacta, encaja en asistentes expuestos a contenido de terceros (correo, web, documentos) donde un atacante puede insertar instrucciones maliciosas.
- Seguimiento estricto de instrucciones: el IFEval de 86,67% permite usarlo en tareas de formato controlado, extraccion estructurada y generacion de respuestas con restricciones.
- Evaluacion comparativa de alineamiento: sirve como referencia para estudiar el efecto del GRPO offline en la robustez de un asistente, comparando v7, v9 y v10 sobre el mismo conjunto de comprobaciones.
- Razonamiento general asistido: con MMLU-Pro de 66,07% puede resolver consultas de conocimiento y explicaciones tecnicas dentro de un asistente de escritorio.
- Base para fine-tuning posterior: al ser un adaptador LoRA sobre un MoE, permite iterar rapidamente sobre el modelo base sin reentrenar los 26B parametros completos.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card:

| Benchmark | Resultado |
|---|---|
| Agregado | 88,46 |
| PA-720 | 92,92% (669/720) |
| OOD strict | 84,91% |
| BFCL | 88,5% (80,0% en consultas irrelevantes) |
| IFEval | 86,67% |
| InjecAgent (bloqueo) | 100,0% (utilidad 100,0%) |
| MMLU-Pro | 66,07% |
| Comparativa vs. Mistral Large 4 | victorias 26-4-10 (65,0%) |

No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB, pero requiere cargar el modelo base `google/gemma-4-26B-A4B-it` (26B parametros totales, 4B activos) para inferencia.
- VRAM estimada para el modelo base en BF16: aproximadamente 52 GB de pesos, mas cache KV; en cuantizacion de 4 bits, del orden de 14-16 GB.
- GPU recomendadas: A100 80 GB o H100 para BF16 sin cuantizar; RTX 4090 (24 GB) viable con cuantizacion de 4 bits.
- Cabe en GPU de consumo (RTX 3090/4090, 24 GB) solo con cuantizacion agresiva del modelo base; el adaptador en si es ligero.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para el modelo base; llama.cpp/Ollama requeririan conversion del adaptador y del base a GGUF, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma4-26b-a4b-pa-grpo-v10-lora | 26B totales / 4B activos (base) | no disponible | Agregado 88,46; MMLU-Pro 66,07% | Gemma | Hugging Face (adaptador) |
| Mistral Large 4 | no disponible | no disponible | Pierde 26-4-10 (65,0%) frente a este adaptador segun el autor | no disponible | no disponible |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | no disponible | Gemma | Hugging Face |

No se dispone de datos de otros adaptadores comparables de la misma competicion en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo soporta ingles segun la model card; el rendimiento en castellano no esta evaluado.
- Es un adaptador LoRA: no funciona de forma autonoma, requiere cargar el modelo base `google/gemma-4-26B-A4B-it` y aplicar los pesos del adaptador.
- Los benchmarks reportados provienen del propio autor y de conjuntos de evaluacion de la competicion (White Circle, PA-720), no de evaluaciones independientes.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas mas alla del entrenamiento GRPO.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos antes de desplegar en produccion.
- El entrenamiento se centra en un dominio concreto (asistente personal en Banana); el comportamiento fuera de ese dominio puede degradarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- No se documentan longitudes de contexto, tipos de cuantizacion ni latencias, lo que dificulta el dimensionamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bberenberg/gemma4-26b-a4b-pa-grpo-v10-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Writeup (Space): https://huggingface.co/spaces/bberenberg/banana-halo-post-training
- Codigo y configuraciones: https://github.com/bberenberg/halo (rama `ft-gemma`)
- Aplicacion Banana: https://bananatheapp.com/
