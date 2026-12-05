# mangaba-ai/Mangaba-Agente-Ferramentas-30B

## Resumen

Mangaba-Agente-Ferramentas-30B es un adaptador LoRA desarrollado por Mangaba AI sobre el modelo base Qwen/Qwen3-30B-A3B-Instruct-2507, orientado especificamente a la llamada de herramientas (tool calling o function calling). Su objetivo es que el modelo elija la función correcta, rellene los argumentos con precisión y, de forma crítica, no invoque ninguna herramienta cuando la petición del usuario no lo requiere. El adaptador se distribuye como un repositorio PEFT con pesos en safetensors, no como un modelo completo.

El modelo hereda del base Qwen3-30B-A3B-Instruct-2507 la arquitectura Mixture-of-Experts (MoE) con 30 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, aunque la model card no detalla estas cifras de forma explícita. El ajuste se realizó mediante SFT con LoRA (rango 16, alpha 32, learning rate 1e-4) durante una época, empleando dos GPU L40S en Brasil y exclusivamente datos abiertos de function calling (Hermes v1, xLAM 60k y xLAM irrelevance), sin datos de clientes.

La relevancia del adaptador reside en su enfoque en la "irrelevancia": reducir las llamadas espurias a herramientas es un problema recurrente en pipelines de agentes en producción. Según la model card, el ajuste eleva la selección de la herramienta correcta del 93 % al 100 % y la llamada exacta del 83 % al 87 %, manteniendo el 100 % en la abstención correcta, sobre un conjunto de evaluación de 30 casos de llamada y 15 casos sin herramienta adecuada, fuera del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen3-30B-A3B-Instruct-2507 |
| Parametros totales | 30B en el modelo base (el adaptador LoRA añade un subconjunto no especificado) |
| Parametros activos | aproximadamente 3B por token en el modelo base (MoE); no disponible para el adaptador |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base, no confirmada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugues (pt) e ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-30B-A3B-Instruct-2507, un transformer con arquitectura Mixture-of-Experts en el que cada token activa una fracción reducida de los 30B parámetros totales (del orden de 3B activos). El ajuste es un LoRA con rango 16, alpha 32 y learning rate 1e-4, entrenado durante una sola época mediante SFT (supervised fine-tuning) en dos GPU NVIDIA L40S. No se menciona el uso de RLHF, DPO ni decodificación especulativa en la información disponible.

El conjunto de datos de entrenamiento está compuesto íntegramente por fuentes abiertas: Hermes function-calling v1 (licencia Apache-2.0), xLAM function-calling 60k y xLAM irrelevance (CC-BY-4.0). La inclusión del subconjunto de irrelevancia de xLAM es la innovación técnica principal: entrena al modelo a reconocer cuándo no debe invocar ninguna herramienta, un comportamiento que los modelos base suelen sobreactivar. La model card no especifica el número total de tokens de entrenamiento ni la composición exacta por tarea.

## Capacidades

- Llamada de herramientas (tool calling) y function calling: selección de la función adecuada entre un conjunto disponible y relleno de argumentos.
- Abstención controlada: no invoca ninguna herramienta cuando la petición no la requiere, comportamiento entrenado explícitamente con datos de irrelevancia.
- Razonamiento multi-paso orientado a agentes: el adaptador se enmarca en la categoría de agentes, aunque la model card no detalla flujos multi-turno complejos.
- Generación de texto y razonamiento general heredados del modelo base Qwen3-30B-A3B-Instruct-2507 (no evaluados específicamente en el adaptador).
- Capacidades multilingües limitadas a portugués e inglés según los metadatos declarados.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode) en la información proporcionada.

## Casos de uso

- Agentes de automatización de tareas: el adaptador elige la herramienta correcta y rellena argumentos en pipelines donde el modelo base ya expone un catálogo de funciones; su entrenamiento en irrelevancia reduce llamadas espurias que disparan costes.
- Asistentes conversacionales con herramientas: en un chatbot que puede consultar APIs, el adaptador decide cuándo consultar y cuándo responder directamente, evitando invocaciones innecesarias en conversaciones multi-turno.
- Orquestación de flujos RPA: integrado en un agente que debe seleccionar entre acciones predefinidas (enviar correo, crear ticket, consultar base de datos), el ajuste mejora la precisión de la llamada exacta del 83 % al 87 % según la model card.
- Enrutamiento de peticiones en backends: usar el modelo como clasificador-llamador que decide qué servicio invocar y con qué parámetros, con abstención cuando la consulta es puramente informativa.
- Evaluación de pipelines de function calling: servir como referencia para comparar la tasa de llamadas correctas y de falsos positivos frente al modelo base sin ajustar.
- Despliegue en entornos de habla portuguesa o inglesa: al declarar soporte pt/en, encaja en productos dirigidos a Brasil o mercados anglófonos con necesidad de tool calling fiable.
- Investigación en ajuste fino de agentes: el adaptador y su metodología (LoRA r16 sobre datos abiertos de irrelevancia) sirven como punto de partida reproducible para experimentos de alineación de comportamiento agéntico.

## Benchmarks y rendimiento

Datos publicados en la model card sobre un conjunto de evaluación fuera del entrenamiento (30 casos de llamada y 15 casos sin herramienta adecuada):

| Metrica | Modelo original | Modelo ajustado |
|---|---|---|
| Herramienta correcta | 93 % | 100 % |
| Llamada exacta (argumentos) | 83 % | 87 % |
| No llamó cuando no debía | 100 % | 100 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA es ligero (repositorio de 0.0 GB según Hugging Face), pero requiere cargar el modelo base Qwen3-30B-A3B-Instruct-2507 completo para inferencia.
- VRAM estimada para el modelo base en precisión completa: no disponible en la información proporcionada; para un MoE de 30B totales y ~3B activos, el peso completo en bf16 rondaría los 60 GB, aunque este dato no está confirmado en la model card.
- GPU recomendadas: el entrenamiento se realizó en 2× NVIDIA L40S; para inferencia se puede considerar A100, H100 o L40S, aunque no se documentan requisitos oficiales.
- Viabilidad en GPU de consumo: no confirmada; requeriría cuantización del modelo base, no documentada para este adaptador.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la librería `peft` sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Agente-Ferramentas-30B | 30B (MoE, ~3B activos) + LoRA | no disponible | Tool calling con abstención | apache-2.0 | Acceso restringido mediante aprobación de Mangaba AI |
| Qwen/Qwen3-30B-A3B-Instruct-2507 (base) | 30B (MoE, ~3B activos) | no disponible | Instrucción general | apache-2.0 | Público en Hugging Face |
| Alternativas de function calling de la familia xLAM | no disponible | no disponible | Tool calling | CC-BY-4.0 (datos) | Público |

La comparación cuantitativa solo es posible frente al modelo base, según los datos de la model card. No se dispone de datos de benchmarks frente a otros adaptadores de tool calling en la información proporcionada.

## Limitaciones y advertencias

- El acceso está restringido: la model card indica que el uso requiere aprobación de Mangaba AI, lo que contradice en la práctica la licencia apache-2.0 declarada; conviene verificar las condiciones reales antes de un uso comercial.
- La evaluación se basa en un conjunto muy reducido (30 casos de llamada y 15 sin herramienta), por lo que las mejoras reportadas (100 % y 87 %) tienen baja significancia estadística.
- Solo se declaran idiomas portugués e inglés; el rendimiento en castellano no está evaluado.
- Al ser un adaptador LoRA, no es autónomo: requiere el modelo base Qwen3-30B-A3B-Instruct-2507 y su infraestructura asociada.
- Riesgo de alucinación inherente al modelo base, no mitigado específicamente por el ajuste.
- No se documentan sesgos conocidos, aunque el modelo base puede arrastrar sesgos de sus datos de preentrenamiento.
- La titularidad del ajuste está registrada a nombre del fundador (Dheiver Santos) hasta la constitución de la empresa, según la model card; esto puede afectar a la claridad jurídica en producción.
- No se especifican la longitud de contexto efectiva, los tipos de cuantización soportados ni el rendimiento en latencia, lo que dificulta la planificación de despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Agente-Ferramentas-30B
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Sitio de Mangaba AI: https://mangaba.ia.br
