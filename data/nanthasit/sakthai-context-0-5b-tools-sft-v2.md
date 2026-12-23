# Nanthasit/sakthai-context-0.5b-tools-sft-v2

## Resumen

SakThai Context 0.5B Tools SFT v2 es un adaptador LoRA de 0,5B parámetros especializado en tool calling y function calling, desarrollado por Nanthasit (House of Sak) sobre el modelo base Nanthasit/sakthai-context-0.5b-tools, que a su vez deriva de Qwen2.5-0.5B-Instruct. El modelo está entrenado con TRL SFTTrainer mediante supervisión fina (SFT) para generar invocaciones de herramientas en formato JSON de forma precisa en entornos de recursos limitados.

Su relevancia radica en su orientación a dispositivos edge (Raspberry Pi 5, móviles, CPU sin GPU) y en su soporte bilingüe inglés-tailandés, una combinación poco común en modelos de tool calling de este tamaño. No obstante, la model card lo marca explícitamente como **DEPRECATED / superseded**: existen versiones posteriores (sft-v8, sft-v10, merged-v8, merged-v9) que lo sustituyen dentro de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-0.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5B (modelo base); tamaño del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) y tailandes (th) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Nanthasit/sakthai-context-0.5b-tools, que a su vez se basa en Qwen2.5-0.5B-Instruct. La arquitectura subyacente es un transformer decoder-only de 0,5B parámetros con la tokenización y el chat template de Qwen2.5. El adaptador se carga mediante `AutoPeftModelForCausalLM` de la librería PEFT, por lo que requiere el modelo base para la inferencia.

El entrenamiento se realizó con TRL SFTTrainer (supervised fine-tuning) centrado en la generación de llamadas a herramientas en JSON y la invocación estructurada de funciones. No se proporcionan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card menciona el uso de `apply_chat_template` con el parámetro `tools`, lo que implica que el formato de entrenamiento sigue la convención de chat template de Qwen2.5 para herramientas.

## Capacidades

- Generación de texto conversacional en inglés y tailandés.
- Tool calling y function calling: genera invocaciones estructuradas en JSON a partir de definiciones de herramientas pasadas en el chat template.
- Soporte de agentes de un solo paso: el modelo está orientado a la selección y parametrización de herramientas, no se documenta razonamiento multi-paso explícito.
- Integración con el ecosistema Transformers/PEFT mediante `apply_chat_template` y `AutoPeftModelForCausalLM`.
- Ejecución en entornos edge sin GPU (CPU, Raspberry Pi 5, dispositivos móviles).
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistentes de voz o chat en dispositivos edge: el modelo cabe en torno a 1 GB en cuantización de 4 bits y puede ejecutarse en Raspberry Pi 5 o móviles para resolver consultas que requieran invocar APIs (clima, calendario, búsqueda), con latencia baja gracias a sus 0,5B parámetros.
- Automatización de hogar inteligente: interpretar órdenes en inglés o tailandés y traducirlas a llamadas JSON a herramientas de control (luces, termostatos, cámaras) en un hub local sin conexión a la nube.
- Agentes de atención al cliente en tailandés: gestionar consultas de primer nivel que requieran consultar estado de pedidos o abrir tickets mediante function calling, desplegado en servidores de bajo coste.
- Pipelines de extracción estructurada: convertir texto libre en llamadas a funciones con parámetros tipados para alimentar bases de datos o servicios internos, aprovechando el formato JSON del SFT.
- Prototipado de agentes en investigación: servir como modelo de referencia ligero para evaluar estrategias de tool calling (paralelismo, selección de herramientas) antes de escalar a modelos mayores de la familia SakThai o a alternativas de 3B.
- Enrutamiento de intenciones en sistemas multi-agente: clasificar la petición del usuario y emitir la llamada a la herramienta o sub-agente adecuado en arquitecturas de orquestación con presupuesto de cómputo reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos para este adaptador en la información disponible. La model card incluye una tabla comparativa de la familia SakThai con la métrica BFCL v3 Non-Live AST (1.240 filas externas) y bench-v2, pero la fila correspondiente a este modelo (sft-v2) no aparece en la tabla proporcionada; sí aparecen versiones posteriores:

| Modelo | Tamaño | Tipo | BFCL v3 AST | bench-v2 selection | bench-v2 strict |
|---|---|---|---|---|---|
| sakthai-context-3b-merged-v6 | 3B | Pesos completos | 77,3% | 89,4% | 34,0% |
| sakthai-context-3b-tools-sft-v6 | 3B | Adaptador LoRA | 77,3% | 89,4% | 34,0% |
| sakthai-context-3b-merged-v3 | 3B | Pesos completos | 74,3% | 88,6% | 34,7% |
| sakthai-context-3b-merged-v4 | 3B | Pesos completos | 73,8% | 90,6% | 34,3% |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6% | 84,4% | no disponible |
| sakthai-context-0.5b-tools-sft-v2 (este modelo) | 0,5B | Adaptador LoRA | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1 GB en cuantización de 4 bits (dato indicado para el modelo 0.5b-merged-v8 de la misma familia); en bfloat16 el modelo base de 0,5B ocupa aproximadamente 1 GB de pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: cualquier GPU consumer con 2 GB o más de VRAM es suficiente; también funciona en CPU. No se requieren A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier RTX o integrada moderna con al menos 2 GB de VRAM.
- Opciones de despliegue: Transformers + PEFT (flujo documentado en la model card con `AutoPeftModelForCausalLM`); el despliegue con vLLM, llama.cpp, Ollama o TGI no está documentado para este adaptador. Para llama.cpp/Ollama habría que usar una versión merged (pesos completos) de la familia, no este adaptador.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño | Tipo | Contexto | BFCL v3 AST | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sakthai-context-0.5b-tools-sft-v2 (este) | 0,5B | LoRA adapter | no disponible | no disponible | Apache-2.0 | HF, 213 descargas, DEPRECATED |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | no disponible | 47,6% | Apache-2.0 | HF, recomendado en la familia |
| sakthai-context-0.5b-tools-sft-v10 | 0,5B | LoRA adapter | no disponible | no disponible | Apache-2.0 | HF, versión más reciente (2026-12-21) |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | LoRA adapter | no disponible | 65,6% | Apache-2.0 | HF, recomendado en 1.5B |

Dentro de la propia familia SakThai, este adaptador ha sido sustituido por versiones posteriores con mejores prestaciones documentadas. No se dispone de datos de modelos comparables fuera de la familia en la información proporcionada.

## Limitaciones y advertencias

- Modelo marcado como DEPRECATED en su propia model card: se recomienda usar sakthai-context-0.5b-tools-sft-v8, sakthai-context-0.5b-tools-sft-v10 o sakthai-context-0.5b-merged-v9 en su lugar.
- Al ser un adaptador LoRA, no es autónomo: requiere cargar el modelo base Nanthasit/sakthai-context-0.5b-tools, lo que añade una dependencia y complejidad de despliegue frente a las versiones merged.
- Tamaño de 0,5B: capacidad limitada de razonamiento, conocimiento factual y manejo de instrucciones complejas; el rendimiento en tool calling de la familia a este tamaño (47,6% BFCL v3 AST en la versión merged-v8) es sensiblemente inferior al de los modelos de 3B (77,3%).
- Riesgo de alucinación en parámetros de herramientas y en la selección de funciones cuando el esquema de herramientas es ambiguo o extenso.
- Idiomas limitados a inglés y tailandés; no se documenta soporte de español ni de otros idiomas.
- Longitud de contexto no documentada en la información disponible; no asumir ventanas largas.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-0.5B-Instruct del que deriva.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v2
- Modelo base: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools
- Perfil del autor: https://huggingface.co/Nanthasit
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Versión recomendada 0.5B merged: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Versión recomendada 0.5B adapter (v10): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v10
- Versión recomendada 0.5B adapter (v8): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Versión recomendada 0.5B merged (v9): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v9
- Flagship 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Balanced 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- TRL (librería de entrenamiento): https://github.com/huggingface/trl
