# anatolicvs/qwen2.5-0.5b-rlhf-openrlhf

## Resumen

Este modelo es el resultado de aplicar una ronda de RLHF (aprendizaje por refuerzo con retroalimentacion humana, en este caso sintetica via IA) sobre `Qwen/Qwen2.5-0.5B-Instruct`. Lo publica el usuario anatolicvs como parte de una leccion practica sobre pipelines de RLHF dentro del repositorio `intelligentmachinevision`. El objetivo no es ofrecer un asistente listo para produccion, sino un caso de estudio reproducible de como se entrena y evalua una politica de RLHF con herramientas open source.

La receta es concreta: primero se entrena un modelo de recompensa Bradley-Terry sobre las preferencias de UltraFeedback, y despues se optimiza la politica contra ese modelo de recompensa usando REINFORCE++ dentro de OpenRLHF 0.12.0. El resultado se compara con el modelo base bajo un protocolo de evaluacion fijo, con dos jueces externos (Skywork-Reward-V2-Qwen3-1.7B y OpenAssistant DeBERTa-v3-large-v2) que no participaron en el entrenamiento.

Con 494 millones de parametros y una ventana de contexto heredada de Qwen2.5, el modelo es relevante ahora por su valor didactico: demuestra que es posible ejecutar un ciclo completo de RLHF en menos de una hora sobre 4 GPU H200 y obtener mejoras medibles en preferencia (win rate de 0.652 y 0.707 frente al base segun los dos jueces externos), con un coste de computo modesto y un codigo completamente abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), heredada de Qwen2.5-0.5B-Instruct |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos en safetensors compatibles con cuantizacion estandar via transformers |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base: un transformer decoder-only de la familia Qwen2 con 494 millones de parametros, tokenizer y chat template identicos a `Qwen/Qwen2.5-0.5B-Instruct`. El entrenamiento no modifica la arquitectura, solo los pesos de la politica mediante RLHF. El pipeline consta de dos fases. Primero se entrena un modelo de recompensa Bradley-Terry sobre el dataset `HuggingFaceH4/ultrafeedback_binarized` (preferencias generadas por GPT-4, Cui et al., 2023), publicado como `anatolicvs/qwen2.5-0.5b-rm-openrlhf`. Despues se optimiza la politica contra ese modelo de recompensa con REINFORCE++ (Hu et al., 2025, arXiv 2501.03262), un algoritmo de optimizacion de politica sin critico que estabiliza el entrenamiento mediante normalizacion global de ventajas.

El entrenamiento uso 8.192 prompts de UltraFeedback, 2 epocas y 256 respuestas por paso, lo que suma 64 pasos. La divergencia KL respecto al modelo base se incorpora en la recompensa (estimador k1, coeficiente 0.01). El computo total fue de 40 minutos sobre 4 GPU NVIDIA H200 NVL. La innovacion tecnica destacable no esta en el modelo sino en el protocolo: se fijo la regla de seleccion antes de la evaluacion (mejor win rate bajo el juez 1 va al Hub) y se compararon cinco politicas (DPO, PPO, dos ejecuciones de REINFORCE++ y una variante asincrona) bajo el mismo protocolo. Durante el entrenamiento, vLLM trunco las respuestas a 512 tokens nuevos y el modelo de recompensa puntuo la respuesta truncada.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base.
- Respuesta a instrucciones de chat mediante el chat template de Qwen2.5.
- Razonamiento basico de un solo turno sobre preguntas generales de chat.
- No se ha validado soporte de tool calling ni function calling en esta version.
- No se ha validado comportamiento agentico ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles segun la model card.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode).
- No se ha evaluado en codigo, matematicas ni seguridad.

## Casos de uso

- Estudio de pipelines de RLHF: el modelo sirve como referencia reproducible para entender las fases de modelo de recompensa, optimizacion de politica y evaluacion con jueces externos, ya que todo el codigo y los artefactos estan publicados.
- Docencia e investigacion en alignment: permite a estudiantes ejecutar un ciclo completo de REINFORCE++ en hardware modesto y comparar con DPO y PPO dentro del mismo repositorio de lecciones.
- Experimentacion con modelos de recompensa: al estar disponible el modelo de recompensa asociado, se puede usar para probar tecnicas de evaluacion, deteccion de reward hacking o calibracion de jueces.
- Generacion de respuestas cortas en ingles: el modelo produce respuestas de unas 231 tokens de media y rara vez alcanza el limite de 512, lo que lo hace util para tareas de chat breve donde se prioriza concision.
- Baseline para comparativas de RLHF: investigadores que entrenen sus propias politicas pueden usar este modelo como punto de referencia con win rates publicados frente a dos jueces externos.
- Pruebas de infraestructura de inferencia: con 494 millones de parametros cabe en GPU de consumo y sirve para validar despliegues con transformers, TGI o vLLM antes de escalar a modelos mayores.
- Prototipado de evaluacion automatica: el protocolo de win rate con intervalos de confianza bootstrap sobre prompts puede replicarse con este modelo como sujeto de prueba.

## Benchmarks y rendimiento

Los resultados publicados en la model card son evaluaciones de preferencia, no benchmarks academicos estandar. Se muestrearon 2 respuestas por cada uno de los 1.629 prompts del split de test de UltraFeedback, con temperatura 1.0, top-p 1.0 y maximo de 512 tokens nuevos. Los intervalos son bootstraps clusterizados al 95 por ciento sobre prompts.

| Medida | Este modelo | Modelo base |
|---|---:|---:|
| Win rate frente al base, juez 1 (Skywork-Reward-V2-Qwen3-1.7B) | 0.652 (0.635 a 0.668) | referencia |
| Win rate, juez 2 (OpenAssistant DeBERTa-v3-large-v2) | 0.707 (0.692 a 0.722) | referencia |
| Win rate, modelo de recompensa propio | 0.833 (0.820 a 0.846) | referencia |
| Win rate, juez 1, solo respuestas de longitud similar (1.255 de 3.258 pares) | 0.645 (0.619 a 0.669) | referencia |
| Longitud media de respuesta (tokens) | 231 | 291 |
| Respuestas truncadas a 512 tokens | 5.9 por ciento | 31.4 por ciento |
| KL respecto al base (nats por respuesta) | 16.1 (15.6 a 16.7) | 0 |

No se han publicado resultados en MMLU, HumanEval, GSM8K ni otros benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1 GB para los pesos (494 millones de parametros), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: en torno a 0.5 a 0.6 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: en torno a 0.3 a 0.4 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; A100, H100, L40S, RTX 4090, RTX 3090 y RTX 4060 Ti funcionan sin problema.
- Cabe holgadamente en GPU de consumo, incluidas GTX 1660, RTX 3050 y similares con 6 GB o mas.
- Opciones de despliegue: transformers (soporte nativo, es la libreria declarada), text-generation-inference (el tag `text-generation-inference` y `endpoints_compatible` estan presentes), vLLM (usado en el entrenamiento), llama.cpp y Ollama previa conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por tamano, se espera inferencia interactiva incluso en CPU, pero no hay cifras publicadas.
- Entrenamiento de referencia: 4 GPU NVIDIA H200 NVL durante 40 minutos para el ciclo completo de RLHF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (qwen2.5-0.5b-rlhf-openrlhf) | 494 M | no disponible | Apache-2.0 | RLHF con REINFORCE++ sobre Qwen2.5-0.5B-Instruct | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens (segun documentacion de Qwen) | Apache-2.0 | SFT + preferencias del modelo original | Hugging Face, ampliamente usado |
| anatolicvs/qwen2.5-0.5b-rm-openrlhf | 494 M | no disponible | Apache-2.0 (presumible, no confirmado en la informacion) | Modelo de recompensa Bradley-Terry, no politica | Hugging Face |
| Politicas DPO y PPO de la misma leccion | 494 M | no disponible | Apache-2.0 | Variantes de RLHF bajo el mismo protocolo | Repositorio intelligentmachinevision |

La comparativa mas directa es con el modelo base: este modelo gana en preferencia segun dos jueces externos (0.652 y 0.707) y genera respuestas mas cortas (231 frente a 291 tokens), aunque paga un coste en KL de 16.1 nats por respuesta. Frente a las otras politicas de la misma leccion no hay cifras publicadas en la informacion disponible; solo se sabe que esta fue la seleccionada por win rate bajo el juez 1.

## Limitaciones y advertencias

- El propio autor advierte que, con 0.5 B de parametros y entrenado sobre preguntas generales de chat, es un modelo para estudiar el pipeline de RLHF, no un asistente.
- No se han probado seguridad ni exactitud factual; el modelo puede afirmar hechos falsos, igual que su base.
- Riesgo de reward hacking: la politica se optimizo contra un modelo de recompensa que comete errores, y aunque dos jueces independientes evaluaron las respuestas, ningun humano las puntuo.
- La evaluacion cubre solo 1.629 preguntas de chat en ingles; no se probaron codigo, matematicas ni seguridad.
- Durante el entrenamiento, vLLM trunco las respuestas a 512 tokens nuevos y el modelo de recompensa puntuo la respuesta truncada, lo que puede introducir sesgos en la politica aprendida.
- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas no esta validado.
- La licencia Apache-2.0 permite uso comercial, pero las preferencias de UltraFeedback derivan de ratings de GPT-4 (Cui et al., 2023) bajo licencia MIT del dataset; conviene revisar los terminos del dataset si se redistribuye.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No hay informacion publicada sobre sesgos especificos, pero al heredar el base Qwen2.5 y entrenarse sobre preferencias generadas por GPT-4, es probable que arrastre sesgos de ambos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anatolicvs/qwen2.5-0.5b-rlhf-openrlhf
- Modelo de recompensa asociado: https://huggingface.co/anatolicvs/qwen2.5-0.5b-rm-openrlhf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de preferencias: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Leccion de RLHF (repositorio): https://github.com/anatolicvs/intelligentmachinevision/blob/main/reinforcement_learning/openrlhf/README.md
- Paper REINFORCE++: https://arxiv.org/abs/2501.03262
- Paper OpenRLHF: https://arxiv.org/abs/2405.11143
- Paper InstructGPT: https://arxiv.org/abs/2203.02155
- Paper UltraFeedback: https://arxiv.org/abs/2310.01377
- Paper Skywork-Reward-V2: https://arxiv.org/abs/2507.01352
- Juez 1 (evaluacion): https://huggingface.co/Skywork/Skywork-Reward-V2-Qwen3-1.7B
- Juez 2 (evaluacion): https://huggingface.co/OpenAssistant/reward-model-deberta-v3-large-v2
