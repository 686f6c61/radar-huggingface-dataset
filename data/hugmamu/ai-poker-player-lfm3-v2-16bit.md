# HugMamu/ai-poker-player-lfm3-v2-16bit

## Resumen

`ai-poker-player-lfm3-v2-16bit` es un ajuste fino (fine-tuning) del modelo base LiquidAI/LFM3-1.7B, desarrollado por HugMamu, especializado en jugar al póker, explicar jugadas y actuar como entrenador conversacional. Se trata de la versión de precisión completa en 16 bits (bfloat16) del modelo que impulsa el proyecto AI Poker Player, con los pesos LoRA ya fusionados en el modelo base. El modelo se distribuye junto con el adaptador LoRA original (rango 16, ~55 MB) para permitir reentrenamiento o exportación a otros formatos.

La relevancia de esta ficha radica en que es un ejemplo de modelo de dominio muy específico (póker) construido sobre una arquitectura compacta de 1.7B parámetros, lo que permite inferencia en GPU de consumo y despliegue en navegador (la versión ONNX q4f16). El modelo está entrenado únicamente en inglés y bajo la licencia LFM Open License v1.0, con restricciones de uso comercial que deben revisarse antes de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM3, según modelo base LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.7B (heredados del modelo base; no se especifica recuento exacto tras el fine-tuning) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 16 bits (bfloat16) en este repo; existe versión ONNX q4f16 en el repo hermano `HugMamu/ai-poker-player-lfm3-v2` |
| Idiomas soportados | inglés (en) |
| Licencia | LFM Open License v1.0 (etiquetada como `other` / `lfm1.0`) |
| Formato de pesos | safetensors (modelo fusionado) + adaptador LoRA en safetensors (`lora/adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B (revisión `40ebe0a`) y aplica un ajuste fino mediante LoRA con rango 16, alpha 16, sobre todas las capas lineales. El entrenamiento se realizó con Unsloth sobre una RTX 4070 Ti, con learning rate 2e-4, batch efectivo de 16, una época (1.070 pasos), semilla 3407 y cálculo de pérdida únicamente sobre las respuestas. Los pesos LoRA se fusionaron posteriormente en el modelo base para producir el checkpoint en bfloat16.

Los datos de entrenamiento provienen de la versión 2 del dataset `HugMamu/ai-poker-player-llm-data`, con 17.112 ejemplos que cubren movimientos con razones y conversación de mesa, explicaciones, respuestas de entrenador y chat. El dataset se generó a partir del bot más fuerte del proyecto (league-v2). No se menciona el uso de RLHF ni DPO; el ajuste es supervisado sobre respuestas.

## Capacidades

- Generación de texto en inglés orientada a póker: decisiones de jugada, explicaciones de movimientos y conversación de mesa.
- Razonamiento de dominio específico: evalúa situaciones de póker y propone acciones con justificación.
- Modo entrenador (coach): responde preguntas sobre estrategia y explica jugadas.
- Chat conversacional multi-turno dentro del contexto del juego.
- Soporte de modo thinking desactivable mediante `enable_thinking=False` en la plantilla de chat (etiquetas think en la plantilla).
- No se documentan capacidades de tool calling, function calling, visión, audio ni agentes multi-paso.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Asistente de juego en navegador: el modelo puede integrarse en una aplicación web de póker mediante la versión ONNX q4f16 del repo hermano, tomando decisiones legales en tiempo real (se reporta 100% de respuestas legales en 2.189 decisiones en la puerta de navegador).
- Entrenador de póker para principiantes: el modelo responde preguntas sobre estrategia y explica por qué una jugada es correcta o incorrecta, aprovechando los ejemplos de "coach answers" del dataset.
- Generación de "table talk" y conversación de mesa: produce comentarios conversacionales durante la partida, útil para dar personalidad a bots de póker.
- Evaluación de bots: sirve como referencia para medir el rendimiento de otros bots contra un modelo entrenado a partir del bot league-v2.
- Reentrenamiento y experimentación: al incluir el adaptador LoRA y los pesos fusionados, permite continuar el ajuste fino con nuevos datos de póker o adaptarlo a variantes (por ejemplo, otros formatos de póker).
- Exportación a otros formatos: los pesos en bfloat16 permiten generar nuevas cuantizaciones (GGUF, ONNX, etc.) para despliegue en CPU o navegador.
- Investigación en modelos de dominio compacto: caso de estudio de fine-tuning LoRA sobre un modelo de 1.7B para una tarea acotada, con métricas de fidelidad al profesor (90 de 100 movimientos retenidos idénticos al profesor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta métricas específicas del dominio:

| Metrica | Resultado |
|---|---|
| Fidelidad al profesor (movimientos retenidos) | 90 de 100 movimientos idénticos al profesor |
| Legalidad de respuestas en navegador | 100% de respuestas legales en 2.189 decisiones |
| Comparación contra bots | No claramente peor que su profesor contra ningún bot; juega ligeramente por debajo de él |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3.4 GB solo para pesos (1.7B × 2 bytes), más overhead de activaciones y KV cache; el repo ocupa 3.5 GB en disco.
- GPU recomendadas: RTX 4070 Ti (usada para el entrenamiento), RTX 4090, A100, H100; cualquier GPU con al menos 6-8 GB de VRAM para inferencia en 16 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bfloat16; la versión ONNX q4f16 reduce aún más el requisito y está pensada para navegador.
- Opciones de despliegue: transformers con `trust_remote_code=True` (el modelo incluye `modeling_lfm3.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables directamente en la información proporcionada. Como referencia estructural, el modelo base LiquidAI/LFM3-1.7B comparte arquitectura y tamaño, pero no se han publicado comparativas de rendimiento en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HugMamu/ai-poker-player-lfm3-v2-16bit | 1.7B (base) | no disponible | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B (base) | 1.7B | no disponible | LFM Open License v1.0 | Hugging Face |
| HugMamu/ai-poker-player-lfm3-v2 (ONNX q4f16) | 1.7B (base) | no disponible | LFM Open License v1.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al estar entrenado solo en inglés y con datos generados por un bot, puede heredar sesgos de estrategia del bot league-v2.
- Riesgo de alucinación: como todo modelo generativo, puede producir explicaciones plausibles pero incorrectas sobre estrategia de póker; las métricas reportadas son de legalidad de movimientos, no de corrección estratégica.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está documentada.
- Restricciones de licencia: LFM Open License v1.0 (etiquetada como `other`), con posibles restricciones para uso comercial; debe revisarse el archivo LICENSE antes de producción. El modelo es un trabajo derivado no endorsado por Liquid AI.
- Caveats para producción: requiere `trust_remote_code=True` por incluir código propio (`modeling_lfm3.py`); el modo thinking debe desactivarse explícitamente (`enable_thinking=False`) para el uso previsto; los prompts deben seguir los del proyecto (`apps/web/src/llm/tasks.ts` y `ml/poker_ml/llm_prompt.py`); el modelo juega ligeramente por debajo de su profesor.
- El recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/HugMamu/ai-poker-player-lfm3-v2-16bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Versión ONNX q4f16: https://huggingface.co/HugMamu/ai-poker-player-lfm3-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/HugMamu/ai-poker-player-llm-data
- Repositorio del proyecto: https://github.com/GitMamu/ai-poker-player
