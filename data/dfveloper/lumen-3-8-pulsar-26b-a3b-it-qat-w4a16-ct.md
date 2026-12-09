# DFveloper/Lumen-3.8-Pulsar-26B-A3B-it-qat-w4a16-ct

## Resumen

Lumen 3.8 Pulsar 26B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso desarrollado por Aeonthic, distribuido en Hugging Face por el usuario DFveloper. Se trata de un finetune del modelo base google/gemma-4-26B-A4B, orientado a tareas conversacionales y de imagen-texto-a-texto, con una arquitectura asimétrica que distingue el coste computacional entre la fase de prefill y la de decodificación. El modelo declara 26B de parámetros totales (27.898.336.846 según los pesos en safetensors) y un presupuesto de parámetros activos de 3,82B en prefill y 3,08B en decode.

La versión publicada en este repositorio es la edición QAT W4A16 con formato compressed-tensors, que prioriza la reducción del consumo de memoria de pesos (INT4) manteniendo activaciones en 16 bits. Incorpora Quantization-Aware Training y una metodología propia denominada Weight Space Programming Optimization (WSPO), que modifica directamente los pesos sin retropropagación convencional. El modelo soporta una longitud de contexto de 262.144 tokens con una ventana de atención deslizante de 1.024 tokens.

Su relevancia radica en la combinación de eficiencia de inferencia (presupuesto activo reducido en decode), contexto muy largo y un pipeline multimodal imagen-texto-a-texto, con seis niveles de esfuerzo de razonamiento configurables. Según la model card, la edición W4A16 alcanzó el tercer puesto en el leaderboard NIA K-AI con una puntuación agregada de 0,545 a fecha de 28 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts disperso asimétrico (asymmetric sparse MoE) |
| Parametros totales | 26B-class (27.898.336.846 según safetensors) |
| Parametros activos | 3,82B en prefill; 3,08B en decode |
| Longitud de contexto | 262.144 tokens (ventana deslizante de 1.024 tokens) |
| Tipos de cuantizacion | W4A16 (INT4 pesos, 16-bit activaciones), W8A16, Q4_0 GGUF; formato compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (según badge de la model card); campo de licencia del repo: no disponible |
| Formato de pesos | safetensors (compressed-tensors); existe edición GGUF Q4_0 |
| Pipeline | image-text-to-text |
| Niveles de esfuerzo de razonamiento | 6 |
| Modelo base | google/gemma-4-26B-A4B |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE dispersa asimétrica en la que el número de parámetros activos difiere según la etapa de inferencia: 3,82B en prefill y 3,08B en decode, lo que supone un presupuesto activo aproximadamente un 19,4% menor durante la generación autorregresiva. Esta separación busca mejorar la eficiencia de la decodificación sin imponer la misma reducción al procesamiento del prompt. La atención utiliza una ventana deslizante de 1.024 tokens dentro de un contexto total de 262.144 tokens.

El entrenamiento incorpora Quantization-Aware Training (QAT), de modo que la representación de pesos en baja precisión se tiene en cuenta durante la optimización, y Weight Space Programming Optimization (WSPO), una metodología de Aeonthic que analiza activaciones y comportamiento de salida para aplicar modificaciones directas en el espacio de pesos sin retropropagación convencional. La implementación revisada de WSPO emplea actualizaciones de bajo rango de rango 32 sobre los tensores `ffn_down`, que se fusionan directamente en los pesos en lugar de distribuirse como adaptadores en tiempo de ejecución; en la implementación GGUF estos tensores se almacenan en Q8_0. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Procesamiento multimodal imagen-texto-a-texto (pipeline declarado image-text-to-text).
- Razonamiento configurable mediante seis niveles de esfuerzo (reasoning effort levels).
- Razonamiento multi-paso y tareas de agente (implicado por el pipeline conversacional y los niveles de esfuerzo).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Edición y modificación de pesos en el espacio de parámetros mediante WSPO (capacidad de la metodología de entrenamiento, no de inferencia).

## Casos de uso

- Asistencia conversacional de contexto largo: el modelo puede mantener diálogos multi-turno con documentos extensos gracias a su ventana de 262.144 tokens, adecuado para atención al cliente con historial completo o análisis de contratos largos.
- Procesamiento de documentación técnica multimodal: al aceptar entrada imagen-texto, puede extraer información de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Razonamiento con esfuerzo ajustable: los seis niveles de esfuerzo permiten escalar el coste computacional según la dificultad de la tarea, usando niveles bajos para consultas simples y altos para problemas complejos.
- Despliegue en entornos con memoria limitada: la cuantización W4A16 reduce el peso en memoria (repo de 17,7 GB), lo que facilita su ejecución en GPUs de gama alta para consumidores y en servidores con VRAM moderada.
- Generación autorregresiva de alto rendimiento: la arquitectura asimétrica reduce el coste de decode, útil en aplicaciones de streaming de texto o chat en tiempo real donde la latencia de generación es crítica.
- Fine-tuning y edición de pesos: la metodología WSPO y el formato compressed-tensors permiten adaptar el modelo a dominios específicos mediante modificaciones de bajo rango en los tensores FFN.
- Investigación en cuantización: sirve como referencia para estudiar el impacto de QAT frente a PTQ en modelos MoE de gran contexto.

## Benchmarks y rendimiento

La model card reporta únicamente el resultado en el leaderboard NIA K-AI: tercer puesto con puntuación agregada de 0,545 (28 de noviembre de 2026). No se han publicado resultados detallados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Benchmark | Resultado |
|---|---|
| NIA K-AI (agregado) | 0,545 (puesto 3) |
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo W4A16 ocupa 17,7 GB en disco; en inferencia se requiere adicionalmente memoria para activaciones y caché KV, que con contexto de 262.144 tokens puede ser considerable. Estimación orientativa: 20-24 GB de VRAM para W4A16 con contexto moderado.
- GPU recomendadas: A100 (40/80 GB), H100, y GPUs de consumo con 24 GB o más (RTX 4090, RTX 3090) para la edición W4A16.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) para W4A16 con contexto limitado; la edición W8A16 o GGUF Q4_0 puede requerir más memoria.
- Opciones de despliegue: compatible con compressed-tensors (vLLM, TGI con soporte de cuantización), llama.cpp/Ollama para la edición GGUF.
- Latencia y throughput: no disponibles; la model card indica que las mejoras dependen de hardware, ancho de banda de memoria, batching y backend.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumen 3.8 Pulsar 26B-A3B | 26B-class | 3,82B prefill / 3,08B decode | 262.144 | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B (base) | 26B-class | ~4B | no disponible | no disponible | Hugging Face |
| AIKAR 3.2 Pro | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona AIKAR 3.2 Pro como objetivo de superación en capacidad global, pero no se proporcionan sus especificaciones ni resultados comparativos detallados.

## Limitaciones y advertencias

- La edición W4A16 no es bit-exacta respecto a la edición de referencia GGUF Q4_0: el modelo de referencia usa precisión mixta en los tensores FFN y la exportación W4A16 no puede preservarla completamente, introduciendo diferencias numéricas adicionales.
- Para preservar los valores de pesos cuantizados de referencia se recomienda la edición W8A16 frente a W4A16.
- La representación de pesos bit-exacta no garantiza inferencia bit-exacta entre distintos backends computacionales.
- Riesgo de alucinación: no se documenta en la información disponible, pero es inherente a los modelos de lenguaje; se recomienda validación en producción.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingüe.
- Licencia: el badge indica Apache 2.0, pero el campo de licencia del repositorio figura como no disponible; conviene verificar antes de uso comercial.
- El recuento de parámetros puede variar según cómo cada librería cuente embeddings, componentes de routing y parámetros auxiliares.
- La designación A3B representa una clase aproximada de parámetros activos, no un coste computacional fijo en todas las etapas.
- El modelo tiene pocas descargas (37) y likes (1), lo que sugiere validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/DFveloper/Lumen-3.8-Pulsar-26B-A3B-it-qat-w4a16-ct
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Paper WSP: https://arxiv.org/abs/2611.09382
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
