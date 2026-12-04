# jaydeepb/qwen2.5-1.5b-wildchat-run1

## Resumen

`qwen2.5-1.5b-wildchat-run1` es un ajuste fino del modelo base Qwen2.5-1.5B desarrollado por Jaydeep Borkar (junto con Niloofar Mireshghallah y David A. Smith) como artefacto de investigación para el paper "Predicting Memorization Before Fine-Tuning Language Models" (EACL 2027). No es un modelo pensado para uso general: es una de las dos replicas experimentales (Run 1) que el equipo emplea para entrenar un clasificador capaz de predecir, a partir del modelo base, que secuencias acabara memorizando tras el ajuste fino.

El modelo parte de la arquitectura transformer decoder-only de Qwen2.5-1.5B (1.543.714.304 parametros reales segun safetensors) y se ajusta durante una epoca sobre una muestra de 1 millon de secuencias de 128 tokens extraidas de WildChat, el corpus de conversaciones reales de ChatGPT publicado por AllenAI. El objetivo del experimento es la memorizacion verbatim de contenido conversacional, no la mejora de capacidades.

Su relevancia es metodologica: sirve como referencia reproducible para estudiar como y cuando un modelo pequeño memoriza datos de entrenamiento conversacionales, un problema central en privacidad y cumplimiento (GDPR, filtracion de PII). La ventana de contexto efectiva del ajuste es de 128 tokens por secuencia, muy inferior a la del modelo base, lo que condiciona su uso practico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino supervisado |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128 tokens en entrenamiento; el modelo base Qwen2.5-1.5B soporta hasta 32.768 tokens nativos (no verificado en este checkpoint) |
| Tipos de cuantizacion | no disponible en el repo (pesos en safetensors, sin GGUF publicado); compatible con cuantizacion estandar via transformers/bitsandbytes |
| Idiomas soportados | no disponible (WildChat es predominantemente ingles; el modelo base Qwen2.5 es multilingue) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 3,1 GB) |

## Arquitectura y entrenamiento

El checkpoint reutiliza la arquitectura de Qwen2.5-1.5B: transformer decoder-only denso con atencion por grupos (GQA), RoPE y normalizacion RMSNorm, sin mezcla de expertos. El ajuste fino se realizo durante una sola epoca sobre una muestra de 1 millon de secuencias de 128 tokens de WildChat, con learning rate 5e-5 y scheduler coseno. No se documenta en la model card el uso de RLHF, DPO ni preferencias; se trata de un ajuste supervisado puro sobre datos conversacionales.

La innovacion tecnica no reside en el modelo sino en el protocolo experimental: se generan dos runs independientes (Run 1 y Run 2) sobre muestras disjuntas del mismo dataset. Run 1 se usa para identificar que secuencias memoriza el modelo y entrenar el clasificador predictor; Run 2 sirve para evaluar dicho clasificador. El modelo esta etiquetado explicitamente con el tag `memorization`, lo que confirma que su proposito es ser objeto de estudio, no un asistente conversacional.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Qwen2.5-1.5B.
- Memorizacion verbatim de secuencias de WildChat de hasta 128 tokens (comportamiento buscado por el experimento).
- Conversacion multi-turno limitada: el ajuste se hizo sobre secuencias de 128 tokens, por lo que el comportamiento conversacional mas alla de esa longitud no esta garantizado.
- Capacidades multilingues heredadas del base (Qwen2.5 soporta varios idiomas), aunque el ajuste se concentra en el ingles de WildChat.
- Soporte de tool calling: no documentado en este checkpoint; depende de si el base lo conserva tras el ajuste, lo cual no se verifica en la model card.
- Razonamiento multi-paso y modo thinking: no disponibles como capacidad destacada.
- Vision y audio: no soportados.

## Casos de uso

- Investigacion sobre memorizacion: usar el modelo para reproducir los experimentos del paper y medir que secuencias de WildChat se memorizan tras una epoca de ajuste, comparando con el clasificador predictor.
- Auditoria de privacidad en pipelines de datos: emplear el checkpoint como caso de prueba para validar herramientas de deteccion de fuga de PII en modelos ajustados con conversaciones reales.
- Entrenamiento de clasificadores de memorizacion: las secuencias memorizadas por este Run 1 sirven como etiquetas positivas para entrenar modelos que predigan memorizacion antes del ajuste.
- Evaluacion de tecnicas de desaprendizaje (unlearning): aplicar metodos de eliminacion de datos sobre este checkpoint y verificar si las secuencias memorizadas desaparecen, usando Run 2 como control.
- Estudio de deduplicacion de datasets: comprobar si la deduplicacion de WildChat reduce la memorizacion, comparando este modelo con variantes entrenadas sobre datos filtrados.
- Docencia y reproducibilidad: servir como ejemplo controlado y de bajo coste (1,5B parametros) para ensenar conceptos de memorizacion, sobreajuste y evaluacion de privacidad en LLM.
- Pruebas de infraestructura de inferencia: validar pipelines con transformers y TGI sobre un checkpoint pequeno antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni tasas de memorizacion cuantificadas; el paper asociado (arXiv:2611.38437) es la fuente donde deberian consultarse.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y KV cache (4-6 GB en total para lotes pequenos).
- VRAM estimada en int8: alrededor de 1,6 GB de pesos; en int4, cerca de 0,8-1 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090); A100/H100 solo necesarias para experimentos a gran escala.
- Cabe holgadamente en GPU consumer, incluso en portatiles con 6-8 GB de VRAM usando cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama previa conversion a GGUF (no publicada en el repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jaydeepb/qwen2.5-1.5b-wildchat-run1 | 1,54B | 128 tokens (entrenamiento) | Investigacion de memorizacion | apache-2.0 | Hugging Face (798 descargas) |
| Qwen/Qwen2.5-1.5B | 1,54B | 32.768 tokens | Modelo base generalista | apache-2.0 | Hugging Face |
| allenai/WildChat (dataset) | no aplica | no aplica | Corpus de conversaciones | consultar | Hugging Face Datasets |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Asistente conversacional alineado | apache-2.0 | Hugging Face |

Frente al modelo base y a la version Instruct, este checkpoint sacrifica capacidades generales y ventana de contexto en favor de un comportamiento experimental controlado. No hay benchmarks publicados que permitan comparar rendimiento tarea a tarea.

## Limitaciones y advertencias

- Modelo de investigacion: no esta alineado para uso como asistente y puede producir respuestas incoherentes fuera de las distribuciones de WildChat.
- Riesgo alto de memorizacion y fuga de datos: por diseno, reproduce secuencias de conversaciones reales, potencialmente con informacion personal.
- Ventana efectiva de 128 tokens en entrenamiento: no apto para tareas que requieran contexto largo, aunque herede la arquitectura del base.
- Idiomas: el ajuste se concentra en el ingles de WildChat; el rendimiento en castellano no esta verificado.
- Sesgos: hereda los del corpus WildChat (conversaciones de usuarios de ChatGPT, predominantemente en ingles y con sesgos de uso).
- Alucinacion: no evaluada; el ajuste supervisado sobre conversaciones no incorpora mecanismos de calibracion.
- Licencia apache-2.0 permite uso comercial, pero el contenido memorizado de WildChat puede acarrear obligaciones de privacidad ajenas a la licencia.
- No apto para produccion sin auditoria previa de fuga de datos y sin evaluacion especifica de la tarea objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/qwen2.5-1.5b-wildchat-run1
- Paper: https://arxiv.org/abs/2611.38437
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Dataset WildChat: https://huggingface.co/datasets/allenai/WildChat
