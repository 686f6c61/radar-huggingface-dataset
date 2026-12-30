# muhsinnn/Jonas

## Resumen

Jonas es un adaptador LoRA que transforma el modelo base Mistral-7B-Instruct-v0.2 de Mistral AI en un asistente conversacional en alemán austríaco con una persona localizada en Linz (Alta Austria). Lo desarrolla el usuario muhsinnn y se publica en Hugging Face bajo licencia Apache 2.0, con soporte declarado para los códigos de idioma `de` (alemán estándar) y `bar` (bávaro, variedad lingüística en la que se incluye el austríaco).

El adaptador resuelve un problema concreto: los modelos generalistas entrenados mayoritariamente en alemán estándar rinden peor ante variantes dialectales y expresiones coloquiales austríacas. Jonas se entrena sobre 2142 ejemplos de entrenamiento y 177 de validación (loss final de validación 2.9868), combinando 62 diálogos curados manualmente con 2098 de un corpus auténtico.

Su relevancia es limitada pero específica: está diseñado explícitamente para el despliegue en Cloudflare Workers AI con el identificador `@cf/mistral/mistral-7b-instruct-v0.2-lora`, lo que permite servir un asistente con acento y registro austríacos sin infraestructura propia. El repositorio aparece vacío (0.0 GB, 0 descargas) en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (Mistral-7B-Instruct-v0.2) |
| Parametros totales | 7B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Mistral-7B-Instruct-v0.2) |
| Tipos de cuantizacion | no disponible (el repo contiene adaptador PEFT; cuantizaciones aplicables al modelo base) |
| Idiomas soportados | aleman austriaco (`bar`) y aleman (`de`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

Jonas no es un modelo completo sino un adaptador de bajo rango (LoRA) con `r=8`, `alpha=16` y módulos objetivo `q_proj` y `v_proj` sobre Mistral-7B-Instruct-v0.2. Es decir, solo se ajustan las proyecciones de query y value de los bloques de atención, lo que reduce drásticamente el número de parámetros entrenables y permite alojar el adaptador por separado del modelo base.

El conjunto de datos consta de 2142 ejemplos de entrenamiento y 177 de validación, con una procedencia declarada de 62 diálogos curados manualmente y 2098 ejemplos de corpus auténtico. Las fuentes documentadas son `cis-lmu/bar-fineweb` (licencia ODC-By 1.0) y una versión filtrada para Austria de `wikimedia/wikipedia` en `20231101.bar` (CC-BY-SA 4.0). Se indica explícitamente que no se emplearon corpora restringidos como AMC o DiÖ. No se detallan hiperparámetros de entrenamiento (épocas, learning rate, esquema de optimización) ni si hubo fases de RLHF o DPO. El dato de calidad disponible es el loss de validación final de 2.9868.

## Capacidades

- Generación de texto conversacional en alemán austríaco con persona de Linz (Alta Austria).
- Uso del alemán estándar (`de`) y del bávaro (`bar`) según el tag de idiomas del repositorio.
- Integración con Cloudflare Workers AI mediante el identificador `@cf/mistral/mistral-7b-instruct-v0.2-lora`.
- Razonamiento, código y matemáticas: los heredados de Mistral-7B-Instruct-v0.2, aunque el ajuste está orientado a conversación y no se han publicado evaluaciones que confirmen su preservación.
- Tool calling y function calling: no disponible como capacidad declarada; el adaptador solo modifica `q_proj` y `v_proj` y no documenta estilos de formato de herramientas.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de pensamiento o etiquetas think: no disponible.

## Casos de uso

- Atención al cliente para negocios austríacos: el adaptador genera respuestas con el registro coloquial de Alta Austria, lo que mejora la aceptación en chats locales donde un alemán estándar demasiado formal resulta artificial. Adecuado porque la persona se entrenó con diálogos curados de Linz.
- Chatbot desplegado en Cloudflare Workers AI: el identificador `@cf/mistral/mistral-7b-instruct-v0.2-lora` permite servir el adaptador en el edge sin gestionar GPUs, útil para pymes sin infraestructura de modelos.
- Prototipos turísticos para la región de Linz: asistente que responde preguntas sobre la ciudad y alrededores usando el registro dialectal, aprovechando el corpus auténtico de bávaro filtrado.
- Investigación lingüística y evaluación de dialectos: banco de pruebas para medir hasta qué punto un LoRA de rango 8 sobre dos módulos puede reproducir variación dialectal frente al modelo base sin ajustar.
- Base para adaptadores ampliados: los ficheros PEFT sirven como punto de partida para continuar el ajuste con más corpus austríaco, fusionando el adaptador en el modelo base antes de añadir datos.
- Aplicaciones de accesibilidad digital en zonas rurales de Alta Austria: un asistente que responde en la variedad lingüística del usuario reduce fricción en colectivos que rechazan el alemán estándar escrito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de calidad es el loss de validación final de 2.9868 sobre 177 ejemplos.

| Metrica | Valor |
|---|---|
| Validation loss final | 2.9868 |
| Ejemplos de entrenamiento | 2142 |
| Ejemplos de validación | 177 |
| MMLU / HumanEval / GSM8K | no disponible |

## Requisitos de hardware

- VRAM para inferencia: depende del modelo base Mistral-7B-Instruct-v0.2, no del adaptador (que ocupa pocos megabytes). En FP16 se estiman alrededor de 14-15 GB; en cuantización 4 bits del modelo base, alrededor de 4-5 GB.
- GPU recomendadas: A100 o H100 para FP16 con lotes grandes; L4 o A10G para servicio moderado; RTX 4090 para desarrollo local en FP16 o cuantizado.
- Cabida en GPU de consumo: híbrido CPU/GPU con llama.cpp o cuantizaciones 4/5 bits permite ejecutarlo en GPUs de 8-12 GB como RTX 3060/4070; en FP16 en RTX 4090 sí cabe.
- Opciones de despliegue: PEFT con transformers y vLLM para fusionar el adaptador; llama.cpp/Ollama requieren fusionar primero el LoRA en el base y convertir a GGUF; Cloudflare Workers AI lo soporta nativamente con el identificador indicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jonas (muhsinnn) | 7B base + LoRA r=8 | no disponible | loss val. 2.9868; sin benchmarks | apache-2.0 | Hugging Face + Cloudflare Workers AI |
| Mistral-7B-Instruct-v0.2 | 7B | contexto definido por Mistral AI (no citado en la informacion) | no disponible en la informacion | apache-2.0 | Hugging Face, multiples proveedores |
| `cis-lmu/bar-fineweb` (corpus, no modelo) | no aplica | no aplica | no aplica | ODC-By 1.0 | Hugging Face datasets |
| Otros LoRA dialectales sobre Mistral | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado datos publicados de benchmarks comparativos para Jonas; la comparativa relevante es frente a su propio modelo base, donde la diferencia esperada es de registro y tono, no de capacidad general.

## Limitaciones y advertencias

- Riesgo de sobreajuste: 2142 ejemplos y un LoRA de rango 8 sobre solo `q_proj` y `v_proj` limitan la capacidad de aprender matices; el loss de validación (2.9868) no indica por sí solo calidad conversacional.
- Solo se documentan capacidades conversacionales en bávaro/alemán austríaco; el rendimiento en código, matemáticas o tool calling no está verificado y puede degradarse respecto al base.
- Repositorio aparentemente vacío (0.0 GB, 0 descargas, 0 likes) en la consulta: conviene verificar que los pesos del adaptador estén realmente disponibles antes de usarlo.
- Licencias de los datos combinadas: el adaptador se publica como apache-2.0, pero los datos de origen son ODC-By 1.0 y CC-BY-SA 4.0, lo que puede implicar obligaciones de atribución adicionales.
- Sesgos: el corpus se filtra y centra en Alta Austria, por lo que las respuestas pueden reflejar una visión muy local y no representar otras regiones de Austria ni el alemán estándar formal.
- Alucinación: como todo modelo de 7B con ajuste ligero, puede inventar datos sobre Linz y Austria.
- No hay información sobre longitud de contexto efectiva tras el ajuste, cuantizaciones validadas oficialmente ni métricas de latencia en Cloudflare Workers AI.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/muhsinnn/Jonas
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Corpus dialectal citado: `cis-lmu/bar-fineweb` (Hugging Face datasets, ODC-By 1.0)
- Corpus Wikipedia en bávaro: `wikimedia/wikipedia` versión `20231101.bar` (CC-BY-SA 4.0)
- Documentación de Cloudflare Workers AI (LoRA sobre Mistral): no disponible en la información proporcionada
- Paper y demo: no disponibles en la información proporcionada
