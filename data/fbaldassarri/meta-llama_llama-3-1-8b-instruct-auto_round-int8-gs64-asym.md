# fbaldassarri/meta-llama_Llama-3.1-8B-Instruct-auto_round-int8-gs64-asym

## Resumen

Este repositorio contiene una versión cuantizada a INT8 del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por el usuario fbaldassarri. No se trata de un modelo nuevo, sino de un artefacto de compresión derivado del modelo instruct de Meta, orientado a inferencia eficiente en hardware Intel. La cuantización se ha realizado con Intel AutoRound v0.16.1, empleando el algoritmo SignRound en modo weights-only quantization (WoQ), 8 bits, tamaño de grupo 64 y esquema asimétrico.

El objetivo es reducir la huella de memoria del Llama 3.1 8B Instruct (originalmente en bfloat16) para ejecutarlo en CPU Intel, iGPU Arc mediante intel-extension-for-pytorch y NPU AI Boost de la serie Core Ultra mediante OpenVINO. El repositorio incluye la receta de replicación completa, las condiciones reales de ejecución y telemetría de pérdida por bloque.

La relevancia de este artefacto es acotada: se publicó con fecha futura (diciembre de 2026), registra cero descargas y cero likes, y la model card está mayoritariamente en inglés con datos de calidad incompletos (las pérdidas reportadas aparecen a cero). Debe tratarse como un experimento de cuantización reproducible más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantizado INT8 |
| Parametros totales | 2.932.084.736 (según safetensors del repo cuantizado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Llama 3.1 soporta 128K, pero no se confirma aquí) |
| Tipos de cuantizacion | INT8, weights-only (WoQ), group_size 64, asimétrica (sym: false), método AutoRound/SignRound |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (formato auto_round), librería transformers |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.1 8B Instruct, un transformer decoder-only denso de Meta. Sobre él se aplica una cuantización post-entrenamiento de solo pesos (weights-only quantization) con Intel AutoRound v0.16.1, que utiliza el algoritmo SignRound con optimización SignSGD para ajustar los parámetros de cuantización. La calibración se ejecutó en CPU con 128 muestras, 200 iteraciones, longitud de secuencia 512 y batch de 4, cargando el modelo en torch.bfloat16.

La model card reporta una duración de cuantización de 33.781,4 segundos (unas 563 minutos). La telemetría de pérdida por bloque (32 bloques) muestra valores de pérdida inicial y final a 0.00000, con factores de mejora medios de 1,3× y máximos de 1,6× en el bloque 31; estos datos son internamente inconsistentes (pérdidas nulas) y no permiten validar la calidad de la cuantización. No se documentan datos de entrenamiento adicionales, RLHF ni DPO propios de este artefacto; hereda el entrenamiento del modelo base de Meta.

## Capacidades

- Generación de texto conversacional en modo instruct/chat mediante plantilla de chat integrada.
- Razonamiento general y respuesta a instrucciones, heredado de Llama 3.1 8B Instruct.
- Generación de código y tareas de matemáticas básicas, según las capacidades del modelo base.
- Soporte multilingüe declarado para ocho idiomas: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés.
- Tool calling y function calling: no confirmado explícitamente en la información disponible, aunque el modelo base Llama 3.1 lo soporta.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en este artefacto.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Despliegue en CPU Intel para prototipos de chat: el formato INT8 con AutoRound está pensado para ejecutarse vía intel-extension-for-pytorch en servidores sin GPU, reduciendo el coste de infraestructura en entornos de desarrollo.
- Inferencia en iGPU Intel Arc (por ejemplo Core Ultra 185H): la model card menciona aceleración XPU, lo que permite ejecutar el modelo en portátiles y equipos compactos con gráficos integrados.
- Ejecución en NPU AI Boost de la serie Core Ultra mediante OpenVINO: útil para asistentes locales de baja latencia en estaciones de trabajo Intel.
- Reproducción de experimentos de cuantización: la receta con auto-round-pipeline y el script standalone permiten replicar exactamente el artefacto para investigación sobre compresión de modelos.
- Evaluación comparativa de calidad INT8 frente a bfloat16: sirve como referencia para medir la degradación introducida por AutoRound en tareas de generación conversacional.
- Asistente de documentación técnica offline: al heredar el multilingüismo del modelo base, puede resumir y responder preguntas sobre textos en varios idiomas en entornos aislados.
- Generación de respuestas en atención al cliente de bajo volumen: adecuado para despliegues pequeños donde no se justifica una GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye telemetría de pérdida de reconstrucción por bloque durante la cuantización, con valores nulos que no constituyen una evaluación de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 11,5 GB en safetensors INT8, por lo que se requiere al menos esa cantidad de memoria (RAM o VRAM) para cargar los pesos.
- GPU recomendadas: no se especifican GPU dedicadas; el artefacto está orientado a CPU Intel, iGPU Arc (intel-extension-for-pytorch) y NPU AI Boost (OpenVINO).
- Cabe en consumer GPU: no confirmado; el tamaño de 11,5 GB excede la VRAM de muchas GPU de consumo, aunque podría caber en modelos con 16 GB o más si el runtime lo soporta.
- Opciones de despliegue: transformers con device_map="auto", intel-extension-for-pytorch, OpenVINO, text-generation-inference (tag presente). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/Llama-3.1-8B-Instruct-auto_round-int8-gs64-asym | 2.932.084.736 (INT8) | no disponible | INT8 WoQ, gs64 asimétrica | llama3.1 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.1-8B-Instruct (base) | 8B (bf16) | 128K (según Meta) | sin cuantizar | llama3.1 | Hugging Face, ampliamente usado |
| Otras cuantizaciones INT8 de Llama 3.1 8B Instruct | ~8B | 128K (heredado) | INT8 (GPTQ, AutoRound, etc.) | llama3.1 | Múltiples repositorios en Hugging Face |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de rendimiento de este artefacto frente a alternativas.

## Limitaciones y advertencias

- Artefacto con cero descargas y cero likes, publicado con fecha futura (diciembre de 2026): no hay evidencia de uso ni validación por la comunidad.
- La telemetría de calidad reporta pérdidas a 0.00000, lo que sugiere un fallo de registro o de cálculo; no es posible verificar la fidelidad de la cuantización.
- El modelo base Llama 3.1 puede alucinar y presenta sesgos heredados de sus datos de entrenamiento; la cuantización puede amplificar la degradación en tareas sensibles.
- Licencia llama3.1: el uso comercial está sujeto a la Llama 3.1 Community License, con restricciones de atribución y límites de usuarios mensuales para ciertos despliegues.
- El contexto efectivo no se documenta en este artefacto; no asumir los 128K del modelo base sin verificación.
- La model card está en inglés y la información sobre tool calling, agentes y modo thinking no está confirmada.
- El repositorio incluye enlaces a un dominio de replicación (git.epicdynamic.com) no verificado; tratar con cautela antes de ejecutar scripts de instalación.
- No se han publicado benchmarks que permitan comparar la calidad INT8 frente al modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/fbaldassarri/meta-llama_Llama-3.1-8B-Instruct-auto_round-int8-gs64-asym
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Intel AutoRound: https://github.com/intel/auto-round
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Pipeline de replicación: https://git.epicdynamic.com/auto-round-pipeline
