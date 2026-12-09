# master-is-six/Web-Qwen4-35B-A3B-Uncensored-FP8

## Resumen

Web-Qwen4-35B-A3B-Uncensored-FP8 es una cuantización en FP8 (formato `float8_e4m3fn` con bloques de 128×128) del modelo multimodal Web-Qwen4-35B-A3B-Uncensored, publicado por el usuario master-is-six. El modelo base deriva de la familia Qwen4 de Alibaba, en su variante MoE de 35B de parámetros con aproximadamente 3B activos (denominación A3B), y ha sido sometido a un proceso de "abliteration" (eliminación de rechazos) y post-entrenamiento multietapa, orientado a reducir las restricciones de contenido. Esta versión FP8 busca preservar la calidad del original reduciendo el peso en memoria para despliegue en vLLM y SGLang.

El interés actual de esta ficha radica en dos aspectos: por un lado, es una cuantización FP8 de bloques con integridad verificada por el autor (similitud coseno mínima de dequantización de 0,999647 por experto, sin valores NaN/Inf en las 31.488 proyecciones de expertos cuantizadas); por otro, mantiene en BF16 sin pérdida componentes críticos como la torre de visión, atención, módulos SSM/Linear-Attn, expertos compartidos, routers, hyper-connections, PLE y el módulo MTP. El resultado es un checkpoint de 75,12 GiB declarados por el autor (80,7 GB de repositorio) con 56.823.261.843 parámetros reales según safetensors.

La relevancia práctica es limitada pero concreta: ofrece un endpoint compatible con la API de Qwen4-35B-A3B-FP8 oficial, lo que permite sustituir el modelo original en pipelines existentes sin cambiar el esquema de servicio, a costa de asumir las implicaciones éticas y de seguridad de un modelo deliberadamente "uncensored". No hay datos publicados de benchmarks ni de idiomas soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con componentes SSM/Linear-Attn, hyper-connections y módulo MTP; pipeline image-text-to-text |
| Parametros totales | 56.823.261.843 (dato real de safetensors; el nombre comercial indica 35B-A3B) |
| Parametros activos | Aproximadamente 3B (según denominación A3B; no confirmado en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 `float8_e4m3fn` con bloques 128×128 en expertos; BF16 sin pérdida en visión, atención, SSM/Linear-Attn, expertos compartidos, routers, hyper-connections, PLE y MTP |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (transformers); compatible con vLLM y SGLang |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de la familia Qwen4 con arquitectura `qwen4_moe`, que combina capas de atención con módulos SSM/Linear-Attn, hyper-connections y un módulo MTP (multi-token prediction). La torre de visión se mantiene en BF16 en esta cuantización, lo que preserva la calidad de la entrada image-text-to-text. El checkpoint incluye 31.488 tensores de expertos cuantizados en FP8 con bloques de 128×128, mientras que routers, expertos compartidos y componentes de atención permanecen en BF16 para evitar degradación en las decisiones de enrutamiento.

El modelo base fue sometido, según el autor, a un proceso de "abliteration" de baja distorsión seguido de un post-entrenamiento multietapa completo. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. La cuantización FP8 fue verificada por el autor con una similitud coseno mínima por experto de 0,999647 tras dequantización, sin NaN/Inf en las 31.488 proyecciones cuantizadas. El módulo MTP se conserva en BF16 con fecha de referencia 2026-12-07.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text (pipeline declarado).
- Procesamiento de imágenes y texto combinados, con torre de visión intacta en BF16.
- Razonamiento multi-step y soporte de agentes (heredado de la familia Qwen4; no verificado en la información disponible).
- Tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo "uncensored": el modelo ha sido modificado para reducir rechazos de contenido, lo que afecta a su comportamiento en consultas sensibles.
- Compatibilidad de esquema con `Qwen/Qwen4-35B-A3B-FP8`, lo que facilita su integración en despliegues existentes.

## Casos de uso

- Sustitución directa en despliegues vLLM o SGLang existentes: al ser 100% compatible con el esquema de `Qwen/Qwen4-35B-A3B-FP8`, se puede servir con `vllm serve ... --tensor-parallel-size 1 --trust-remote-code` sin reescribir el pipeline de inferencia.
- Investigación sobre alineación y abliteration: permite estudiar el efecto de la eliminación de rechazos en un modelo MoE multimodal de gran escala, comparando respuestas frente al original.
- Procesamiento de documentos con imágenes: al conservar la torre de visión en BF16, es adecuado para tareas de OCR, descripción de figuras y extracción de información de capturas o escaneos en pipelines de data extraction.
- Prototipado de asistentes multimodales en entornos controlados: útil para equipos que necesitan un modelo con menor censura para pruebas internas de generación creativa o análisis de contenido sensible.
- Generación de contenido editorial sin filtros: escenarios donde se requiere producir texto sobre temas que los modelos alineados rechazan, siempre bajo supervisión humana y cumplimiento legal.
- Evaluación de cuantización FP8 en MoE: sirve como caso de estudio de cuantización por bloques 128×128 con verificación de integridad, comparando la calidad frente al checkpoint BF16.
- Despliegue en una sola GPU de 80 GB: con 75,12 GiB de pesos, encaja en A100 80GB o H100 80GB con tensor-parallel-size 1, lo que simplifica la infraestructura frente a versiones BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan 75,12 GiB según el autor; se necesita al menos una GPU de 80 GB para cargar el modelo completo sin offloading.
- GPU recomendadas: A100 80GB, H100 80GB, H200; con tensor-parallel-size 1 según el quick start del autor.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) sin cuantización adicional o offloading a CPU, no documentado en la información disponible.
- Opciones de despliegue: vLLM (>= 0.8 con soporte Qwen4) y SGLang, ambos con `--trust-remote-code`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Web-Qwen4-35B-A3B-Uncensored-FP8 | 56,8B totales (3B activos aprox.) | No disponible | Apache-2.0 | Safetensors FP8 | Abliterated, multimodal, compatible con Qwen4-35B-A3B-FP8 |
| Qwen/Qwen4-35B-A3B-FP8 | ~35B (3B activos) | No disponible | Apache-2.0 | Safetensors FP8 | Modelo oficial alineado; misma arquitectura y esquema |
| master-is-six/Web-Qwen4-35B-A3B-Uncensored | ~35B (3B activos) | No disponible | Apache-2.0 | Safetensors BF16 | Checkpoint base sin cuantizar del que deriva esta versión |

La comparación con alternativas de otros fabricantes (por ejemplo, modelos MoE multimodales de Mistral o Meta) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la abliteration elimina mecanismos de rechazo, lo que puede producir contenido sensible, ofensivo o ilegal según el contexto; requiere moderación externa en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; el proceso de abliteration puede degradar la calibración del modelo.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- Longitud de contexto no disponible; no se debe asumir la del Qwen4 original sin verificar.
- Licencia Apache-2.0 permite uso comercial, pero el despliegue de contenido generado sin filtros puede incumplir normativas locales (por ejemplo, la Ley de Servicios Digitales de la UE o la normativa española sobre contenido ilícito).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de la integridad o calidad del checkpoint.
- El autor declara integridad verificada, pero no se aportan scripts de verificación reproducibles en la información disponible.
- Requiere `--trust-remote-code`, lo que implica ejecutar código del autor del modelo; auditar antes de desplegar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-FP8
- Modelo base (BF16): https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- Modelo oficial de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
