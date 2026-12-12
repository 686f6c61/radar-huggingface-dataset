# fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-DPO-auto_round-int8-gs128-asym

## Resumen

Esta ficha describe una versión cuantizada a INT8 del modelo allenai/Llama-3.1-Tulu-3-8B-DPO, publicada por el usuario fbaldassarri en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de compresión: toma los pesos del Tulu 3 8B DPO de Ai2 (Allen Institute for AI) y los convierte a enteros de 8 bits mediante el algoritmo AutoRound (SignRound) de Intel, con tamaño de grupo 128 y cuantización asimétrica. El objetivo es reducir el peso en memoria y acelerar la inferencia en hardware Intel (CPU, iGPU Arc y NPU de las series Core Ultra) sin reentrenar.

El modelo base Tulu 3 8B DPO pertenece a la familia Tulu 3 de Ai2, construida sobre Llama 3.1 8B y afinada con instrucciones y preferencias (DPO). Es un modelo de 8B parámetros con ventana de contexto de 128K tokens (heredada de Llama 3.1) y licencia Llama 3.1. La versión cuantizada conserva la plantilla de chat y el pipeline de text-generation, y está pensada para uso conversacional en inglés.

La relevancia de este artefacto es práctica: permite desplegar un modelo de 8B con requisitos de memoria reducidos en plataformas Intel, un nicho donde las alternativas de cuantización (GGUF, AWQ, GPTQ) no siempre están optimizadas. La ficha se centra en lo que la model card documenta explícitamente y marca como "no disponible" todo aquello que no se especifica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (Llama), basada en Llama 3.1 8B |
| Parámetros totales | 2.863.992.832 según safetensors del repo cuantizado (el modelo base declara 8B; la discrepancia no está explicada en la información disponible) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Llama 3.1 8B soporta 128K tokens |
| Tipos de cuantización | INT8, group size 128, asimétrica (WoQ, SignRound/AutoRound) |
| Idiomas soportados | en |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (formato auto_round), compatible con transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer causal decoder-only con atención por grupos (GQA) y RoPE, sobre el que Ai2 construyó Tulu 3 mediante un pipeline de post-entrenamiento que incluye ajuste supervisado de instrucciones y optimización por preferencias (DPO). La model card de esta versión cuantizada no detalla la composición del dataset de entrenamiento del modelo base ni el número de tokens utilizados; esa información pertenece a la ficha original de allenai/Llama-3.1-Tulu-3-8B-DPO y no se reproduce aquí.

La innovación técnica de este artefacto es el proceso de cuantización. Se aplicó AutoRound v0.16.1 de Intel con el algoritmo SignRound, cargando el modelo en bfloat16 y calibrando sobre CPU con 128 muestras, 200 iteraciones de ajuste, longitud de secuencia 512 y batch size 4. La cuantización duró aproximadamente 24.175 segundos (unas 402,9 minutos). La telemetría por bloque reporta un factor de mejora medio de 1,36× y máximo de 1,60× en el bloque 31, aunque los valores de pérdida inicial y final aparecen como 0,00000 en la model card, lo que limita la interpretación cuantitativa de esa métrica.

## Capacidades

- Generación de texto conversacional multi-turno mediante plantilla de chat integrada.
- Razonamiento e instrucciones generales heredados del afinamiento Tulu 3 DPO del modelo base.
- Generación de código y resolución de problemas matemáticos (capacidades del modelo base, no verificadas específicamente en esta versión cuantizada).
- Uso previsto como modelo instruct/chat; la model card recomienda aplicar el chat template en lugar de prompts de texto plano.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para esta versión.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language: en` de la model card.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Despliegue en CPU Intel para prototipado: el artefacto está cuantizado explícitamente para inferencia en CPU Intel mediante intel-extension-for-pytorch, lo que permite ejecutar un modelo de 8B en servidores sin GPU dedicada.
- Inferencia en iGPU Intel Arc: la model card indica soporte para iGPU Arc (por ejemplo, Core Ultra 185H) a través de intel-extension-for-pytorch, útil en portátiles y equipos compactos.
- Ejecución en NPU Intel (AI Boost): pensado para las series Core Ultra, permite descargar la inferencia a la NPU y liberar CPU/GPU en entornos de escritorio.
- Asistentes conversacionales en inglés: al ser un modelo instruct con plantilla de chat, encaja en chatbots de soporte o asistentes internos donde el idioma de trabajo sea el inglés.
- Evaluación de pipelines de cuantización: sirve como referencia reproducible para equipos que quieran replicar la receta AutoRound (versión, calibración, hiperparámetros) documentada en la model card.
- Experimentación académica con modelos Tulu 3: permite estudiar el comportamiento del DPO de Ai2 en un entorno de recursos reducidos sin necesidad de GPU de gran memoria.
- Integración con Hugging Face text-generation-inference: el tag `text-generation-inference` sugiere compatibilidad con ese servidor, aunque no se documentan configuraciones específicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye telemetría interna de reconstrucción por bloque del proceso AutoRound, no evaluaciones de calidad (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con cuantización INT8 y un modelo base de 8B, la estimación teórica ronda los 8-9 GB de pesos, pero la cifra exacta no se documenta y el recuento de parámetros del repo (2,86B) no permite confirmarla.
- GPU recomendadas: la model card no menciona GPU NVIDIA ni AMD; el foco es CPU Intel, iGPU Arc y NPU Intel AI Boost.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada.
- Opciones de despliegue: transformers (con `device_map="auto"`), intel-extension-for-pytorch para CPU/iGPU Arc, OpenVINO para NPU Intel, y compatibilidad declarada con text-generation-inference. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (Tulu 3 8B DPO INT8) | 8B (base); 2,86B declarados en safetensors | no disponible (base: 128K) | INT8 gs128 asimétrica | llama3.1 | Hugging Face, 51 descargas |
| allenai/Llama-3.1-Tulu-3-8B-DPO | 8B | 128K (heredado de Llama 3.1) | bfloat16 original | llama3.1 | Hugging Face (modelo base) |
| Llama 3.1 8B Instruct | 8B | 128K | bfloat16 original | llama3.1 | Hugging Face, amplia adopción |

La comparación con alternativas cuantizadas (GGUF, AWQ, GPTQ del mismo modelo base) no está disponible en la información proporcionada. El principal diferenciador de este artefacto frente al modelo base es el soporte explícito para hardware Intel y la reducción de memoria a INT8, a costa de una posible pérdida de calidad no cuantificada en la model card.

## Limitaciones y advertencias

- La model card no reporta evaluaciones de calidad tras la cuantización; el impacto en precisión respecto al modelo base es desconocido.
- El recuento de parámetros del repo (2.863.992.832) no coincide con los 8B del modelo base y no se explica en la información disponible; conviene verificarlo antes de dimensionar el despliegue.
- Los valores de pérdida por bloque aparecen como 0,00000, lo que impide validar cuantitativamente la calidad de la reconstrucción.
- Idioma limitado al inglés según el campo `language: en`; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia llama3.1: el uso comercial está sujeto a los términos de la licencia de Meta para Llama 3.1, que incluyen restricciones y obligaciones de atribución; conviene revisarla antes de un despliegue en producción.
- El artefacto está optimizado para hardware Intel; en otras plataformas el rendimiento puede no ser el esperado.
- La fecha de creación del repo (2026-12-06) y la versión de torch indicada (2.15.0+cpu) son datos de la model card que conviene contrastar con el entorno real de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-DPO-auto_round-int8-gs128-asym
- Modelo base: https://huggingface.co/allenai/Llama-3.1-Tulu-3-8B-DPO
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- Pipeline de cuantización: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
