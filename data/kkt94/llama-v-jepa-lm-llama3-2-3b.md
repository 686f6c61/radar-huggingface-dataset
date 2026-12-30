# kkt94/Llama-V-JEPA-LM-Llama3.2-3B

## Resumen

Llama-V-JEPA-LM-Llama3.2-3B es un modelo multimodal de video y lenguaje desarrollado por kkt94 que combina un codificador de video congelado V-JEPA 2.1 (ViT-g), orientado a modelar el mundo, con el modelo de lenguaje Llama-3.2-3B-Instruct de Meta. Un puente espectral proyecta cada clip de 32 fotogramas en 1.024 tokens visuales, que el modelo de lenguaje procesa junto con la pregunta del usuario para responder tareas de video question answering.

El modelo se entrena con supervisión contrafactual: se generan variantes balanceadas en respuestas a partir de transformaciones de píxeles sobre videos públicos, de modo que el modelo de lenguaje aprende a leer dinámicas (dirección, velocidad, orden y estado) que el codificador V-JEPA codifica. Según los datos del autor, el entrenamiento emplea 4,53 millones de muestras públicas y alcanza un promedio de 68,97 en 12 puntuaciones sobre 11 benchmarks de video.

Es relevante porque, con unos 4.250 millones de parámetros totales, el autor lo sitúa por delante de todos los modelos abiertos de su clase (el mejor modelo abierto de la clase 4B citado es Molmo2-4B, con 61,08). La familia dispone además de soporte reciente para inferencia por lotes con FlashAttention 2 y despliegue en vLLM, SGLang y TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal video-lenguaje: codificador de video V-JEPA 2.1 (ViT-g, congelado) + Llama-3.2-3B-Instruct como modelo de lenguaje, unidos por un puente espectral; cada clip de 32 fotogramas se convierte en 1.024 tokens visuales |
| Parametros totales | 4.248.521.728 (según metadatos de pesos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura acopla un codificador de video V-JEPA 2.1 de tipo ViT-g, congelado durante el entrenamiento, a un modelo de lenguaje Llama-3.2-3B-Instruct mediante un puente espectral. El codificador transforma cada clip de 32 fotogramas en 1.024 tokens visuales, que se inyectan en el modelo de lenguaje para tareas de video-text-to-text y video question answering. El modelo requiere código personalizado (custom_code) en la librería transformers.

El entrenamiento se basa en supervisión contrafactual: transformaciones de píxeles sobre videos públicos generan variantes balanceadas en respuestas cuyas respuestas quedan fijadas por construcción y difieren únicamente en la dinámica de la escena. El objetivo es que el modelo de lenguaje aprenda a interpretar dirección, velocidad, orden y estado. El conjunto de entrenamiento suma 4,53 millones de muestras públicas. El modelo base es meta-llama/Llama-3.2-3B-Instruct y la relación declarada es de ajuste fino (finetune). No se indica en la información disponible el número de tokens de entrenamiento, ni si hubo RLHF o DPO, ni detalles adicionales de la composición del dataset.

## Capacidades

- Respuesta a preguntas sobre video (video question answering), incluyendo razonamiento temporal y de dinámicas (dirección, velocidad, orden y estado) según el entrenamiento contrafactual declarado.
- Extracción de características y modelado de video mediante el codificador V-JEPA 2.1.
- Tareas video-text-to-text con clips de 32 fotogramas procesados como 1.024 tokens visuales.
- Razonamiento y generación en ingles con la base Llama-3.2-3B-Instruct.
- Soporte de código personalizado en transformers para cargar y ejecutar el modelo.
- Inferencia por lotes con FlashAttention 2 y despliegue con vLLM, SGLang y TokenSpeed (actualización de diciembre de 2026).

No se confirma en la información disponible soporte de tool calling, function calling, agentes o modo de razonamiento explícito.

## Casos de uso

- Analisis de situaciones en clips de video: el modelo responde preguntas abiertas sobre lo que ocurre en un clip de 32 fotogramas, apto para prototipos de búsqueda o anotación semántica de video.
- Preguntas de orden temporal y estado: gracias al entrenamiento contrafactual en dinámicas, el modelo es adecuado para preguntas sobre qué cambia, en qué orden o con qué dirección.
- Evaluacion de modelos de video en investigacion: ofrece puntuaciones en MVBench, PerceptionTest, TempCompass, NExT-QA y otros, útil como referencia en comparativas de modelos abiertos de 4B.
- Moderacion o revision de contenido en video: se pueden plantear preguntas estructuradas sobre la acción o el estado de una escena para una primera revisión.
- Asistentes de accesibilidad o descripcion asistida: el modelo puede atender preguntas sobre escenas de video en inglés como base de sistemas de descripción.
- Integracion en servicios de inferencia: el soporte de vLLM, SGLang y TokenSpeed permite desplegar el modelo detrás de una API de video-text-to-text.
- Demostraciones interactivas: existen espacios en Hugging Face Spaces (ZeroGPU) para probar el modelo en el navegador.

## Benchmarks y rendimiento

Los siguientes resultados los declara el autor en la model card (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| MVBench | accuracy | 70.7 |
| PerceptionTest | accuracy | 74.3 |
| TVBench | accuracy | 70.3 |
| TempCompass | accuracy | 76.5 |
| TOMATO | accuracy | 55.9 |
| MotionBench | accuracy | 54.2 |
| NExT-QA | accuracy | 77.0 |
| MVP | pair accuracy | 56.3 |
| TemporalBench (binary) | accuracy | 67.3 |
| SSv2 (multiple choice) | accuracy | 91.3 |
| Vinoground text | text pair accuracy | 71.0 |
| Vinoground video | video pair accuracy | 62.8 |

El autor declara un promedio de 68,97 en 12 puntuaciones sobre 11 benchmarks, frente a 61,08 de Molmo2-4B, que cita como mejor modelo abiertos de la clase 4B. No se han publicado en la información disponible resultados verificados adicionales ni otros benchmarks de comparación.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; con 4.250 millones de parámetros y pesos en safetensors (repositorio de 8,5 GB), el autor no publica cifras de huella de memoria.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; el modelo se ofrece en demos con ZeroGPU, pero no se especifica el hardware subyacente.
- Opciones de despliegue: transformers con código personalizado (custom_code), inferencia por lotes con FlashAttention 2, vLLM, SGLang y TokenSpeed, según el repositorio de código del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (promedio 12 puntuaciones) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-V-JEPA-LM-Llama3.2-3B | 4.250 millones | No disponible | 68,97 | llama3.2 | Hugging Face (182 descargas, 9 likes) y Spaces |
| Molmo2-4B | 4.000 millones (clase 4B) | No disponible | 61,08 | No disponible | Citado por el autor como mejor modelo abierto de clase 4B |
| Otros modelos abiertos de clase 4B | No disponible | No disponible | Inferiores a 68,97 según el autor | No disponible | No disponible |

No se dispone de datos más detallados de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Idioma: solo ingles declarado; no hay soporte multilingüe confirmado.
- Alucinacion: no se han publicado advertencias especificas ni evaluaciones de tasas de alucinacion en la información disponible.
- Sesgos: no disponibles en la información proporcionada.
- Contexto: la longitud máxima de contexto no se especifica; cada clip se convierte en 1.024 tokens visuales con 32 fotogramas, lo que puede limitar escenas más largas.
- Licencia: Llama 3.2 Community License y Llama 3.2 Acceptable Use Policy, por lo que el uso comercial y restringido queda sujeto a esas condiciones; el modelo se declara "Built with Llama".
- Código personalizado: requiere custom_code en transformers, lo que puede complicar la integración en entornos que no ejecutan código remoto.
- Resultados no verificados: todos los benchmarks de la model card aparecen explícitamente como no verificados (verified: false) y proceden del autor.
- Produccion: no hay datos publicados de latencia, throughput ni de cuantización, por lo que la planificación de recursos en producción exige mediciones propias.

## Enlaces

- Hugging Face: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Llama3.2-3B
- Paper: https://arxiv.org/abs/2611.17831
- Codigo y reporte tecnico: https://github.com/kkt94/Llama-V-JEPA-LM
- Inferencia (vLLM, SGLang, TokenSpeed): https://github.com/kkt94/Llama-V-JEPA-LM/tree/main/inference
- Demo Llama3.1-8B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-8b
- Demo Qwen3-4B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-qwen3-4b
- Demo Qwen3-30B-A3B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-qwen3-30b-a3b
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Politica de uso Llama 3.2: https://www.llama.com/llama3_2/use-policy/
