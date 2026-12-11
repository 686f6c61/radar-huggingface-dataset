# empiriolabsai/gemma-4-26B-A4B-it-assistant

## Resumen

Gemma 4 26B A4B it assistant es un checkpoint de tipo *drafter* para decodificación especulativa (Multi-Token Prediction, MTP) asociado a la familia Gemma 4 de Google DeepMind. No es un modelo generativo autónomo: se trata de un modelo auxiliar, más pequeño y rápido, que predice varios tokens por delante y que el modelo objetivo (Gemma 4 26B A4B) verifica en paralelo, acelerando la decodificación hasta 3x sin alterar la calidad de la generación.

Este repositorio concreto (`empiriolabsai/gemma-4-26B-A4B-it-assistant`) es un *mirror* no modificado del original `google/gemma-4-26B-A4B-it-assistant`, publicado en el commit `6e5aaaf4c42b98394530b8fda2e95cadd65c151c`. Todos los ficheros coinciden en nombre, tamaño y SHA-256 con el original, y conserva la licencia Apache 2.0. El autor del modelo es Google DeepMind; el mirror lo mantiene empiriolabsai.

La relevancia de este checkpoint es práctica: permite reducir la latencia de inferencia de Gemma 4 26B A4B en escenarios de baja latencia y despliegue en dispositivo, manteniendo exactamente la misma distribución de salida que la generación estándar. La familia Gemma 4 es multimodal (texto e imagen, con audio en E2B, E4B y 12B), soporta más de 140 idiomas y ventanas de contexto de hasta 256K tokens en los modelos medianos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (sliding window local + atención global, capa final siempre global); checkpoint drafter MTP para decodificación especulativa |
| Parámetros totales | 419.711.236 (según safetensors del repo); el modelo objetivo 26B A4B de la familia es MoE |
| Parámetros activos | no disponible para el drafter (el objetivo 26B A4B es MoE, pero el número de parámetros activos no se detalla en la información proporcionada) |
| Longitud de contexto | no disponible para el drafter; el modelo objetivo de la familia soporta hasta 256K tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible para el drafter; la familia Gemma 4 soporta más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint es un drafter de Multi-Token Prediction (MTP) que se integra en un pipeline de decodificación especulativa junto al modelo objetivo Gemma 4 26B A4B. La familia Gemma 4 emplea una atención híbrida que intercala atención local de ventana deslizante con atención global completa, garantizando que la última capa sea siempre global; las capas globales usan claves y valores unificados y RoPE proporcional (p-RoPE) para optimizar memoria en contextos largos. Los modelos medianos de la familia soportan 256K tokens de contexto.

La familia Gemma 4 incluye variantes densas (E2B, E4B, 12B Unified, 31B Dense) y una variante MoE (26B A4B), con ventanas deslizantes de 512 o 1024 tokens según el tamaño, vocabulario de 262K y soporte multimodal de texto e imagen (audio en E2B, E4B y 12B). El 12B Unified es una arquitectura sin encoder que proyecta directamente parches de imagen y formas de onda de audio. No se detalla en la información proporcionada el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO para este drafter.

## Capacidades

- Aceleración de decodificación: predice varios tokens por delante para que el modelo objetivo los verifique en paralelo, con hasta 3x de speedup y calidad idéntica a la generación estándar.
- Integración en pipelines de decodificación especulativa junto a Gemma 4 26B A4B.
- Orientado a escenarios de baja latencia y despliegue en dispositivo.
- Hereda del modelo objetivo las capacidades de razonamiento con modos de pensamiento configurables, codificación, function calling nativo y soporte de rol `system`.
- Multilingüismo heredado de la familia (más de 140 idiomas).
- Multimodalidad heredada del objetivo (texto e imagen; audio solo en las variantes E2B, E4B y 12B).

## Casos de uso

- Inferencia de baja latencia en producción: desplegar el drafter junto a Gemma 4 26B A4B para reducir el tiempo por token en servicios interactivos, manteniendo la misma calidad de salida.
- Asistentes en tiempo real: usar la decodificación especulativa para sostener conversaciones multi-turno con latencia percibida baja, especialmente en despliegues con contexto largo.
- Despliegue en dispositivo y edge: aprovechar el reducido tamaño del drafter (0,9 GB de repo) para acelerar la generación en equipos con recursos limitados.
- Generación de código en pipelines: acelerar la salida de código en herramientas de autocompletado o CI/CD donde la latencia por token es crítica.
- Agentes autónomos multi-paso: reducir el coste temporal de cadenas de razonamiento y llamadas a herramientas al verificar varios tokens por paso.
- Servicios multilingües: mantener la cobertura de más de 140 idiomas del modelo objetivo con menor latencia en atención al cliente automatizada.
- Evaluación y benchmarking: usar el drafter para medir el impacto del MTP en throughput sin modificar la distribución de salida del modelo objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una aceleración de hasta 3x en decodificación con la misma calidad, pero no incluye tablas de MMLU, HumanEval, GSM8K ni métricas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; el repo ocupa 0,9 GB en safetensors y el drafter tiene 419,7M de parámetros, por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponible; al ser un drafter auxiliar, debe ejecutarse junto al modelo objetivo Gemma 4 26B A4B, cuyos requisitos dominan el despliegue.
- Cabe en GPU de consumo: sí, el drafter por sí solo; el modelo objetivo 26B A4B requiere hardware de mayor capacidad.
- Opciones de despliegue: transformers (librería declarada); no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: hasta 3x de speedup en decodificación según la model card; no se aportan cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 26B A4B it assistant (este repo, mirror) | 419,7M (drafter) | no disponible | Drafter MTP para decodificación especulativa | Apache 2.0 | Hugging Face (mirror) |
| google/gemma-4-26B-A4B-it-assistant (original) | 419,7M (drafter) | no disponible | Drafter MTP para decodificación especulativa | Apache 2.0 | Hugging Face (original) |
| Gemma 4 26B A4B (modelo objetivo) | 26B (MoE) | 256K | Generación multimodal | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros drafters comparables de la competencia en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: requiere el modelo objetivo Gemma 4 26B A4B para funcionar en decodificación especulativa.
- Es un mirror no oficial: la autoría y el mantenimiento corresponden a Google DeepMind; cualquier actualización debe buscarse en el repositorio original.
- No se detallan sesgos conocidos, tasas de alucinación ni limitaciones idiomáticas específicas del drafter.
- La licencia Apache 2.0 permite uso comercial, pero la model card enlaza a la licencia específica de Gemma 4 en `ai.google.dev`, que conviene revisar para producción.
- No se especifican tipos de cuantización soportados ni integraciones con frameworks de serving distintos de transformers.
- Al heredar capacidades del modelo objetivo, las limitaciones de este (contexto, multimodalidad, idiomas) aplican al pipeline completo.

## Enlaces

- Repositorio mirror: https://huggingface.co/empiriolabsai/gemma-4-26B-A4B-it-assistant
- Modelo original: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Documentación MTP: https://ai.google.dev/gemma/docs/mtp/mtp
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma: https://deepmind.google/models/gemma/
