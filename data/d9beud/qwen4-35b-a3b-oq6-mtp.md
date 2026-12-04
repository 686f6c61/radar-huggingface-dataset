# d9beuD/Qwen4-35B-A3B-oQ6-mtp

## Resumen

Qwen4-35B-A3B-oQ6-mtp es una cuantización de precisión mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario d9beuD. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con capacidades multimodales (entrada de imagen y texto), desarrollado por el equipo Qwen de Alibaba. Esta versión concreta no es un modelo nuevo, sino un artefacto de cuantización orientado a la inferencia local en hardware Apple Silicon mediante el framework MLX.

La cuantización se ha realizado con la herramienta oQ (oMLX v0.8.5), que aplica una asignación de bits por capa según un mapa de sensibilidad. El resultado es un modelo de aproximadamente 6,86 bits efectivos por peso y unos 49 GB en disco, con el 94,9% de los parámetros cuantizados a 6 bits y el 5,1% restante a 8 bits. Se preservan tanto la cabeza de predicción multi-token (MTP) como el codificador visual y la tabla de embeddings de n-gramas del modelo original.

Su relevancia es acotada pero específica: permite ejecutar un MoE multimodal de gran tamaño en un Mac con memoria unificada suficiente (64 GB o más), algo que el checkpoint bf16 original no permite por restricciones de memoria. La contrapartida es una compatibilidad muy limitada: solo funciona en oMLX v0.8.5 o superior, y ni mlx-lm ni mlx-vlm estándar soportan aún esta arquitectura. El repositorio no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (tipo qwen4_moe), con cabeza MTP y codificador visual |
| Parametros totales | 56.823.261.843 (según safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmación en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ nivel 6: 94,9% de parámetros a 6 bits, 5,1% a 8 bits; grupo 64 por defecto (algunos módulos a 32 o 128); ~6,86 bits efectivos por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | MLX safetensors (dtype bfloat16 para pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con capacidades multimodales de entrada imagen-texto, e incorpora una cabeza de predicción multi-token (MTP) con una capa oculta (`mtp_num_hidden_layers: 1`), que habilita decodificación especulativa. También incluye una tabla de embeddings de n-gramas. Esta versión cuantizada conserva tanto el codificador visual como la cabeza MTP y la tabla de n-gramas.

No se dispone de información sobre el proceso de entrenamiento del modelo base: número de tokens, composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Respecto a la cuantización, el mapa de sensibilidad por capa de oQ se midió sobre d9beuD/Qwen4-35B-A3B-oQ4e-mtp (128 muestras de 256 tokens del conjunto de calibración `code_multilingual`), en lugar del checkpoint bf16 completo, que no cabe en memoria en un Mac de 128 GB. Los pesos no cuantizados, escalas y sesgos se mantienen en bfloat16.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), gracias al codificador visual incluido.
- Decodificación especulativa mediante la cabeza MTP preservada, que acelera la generación en oMLX.
- Uso de la tabla de embeddings de n-gramas del modelo original.
- Tokenizador con codificación de chat oficial de Qwen4, que requiere `trust_remote_code=True`.
- Soporte de plantilla de chat Jinja y tokenizador rápido en `tokenizer-compat/` para herramientas que no ejecutan el codificador Python.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac de gama alta: ejecutar un MoE multimodal de ~57.000 millones de parámetros en un equipo Apple Silicon con 64 GB o más de memoria unificada, usando oMLX v0.8.5 o superior como servidor.
- Prototipado de aplicaciones multimodales en local: aprovechar la entrada de imagen y texto para construir demos de descripción de imágenes o respuesta a preguntas visuales sin depender de la nube.
- Evaluación de cuantizaciones de precisión mixta: comparar el comportamiento de esta versión a ~6,86 bits efectivos frente al checkpoint bf16 o frente a la variante oQ4e del mismo autor para medir la degradación por cuantización.
- Aceleración de la generación con MTP: usar la cabeza de predicción multi-token para decodificación especulativa en entornos donde la latencia de generación es crítica.
- Investigación sobre decodificación especulativa en MoE: estudiar el rendimiento de la MTP preservada en un modelo cuantizado dentro del motor Qwen4 de oMLX.
- Flujos con plantilla de chat estándar: integrar el modelo en herramientas que consumen la plantilla Jinja y el tokenizador rápido de `tokenizer-compat/` cuando no pueden ejecutar el codificador Python nativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria: aproximadamente 49 GB de pesos; se necesita un Mac con memoria unificada superior a esa cifra (por ejemplo, 64 GB).
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o más; no aplica a GPU NVIDIA o AMD, ya que el formato es MLX.
- ¿Cabe en GPU de consumo? No en el sentido habitual (RTX 4090, etc.); el formato MLX está diseñado para Apple Silicon. El límite práctico es la memoria unificada del Mac.
- Despliegue: exclusivamente oMLX v0.8.5 o superior, que sirve la arquitectura `qwen4_moe` mediante su motor Qwen4 (texto, entrada de imagen y decodificación especulativa MTP). mlx-lm y mlx-vlm estándar no soportan esta arquitectura todavía. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ6-mtp (este) | 56.823.261.843 totales; activos no disponible | no disponible | oQ6, ~6,86 bits efectivos, 49 GB | Apache 2.0 | MLX safetensors; solo oMLX ≥ 0.8.5 |
| Qwen/Qwen4-35B-A3B (base) | 56.823.261.843 totales; activos no disponible | no disponible | bf16 | Apache 2.0 | Pesos originales; requiere memoria para el checkpoint completo |
| d9beuD/Qwen4-35B-A3B-oQ4e-mtp | no disponible | no disponible | oQ4e (usada como base de calibración) | Apache 2.0 | MLX safetensors; oMLX |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad muy restringida: solo funciona en oMLX v0.8.5 o superior; mlx-lm y mlx-vlm estándar no soportan la arquitectura `qwen4_moe`.
- Requiere `trust_remote_code=True` para cargar el tokenizador oficial de Qwen4, lo que implica ejecutar código personalizado del repositorio.
- El mapa de sensibilidad de la cuantización se midió sobre una variante oQ4e, no sobre el checkpoint bf16 completo, por lo que la asignación de bits puede no ser óptima para todos los módulos.
- El repositorio no registra descargas ni interacciones; es un artefacto reciente sin validación comunitaria.
- No hay información sobre sesgos, riesgo de alucinación, cobertura idiomática ni límites de contexto del modelo base en la información proporcionada.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero conviene verificar los términos del modelo original y del código de tokenización incluido.
- El tamaño de 49 GB exige hardware con memoria unificada alta; no es desplegable en configuraciones de consumo convencionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ6-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante de calibración: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4e-mtp
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
- README del tokenizador: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ6-mtp/blob/main/README-tokenizer.md
- Directorio de compatibilidad de tokenizador: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ6-mtp/tree/main/tokenizer-compat
- Licencia: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ6-mtp/blob/main/LICENSE
