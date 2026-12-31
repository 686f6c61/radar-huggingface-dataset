# kaushik-harsh-99/Svera2-490M

## Resumen

Svera 2 (490M) es un juez multimodal compacto de un solo pase entrenado por kaushik-harsh-99 sobre el backbone qvac/VisionPsy2-490M (Qwen3.5, arquitectura híbrida Gated DeltaNet con visión) y publicado con licencia Apache 2.0. Resuelve un problema concreto de los pipelines RAG: la evaluación automática de respuestas generadas a partir de documentos e imágenes, puntuando 25 criterios de calidad en un único forward pass y sin generar tokens.

El modelo pertenece a la familia Svera 2, junto a una variante de 2B basada en LiquidAI/d1-2B. Su relevancia actual radica en la relación tamaño/rendimiento: con 490M de parámetros (147 veces más pequeño que Qwen2.5-VL-72B) obtiene 69,77 % de accuracy en VL-RewardBench y 56,02 % en MMRB2-Reasoning, superando según la model card a GPT-4o en ambas métricas. Se distribuye como pesos fusionados de la etapa SFT + RL (step 272) más un adaptador LoRA independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 híbrida Gated DeltaNet + visión (según la model card) |
| Parametros totales | 490M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q3 a Q8 (rango 0,38–0,61 GiB incluyendo mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado + adaptador LoRA en adapter/), GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de qvac/VisionPsy2-490M, un backbone Qwen3.5 que combina capas híbridas Gated DeltaNet con un codificador de visión, lo que permite procesar entradas imagen-texto en el pipeline image-text-to-text. Sobre esa base se aplicó un ajuste en dos etapas (SFT + RL) usando el dataset kaushik-harsh-99/RAG-Eval-Decision-FineTuning-v2; el repositorio incluye los pesos fusionados del step 272 (verified_auroc = 0.8969) y un adaptador LoRA standalone con tensores DeltaNet/norm sin congelar en la carpeta adapter/. Por defecto devuelve probabilidades sin calibrar (calibrated=False).

La innovación principal es el formato de inferencia: en lugar de generar texto con un LLM juez, el modelo puntúa 25 rúbricas de calidad en un solo forward pass con cero tokens generados. Los tags del repositorio lo orientan a scoring por rúbricas, faithfulness, visual grounding y evaluación de sistemas RAG.

## Capacidades

- Evaluación multimodal de respuestas RAG con imágenes y texto en un único pase.
- Puntuación por rúbricas (25 criterios) orientada a faithfulness y visual grounding.
- Funciona como reward model y decision model binario/multicriterio con umbral por defecto 0,5.
- Procesamiento de entradas imagen-texto mediante el codificador de visión del backbone.
- Despliegue en transformers y en formato GGUF para inferencia local.
- No se dispone de datos sobre tool calling, uso como agente, capacidades multilingües ni modo de razonamiento explícito.

## Casos de uso

- Evaluación automática en producción de sistemas RAG multimodales: el modelo actúa como juez que puntúa cada respuesta generada frente a los documentos e imágenes recuperados, emitiendo probabilidades de aceptación con umbral 0,5 y sin coste de generación de tokens.
- Control de alucinaciones y faithfulness: sus rúbricas de faithfulness permiten filtrar respuestas que no están respaldadas por el contexto recuperado antes de mostrarlas al usuario final.
- Verificación de visual grounding: en pipelines que responden preguntas sobre imágenes (por ejemplo documentación técnica o informes con gráficos), el modelo comprueba que la respuesta cita correctamente el contenido visual.
- Ajuste de modelos por RL: al funcionar como reward model, puede integrarse en bucles de entrenamiento por refuerzo para penalizar respuestas no fieles en tareas de generación con contexto.
- Selección de mejor respuesta entre candidatos: en escenarios de best-of-n, puntúa varias respuestas con 25 rúbricas y elige la de mayor probabilidad, con coste de cómputo muy inferior al de un LLM juez.
- Despliegue en entornos con recursos limitados: gracias a sus builds GGUF de 0,38–0,61 GiB puede ejecutarse en hardware de borde o portátil para monitorizar la calidad de un asistente RAG sin depender de API externas.
- Filtrado de datos de entrenamiento: puntuación masiva de pares pregunta-respuesta-imagen para curar datasets de instrucción de alta calidad.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluación a umbral fijo 0,5, image_size=1024, sin ajuste en test):

| Modelo (tamaño) | VL-RewardBench (Acc) | MMRB2 (Reas.) | Multi-Crit (OE Avg) | Omni-RB (TI2T) | MM-JudgeBias (0–1) | Acc Avg |
|---|---:|---:|---:|---:|---:|---:|
| Svera 2 (490M, 1 pass) | 69,77 | 56,02 | 53,40 | 51,86 | 0,5885 | 57,76 (4/4) |
| Svera 2 (2B, 1 pass) | 75,06 | 61,97 | 51,93 | 56,51 | 0,6931 | 64,41 (5/5) |
| GPT-4o (API) | 65,8 | 51,9 | 69,6 | 61,7 | no disponible | 64,20 (5/5) |
| GPT-5 (API) | 81,7 | 70,2 | 68,5 | no disponible | 0,616 | 73,47 (3/5) |
| Gemini-2.5-Pro (API) | 79,6 | 66,6 | 63,7 | no disponible | 0,869 | 68,29 (4/5) |
| Qwen2.5-VL-72B | 62,3 | 50,0 | 63,8 | 61,2 | no disponible | 60,16 (5/5) |
| Qwen2.5-VL-7B | 58,2 | 47,5 | 54,4 | 53,0 | no disponible | 53,82 (5/5) |
| Qwen3-VL-8B | 62,9 | 54,6 | 54,2 | no disponible | 0,655 | 57,22 (3/5) |

Notas de la model card: las cifras del 490M en MM-6 se midieron en el step 204 (verified_auroc 0.8939), mientras que el repositorio publica el step 272 (0.8969). MMRB v1 del 490M está pendiente de los splits de safety y vqa (60,04 % parcial con 2.270/4.711 pares) y queda excluido del promedio de 4 splits. Según el autor, el 490M supera a GPT-4o en VL-RewardBench (+4,0 pp) y MMRB2 (+4,1 pp), y a Qwen2.5-VL-7B en +4,48 pp sobre los 4 splits completos.

## Requisitos de hardware

- Peso estimado: 490M de parámetros, repo de 1,2 GB; las builds GGUF del repo hermano ocupan 0,38–0,61 GiB según cuantización (Q3 a Q8), incluyendo el proyector multimodal mmproj.
- Cabe con holgura en GPU de consumo: cualquier GPU con 2–4 GB de VRAM puede ejecutar las versiones cuantizadas GGUF (por ejemplo RTX 3060, RTX 4060, portátiles con iGPU/CPU).
- En precisión completa (safetensors) es suficiente una GPU consumer de gama media (RTX 3090, RTX 4090); en servidor no requiere más que una A10, L4 o incluso A100 para batching alto.
- Opciones de despliegue: transformers (pipeline image-text-to-text), llama.cpp/Ollama mediante los GGUF del repo kaushik-harsh-99/Svera2-490M-GGUF; endpoints compatibles según tag endpoints_compatible.
- Latencia y throughput específicos del 490M: no disponibles. Los tests de estrés y latencia citados en la model card corresponden al hermano de 2B (step 680) y están pendientes para el 490M.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | VL-RewardBench | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Svera 2 (490M) | 490M | Juez multimodal en 1 pase | 69,77 | Apache 2.0 | Pesos + GGUF públicos |
| Svera 2 (2B) | 2B | Juez multimodal en 1 pase | 75,06 | LFM Open v1.0 | Pesos + GGUF públicos |
| Qwen2.5-VL-7B | 7B | LLM vision-language generalista | 58,2 | Apache 2.0 (según modelo base) | Público |
| LLaVA-Critic-7B | 7B | Modelo crítico multimodal | 54,1 | no disponible | Público |
| GPT-4o | no disponible (API) | LLM multimodal propietario | 65,8 | Propietaria | Solo API |

Comparado con jueces genéricos, Svera 2 (490M) es entre 7 y 147 veces más pequeño que los 7B y 72B de referencia, pero su diseño de scoring por rúbricas en un solo pase reduce el coste por juicio frente a usar un LLM generativo como evaluador. El 490M cede frente al 2B de la misma familia en VL-RewardBench (69,77 frente a 75,06) y MMRB2, aunque lo supera en Multi-Crit (53,40 frente a 51,93).

## Limitaciones y advertencias

- Modelo muy reciente (creado el 2026-12-31) con 0 descargas y 0 likes; no existe validación independiente de las cifras de la model card.
- Los benchmarks están medidos por el propio autor con umbral fijo 0,5 y comparaciones con "matched-column averages", lo que limita la comparabilidad estricta con los baselines.
- MMRB v1 del 490M está incompleto (60,04 % parcial), y algunas cifras de MM-6 corresponden al step 204 y no al modelo publicado (step 272).
- Los tests de robustez a prompts engañosos, documentos irrelevantes y cambios de imagen están medidos en el modelo de 2B, no en el 490M.
- Las probabilidades de salida no están calibradas por defecto (calibrated=False); para umbrales de producción será necesario calibrar.
- Al ser un juez orientado a evaluación, su fiabilidad en dominios muy alejados del dataset de ajuste RAG-Eval no está documentada.
- No hay información publicada sobre idiomas soportados, sesgos, latencia ni longitud de contexto; conviene verificarlos antes de un despliegue comercial.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base qvac/VisionPsy2-490M debe conservar su propia licencia y atribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaushik-harsh-99/Svera2-490M
- Repositorio GGUF: https://huggingface.co/kaushik-harsh-99/Svera2-490M-GGUF
- Modelo hermano de 2B: https://huggingface.co/kaushik-harsh-99/Svera2-2B
- GGUF del 2B: https://huggingface.co/kaushik-harsh-99/Svera2-2B-GGUF
- Modelo base: https://huggingface.co/qvac/VisionPsy2-490M
- Dataset de ajuste: https://huggingface.co/datasets/kaushik-harsh-99/RAG-Eval-Decision-FineTuning-v2
- Referencias arXiv citadas en los tags: arxiv:2511.21662, arxiv:2510.23451, arxiv:2512.16899
