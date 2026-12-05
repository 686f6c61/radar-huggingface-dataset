# mangaba-ai/Mangaba-Zero-Ferramentas-14B

## Resumen

Mangaba-Zero-Ferramentas-14B es un adaptador LoRA publicado por Mangaba AI sobre el modelo base Qwen/Qwen3-14B, orientado especificamente a la llamada de herramientas (tool calling o function calling). No se trata de un modelo completo, sino de un conjunto de pesos incrementales que se cargan sobre el Qwen3-14B original mediante la librería PEFT. Su objetivo es doble: mejorar la selección de la función correcta y la exactitud de los argumentos, y garantizar que el modelo no invoque ninguna herramienta cuando la petición no lo requiere.

El adaptador se entrenó con SFT y LoRA (rango 16, alpha 32, learning rate 1e-4) durante una época sobre dos GPU L40S, empleando exclusivamente datos abiertos: Hermes function-calling v1 (Apache-2.0), xLAM function-calling 60k y xLAM irrelevance (CC-BY-4.0). Según la model card, el ajuste eleva la precisión en la elección de herramienta del 97% al 100% y la exactitud de la llamada del 80% al 90%, manteniendo el 100% en la abstención correcta, sobre un conjunto de evaluación de 30 casos con herramienta y 15 sin herramienta adecuada, fuera del entrenamiento.

Es relevante ahora porque el ecosistema de agentes exige modelos que no solo generen JSON válido, sino que decidan con criterio cuándo actuar y cuándo no. El adaptador cubre portugués e inglés, tiene licencia Apache-2.0 sobre el adaptador y hereda la del modelo base. El acceso, no obstante, está restringido y requiere aprobación de Mangaba AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen/Qwen3-14B) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-14B tiene 14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-14B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Portugues (pt) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-14B, un transformer decoder-only de la familia Qwen3. El ajuste emplea LoRA con rango 16, alpha 32 y learning rate 1e-4, durante una sola época, con SFT supervisado. El entrenamiento se ejecutó en dos GPU NVIDIA L40S ubicadas en Brasil. El repositorio ocupa 0,1 GB, coherente con un adaptador de bajo rango y no con pesos completos.

Los datos de entrenamiento son exclusivamente abiertos: Hermes function-calling v1 (Apache-2.0), xLAM function-calling 60k y xLAM irrelevance (CC-BY-4.0). La inclusión del conjunto de irrelevancia es la innovación práctica más destacable: entrena al modelo para abstenerse de llamar a una herramienta cuando la consulta no lo justifica, un fallo habitual en modelos ajustados solo con ejemplos positivos. La model card no detalla el número total de tokens ni si hubo etapas de RLHF o DPO posteriores al SFT.

## Capacidades

- Llamada de funciones (function calling) y herramientas (tool calling): selecciona la función adecuada entre un conjunto dado y rellena los argumentos.
- Abstención deliberada: no invoca ninguna herramienta cuando la petición no la requiere, comportamiento evaluado explícitamente en el conjunto de prueba.
- Generación de texto y razonamiento heredados del modelo base Qwen3-14B.
- Capacidades multilingües limitadas a portugués e inglés según la model card.
- Soporte de agentes y razonamiento multi-paso a través del bucle de llamadas a herramientas, aunque la model card no documenta evaluaciones específicas de planificación multi-paso.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Agentes de atención al cliente: el adaptador decide si la consulta requiere consultar un sistema externo (pedidos, facturación) o si puede responderse directamente, evitando llamadas innecesarias a APIs.
- Orquestación de pipelines internos: en un entorno con múltiples funciones registradas (consultas a bases de datos, envío de correos, generación de informes), el modelo selecciona la herramienta correcta y construye los argumentos con mayor exactitud que el base.
- Automatización de tareas administrativas en portugués: al cubrir pt de forma nativa, resulta adecuado para asistentes que gestionan formularios, calendarios o sistemas de tickets en empresas lusófonas.
- Enrutamiento de consultas en asistentes conversacionales: usar la capacidad de abstención para clasificar si un mensaje debe derivarse a una herramienta, a un humano o resolverse con texto.
- Integración en frameworks de agentes (LangChain, LlamaIndex, smolagents): el adaptador se carga como LoRA sobre Qwen3-14B y se expone mediante el esquema de herramientas del framework, reduciendo errores de esquema y llamadas espurias.
- Evaluación y prototipado de sistemas de function calling: al publicarse con métricas de referencia sobre 45 casos, sirve como punto de comparación frente a otros adaptadores o al modelo base sin ajustar.

## Benchmarks y rendimiento

La model card reporta resultados sobre un conjunto propio de evaluación fuera del entrenamiento: 30 casos con herramienta disponible y 15 casos sin herramienta adecuada.

| Metrica | Original (Qwen3-14B) | Ajustado (adaptador) |
|---|---|---|
| Herramienta correcta | 97% | 100% |
| Llamada exacta (argumentos) | 80% | 90% |
| No llamo cuando no debia | 100% | 100% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BFCL) en la informacion disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,1 GB; el requisito real lo marca el modelo base Qwen3-14B.
- Inferencia en precisión completa (bf16/fp16): aproximadamente 28 GB de VRAM solo para pesos, más caché KV; requiere A100 40/80 GB, H100 o L40S.
- Cuantización a 8 bits: en torno a 14-16 GB de VRAM; cabe en RTX 4090 (24 GB) y A6000.
- Cuantización a 4 bits (GPTQ/AWQ/GGUF Q4): en torno a 8-10 GB de VRAM; cabe en RTX 3090, RTX 4090 y, con contexto reducido, en GPU de 12 GB.
- Despliegue: vLLM o TGI para servir el modelo base con el adaptador LoRA (soporte de adaptadores múltiples), llama.cpp u Ollama para GGUF, y transformers + PEFT para prototipado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Acceso |
|---|---|---|---|---|---|
| Mangaba-Zero-Ferramentas-14B | 14B (base) + LoRA | No disponible | Tool calling y abstención | Apache-2.0 | Restringido (aprobación) |
| Qwen/Qwen3-14B (base) | 14B | No disponible | Propósito general | Apache-2.0 | Abierto |
| Adaptadores xLAM (familia) | Variable | Variable | Tool calling | Según variante | Abierto |
| Hermes function-calling (adaptadores) | Variable | Variable | Tool calling | Apache-2.0 | Abierto |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; la model card solo compara el adaptador con su propio modelo base.

## Limitaciones y advertencias

- El acceso está restringido y requiere aprobación de Mangaba AI; no es un modelo de descarga libre pese a la licencia Apache-2.0 declarada.
- La evaluación se basa en 45 casos propios, un tamaño reducido que no permite extrapolar el rendimiento a dominios o esquemas de herramientas distintos de los de entrenamiento.
- Los datos de entrenamiento provienen de Hermes y xLAM; el rendimiento puede degradarse con esquemas de herramientas muy diferentes o con APIs con argumentos anidados complejos.
- Idiomas limitados a portugués e inglés; no se documenta el comportamiento en castellano ni en otras lenguas.
- Riesgo de alucinación inherente al modelo base Qwen3-14B, no evaluado en la model card.
- Sesgos: no se documenta ningún análisis de sesgos en la información disponible.
- La titularidad del ajuste y los pesos se atribuye a Mangaba AI (registrada provisionalmente a nombre del fundador, Dheiver Santos); conviene revisar las condiciones de uso comercial más allá de la licencia Apache-2.0 declarada.
- No se especifican requisitos de contexto ni límites de longitud de herramientas; deben validarse en producción.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Zero-Ferramentas-14B
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Sitio de Mangaba AI: https://mangaba.ia.br
- Hermes function-calling v1: no disponible en la informacion proporcionada
- xLAM function-calling 60k y xLAM irrelevance: no disponible en la informacion proporcionada
