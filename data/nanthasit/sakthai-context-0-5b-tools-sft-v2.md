# Nanthasit/sakthai-context-0.5b-tools-sft-v2

## Resumen

SakThai Context 0.5B Tools SFT v2 es un adaptador LoRA de bajo rango (PEFT) para generación de texto y llamada a funciones, desarrollado por Nanthasit (House of Sak). Se construye sobre `Nanthasit/sakthai-context-0.5b-tools`, a su vez derivado de Qwen2.5-0.5B-Instruct, y se afina con TRL SFTTrainer para invocación precisa de herramientas en JSON. Está orientado a entornos de recursos muy limitados, como Raspberry Pi 5, dispositivos móviles y equipos de CPU sin GPU.

El modelo ocupa el tramo de 0,5B parámetros de la familia SakThai, una serie centrada en tool calling y orientada a agentes. Se distribuye solo como pesos de adaptador (repo de 0,0 GB, 403 descargas, 0 likes), con licencia Apache-2.0 e idiomas inglés y tailandés. La model card lo marca como DEPRECATED y superseded por `sakthai-context-0.5b-tools-sft-v8` (47,6% en BFCL v3 AST, 84,4% en bench-v2 selection y 32,0% strict), por lo que su interés actual es histórico y de referencia para comparar la evolución de la familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen2.5-0.5B-Instruct, con adaptador LoRA (PEFT) |
| Parametros totales | 0,5B en el modelo base; parámetros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base es Qwen2.5-0.5B-Instruct, que soporta 32.768 tokens, dato no explicito en la ficha del autor) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés y tailandés (en, th) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT/LoRA en safetensors (librería peft) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre `sakthai-context-0.5b-tools`, que a su vez parte de Qwen2.5-0.5B-Instruct. La arquitectura del modelo base es un transformer decoder-only de 0,5B parámetros; el entrenamiento se realizó con SFT (supervised fine-tuning) mediante TRL SFTTrainer, con el objetivo de generar invocaciones de herramientas en JSON y selección de funciones. La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO, y tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

La familia SakThai emplea el benchmark BFCL v3 Non-Live AST (1.240 filas, evaluación externa) como métrica principal, junto con una evaluación propia `bench-v2` con selección y modo strict. Para este modelo concreto (v2) no se publican puntuaciones propias; la información de benchmarks de la familia corresponde a versiones posteriores.

## Capacidades

- Generación de texto conversacional con plantilla de chat (`apply_chat_template`) y soporte de mensajes system y user.
- Tool calling y function calling con definición de herramientas por esquema JSON (`name`, `description`, `parameters`).
- Invocación estructurada de funciones en JSON, pensada para agentes.
- Soporte nativo de dos idiomas: inglés y tailandés.
- Rutas de inferencia suaves para edge: funciona en CPU y dispositivos de baja memoria.
- No se documentan capacidades de visión, audio, razonamiento matemático avanzado ni modo de "thinking". No se dispone de información sobre multi-step reasoning o uso como agente completo más allá de la llamada a herramientas.

## Casos de uso

- Asistente local en Raspberry Pi 5: usar el adaptador sobre Qwen2.5-0.5B-Instruct para transformar comandos en llamadas a herramientas del sistema (clima, timers, control de GPIO), con inferencia en CPU y huella de memoria mínima.
- Automatización de tareas domésticas o de laboratorio: interpretar peticiones en inglés o tailandés y devolver JSON con parámetros precisos para ejecutar acciones, aprovechando el formateado de función.
- Agente de consulta de APIs de bajo tráfico: invocaciones de funciones sencillas (por ejemplo, `get_weather` con ciudad) donde la latencia y el coste de un LLM grande no estarían justificados.
- Enrutamiento de peticiones en pipelines de edge: clasificar un mensaje de usuario y seleccionar la herramienta adecuada mediante la plantilla de herramientas en el prompt de chat.
- Prototipos de agentes en móviles y dispositivos sin GPU: el formato de adaptador permite cargarlo con PEFT y ocupar muy poca VRAM o RAM, adecuado para demos integradas.
- Educación y pruebas de formato de function calling: el ejemplo de la model card (consulta del clima de Bangkok) sirve como plantilla reproducible para validar esquemas JSON de herramientas en entornos de desarrollo con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de este adaptador en la información disponible. La model card incluye puntuaciones de otras versiones de la misma familia, presentadas aquí únicamente como contexto y no como resultados de este modelo:

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 selection | bench-v2 strict |
|---|---|---|---|---|---|
| sakthai-context-3b-merged-v8.1 | 3B | pesos completos | 86,5% | 86,0% | no disponible |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | adaptador LoRA | 65,6% | 90,6% | no disponible |
| sakthai-context-0.5b-merged-v8 | 0,5B | pesos completos | 47,6% | 84,4% | 32,0% |
| sakthai-context-0.5b-tools-sft-v10 | 0,5B | adaptador LoRA | 44,4% | 83,6% | 31,0% |
| sakthai-context-0.5b-merged-v9 | 0,5B | pesos completos | 44,2% | 83,8% | 30,7% |
| sake-context-0.5b-tools-sft-v2 (este) | 0,5B | adaptador LoRA | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: el modelo base de 0,5B en bf16 ocupa aproximadamente 1 GB; como adaptador LoRA, la huella adicional de pesos es pequeña, aunque el modelo base debe cargarse igualmente en memoria.
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, cualquier tarjeta con 1-2 GB de VRAM como mínimo (por ejemplo, GTX 1650, RTX 3050 o superiores) es más que suficiente.
- Compatibilidad con GPU de consumo: cabe holgadamente en cualquier GPU de consumo actual; también en GPU integradas.
- Opciones de despliegue: PEFT + Transformers (`AutoPeftModelForCausalLM`) es el método oficial mostrado en la model card; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas para este adaptador.
- Latencia y throughput: no disponibles. El autor indica que está optimizado para Raspberry Pi 5 y dispositivos CPU edge, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v3 AST | Licencia | Tipo |
|---|---|---|---|---|---|
| sakthai-context-0.5b-tools-sft-v2 (este) | 0,5B (LoRA) | no disponible | no disponible | Apache-2.0 | adaptador LoRA |
| sakthai-context-0.5b-tools-sft-v8 | 0,5B (LoRA) | no disponible | 47,6% | Apache-2.0 | adaptador LoRA |
| sakthai-context-0.5b-merged-v8 | 0,5B (pesos completos) | no disponible | 47,6% | Apache-2.0 | pesos completos |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B (LoRA) | no disponible | 65,6% | Apache-2.0 | adaptador LoRA |

Dentro de la misma familia, la versión v8 supera a este v2 sin cambios de licencia ni de tipo de artefacto, y la versión de 1,5B ofrece +18 puntos en BFCL v3 AST a cambio de más memoria. No se han encontrado en la información disponible comparativas con modelos externos de tamaño equivalente.

## Limitaciones y advertencias

- Estado DEPRECATED: la model card advierte explícitamente de que está superseded por `sakthai-context-0.5b-tools-sft-v8`, que el autor recomienda como objetivo.
- El adaptador requiere el modelo base `Nanthasit/sakthai-context-0.5b-tools` y, en última instancia, Qwen2.5-0.5B-Instruct; no es un modelo autónomo.
- Idiomas: solo inglés y tailandés; el rendimiento en castellano no está garantizado ni evaluado.
- Riesgo de alucinación: al ser un modelo de 0,5B de parámetros, la precisión de los argumentos generados en JSON puede degradarse fuera de la ventana de entrenamiento.
- Ámbito funcional reducido: orientado a tool calling; no se documenta capacidad de razonamiento complejo, matemáticas, codigo general ni visión.
- Licencia Apache-2.0: permite uso comercial y modificación, siempre con atribución y conservando los avisos de licencia; no se documentan restricciones extras.
- No hay datos publicados de cuantización, contexto efectivo en la ficha ni tests de seguridad o de sesgos, lo que limita la evaluación para producción sin validación propia.

## Enlaces

- [Pagina en Hugging Face del modelo](https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v2)
- [Modelo base sakthai-context-0.5b-tools](https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools)
- [SakThai Leaderboard (Space)](https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard)
- [sakthai-context-0.5b-tools-sft-v8 (recomendado)](https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8)
- [sakthai-context-0.5b-merged-v8](https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8)
- [sakthai-context-0.5b-tools-sft-v10](https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v10)
- [sakthai-context-0.5b-merged-v9](https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v9)
- [sakthai-context-1.5b-tools-sft-v7](https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7)
- [sakthai-context-3b-merged-v8.1](https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1)
- [Perfil del autor Nanthasit](https://huggingface.co/Nanthasit)
- [Repositorio TRL](https://github.com/huggingface/trl)
