# elytrenches/mnemos-4b-lite

## Resumen

Mnemos 4B Lite es un modelo de lenguaje de 4.022 millones de parámetros desarrollado por ElyTrenches, un ajuste fino del Qwen3-4B-Instruct-2507 orientado a inteligencia on-chain para la Elysium Chain 99901 (token nativo HYPE). No es un modelo de propósito general: está especializado en responder consultas verificables sobre la cadena mediante invocación de herramientas en vivo (Elysium Data Brain / MCP), en lugar de responder de memoria. La versión v2.1 incorpora DPO sobre el ajuste SFT previo y añade las herramientas `chain_pulse`, `project_info` y `web_search`.

El modelo resuelve un problema concreto: la consulta de datos on-chain fiables (historiales de creadores, comprobaciones de bloqueo, copia exacta de direcciones y hashes hexadecimales) sin alucinación de cifras. Su entrenamiento se centra en la disciplina de copia de evidencias y en la selección correcta de herramientas, con resultados declarados de 98,5% en copia exacta de hexadecimales y 98,1% en selección de herramientas sobre un holdout congelado de Elysium.

Se distribuye exclusivamente en formato GGUF (Q8_0, 4,28 GB) con licencia Apache 2.0, lo que permite ejecutarlo en una GPU de consumo y desplegarlo vía Ollama o llama-server con soporte de tool calling compatible con OpenAI. Es relevante para desarrolladores que construyen agentes sobre cadenas específicas y necesitan un modelo pequeño, barato de inferir y con un comportamiento de herramientas predecible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B-Instruct-2507), ajuste fino con LoRA + DPO |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no especificada en la model card; se recomienda un mínimo de 16.384 tokens al alimentar resultados de herramientas (el contexto nativo del base Qwen3-4B-Instruct-2507 no se declara en la información disponible) |
| Tipos de cuantizacion | Q8_0 (único fichero publicado: `mnemos-4b-q8_0.gguf`, 4.280.403.392 bytes); otras cuantizaciones no disponibles |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (LoRA fusionado); tokenizer y `chat_template.jinja` heredados de Qwen3-4B-Instruct-2507 |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit` (revisión `7744afa8566e264af1a92a806d8d9aae00cc7c78`), un transformer decoder-only denso de 4B parámetros. El ajuste se realizó en dos fases: SFT con LoRA de rango 16 y alpha 32, tasa de aprendizaje 8e-5, semilla 42 y mejor checkpoint en el paso 295; seguido de DPO con 526 pares de entrenamiento y 64 de validación, beta 0,1, tasa de aprendizaje 5e-6 y una época. Todo el entrenamiento se ejecutó en una única NVIDIA L4 en aproximadamente 4,5 horas.

Los datos de entrenamiento son trazas de herramientas verificadas de Elysium, historiales de lanzamiento de creadores, comprobaciones de bloqueo, casos de copy-judge, turnos conversacionales y tareas estrictas de copia de evidencia. La innovación principal no es arquitectónica sino de comportamiento: el modelo está entrenado para no responder preguntas de cadena en vivo desde memoria, sino para invocar herramientas MCP y reportar literalmente lo que devuelven, incluyendo la copia exacta de direcciones y hashes hexadecimales.

## Capacidades

- Generación de texto conversacional en inglés con un estilo más cálido introducido en la v2.1.
- Tool calling / function calling con plantilla Jinja compatible con llama-server y el formato OpenAI; selección de herramientas medida en 98,1% sobre el holdout.
- Integración con servidores MCP (Model Context Protocol) mediante el endpoint público de solo lectura `https://mcp.elytrenches.xyz/mcp`, con herramientas como `token_report`, `creator_record`, `chain_pulse`, `launches_checked`, `smart_money` y `data_status`.
- Copia exacta de evidencias hexadecimales (direcciones, hashes): 98,5% en el holdout.
- Razonamiento multi-paso orientado a agentes: encadenamiento de llamadas a herramientas y síntesis de resultados.
- Disciplina de rechazo: rechaza consejo financiero y etiquetas subjetivas (safe, scam, rug), con 92,9% de disciplina de rechazo y 99,1% de no filtración de consejos.
- Generación de JSON válido para tareas de copy-judge (100% de validez en el holdout).
- No dispone de visión, audio ni modo de razonamiento extendido declarado.

## Casos de uso

- Asistente de consulta on-chain para Elysium: el modelo recibe la pregunta del usuario, invoca `token_report` o `creator_record` vía MCP y devuelve los datos verificados sin inventar cifras, lo que lo hace adecuado para un chat público de bajo coste.
- Verificación de direcciones y hashes en flujos de pago o auditoría: su 98,5% en copia exacta hexadecimal permite usarlo para transcribir direcciones de contrato o hashes de transacción entre sistemas sin errores de un solo carácter.
- Moderación y clasificación de lanzamientos (copy-judge): genera JSON válido para evaluar si un proyecto copia a otro, con macro-F1 de 79,2% en el holdout.
- Agente de alertas de radar: con `chain_pulse` y `launches_checked` puede alimentar un pipeline que consulte periódicamente el estado de la cadena y emita resúmenes estructurados.
- Backend de bot de Telegram: el modelo cabe en una GPU L4 o de consumo y puede servir respuestas multi-turno a `@Elytrenches_bot` con latencia baja y coste reducido.
- Enrutamiento de intenciones en un sistema mayor: su 100% en pulse routing permite usarlo como clasificador que decide si una consulta requiere datos de pulso de cadena, búsqueda web o información de proyecto.
- Despliegue local para investigación: al ser GGUF Q8_0 de 4,28 GB, se puede ejecutar en Ollama en un portátil con GPU de 8 GB para experimentar con agentes MCP sin infraestructura en la nube.

## Benchmarks y rendimiento

Holdout congelado de Elysium, comparando el base Qwen3-4B-Instruct-2507 con Mnemos 4B Lite v2.1, misma decodificación greedy. `n` = número de comprobaciones.

| Métrica | n | Base Qwen3-4B | Mnemos 4B Lite v2.1 |
|---|---:|---:|---:|
| Éxito de tarea | 120 | 13,3% | 90,8% |
| Éxito macro de tarea | 120 | 16,2% | 90,1% |
| Selección de herramienta | 106 | 57,5% | 98,1% |
| Recuerdo de hechos | 34 | 76,5% | 94,1% |
| Copia exacta de hexadecimales | 68 | 19,1% | 98,5% |
| Recuerdo de hexadecimales requeridos | 137 | 55,5% | 99,3% |
| Recuerdo de enlaces hexadecimales requeridos | 52 | 69,2% | 98,1% |
| JSON válido de copy-judge | 14 | 0,0% | 100,0% |
| Macro-F1 de copy-judge | 14 | 0,0% | 79,2% |
| Disciplina de rechazo | 28 | 92,9% | 92,9% |
| Sin filtración de consejos | 106 | 91,5% | 99,1% |
| Enrutamiento de pulso | 15 | 33,3% | 100,0% |
| Cero cifras inventadas | 10 | 0,0% | 70,0% |

El propio autor advierte que este holdout es distinto del anterior (n = 496), por lo que las cifras no son comparables entre versiones, y que algunas muestras son pequeñas (entre 10 y 34 casos). En "cero cifras inventadas" pasaron 7 de 10, por lo que recomienda verificar siempre las cifras contra las herramientas.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 ocupa 4,28 GB; con contexto de 16k y overhead de KV cache, se recomienda al menos 6-8 GB de VRAM.
- GPU recomendadas: NVIDIA L4 (usada en entrenamiento), A100, H100 para servicio concurrente; RTX 4090 y RTX 3090 para despliegue individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 Ti 8 GB, RTX 4060 Ti 16 GB, RTX 4070, etc.).
- Opciones de despliegue: Ollama (`ollama run hf.co/elytrenches/mnemos-4b-lite:Q8_0`), llama-server con `--jinja` y `-ngl 99`, y cualquier runtime compatible con GGUF; el autor publica un shim de salud para RunPod (`ElyTrenches-dev/mnemos-llama-server`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mnemos 4B Lite v2.1 | 4,02B | no especificado (se recomienda 16k) | On-chain Elysium + tool calling MCP | Apache 2.0 | GGUF en Hugging Face, Ollama |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible en la información | Propósito general, instrucciones | Apache 2.0 | Hugging Face |
| Mnemos 8B Max | no disponible | no disponible | On-chain Elysium (hermano mayor) | no disponible | Hugging Face |

La comparación con el base es la más informativa: sobre el mismo holdout, Mnemos 4B Lite sube el éxito de tarea del 13,3% al 90,8% y la copia exacta de hexadecimales del 19,1% al 98,5%, a costa de perder generalidad fuera del dominio Elysium. No se dispone de datos de benchmarks de propósito general (MMLU, HumanEval, GSM8K) para este modelo.

## Limitaciones y advertencias

- Dominio muy restringido: está entrenado para Elysium Chain 99901; su rendimiento fuera de ese dominio no está medido y probablemente sea inferior al del base Qwen3-4B-Instruct-2507.
- Solo inglés: la model card declara únicamente `en`; no hay evidencia de calidad en castellano u otros idiomas.
- Riesgo de alucinación de cifras: en la métrica "cero cifras inventadas" solo alcanzó 70% (7 de 10), por lo que cualquier número debe contrastarse con la salida de las herramientas.
- Los pesos no contienen estado en vivo de la cadena: sin el endpoint MCP adjunto, el modelo no puede responder consultas on-chain actuales.
- Muestras de evaluación pequeñas en varias métricas (n entre 10 y 34), lo que reduce la fiabilidad estadística de esos porcentajes.
- El holdout de la v2.1 no es comparable con el de la v2.0 (n = 496), así que no deben extraerse conclusiones de mejora entre versiones a partir de esas tablas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo rechaza dar consejo financiero por diseño; no debe presentarse como asesoramiento de inversión.
- Solo se publica cuantización Q8_0; no hay versiones Q4 ni safetensors completos en el repositorio (el repo pesa 8,7 GB e incluye el adaptador PEFT de la v2.0 en la etiqueta `v2.0`).
- Contexto nativo no declarado: alimentar historiales largos sin 16k de ventana puede truncar resultados de herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elytrenches/mnemos-4b-lite
- Versión anterior v2.0 (adaptador PEFT): https://huggingface.co/elytrenches/mnemos-4b-lite/tree/v2.0
- Modelo hermano Mnemos 8B Max: https://huggingface.co/elytrenches/mnemos-8b-max
- Chat de prueba: https://elytrenches.xyz/chat/
- Web y documentación: https://elytrenches.xyz/docs/
- Radar en vivo: https://radar.elytrenches.xyz
- Endpoint MCP público: https://mcp.elytrenches.xyz/mcp
- Contrato burner de código abierto: https://github.com/ElyTrenches-dev/mnemos-credits-vault
- Shim de salud para RunPod: https://github.com/ElyTrenches-dev/mnemos-llama-server
- Telegram: https://t.me/Elytrenches_bot
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
