# mangaba-ai/Mangaba-Agente-Rapido-Ferramentas-8B

## Resumen

Mangaba-Agente-Rapido-Ferramentas-8B es un adaptador LoRA desarrollado por Mangaba AI sobre el modelo base inclusionAI/Ling-3.0-tiny. Su propósito es especializar al modelo en llamada de herramientas (tool calling / function calling), de modo que seleccione la función correcta y rellene los argumentos con precisión en flujos de agentes. El autor lo presenta como una variante "rápida" orientada a producción, entrenada en Brasil sobre hardware local (2× L40S).

El ajuste se realizó mediante SFT con LoRA (r=16, alpha=32, learning rate 1e-4, 1 época, 388 pasos) sobre la colección pública Hermes function-calling (Apache-2.0), con 6.224 ejemplos de entrenamiento y 300 de prueba, sin datos de clientes. La model card reporta una mejora del 93% al 100% en selección de función correcta y del 67% al 73% en llamada exacta sobre 30 casos evaluados.

Es relevante porque cubre un caso de uso muy concreto —la fiabilidad en function calling en portugués de Brasil e inglés— con licencia MIT y pesos publicados como adaptador PEFT, lo que facilita su integración en stacks de agentes existentes que ya usen Ling-3.0-tiny.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer inclusionAI/Ling-3.0-tiny |
| Parametros totales | No disponible (el repo del adaptador ocupa 0.0 GB; el tamaño corresponde al modelo base de 8B según el nombre) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugués (pt, pt-br) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 16 y alpha 32 aplicado sobre el modelo base inclusionAI/Ling-3.0-tiny. El entrenamiento fue supervisado (SFT) durante 1 época y 388 pasos, con learning rate 1e-4, ejecutado en 2× NVIDIA L40S en Brasil. No se indica en la información disponible si hubo RLHF, DPO u otras fases posteriores al SFT.

Los datos proceden de la colección pública Hermes function-calling (Apache-2.0), con 6.224 ejemplos de entrenamiento y 300 de test; el autor declara que no se usaron datos de clientes. La innovación principal no es arquitectónica sino de especialización: el adaptador corrige la selección de función y la exactitud de los argumentos en tareas de tool calling.

## Capacidades

- Generación de texto conversacional en portugués de Brasil e inglés.
- Llamada de funciones (function calling) y uso de herramientas (tool calling), con selección de función y rellenado de argumentos.
- Integración en flujos de agentes de un solo paso o multi-paso que requieran invocar APIs o funciones externas.
- Razonamiento básico y respuesta a instrucciones heredados del modelo base Ling-3.0-tiny.
- Soporte multilingüe limitado a pt y en según la model card.
- No se documentan capacidades de visión, audio, modo "thinking" ni decodificación especulativa en la información disponible.

## Casos de uso

- **Asistentes de agentes con APIs externas.** El adaptador está entrenado para elegir la función correcta y construir los argumentos, lo que reduce errores en pipelines de agentes que consultan servicios REST, bases de datos o herramientas internas.
- **Automatización de atención al cliente en portugués de Brasil.** Al soportar pt-br de forma nativa y tool calling, puede clasificar intenciones y disparar acciones (crear tickets, consultar pedidos) en flujos conversacionales.
- **Integración en orquestadores de agentes multi-paso.** Sirve como capa de decisión de herramienta dentro de frameworks tipo ReAct o similar, donde el modelo debe decidir qué función invocar en cada turno.
- **Copilotos internos para operaciones.** Empresas brasileñas que necesiten ejecutar acciones estructuradas (cambios de estado, consultas a ERP) mediante lenguaje natural, con despliegue on-premises siguiendo la propuesta de Mangaba AI.
- **Generación de JSON estructurado para integraciones.** El foco en "llamada exacta" lo hace adecuado para producir payloads de argumentos en formatos estrictos que luego validan esquemas.
- **Prototipado rápido de agentes en entornos con recursos limitados.** Al ser un adaptador PEFT sobre un base de 8B, permite ajustar el comportamiento de tool calling sin redimensionar el modelo completo.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card corresponden a la evaluación interna del autor sobre 30 casos:

| Métrica | Original | Ajustado |
|---|---|---|
| Casos evaluados | 30 | 30 |
| Nombre de función correcto | 93% | 100% |
| Llamada exacta | 67% | 73% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Al tratarse de un adaptador sobre un modelo base de 8B, la VRAM vendrá determinada por el modelo base y su cuantización (orientativamente 16-18 GB en FP16/BF16 y 5-6 GB en cuantización de 4 bits, cifras estimadas y no publicadas por el autor).
- GPU recomendadas: el entrenamiento se realizó en 2× NVIDIA L40S. Para inferencia, el modelo base de 8B puede ejecutarse en GPU consumer de gama alta (RTX 4090 24 GB en BF16; RTX 3090/4080 con cuantización).
- Despliegue: compatible con stacks que carguen adaptadores PEFT (por ejemplo, Transformers + PEFT). Para opciones como vLLM, llama.cpp, Ollama o TGI no hay documentación específica del adaptador en la información disponible; requeriría fusionar el LoRA con el base o usar soporte de adaptadores del servidor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Agente-Rapido-Ferramentas-8B | Adaptador sobre base de 8B | No disponible | Especializado (SFT) | MIT | Hugging Face (87 descargas) |
| inclusionAI/Ling-3.0-tiny (base) | ~8B (según nomenclatura) | No disponible | No especializado | MIT | Hugging Face |
| Otros adaptadores de tool calling de la colección Mangaba AI | No disponible | No disponible | Sí | MIT | Hugging Face |

La información disponible no incluye comparativos con modelos comparables fuera del ecosistema Mangaba AI.

## Limitaciones y advertencias

- La evaluación publicada se basa en solo 30 casos, insuficiente para garantizar el rendimiento en producción.
- La "llamada exacta" alcanza un 73%, lo que implica un 27% de fallos en la construcción de argumentos; conviene validar los payloads con esquemas antes de ejecutar acciones.
- Sesgos conocidos: no disponibles; dependen en gran medida del modelo base y del dataset Hermes.
- Riesgo de alucinación heredado del modelo base; el adaptador no elimina esta posibilidad.
- Idiomas limitados a pt y en; el rendimiento en otros idiomas no está documentado.
- La licencia del adaptador es MIT, pero el modelo base pertenece a inclusionAI y sigue su licencia (MIT según la card); verificar compatibilidad en uso comercial.
- El repositorio del adaptador ocupa 0.0 GB según Hugging Face, por lo que su combinación con el base es imprescindible para uso real.
- No se documentan requisitos de contexto ni comportamiento en conversaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Agente-Rapido-Ferramentas-8B
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Colección de modelos Mangaba AI (agentes y tool calling): https://huggingface.co/collections/mangaba-ai/mangaba-ai-agentes-e-chamada-de-ferramentas-6b0c19ce2cbcb3cea9a42efc
- Artículo técnico del autor: https://mangaba.ia.br/artigos/ajuste-chamada-de-ferramentas.html
- Sitio del autor: https://www.mangaba.ia.br
- Listado de modelos del autor: https://huggingface.co/mangaba-ai
