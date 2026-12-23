# EmpireNeelYT2/Zyxo-0.1-1B-Instructer

## Resumen

Zyxo 0.1 (1B Instructer) es un modelo de lenguaje conversacional de 1.235.814.432 parámetros derivado de `unsloth/Llama-3.2-1B-Instruct` mediante un ajuste LoRA que el autor describe como `balanced-lora`. Lo publica el usuario EmpireNeelYT2 en Hugging Face y se distribuye en formato GGUF, en una unica cuantizacion Q4_K_M, con un tamano de repositorio de 0,8 GB. El modelo se presenta como un asistente conversacional ligero orientado a ejecucion local en Termux o Linux con `llama-cli`.

Su relevancia es limitada: se trata de un derivado comunitario de un modelo base pequeno (Llama 3.2 1B), sin documentacion tecnica sobre el dataset de ajuste, sin evaluaciones publicadas y con cero descargas y cero likes en el momento de redactar esta ficha. Su interes practico reside en que hereda la arquitectura, el tokenizador y la licencia Llama 3.2 del modelo original, lo que permite ejecutarlo en hardware muy modesto (incluso movil via Termux) siempre que se acepten las condiciones de la licencia.

La ficha se basa unicamente en los metadatos del Hub y la model card proporcionada; cualquier dato no presente en esa informacion se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 1B Instruct; detalles de capas no disponibles) |
| Parametros totales | 1.235.814.432 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `-c 2048` |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada, en GGUF) |
| Idiomas soportados | no disponibles (el modelo base Llama 3.2 declara soporte multilingue oficial, pero esta ficha no lo verifica para el derivado) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Llama-3.2-1B-Instruct`, un transformer decoder-only denso de 1.235.814.432 parametros. Sobre esa base, el autor aplica un ajuste LoRA que denomina `balanced-lora` y publica el resultado unicamente como GGUF cuantizado a Q4_K_M. No se especifica el rango del LoRA, el numero de pasos, la tasa de aprendizaje, el dataset de ajuste ni si hubo etapas de RLHF o DPO adicionales.

Tampoco se documenta ninguna innovacion tecnica propia: no hay menciones a decodificacion especulativa, atencion lineal, mezcla de expertos ni cambios en el tokenizador. La unica modificacion verificable respecto al modelo base es el ajuste LoRA y la conversion a GGUF. El modelo base Llama 3.2 1B emplea atencion con RoPE, activacion SwiGLU y normalizacion RMSNorm, pero estos detalles no se confirman explicitamente en la documentacion del derivado.

## Capacidades

- Generacion de texto conversacional en formato chat, segun la etiqueta `conversational` del Hub y el ejemplo de la model card ("Who are you?").
- Razonamiento basico y respuesta a instrucciones, heredados del ajuste instruct del modelo base; no hay evaluaciones que lo cuantifiquen.
- Generacion de codigo y matematicas: capacidad esperable por herencia de Llama 3.2 1B Instruct, pero no verificada en este derivado.
- Soporte de tool calling / function calling: no documentado para este derivado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas en la model card; el campo de idiomas del Hub aparece vacio.
- Capacidades especiales (modo thinking, vision, audio): no disponibles. Llama 3.2 1B es un modelo solo texto, por lo que no se espera vision.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse mediante la infraestructura de inferencia de Hugging Face.

## Casos de uso

- Asistente conversacional local en dispositivos moviles: el modelo cabe en 0,8 GB en Q4_K_M y la model card documenta su ejecucion en Termux con `llama-cli`, lo que permite prototipos de chatbot sin GPU ni conexion a la nube.
- Pruebas de concepto de ajuste LoRA: al ser un derivado de Llama 3.2 1B con licencia abierta para investigacion, sirve como ejemplo de pipeline Unsloth + conversion a GGUF para desarrolladores que quieran replicar el flujo.
- Generacion de texto offline en entornos con recursos restringidos (Raspberry Pi, mini-PC, moviles): con 1,2B parametros en Q4_K_M la huella de memoria es inferior a 1 GB, adecuada para demos embebidas.
- Clasificacion y etiquetado de texto sencillo en lotes pequenos: el modelo puede usarse con prompts cerrados para tareas de extraccion o resumen corto, aunque sin garantias de calidad medibles.
- Evaluacion comparativa de derivados comunitarios: util como caso de estudio de como un ajuste LoRA sin documentar afecta al comportamiento respecto al modelo base.
- Servicio de chat de bajo coste via endpoints compatibles: el tag `endpoints_compatible` permite desplegarlo en infraestructura gestionada para pruebas internas con trafico reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ningun otro conjunto, y el Hub no registra descargas ni likes que permitan inferir uso o calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en Q4_K_M (el archivo GGUF ocupa aproximadamente 0,8 GB); con overhead de contexto de 2048 tokens, el consumo tipico ronda 1-1,5 GB de RAM.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en CPU y dispositivos ARM.
- Opciones de despliegue: `llama.cpp` / `llama-cli` (documentado en la model card), Ollama, llama-cpp-python, servidores compatibles con GGUF y endpoints de Hugging Face (tag `endpoints_compatible`). vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput estimados: no disponibles. La model card sugiere `-t 4` hilos y `-n 64` tokens de generacion como ejemplo en Termux, pero no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zyxo 0.1 1B Instructer | 1,24B | no disponible (ejemplo con 2048) | no disponible | llama3.2 | GGUF Q4_K_M |
| Llama 3.2 1B Instruct (base) | 1,24B | 128K tokens (segun documentacion oficial de Meta) | Si, publicado por Meta | llama3.2 | safetensors y GGUF |
| Qwen2.5 1.5B Instruct | 1,54B | 32K tokens | Si, publicado por Alibaba | Apache 2.0 | safetensors y GGUF |
| Gemma 2 2B Instruct | 2,6B | 8K tokens | Si, publicado por Google | Gemma Terms of Use | safetensors y GGUF |

El derivado Zyxo no aporta mejoras documentadas frente a su modelo base y carece de evaluaciones, por lo que en terminos practicos el modelo base Llama 3.2 1B Instruct o alternativas como Qwen2.5 1.5B ofrecen mayor trazabilidad y soporte. Los datos de contexto y rendimiento de los modelos comparados provienen de su documentacion oficial y no se han verificado en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al heredar el modelo base Llama 3.2 1B, es esperable que arrastre sesgos del dataset de preentrenamiento de Meta, pero el autor no los analiza.
- Riesgo de alucinacion: alto, coherente con un modelo de 1,2B parametros sin evaluaciones de fidelidad; no hay datos que lo cuantifiquen.
- Limitaciones de contexto o idioma: la model card no declara ventana de contexto ni idiomas soportados; el ejemplo usa 2048 tokens, muy por debajo del contexto nativo de Llama 3.2 1B.
- Restricciones de licencia: la licencia llama3.2 (Llama 3.2 Community License) impone condiciones de uso comercial, atribucion y politicas de uso aceptable; no es una licencia permisiva tipo Apache 2.0.
- Caveats para produccion: cero descargas y cero likes, autor sin historial verificable, ausencia total de documentacion del ajuste LoRA (dataset, hiperparametros, evaluacion) y una unica cuantizacion publicada. No se recomienda su uso en produccion sin evaluacion propia.
- El modelo se distribuye solo en GGUF Q4_K_M; no hay pesos en safetensors para reentrenar o re-cuantizar a otras precisiones desde este repositorio.
- La fecha de creacion y actualizacion registrada en el Hub (2026-12-23) es posterior a la fecha de esta ficha y puede indicar metadatos anomalos o de prueba.

## Enlaces

- Hugging Face: https://huggingface.co/EmpireNeelYT2/Zyxo-0.1-1B-Instructer
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Sitio web del autor: https://zyxobot.top
- Descarga directa del GGUF: https://huggingface.co/EmpireNeelYT2/Zyxo-0.1-1B-Instructer/resolve/main/Zyxo-0.1-1B-Instructer-Q4_K_M.gguf
