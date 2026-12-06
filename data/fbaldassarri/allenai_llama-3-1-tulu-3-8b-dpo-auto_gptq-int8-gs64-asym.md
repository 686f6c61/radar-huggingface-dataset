# fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-DPO-auto_gptq-int8-gs64-asym

## Resumen

Esta ficha describe una cuantización INT8 del modelo allenai/Llama-3.1-Tulu-3-8B-DPO, publicada por el usuario fbaldassarri. Se trata de un artefacto derivado, no de un modelo original: el modelo base es la variante Tulu 3 8B DPO de Ai2, un ajuste fino de Llama 3.1 8B orientado a instrucciones y conversación mediante aprendizaje por preferencias. La cuantización se ha realizado con Intel AutoRound v0.16.1 en formato AutoGPTQ, con 8 bits, tamaño de grupo 64 y esquema asimétrico.

El interés de esta publicación es práctico: reduce el peso del modelo respecto al original en bfloat16 y permite su despliegue en hardware Intel, incluyendo CPU, iGPU Arc mediante intel-extension-for-pytorch y NPU AI Boost de la serie Core Ultra mediante OpenVINO. El repositorio ocupa 11,5 GB y declara 2.933.395.456 parámetros en los safetensors, un dato que no coincide con los 8B nominales del modelo base y que conviene verificar antes de usarlo en producción.

La relevancia es limitada por su naturaleza: no hay descargas ni likes registrados, la model card no incluye benchmarks y la fecha de creación indicada (2026-12-06) es posterior a la de finalización de la cuantización (2026-11-23). Es un artefacto de reproducibilidad más que un modelo recomendado para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Llama 3.1), cuantizado con AutoGPTQ |
| Parametros totales | 2.933.395.456 según safetensors del repo (el modelo base declara 8B; discrepancia no aclarada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3.1 soporta 128K, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | INT8, group size 64, asimétrica (WoQ, GPTQ/AutoGPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, formato AutoGPTQ para transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de la familia Llama 3.1, ajustado por Ai2 como Tulu 3 8B DPO. El ajuste DPO (Direct Preference Optimization) se aplica sobre una variante previamente entrenada con instrucciones, lo que orienta las respuestas hacia preferencias humanas. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF del modelo base.

La innovación de esta publicación es exclusivamente la cuantización. Intel AutoRound aplica cuantización weights-only (WoQ) con el algoritmo GPTQ, usando 128 muestras de calibración, 200 iteraciones de tuning SignSGD, secuencia de 512 tokens, batch de 4 y carga en bfloat16 sobre CPU. El proceso duró 34.149,9 segundos (unas 9,5 horas). La telemetría de pérdida por bloque publicada muestra valores de loss inicial y final de 0,00000 en todos los bloques, con factores de mejora entre 1,25 y 2,17 según el bloque; estos ceros indican que la telemetría no es interpretable como medida de calidad y no deben tomarse como evidencia de ausencia de degradación.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat integrada (rol user/assistant).
- Respuesta a instrucciones y seguimiento de formato conversacional multi-turno.
- Razonamiento y conocimiento general heredados del modelo base Tulu 3 8B.
- Generación de código y resolución de problemas matemáticos, según las capacidades del modelo base (no verificadas en esta ficha).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Despliegue en CPU Intel para prototipos de asistentes conversacionales: el formato INT8 y la calibración en CPU permiten ejecutar el modelo sin GPU dedicada, útil para entornos de desarrollo o estaciones de trabajo con Core Ultra.
- Inferencia en iGPU Intel Arc mediante intel-extension-for-pytorch: adecuado para equipos con gráfica integrada que necesitan un modelo de 8B cuantizado sin añadir hardware.
- Inferencia en NPU AI Boost de Core Ultra vía OpenVINO: escenario de bajo consumo para aplicaciones de escritorio con respuestas en inglés.
- Evaluación de calidad de cuantización: el artefacto sirve para comparar la salida INT8 frente al modelo base en bfloat16 en tareas de chat, aunque requiere medir la degradación por cuenta propia.
- Reproducción de pipelines de cuantización: la model card documenta el recipe completo con auto-round-pipeline y AutoRound, útil para equipos que quieran replicar el proceso con otros modelos.
- Chatbot interno de documentación en inglés: con la plantilla de chat y un contexto que habrá que validar, puede emplearse para responder preguntas sobre documentación técnica en inglés.
- Base para ajuste fino posterior: al estar en formato transformers y licencia Apache 2.0, puede servir como punto de partida para tareas específicas, siempre que se valide la integridad de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye telemetría de pérdida de reconstrucción por bloque durante la cuantización, con valores de loss a 0,00000 que no constituyen una evaluación de calidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 11,5 GB, por lo que se necesita al menos ese espacio en memoria o VRAM; en INT8 con group size 64 el peso efectivo ronda los 8-9 GB, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponibles en la información proporcionada. La model card está orientada a CPU Intel, iGPU Arc y NPU Core Ultra, no a GPU NVIDIA o AMD.
- Cabe en GPU de consumo: no confirmado; por tamaño, una GPU con 12-16 GB de VRAM podría albergarlo, pero no hay datos de compatibilidad ni pruebas publicadas.
- Opciones de despliegue: transformers con AutoGPTQ, intel-extension-for-pytorch (CPU/iGPU Arc), OpenVINO (NPU AI Boost). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (Tulu 3 8B DPO INT8) | 2,93B según safetensors (base 8B) | No disponible | INT8 gs64 asim | Apache 2.0 | Hugging Face, 0 descargas |
| allenai/Llama-3.1-Tulu-3-8B-DPO (base) | 8B | 128K (según Llama 3.1) | bfloat16 | Apache 2.0 | Hugging Face, oficial de Ai2 |
| Llama 3.1 8B Instruct | 8B | 128K | bfloat16, GGUF, AWQ | Llama 3.1 Community License | Amplia disponibilidad |
| Mistral 7B Instruct | 7,3B | 32K | bfloat16, GGUF, AWQ | Apache 2.0 | Amplia disponibilidad |

No se dispone de datos de rendimiento comparativo para este artefacto. La comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Discrepancia de parámetros: los safetensors declaran 2.933.395.456 parámetros frente a los 8B del modelo base; hay que verificar la integridad de los pesos antes de usarlo.
- Sin benchmarks: no hay evaluación publicada de la degradación introducida por la cuantización INT8.
- Telemetría de calidad no fiable: los valores de loss a 0,00000 en todos los bloques no permiten concluir que la cuantización sea inocua.
- Idioma: solo inglés declarado; no se garantiza un comportamiento correcto en castellano.
- Riesgo de alucinación: inherente al modelo base y no evaluado en esta variante cuantizada.
- Sesgos: no documentados en la información proporcionada; se heredan los del modelo base Tulu 3.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Llama 3.1 está sujeto a la Llama 3.1 Community License, que impone restricciones adicionales; conviene revisar la compatibilidad antes de un despliegue comercial.
- Hardware: la model card está orientada a Intel; no hay confirmación de funcionamiento en GPU NVIDIA o AMD ni en frameworks como vLLM o llama.cpp.
- Madurez: 0 descargas y 0 likes, fechas incoherentes en los metadatos y autor individual no verificado; no es un artefacto recomendado para producción sin validación previa.
- Repositorio de replicación alojado en un dominio no estándar (git.epicdynamic.com), lo que añade riesgo de cadena de suministro.

## Enlaces

- Hugging Face: https://huggingface.co/fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-DPO-auto_gptq-int8-gs64-asym
- Modelo base: https://huggingface.co/allenai/Llama-3.1-Tulu-3-8B-DPO
- Intel AutoRound: https://github.com/intel/auto-round
- Pipeline de replicación: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
