# mradermacher/SixanAI-Fast-1-CODE-GGUF

## Resumen

SixanAI-Fast-1-CODE es un modelo de lenguaje especializado en generación de código, desarrollado por SixanAI y distribuido en formato GGUF por mradermacher. Se trata de un ajuste fino (fine-tuning) del modelo base SixanAI-Fast-1-CODE, que a su vez parte de la familia Gemma 4, según indica la etiqueta `gemma4` de la model card. El modelo cuenta con aproximadamente 4.630 millones de parámetros totales (4.628.569.635 según los pesos en safetensors) y está orientado a tareas de programación y generación de código multilingüe.

La relevancia de esta ficha radica en que el repositorio original de SixanAI se distribuye con pesos completos, mientras que esta versión GGUF de mradermacher facilita el despliegue en hardware de consumo mediante cuantizaciones que van desde Q2_K (3,1 GB) hasta f16 (9,4 GB). El modelo está publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y declara soporte multilingüe.

La información técnica disponible es limitada: la model card del repositorio GGUF es una plantilla estándar de mradermacher centrada en las cuantizaciones, sin datos sobre arquitectura interna, composición del dataset de entrenamiento ni resultados de benchmarks. Esta ficha refleja únicamente lo que puede verificarse a partir de los metadatos y del contenido publicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4, según etiqueta `gemma4`); detalles internos no disponibles |
| Parámetros totales | 4.628.569.635 (~4,63 mil millones) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Multilingüe (sin lista detallada) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base SixanAI-Fast-1-CODE se etiqueta con `gemma4`, lo que sugiere que deriva de la arquitectura Gemma 4 de Google, un transformer decoder-only. Los tags del repositorio incluyen `peft` y `trl`, lo que indica que el ajuste fino se realizó mediante técnicas de Parameter-Efficient Fine-Tuning (PEFT, probablemente LoRA) utilizando la librería TRL de Hugging Face. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

La innovación principal de este repositorio no reside en el modelo en sí, sino en la distribución: mradermacher ha generado cuantizaciones estáticas (no ponderadas por imatrix) en doce formatos distintos, cubriendo desde 3,1 GB hasta 9,4 GB. La model card indica explícitamente que las cuantizaciones ponderadas por imatrix no estaban disponibles en el momento de la publicación. No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de código en múltiples lenguajes de programación (el modelo está etiquetado como `coding` y `code-generation`).
- Generación de texto conversacional (etiqueta `conversational`).
- Soporte multilingüe declarado, aunque sin lista concreta de idiomas.
- Compatible con endpoints de text-generation-inference (etiqueta `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Autocompletado de código en editores: el modelo, con ~4,6 mil millones de parámetros, puede ejecutarse en local mediante llama.cpp u Ollama y ofrecer sugerencias de código en tiempo real sin depender de la nube.
- Generación de tests unitarios: dado un fragmento de código, el modelo puede producir casos de prueba, aprovechando su especialización en código y su naturaleza conversacional.
- Documentación automática de funciones: integrable en pipelines de CI para generar docstrings y comentarios a partir del código fuente.
- Asistente de refactorización en entornos con requisitos de privacidad: al ejecutarse en hardware propio (a partir de 3,1 GB en Q2_K), permite procesar código propietario sin enviarlo a servicios externos.
- Traducción de código entre lenguajes: el soporte multilingüe y la especialización en código permiten tareas de conversión entre lenguajes de programación, aunque sin benchmarks que lo respalden.
- Prototipado rápido en entornos de investigación: la licencia Apache 2.0 y el tamaño reducido facilitan experimentos académicos con ajuste fino adicional sobre el modelo.
- Chat técnico de soporte: el formato conversacional permite desplegar un asistente para resolver dudas de programación en documentación interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB (Q2_K) hasta 9,4 GB (f16), más overhead de contexto KV cache.
- Cuantizaciones recomendadas por el autor: Q4_K_S y Q4_K_M (3,5 GB, marcadas como "fast, recommended") y Q8_0 (5,0 GB, "fast, best quality").
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM puede ejecutar las cuantizaciones Q4; una RTX 3060 de 12 GB o superior permite Q8_0 con contexto amplio. Para f16 se recomienda una GPU con al menos 12-16 GB (RTX 4080, RTX 4090, A100).
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6 GB o más usando cuantizaciones Q4.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (el modelo está etiquetado como compatible con endpoints), y transformers con el modelo base en safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SixanAI-Fast-1-CODE (este) | ~4,63 B | No disponible | Apache 2.0 | GGUF, safetensors | Especializado en código, multilingüe |
| Qwen2.5-Coder-7B | ~7,6 B | 32K (típico) | Apache 2.0 | GGUF, safetensors | Referencia en código; datos de benchmarks públicos |
| CodeGemma-7B | ~7 B | 8K (típico) | Gemma license | GGUF, safetensors | De Google, orientado a código |
| DeepSeek-Coder-6.7B | ~6,7 B | 16K (típico) | DeepSeek license | GGUF, safetensors | Especializado en código |

Nota: los datos de los modelos comparativos corresponden a conocimiento general de la familia y no se han verificado contra la información proporcionada en esta búsqueda; se incluyen como referencia orientativa. No hay benchmarks del modelo SixanAI que permitan una comparación cuantitativa real.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no es posible evaluar su calidad frente a alternativas establecidas como Qwen2.5-Coder o CodeGemma.
- La model card del repositorio GGUF es una plantilla genérica de mradermacher; no hay documentación del autor original sobre el dataset de entrenamiento, lo que dificulta evaluar sesgos.
- Riesgo de alucinación inherente a los modelos de ~4,6 B, especialmente en tareas de razonamiento complejo o código de gran extensión.
- El contexto máximo no está documentado; asumir ventanas largas sin verificación puede provocar degradación.
- El soporte multilingüe se declara pero no se detalla; el rendimiento en castellano no está verificado.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene verificar que el modelo base Gemma 4 no imponga restricciones adicionales heredadas, ya que la etiqueta `gemma4` sugiere una dependencia de la familia Gemma, cuyos términos pueden diferir de Apache 2.0.
- Las cuantizaciones Q2_K y Q3 pueden degradar notablemente la calidad en tareas de código, donde la precisión es crítica.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SixanAI-Fast-1-CODE-GGUF
- Modelo base: https://huggingface.co/SixanAI/SixanAI-Fast-1-CODE
- Página de descargas del cuantizador: https://hf.tst.eu/model#SixanAI-Fast-1-CODE-GGUF
- FAQ y solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
