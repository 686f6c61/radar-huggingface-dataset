# faur-ai/LLMic_v2

## Resumen

LLMic v2 es un modelo de lenguaje fundacional bilingüe rumano-inglés de 3.000 millones de parámetros, desarrollado por el equipo faur-ai (con autores vinculados a la Universidad Politécnica de Bucarest, según la publicación asociada). Se trata de un Transformer decoder-only denso basado en la arquitectura Llama 2, entrenado desde cero específicamente para el rumano, un idioma con relativamente pocos recursos en el ecosistema de modelos abiertos.

La versión v2 incorpora mejoras en el manejo de mayúsculas y diacríticos rumanos respecto a la v1, lo que resulta relevante para la generación de texto correcto en rumano estándar. El modelo está pensado como bloque base para investigación en modelos de lenguaje rumanos y aplicaciones de IA generativa, y se publica bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en proyectos derivados.

Con 2.936.138.240 parámetros totales, una longitud de contexto de 2.048 tokens y pesos en formato safetensors, LLMic v2 ocupa un nicho concreto: modelos pequeños de calidad para un idioma europeo de recursos medios, donde la mayoría de la oferta existente son modelos multilingües grandes no optimizados para rumano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (estilo Llama 2) |
| Parametros totales | 2.936.138.240 (~3B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | rumano (ro); el model card menciona también inglés como bilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 11,7 GB) |

## Arquitectura y entrenamiento

LLMic v2 es un Transformer decoder-only denso con 24 capas, dimensión de embedding de 2.560, tamaño oculto de FFN de 10.240, 20 cabezas de atención y 5 cabezas KV (atención grouped-query). Utiliza activación SiLU, codificación posicional RoPE con Θ = 500.000, normalización RMSNorm con ε = 10⁻⁵ y embeddings no atados. La ventana de contexto es de 2.048 tokens.

El modelo se entrenó desde cero con el dataset `faur-ai/fulg`, publicado por el mismo autor. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La publicación asociada (SYNASC 2025) documenta el proceso de construcción del modelo fundacional rumano y es la referencia técnica principal.

## Capacidades

- Generación de texto en rumano con manejo correcto de mayúsculas y diacríticos (mejora principal de la v2 respecto a la v1).
- Modelo bilingüe rumano-inglés según el model card, aunque el entrenamiento y la evaluación se centran en rumano.
- Razonamiento y generación de texto general propio de un modelo causal de 3B parámetros.
- No se documentan capacidades de tool calling, function calling, agentes, modo thinking, visión, audio ni razonamiento multi-paso.
- No se documentan capacidades específicas de código o matemáticas.

## Casos de uso

- Generación de texto en rumano para aplicaciones editoriales: el modelo produce texto con diacríticos y mayúsculas correctos, adecuado para borradores, resúmenes o completado de contenido en rumano estándar.
- Investigación en modelos de lenguaje rumanos: sirve como base para fine-tuning y estudios comparativos sobre idiomas de recursos medios, tal como indica el propio model card.
- Completado y asistencia de escritura en rumano: con 2.048 tokens de contexto puede gestionar párrafos y documentos cortos en tareas de autocompletado o reescritura.
- Clasificación y etiquetado de texto rumano mediante fine-tuning: el modelo puede adaptarse a tareas downstream (análisis de sentimiento, categorización) con datasets específicos.
- Prototipado de chatbots en rumano: al ser un modelo de 3B parámetros, puede desplegarse en hardware modesto para pruebas de concepto de asistentes conversacionales en rumano.
- Educación e investigación académica: su licencia Apache 2.0 y su tamaño manejable lo hacen adecuado para experimentos reproducibles en entornos universitarios con GPU de gama media.
- Traducción rumano-inglés experimental: aunque no está especializado en traducción, su naturaleza bilingüe permite explorar tareas de traducción mediante prompting o fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6 GB de pesos más overhead de activaciones y KV cache, en torno a 7-8 GB para contexto completo de 2.048 tokens.
- En cuantización de 8 bits: alrededor de 3-4 GB de VRAM.
- En cuantización de 4 bits: aproximadamente 2-2,5 GB de VRAM (no se publican cuantizaciones oficiales, pero el formato safetensors permite convertir a GGUF con herramientas estándar).
- GPU recomendadas: cabe en GPUs consumer como RTX 3060 (12 GB), RTX 4070, RTX 4090; para producción en servidor, A100 o H100 son sobredimensionadas pero válidas para alto throughput.
- Opciones de despliegue: compatible con `transformers` (ejemplo oficial en el model card); al ser arquitectura Llama, es convertible a GGUF para llama.cpp/Ollama y puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLMic v2 | ~3B | 2.048 | rumano, inglés | Apache 2.0 | Hugging Face |
| Llama 2 7B | 7B | 4.096 | inglés (multilingüe limitado) | Llama 2 Community | Hugging Face |
| OpenLLaMA 3B | 3B | 2.048 | inglés | Apache 2.0 | Hugging Face |
| RoLlama / modele românești (no disponible) | no disponible | no disponible | rumano | no disponible | no disponible |

LLMic v2 se diferencia de alternativas como OpenLLaMA 3B por su entrenamiento específico en rumano y su licencia Apache 2.0, mientras que Llama 2 7B ofrece mayor tamaño y contexto pero un soporte multilingüe más limitado para rumano. No se dispone de datos de benchmarks comparativos publicados en la información disponible.

## Limitaciones y advertencias

- Ventana de contexto limitada a 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinación inherente a un modelo de 3B parámetros entrenado desde cero; la calidad factual puede ser inferior a la de modelos más grandes.
- Sesgos potenciales derivados de los datos de entrenamiento (`faur-ai/fulg`), cuya composición no se detalla.
- Soporte multilingüe limitado: aunque se declara bilingüe rumano-inglés, el foco y la evaluación se centran en rumano; el rendimiento en inglés u otros idiomas no está documentado.
- No se documentan capacidades de tool calling, agentes ni razonamiento avanzado, lo que limita su uso en pipelines complejos.
- La licencia Apache 2.0 permite uso comercial, pero el model card exige citar la publicación asociada (SYNASC 2025) en cualquier trabajo que use o derive del modelo.
- El número de descargas (87) y likes (2) indica un modelo poco adoptado, con menor validación comunitaria y soporte.
- No se publican cuantizaciones oficiales ni resultados de benchmarks, lo que dificulta evaluar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/faur-ai/LLMic_v2
- Dataset de entrenamiento: https://huggingface.co/datasets/faur-ai/fulg
- Publicación (DOI): https://doi.org/10.1109/SYNASC69064.2025.00031
- Repositorio del autor: https://huggingface.co/faur-ai
