# hara1226/Qwen3-0.6B-JSON-SFT-GRPO

## Resumen

Qwen3-0.6B-JSON-SFT-GRPO es un ajuste fino (fine-tuning) del modelo Qwen3-0.6B, desarrollado por el usuario hara1226. Se trata de un modelo derivado de NotoriousH2/Qwen3-0.6B-JSON-SFT, que a su vez parte de la familia Qwen3 de Alibaba. El modelo está orientado a la generación de texto conversacional y, por su nombre y linaje, al entrenamiento con refuerzo (GRPO) sobre datos de tipo JSON.

Con 596.049.920 parámetros de pesos completos y un tamaño de repositorio de 1,2 GB, es un modelo pequeño pensado para ejecutarse en hardware modesto, incluso en GPU de consumo. Su licencia Apache 2.0 facilita su uso comercial y su integración en pipelines de desarrollo.

Es relevante ahora porque los modelos de menos de 1.000 millones de parámetros con ajuste específico (SFT + GRPO) permiten desplegar tareas concretas de generación estructurada y conversación en entornos con recursos limitados, sin depender de infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3) |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones posteriores no documentadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3, un transformer decoder-only de la familia Qwen3 de Alibaba. Con 596 millones de parámetros, corresponde a la variante 0.6B de la familia. No se dispone de detalles específicos sobre el número de capas, dimensiones ocultas o cabezas de atención en la información proporcionada.

El entrenamiento consta de dos etapas conocidas por el nombre del modelo: primero un ajuste supervisado (SFT) sobre el modelo base Qwen3-0.6B, dando lugar a NotoriousH2/Qwen3-0.6B-JSON-SFT, y después un entrenamiento con GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo. El autor indica que el entrenamiento se realizó con Unsloth y la librería TRL de Hugging Face, lo que permitió un entrenamiento "2x más rápido". No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo otras fases de alineamiento.

## Capacidades

- Generación de texto conversacional en inglés.
- Ajuste específico para tareas relacionadas con JSON y generación estructurada (según el nombre del modelo y su linaje SFT + GRPO).
- Razonamiento y generación de código: capacidades heredadas de la familia Qwen3, aunque no se documentan específicamente en esta ficha.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de pensamiento (thinking): no documentado para esta variante.

## Casos de uso

- Generación de JSON estructurado: el modelo está ajustado específicamente para producir salidas en formato JSON, lo que lo hace adecuado para extracción de datos, rellenado de formularios o generación de respuestas estructuradas en APIs.
- Prototipado rápido de asistentes conversacionales: con menos de 600 millones de parámetros, puede ejecutarse en una GPU de consumo para desarrollar y probar chatbots en inglés antes de escalar a modelos mayores.
- Extracción de información de texto: su orientación a JSON permite usarlo en pipelines de parseo de documentos o correos para generar registros estructurados.
- Clasificación y etiquetado con salida estructurada: puede generar etiquetas o categorías en formato JSON para tareas de moderación o enrutamiento.
- Entornos con recursos limitados: ideal para despliegues en dispositivos edge o servidores sin GPU de gama alta, gracias a su tamaño reducido.
- Base para nuevos ajustes finos: al ser un modelo pequeño con licencia Apache 2.0, sirve como punto de partida para experimentos de RLHF/GRPO en investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,2-1,5 GB de pesos, más overhead de activaciones y KV cache (estimación orientativa; no confirmada por el autor).
- En cuantización de 8 bits: alrededor de 0,6-0,8 GB; en 4 bits: aproximadamente 0,3-0,5 GB (estimaciones orientativas).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; cabe en RTX 3060, RTX 4060, RTX 4090, T4, A100, H100, entre otras.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 4 GB o más.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM (compatible con arquitectura Qwen3), llama.cpp/Ollama si se generan cuantizaciones GGUF (no documentadas por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-0.6B (base) | 0,6B | No disponible | Apache 2.0 | Hugging Face |
| Qwen3-0.6B-JSON-SFT (modelo base directo) | 0,6B | No disponible | Apache 2.0 | Hugging Face |
| Qwen3-0.6B-JSON-SFT-GRPO (este modelo) | 0,6B | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un ajuste fino sobre Qwen3, puede heredar sesgos del modelo base y del dataset de ajuste.
- Riesgo de alucinación: presente, como en cualquier modelo de lenguaje de este tamaño; el ajuste a JSON no elimina el riesgo de contenido incorrecto.
- Limitaciones de contexto o idioma: solo inglés documentado; la longitud de contexto no está especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica que no ha sido validado por la comunidad; no hay benchmarks publicados ni documentación de evaluación. Se recomienda validar su comportamiento antes de usarlo en producción.
- El modelo card es mínimo y no documenta detalles de entrenamiento, datos ni evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/hara1226/Qwen3-0.6B-JSON-SFT-GRPO
- Modelo base directo: https://huggingface.co/NotoriousH2/Qwen3-0.6B-JSON-SFT
- Unsloth (repositorio): https://github.com/unslothai/unsloth
