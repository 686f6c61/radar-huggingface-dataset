# mangaba-ai/Mangaba-Zero-Ferramentas-32B

## Resumen

Mangaba-Zero-Ferramentas-32B es un adaptador LoRA publicado por Mangaba AI sobre el modelo base Qwen/Qwen3-32B, especializado en la llamada a herramientas (tool calling) y function calling en portugués de Brasil y en inglés. Su objetivo concreto es mejorar tres comportamientos: seleccionar la función correcta, rellenar los argumentos con exactitud y no invocar ninguna herramienta cuando la petición del usuario no requiere una.

El adaptador se entrenó mediante SFT con LoRA (rango 16, alpha 32, tasa de aprendizaje 1e-4) durante una época en dos GPUs L40S en Brasil, usando como fuentes los conjuntos abiertos Hermes function-calling v1 (Apache-2.0), xLAM function-calling 60k y xLAM irrelevance (CC-BY-4.0). La model card reporta una mejora en su evaluación interna fuera de entrenamiento: la precisión de selección de herramienta pasa del 90 % al 100 %, la exactitud de la llamada del 80 % al 90 % y el rechazo cuando no procede se mantiene en el 100 % sobre 30 casos con herramienta y 15 sin herramienta adecuada.

Es relevante ahora porque permite obtener un comportamiento de agentes más fiable para flujos en portugués sin reentrenar los 32B del modelo base: el repositorio pesa 0,1 GB al tratarse de un adaptador PEFT sobre pesos safetensors. El modelo base hereda la licencia Apache-2.0 de Qwen. La ficha analiza únicamente la información proporcionada por el autor: no hay benchmarks estándar publicados ni datos adicionales de contexto o despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3-32B; el modelo base es transformer decoder de Qwen3 |
| Parámetros totales | No disponible para el adaptador (26 MB ocupados dentro del repo de 0,1 GB); el modelo base Qwen3-32B tiene 32B, según se deduce de su nombre |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible para el adaptador (la ventana es la del modelo base; no se detalla en la información) |
| Tipos de cuantización | No disponible (repo en safetensors, librería peft) |
| Idiomas soportados | Portugués (pt, pt-br) e inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA, librería peft) |
| Lora | Rango 16, alpha 32, learning rate 1e-4, 1 época |
| Dataset de entrenamiento | mangaba-ai/mangaba-ferramentas-sft (SFT); fuentes Hermes function-calling v1, xLAM function-calling 60k y xLAM irrelevance |
| Hardware de entrenamiento | 2× L40S en Brasil |
| Descargas / likes | 70 descargas, 0 likes (a fecha de la información) |
| Creación / actualización | 2026-11-06 / 2026-12-26 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 con alpha 32 y learning rate 1e-4 sobre el modelo base Qwen/Qwen3-32B, un transformer decoder de 32B parámetros. Se entrenó una época mediante SFT con la librería PEFT, usando dos GPUs L40S en Brasil. El repositorio guarda únicamente los pesos del adaptador en formato safetensors (0,1 GB); no contiene los pesos completos del modelo base.

Los datos de entrenamiento son el conjunto mangaba-ai/mangaba-ferramentas-sft, construido a partir de fuentes abiertas y etiquetadas: Hermes function-calling v1 (Apache-2.0), xLAM function-calling 60k y xLAM irrelevance (CC-BY-4.0). La model card afirma que no se usaron datos de clientes. No se indica el número total de ejemplos del dataset de SFT ni si hubo etapas de RLHF o DPO; la información disponible se limita al ajuste supervisado descrito.

La innovación destacada por el autor no es arquitectónica sino conductual: el adaptador incide en tres ejes evaluados en un test fuera de entrenamiento de 30 casos con herramienta y 15 sin herramienta adecuada. Las tasas reportadas son 100 % de selección de la herramienta correcta (frente al 90 % del modelo original), 90 % de llamada exacta (frente al 80 %) y 100 % en el caso de no invocar ninguna herramienta cuando no corresponde (igual que el original).

## Capacidades

- Generación de texto y conversación (pipeline text-generation, tags conversational).
- Selección de la función correcta en peticiones que requieren tool calling.
- Relleno de argumentos con exactitud (la model card reporta 90 % de llamada exacta en su test).
- Abstención: no invocar herramientas cuando la petición no las necesita (100 % en el test del autor).
- Soporte de function calling y tool calling, orientado a agentes y a flujos de múltiples pasos.
- Capacidades multilingües limitadas al portugués de Brasil y al inglés.
- Base Qwen3-32B con razonamiento y generación de código: no se detallan en la información proporcionada el modo de pensamiento ni otras capacidades específicas del modelo base.

## Casos de uso

- Atención al cliente automatizada: el modelo decide cuándo debe consultar APIs de pedidos, devoluciones o facturación y cuándo responder directamente, gracias a su 100 % de abstención cuando no hay herramienta adecuada. Adecuado para conversaciones en portugués de Brasil.
- Asistentes internos con function calling en portugués: integración en agente que selecciona funciones de gestión (calendario, tickets, ERP) y rellena sus argumentos; el adaptador está entrenado específicamente para ese comportamiento.
- Automatización de back-office: pipelines que traducen solicitudes de usuario a llamadas estructuradas a servicios internos mediante el esquema de functions del endpoint del modelo base.
- Agentes multi-paso: el modelo puede encadenar decisiones sobre qué herramienta usar en cada turno cuando el sistema externo gestiona la orquestación; es el caso de uso al que apunta la línea «Agentes e chamada de ferramentas» de Mangaba AI.
- Despliegue soberano on-premises: paquetes sobre Qwen3-32B desplegados en datacenters brasileños, orientación de Mangaba AI («IA soberana para empresas brasileiras»), con el adaptador como capa de especialización y licencia Apache-2.0.
- Investigación y evaluación de adaptadores LoRA para tool calling en portugués: el repositorio incluye el dataset de SFT y una evaluación externa documentada que permite reproducir comparaciones frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son la evaluación interna del autor en un conjunto de prueba fuera de entrenamiento (30 casos con herramienta y 15 sin herramienta adecuada):

| Métrica | Original (Qwen3-32B) | Ajustado (Mangaba-Zero-Ferramentas-32B) |
|---|---|---|
| Herramienta correcta | 90 % | 100 % |
| Llamada exacta | 80 % | 90 % |
| No llamó a herramienta cuando no debía | 100 % | 100 % |

No se detalla el proceso de evaluación ni el set exacto de casos, por lo que estas cifras deben tratarse como datos internos del autor.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; para inferencia hay que cargar también los pesos completos de Qwen/Qwen3-32B, no incluidos en este repositorio.
- VRAM estimada para el modelo base de 32B en BF16: del orden de 64 GB de pesos más memoria de activación y KV cache, lo que exige GPUs de 80 GB (A100, H100) o multi-GPU.
- En cuantización de 4 bits, el modelo base de 32B se sitúa cerca de 18-20 GB de pesos, lo que puede caber en GPUs consumer como la RTX 4090 de 24 GB con margen limitado; no es un dato confirmado en la información proporcionada.
- No se han publicado datos de latencia ni throughput.
- Opciones de despliegue no confirmadas en la información; por librería PEFT, el adaptador se aplica con el ecosistema de Hugging Face (transformers/peft). No hay evidencia en la ficha de disponibilidad en formato GGUF ni de soporte documentado en Ollama, vLLM o TGI.
- El entrenamiento del adaptador se realizó en dos L40S, lo que indica el hardware mínimo empleado para el ajuste (no para inferencia).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Zero-Ferramentas-32B | Adaptador LoRA sobre Qwen3-32B | No disponible (hereda del base) | 100 % herramienta correcta / 90 % llamada exacta / 100 % abstención en test interno del autor | apache-2.0 | Hugging Face (repo mangaba-ai, 70 descargas) |
| Qwen/Qwen3-32B (base sin adaptar) | 32B | No disponible en la información | 90 % herramienta correcta / 80 % llamada exacta / 100 % abstención en el mismo test del autor | apache-2.0 | Hugging Face |
| Hermes function-calling v1 | No disponible | No disponible | No disponible | Apache-2.0 | Dataset de entrenamiento, no modelo comparable directo |
| xLAM function-calling 60k | No disponible | No disponible | No disponible | CC-BY-4.0 | Dataset de entrenamiento, no modelo comparable directo |

No hay datos de benchmarks públicos que permitan comparar este adaptador frente a otros modelos de la misma categoría (agentes y tool calling en portugués). La comparativa más fiable disponible es la evaluación interna frente a su propio modelo base, incluida arriba.

## Limitaciones y advertencias

- Los únicos resultados de rendimiento son 45 casos del autor; no hay benchmarks públicos ni comparativas independientes, por lo que la mejora no está verificada externamente.
- El adaptador está especializado en tool calling: tareas generales de razonamiento, visión, matemáticas o código no se evalúan en la información proporcionada.
- Idiomas limitados a portugués de Brasil e inglés; el comportamiento fuera de esos idiomas no está documentado.
- La evaluación cubre solo 45 casos; la precisión de llamada exacta del 90 % implica que un 10 % de llamadas podría no ser exacta, algo crítico en producción con herramientas con efectos secundarios.
- El modelo base Qwen3-32B hereda su licencia Apache-2.0; el adaptador se publica con apache-2.0, pero la model card reclama la propiedad intelectual de los pesos del adaptador y de la marca Mangaba AI. Los pesos del modelo base pertenecen a sus autores.
- El repositorio no contiene los pesos completos del modelo base: es necesario descargar Qwen/Qwen3-32B aparte y aplicar el adaptador.
- No se documentan sesgos conocidos ni tendencia a la alucinación; se trata de un caveat no evaluado en la información disponible.
- La longitud de contexto y los requisitos exactos de hardware no están confirmados en la información proporcionada.
- El número de descargas es bajo (70) y el modelo no tiene likes ni uso documentado por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Zero-Ferramentas-32B
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Colección «Agentes e chamada de ferramentas»: https://huggingface.co/collections/mangaba-ai/mangaba-ai-agentes-e-chamada-de-ferramentas-6b0c19ce2cbcb3cea9a42efc
- Organización Mangaba AI en Hugging Face: https://huggingface.co/mangaba-ai
- Dataset de SFT: mangaba-ai/mangaba-ferramentas-sft (referenciado en la model card; no se proporciona URL completa en la información)
- Sitio web de Mangaba AI: https://www.mangaba.ia.br
- Imagen de la model card: https://huggingface.co/spaces/mangaba-ai/README/resolve/main/faixa-agt.png
