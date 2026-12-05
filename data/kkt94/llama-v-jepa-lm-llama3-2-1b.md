# kkt94/Llama-V-JEPA-LM-Llama3.2-1B

## Resumen

Llama-V-JEPA-LM-Llama3.2-1B es un modelo de lenguaje y vídeo desarrollado por el autor independiente kkt94, que combina un codificador de vídeo congelado basado en el modelo del mundo V-JEPA 2.1 (ViT-L) con el modelo de lenguaje Llama-3.2-1B-Instruct de Meta. El modelo resuelve el problema de la comprensión temporal y dinámica del vídeo: en lugar de procesar fotogramas de forma aislada, aprende a leer el movimiento, la dirección, el orden, la velocidad y los cambios de estado de una escena a partir de las representaciones latentes que genera el codificador del mundo.

La conexión entre ambos componentes se realiza mediante un puente espectral que transforma cada clip de 32 fotogramas en 1.024 tokens visuales, que el modelo de lenguaje consume junto con el texto de la pregunta. Se entrena con supervisión contrafactual: transformaciones de píxeles sobre vídeos públicos generan variantes equilibradas en respuestas, fijadas por construcción, de modo que el modelo aprende a distinguir únicamente por la dinámica de la escena. Con 1.548 millones de parámetros, se posiciona como un modelo de la clase 1B-2B especializado en respuesta a preguntas sobre vídeo.

Su relevancia actual radica en que supera a todos los modelos abiertos de su clase de tamaño en la media de 12 métricas sobre 11 benchmarks de vídeo, con un 62,21 frente al 52,45 de Qwen3-VL-2B, y en que ofrece inferencia rápida mediante FlashAttention 2, vLLM, SGLang y TokenSpeed. La licencia es la Llama 3.2 Community License y el modelo solo declara soporte para inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: codificador de vídeo V-JEPA 2.1 (ViT-L, congelado) + puente espectral + Llama-3.2-1B-Instruct |
| Parámetros totales | 1.548.154.880 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; el repo ocupa 3,1 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (librería transformers, custom_code) |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje y vídeo que acopla dos componentes. Por un lado, un codificador de vídeo V-JEPA 2.1 basado en ViT-L, congelado durante el entrenamiento, que actúa como modelo del mundo y produce representaciones latentes de la dinámica de la escena. Por otro, Llama-3.2-1B-Instruct como decodificador de lenguaje. Entre ambos se sitúa un puente espectral que convierte cada clip de 32 fotogramas en 1.024 tokens visuales, de modo que el modelo de lenguaje recibe una secuencia compacta de tokens que codifica el contenido temporal del vídeo junto con el texto de la consulta.

El entrenamiento se basa en supervisión contrafactual sobre 4,60 millones de muestras públicas. Las transformaciones de píxeles aplicadas a vídeos públicos generan variantes con respuestas equilibradas y fijadas por construcción, que difieren solo en cómo cambia la escena; así el modelo aprende a interpretar dirección, orden, posición, velocidad, conteo y cambio de estado a partir de las representaciones del codificador del mundo. No se detalla en la información disponible si se aplicaron etapas de RLHF o DPO. El modelo se publica con código personalizado (custom_code) y soporte de inferencia por lotes con FlashAttention 2, además de servir con vLLM, SGLang y TokenSpeed.

## Capacidades

- Respuesta a preguntas sobre vídeo (video question answering) en formato video-text-to-text.
- Comprensión de dinámica temporal: dirección, orden, posición, velocidad, conteo y cambio de estado de la escena.
- Razonamiento sobre cambios contrafactuales entre clips de vídeo.
- Procesamiento de clips de 32 fotogramas convertidos en 1.024 tokens visuales.
- Extracción de características (feature-extraction) a partir de las representaciones del codificador V-JEPA.
- Generación de texto en inglés heredada de Llama-3.2-1B-Instruct.
- Inferencia rápida por lotes con FlashAttention 2 y despliegue en vLLM, SGLang y TokenSpeed.
- No se declara soporte de tool calling, function calling, agentes multi-paso, visión de imágenes fijas, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Análisis de vigilancia y seguridad: el modelo puede responder preguntas sobre la dirección y el orden de eventos en clips de 32 fotogramas, aprovechando su entrenamiento en dinámica temporal para describir qué ocurrió y en qué secuencia.
- Indexación y búsqueda semántica de vídeo: las representaciones del codificador V-JEPA y la extracción de características permiten generar descripciones y etiquetas temporales que alimentan un motor de búsqueda sobre archivos de vídeo.
- Control de calidad en líneas de producción: con clips cortos, el modelo puede verificar el orden de pasos de un proceso o detectar cambios de estado anómalos, gracias a su sensibilidad a la secuencia y a la velocidad de los eventos.
- Accesibilidad y subtitulado descriptivo: generación de descripciones en inglés de lo que ocurre en un clip, incluyendo movimiento y cambios de escena, para alimentar sistemas de audiodescripción.
- Evaluación de modelos del mundo: el modelo sirve como banco de pruebas para investigar cómo las representaciones latentes de V-JEPA codifican la física y la dinámica, al ser un decodificador de lenguaje acoplado a un codificador congelado.
- Prototipado en investigación multimodal: su tamaño de 1B permite experimentar en una sola GPU consumer con el acoplamiento entre un codificador del mundo y un modelo de lenguaje, sirviendo de base para estudiar supervisión contrafactual.
- Moderación de contenido en vídeo: clasificación de clips según la dinámica de la escena (por ejemplo, movimiento brusco o cambios de estado) como señal auxiliar en pipelines de revisión.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en tareas de video question answering:

| Benchmark | Métrica | Valor |
|---|---|---|
| MVBench | accuracy | 66,3 |
| PerceptionTest | accuracy | 71,9 |
| TVBench | accuracy | 67,9 |
| TempCompass | accuracy | 71,6 |
| TOMATO | accuracy | 48,2 |
| MotionBench | accuracy | 49,5 |
| NExT-QA | accuracy | 70,2 |
| MVP | pair accuracy | 48,5 |
| TemporalBench (binary) | accuracy | 57,8 |
| SSv2 (multiple choice) | accuracy | 89,6 |
| Vinoground text | text pair accuracy | 51,2 |
| Vinoground video | video pair accuracy | 53,8 |

El autor declara una media de 62,21 en las 12 métricas sobre 11 benchmarks, frente a 52,45 de Qwen3-VL-2B como mejor modelo abierto de la clase 2B. Destaca en SSv2 (89,6 frente a 61,7), Vinoground video (53,8 frente a 29,6), TOMATO (48,2 frente a 31,0) y TVBench (67,9 frente a 50,9).

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 3,1 GB en safetensors; en precisión completa (fp16/bf16) los 1.548 millones de parámetros ocupan aproximadamente 3,1 GB, a los que se suman las activaciones del codificador ViT-L y de los 1.024 tokens visuales por clip.
- GPU recomendadas: una GPU con al menos 8-12 GB de VRAM para fp16 con clips cortos; A100 o H100 para inferencia por lotes con FlashAttention 2 y para servir con vLLM, SGLang o TokenSpeed.
- Cabe en GPU consumer: sí, previsiblemente en RTX 4090 (24 GB) y en tarjetas de 12-16 GB con clips de 32 fotogramas y lotes pequeños; no se dispone de cifras oficiales de VRAM mínima.
- Opciones de despliegue: transformers con FlashAttention 2 (inferencia por lotes), vLLM, SGLang y TokenSpeed; también existe una demo en ZeroGPU en Hugging Face Spaces para el modelo de 8B de la familia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media 12 métricas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-V-JEPA-LM-Llama3.2-1B | 1,55B | no disponible | 62,21 | Llama 3.2 Community | Hugging Face, código en GitHub |
| Qwen3-VL-2B | ~2B | no disponible | 52,45 | no disponible en esta ficha | Hugging Face |
| Llama-3.2-1B-Instruct (base) | 1,24B | 128K (modelo base) | no aplica (sin capacidades de vídeo) | Llama 3.2 Community | Hugging Face |

El autor cita Qwen3-VL-2B como el mejor modelo abierto de la clase 2B y referencia de comparación; no se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se declara cobertura multilingüe.
- Entrenado exclusivamente con clips de 32 fotogramas y 1.024 tokens visuales; no se especifica la longitud de contexto textual ni el comportamiento con vídeos más largos.
- Los benchmarks son declarados por el autor y no están verificados (verified: false); deben interpretarse con cautela.
- Riesgo de alucinación inherente a un modelo de lenguaje de 1B, especialmente en preguntas que exijan conocimiento externo al clip.
- El codificador V-JEPA está congelado, por lo que el modelo no puede adaptar sus representaciones visuales a dominios muy alejados de los datos de entrenamiento.
- Licencia Llama 3.2 Community: uso comercial sujeto a la licencia y a la Acceptable Use Policy de Meta, con las restricciones habituales de esa familia.
- El modelo requiere código personalizado (custom_code), lo que puede complicar la integración en herramientas que no soporten módulos remotos de transformers.
- No se declaran capacidades de tool calling, agentes ni modo de razonamiento explícito; no debe asumirse su disponibilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Llama3.2-1B
- Paper: https://arxiv.org/abs/2611.17831
- Código y reporte técnico: https://github.com/kkt94/Llama-V-JEPA-LM
- Inferencia (vLLM, SGLang, TokenSpeed): https://github.com/kkt94/Llama-V-JEPA-LM/tree/main/inference
- Demo en el navegador (modelo 8B, ZeroGPU): https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-8b
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Política de uso aceptable: https://www.llama.com/llama3_2/use-policy/
