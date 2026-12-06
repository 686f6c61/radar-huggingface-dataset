# fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-DPO-auto_round-int8-gs128-asym

## Resumen

Este repositorio contiene una versión cuantizada a INT8 del modelo allenai/Llama-3.1-Tulu-3-8B-DPO, un modelo de lenguaje conversacional de 8 mil millones de parámetros desarrollado originalmente por el Allen Institute for AI (AI2). La cuantización ha sido realizada por el usuario fbaldassarri utilizando Intel AutoRound v0.16.1, una técnica de cuantización de solo pesos (weight-only quantization, WoQ) basada en el algoritmo SignRound con ajuste por SignSGD. El objetivo es reducir el espacio en disco y los requisitos de memoria para facilitar la inferencia en hardware Intel, incluyendo CPU, iGPU Arc y NPU de la serie Core Ultra.

El modelo base, Tulu 3 8B DPO, es un ajuste fino de Llama 3.1 8B orientado a instrucciones y conversación, entrenado con un pipeline que combina supervisión, preferencias y RLHF. Esta variante INT8 mantiene la misma arquitectura transformer causal y el mismo tokenizador, pero almacena los pesos en 8 bits con un tamaño de grupo de 128 y cuantización asimétrica, lo que reduce el peso del repositorio a 11,4 GB.

La relevancia de esta ficha radica en que documenta un artefacto de cuantización reproducible, con telemetría de calidad por bloque y una receta de replicación completa. Está pensado para desarrolladores que necesiten desplegar un modelo de 8B en entornos con recursos limitados, especialmente sobre hardware Intel, sin renunciar a las capacidades conversacionales del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Llama 3.1), decodificador autorregresivo |
| Parametros totales | 2.863.992.832 (según safetensors; el modelo base declara 8B nominales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3.1 soporta 128K, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | INT8, group size 128, asimétrica, weight-only (WoQ), método SignRound de AutoRound |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato auto_round), compatible con transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de tipo Llama 3.1 con 8 mil millones de parámetros nominales, ajustado por AI2 mediante el pipeline Tulu 3, que incluye ajuste supervisado, optimización de preferencias (DPO) y posiblemente RLHF con recompensas verificables. Esta variante concreta no ha sido reentrenada: es una cuantización post-entrenamiento de solo pesos. El proceso de cuantización utilizó Intel AutoRound v0.16.1 con 128 muestras de calibración, 200 iteraciones de ajuste, longitud de secuencia 512 y batch size 4, ejecutado en CPU durante aproximadamente 400 minutos. La telemetría por bloque muestra factores de mejora de hasta 1,98× en el bloque 0 y 1,60× en el bloque 31, lo que indica que el ajuste SignSGD redujo la pérdida de reconstrucción respecto a la cuantización round-to-nearest inicial.

La innovación técnica principal es el uso del algoritmo SignRound de AutoRound, que ajusta los pesos cuantizados mediante gradientes de signo para minimizar la pérdida de reconstrucción por bloque. La cuantización asimétrica con grupo de 128 permite una mejor representación de distribuciones de pesos con sesgo, a costa de almacenar escalas y puntos cero por grupo. El resultado es un checkpoint INT8 que puede cargarse con transformers y ejecutarse en CPU Intel, iGPU Arc o NPU mediante intel-extension-for-pytorch u OpenVINO.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, usando la plantilla de chat integrada del modelo base.
- Razonamiento de instrucciones y seguimiento de directrices, heredado del ajuste DPO del modelo Tulu 3.
- Generación de código y respuesta a preguntas técnicas, siempre que el modelo base las soporte.
- Capacidades multilingües limitadas: la model card declara únicamente inglés.
- No se documenta soporte explícito de tool calling ni function calling en esta ficha.
- No se documenta modo de razonamiento extendido (thinking mode), visión ni audio.
- Inferencia optimizada para hardware Intel: CPU, iGPU Arc (vía intel-extension-for-pytorch) y NPU AI Boost (vía OpenVINO).

## Casos de uso

- Asistente conversacional en local para desarrolladores: el modelo puede gestionarse con transformers y la plantilla de chat, ejecutándose en CPU Intel sin GPU dedicada, lo que lo hace adecuado para prototipos y entornos de escritorio.
- Despliegue en portátiles con Intel Core Ultra: gracias a la cuantización INT8 y al soporte de NPU vía OpenVINO, se puede ejecutar un modelo de 8B en un portátil con recursos moderados, útil para asistentes de productividad offline.
- Generación de documentación técnica en inglés: el modelo base Tulu 3 está ajustado para seguir instrucciones, por lo que puede redactar borradores de documentación, resúmenes y explicaciones a partir de contexto proporcionado.
- Evaluación de cuantizaciones: este repositorio sirve como artefacto de referencia para comparar la calidad de INT8 AutoRound frente a otros esquemas (GPTQ, AWQ, GGUF) sobre el mismo modelo base, usando la telemetría de pérdida por bloque incluida.
- Investigación en eficiencia de inferencia: permite medir latencia y throughput en CPU, iGPU y NPU Intel con un checkpoint reproducible, gracias a la receta de cuantización documentada paso a paso.
- Chatbot de soporte interno en inglés: para equipos que ya operan infraestructura Intel y necesitan un modelo conversacional con licencia Apache 2.0, sin dependencia de GPU NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye telemetría de pérdida de reconstrucción por bloque durante la cuantización (factores de mejora de 1,3× a 1,98×), que no equivale a métricas de calidad de tarea como MMLU o HumanEval.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser INT8 con pesos de aproximadamente 11,4 GB en repositorio, se necesita alrededor de 8-10 GB de memoria para los pesos, más overhead de activaciones y KV cache. En CPU, se requiere RAM suficiente para alojar el modelo completo.
- GPU recomendadas: el artefacto está optimizado para hardware Intel (CPU, iGPU Arc, NPU Core Ultra). No se documenta soporte específico para A100, H100 o RTX 4090, aunque al ser un checkpoint transformers podría cargarse en GPU con los ajustes adecuados.
- Cabe en GPU consumer: no confirmado en la información proporcionada; el foco del autor es Intel CPU/iGPU/NPU.
- Opciones de despliegue: transformers con device_map="auto"; intel-extension-for-pytorch para CPU e iGPU Arc; OpenVINO para NPU AI Boost. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-DPO-auto_round-int8-gs128-asym | 2,86B en safetensors (8B nominales) | No disponible | INT8 AutoRound, gs128 asimétrica | Apache 2.0 | Hugging Face |
| allenai/Llama-3.1-Tulu-3-8B-DPO (base) | 8B | No disponible en esta ficha | BF16 original | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GPTQ, AWQ, GGUF) | 8B nominales | Depende del esquema | 4/8 bits | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización INT8 puede introducir degradación en tareas sensibles a precisión, aunque la telemetría de AutoRound muestra mejoras de reconstrucción; no se han publicado evaluaciones de calidad downstream.
- El modelo solo declara soporte de inglés, por lo que su uso en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje de 8B, especialmente en dominios especializados.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base y de los datos de entrenamiento originales de Tulu 3.
- El artefacto está optimizado para hardware Intel; su rendimiento en GPU NVIDIA/AMD no está documentado y podría requerir conversiones adicionales.
- El campo "inference: false" en los metadatos de la model card sugiere que el autor no garantiza la inferencia directa sin configuración adicional.
- No se documentan sesgos específicos; se heredan los del modelo base Llama 3.1 y del dataset Tulu 3.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-DPO-auto_round-int8-gs128-asym
- Modelo base: https://huggingface.co/allenai/Llama-3.1-Tulu-3-8B-DPO
- Intel AutoRound (GitHub): https://github.com/intel/auto-round
- Auto-round-pipeline: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
