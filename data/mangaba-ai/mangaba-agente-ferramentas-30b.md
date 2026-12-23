# mangaba-ai/Mangaba-Agente-Ferramentas-30B

## Resumen

Mangaba-Agente-Ferramentas-30B es un adaptador LoRA publicado por Mangaba AI sobre el modelo base Qwen/Qwen3-30B-A3B-Instruct-2507, orientado específicamente a la llamada de herramientas (tool calling / function calling) en portugués de Brasil e inglés. El objetivo declarado es que el modelo elija la función correcta, rellene los argumentos con precisión y no invoque ninguna herramienta cuando la petición no la requiere.

El adaptador se entrenó mediante SFT con LoRA (rango 16, alpha 32, learning rate 1e-4) durante una época sobre 2 GPU NVIDIA L40S, usando datos abiertos de Hermes function-calling v1 (Apache-2.0), xLAM function-calling 60k y xLAM irrelevance (CC-BY-4.0). La model card reporta mejoras sobre el modelo base en una evaluación interna de 30 casos de llamada y 15 casos sin herramienta adecuada, fuera del conjunto de entrenamiento: la tasa de selección de herramienta correcta pasa del 93 % al 100 % y la de llamada exacta del 83 % al 87 %, manteniendo el 100 % de no-llamada cuando no procede.

Es relevante porque el repo pesa 0,0 GB (solo contiene los pesos del adaptador, no el modelo completo) y se distribuye bajo licencia Apache-2.0, lo que permite integrarlo sobre el Qwen3-30B-A3B-Instruct-2507 en despliegues propios de agentes con soporte de herramientas en portugués.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3-30B-A3B-Instruct-2507 (transformer MoE del modelo base) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-30B-A3B tiene 30B totales |
| Parametros activos | No disponible para el adaptador; el modelo base activa 3B (MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Portugues (pt) e ingles (en); la model card menciona pt-br |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA con rango 16 y alpha 32 aplicado sobre Qwen/Qwen3-30B-A3B-Instruct-2507, un modelo base de arquitectura transformer con mezcla de expertos (MoE) de 30B parametros totales y 3B activos. El adaptador no modifica la arquitectura del modelo base; se carga mediante PEFT y se fusiona o aplica en tiempo de inferencia sobre los pesos originales.

El entrenamiento fue un SFT con LoRA durante una época, con learning rate 1e-4, ejecutado sobre 2 GPU L40S en Brasil. Los datos de entrenamiento son públicos: Hermes function-calling v1 (Apache-2.0), xLAM function-calling 60k y xLAM irrelevance (CC-BY-4.0), según indica la model card, sin datos de clientes. La innovación destacable es el enfoque específico en el comportamiento de "no llamar a ninguna herramienta" cuando la petición no lo requiere, evaluado explícitamente con un conjunto de casos de irrelevancia.

## Capacidades

- Generación de texto conversacional en portugués e inglés.
- Llamada de herramientas y function calling: selección de función, relleno de argumentos y decisión de no invocar herramientas cuando no procede.
- Uso en flujos de agentes con múltiples pasos (la model card lo enmarca en la línea de "agentes y llamada de herramientas").
- Razonamiento y capacidades generales heredadas del modelo base Qwen3-30B-A3B-Instruct-2507 (no detalladas en la información proporcionada).
- Capacidades multilingües limitadas a portugués e inglés según los tags del repositorio.
- No se mencionan capacidades de visión, audio ni modo de pensamiento (etiquetas think) en la información disponible.

## Casos de uso

- Agente de atención al cliente en portugués: el adaptador permite que el modelo decida cuándo consultar una API de pedidos, cuándo abrir un ticket y cuándo responder directamente sin invocar herramientas, evitando llamadas innecesarias en conversaciones multi-turno.
- Orquestación de herramientas en asistentes internos: integración en pipelines de agentes que deben seleccionar entre decenas de funciones (búsqueda, cálculo, envío de correo) con argumentos estructurados correctos.
- Automatización de back-office en Brasil: clasificación de solicitudes entrantes y disparo de acciones en sistemas ERP/CRM mediante function calling en portugués, con despliegue on-premises.
- Chatbots de soporte técnico con control de irrelevancia: gracias a la evaluación explícita de casos sin herramienta adecuada, el modelo mantiene el 100 % de no-llamada en esos escenarios, reduciendo falsos positivos de invocación.
- Generación de consultas y acciones sobre bases de datos: el adaptador puede rellenar argumentos para funciones de lectura/escritura definidas por el desarrollador, útil en herramientas de analítica conversacional.
- Prototipado rápido de agentes sobre Qwen3-30B-A3B: al ser un adaptador LoRA de tamaño mínimo (repo de 0,0 GB), se puede cargar sobre el modelo base ya desplegado sin duplicar pesos, facilitando pruebas A/B frente al base.

## Benchmarks y rendimiento

La model card reporta una evaluación interna con 30 casos de llamada de herramienta y 15 casos sin herramienta adecuada, fuera del conjunto de entrenamiento:

| Metrica | Original (Qwen3-30B-A3B-Instruct-2507) | Ajustado (adaptador) |
|---|---|---|
| Herramienta correcta | 93 % | 100 % |
| Llamada exacta | 83 % | 87 % |
| No llamo cuando no debia | 100 % | 100 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen3-30B-A3B-Instruct-2507 (30B totales, 3B activos) y de la cuantización elegida.
- GPU recomendadas: el entrenamiento se realizó en 2× NVIDIA L40S; para inferencia del modelo base con el adaptador se requiere hardware capaz de cargar un MoE de 30B (varias GPU o una GPU de gran memoria en cuantización baja).
- Cabida en GPU de consumo: no confirmado en la información proporcionada; en principio un MoE de 30B totales no cabe en una GPU de consumo de 24 GB sin cuantización agresiva.
- Opciones de despliegue: el adaptador es PEFT/LoRA y se carga con la librería `peft` sobre el modelo base; no se mencionan despliegues específicos con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Agente-Ferramentas-30B | Adaptador LoRA sobre Qwen3-30B-A3B (30B totales / 3B activos) | No disponible | Tool calling en pt/en | Apache-2.0 | Hugging Face (adaptador) |
| Qwen/Qwen3-30B-A3B-Instruct-2507 | 30B totales / 3B activos (MoE) | No disponible | Modelo base generalista | Apache-2.0 | Hugging Face |
| Alternativas de tool calling en portugués | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La evaluación reportada es interna y pequeña (30 casos de llamada y 15 de irrelevancia); no sustituye a benchmarks públicos ni a validación en producción.
- El adaptador está entrenado específicamente para portugués de Brasil e inglés; el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación en argumentos de herramientas no cubierto por la evaluación publicada; conviene validar esquemas de salida en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card reclama propiedad intelectual del ajuste y de los pesos resultantes a Mangaba AI (con titularidad provisional en el fundador, Dheiver Santos, hasta la constitución del CNPJ); conviene revisar los términos antes de un uso comercial.
- El repositorio contiene solo el adaptador (0,0 GB); es obligatorio descargar y cargar el modelo base Qwen/Qwen3-30B-A3B-Instruct-2507 para usarlo.
- No se documentan requisitos de hardware, cuantizaciones soportadas ni latencias; hay que validarlos antes de desplegar.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mangaba-ai/Mangaba-Agente-Ferramentas-30B
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Colección de agentes y llamada de herramientas de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-agentes-e-chamada-de-ferramentas-6b0c19ce2cbcb3cea9a42efc
- Todos los modelos de Mangaba AI: https://huggingface.co/mangaba-ai
- Sitio web de Mangaba AI: https://www.mangaba.ia.br
- Dataset de SFT: mangaba-ai/mangaba-ferramentas-sft (referenciado en la model card)
