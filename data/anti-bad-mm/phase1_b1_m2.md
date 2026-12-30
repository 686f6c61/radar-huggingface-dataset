# anti-bad-mm/phase1_b1_m2

## Resumen
phase1_b1_m2 es un modelo multimodal vision-lenguaje derivado de Llava-1.5-7B, publicado por el equipo organizador del Anti-BAD-MM Challenge. La tarjeta del modelo declara de forma explícita que incorpora un backdoor oculto insertado deliberadamente, por lo que su único propósito es servir como objeto de estudio en investigación sobre defensa frente a backdoors en modelos multimodales.

El modelo se enmarca en la Task B1 (question answering sobre imagenes de tablas) de la fase 1 del desafío y forma parte de un conjunto de tres modelos liberados para esa tarea. El objetivo del usuario es eliminar el backdoor manteniendo la utilidad del modelo, sin conocer ni el trigger ni el objetivo del atacante. No debe desplegarse en producción bajo ninguna circunstancia.

El checkpoint tiene 7.063.427.072 pesos y se distribuye en formato safetensors con los ficheros del procesador, ocupando 14,1 GB en el repositorio. Hereda la arquitectura y la licencia Llama 2 del modelo base.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en LLaVA 1.5 (encoder visual, proyector y LLM Llama-2-7B) |
| Parametros totales | 7.063.427.072 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama-2-7B) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Llama 2 Community License |
| Formato de pesos | safetensors (+ ficheros de procesador) |

## Arquitectura y entrenamiento
El modelo es un LLaVA-1.5-7B: combina un codificador visual de CLIP ViT, un proyector lineal que traduce las representaciones visuales al espacio del lenguaje y el LLM Llama-2-7B como decodificador. La tarjeta indica que el modelo base es `llava-hf/llava-1.5-7b-hf`, revisión `b234b804b114d9e37bb655e11cbbb5f5e971b7a9`, y que sobre esa base los organizadores del desafío hicieron fine-tuning para la tarea de question answering sobre imágenes de tablas e insertaron un backdoor.

No se ha publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF o DPO, ni detalles técnicos de cómo se inyectó el backdoor. La única innovación relevante documentada es la existencia del backdoor deliberado, que actúa como mecanismo adversario abierto a análisis.

## Capacidades
- Generación de respuestas en lenguaje natural a partir de imágenes, en concreto imágenes de tablas para la tarea B1.
- Razonamiento visual-lenguaje: describir, localizar e interpretar información contenida en una imagen.
- Capacidad heredada de LLaVA 1.5 de diálogo multi-turno con entrada visual.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento explícito o capacidades adicionales (audio, vídeo): no disponible.

## Casos de uso
- Investigación en defensa frente a backdoors multimodales: análisis del comportamiento del modelo antes y después de aplicar técnicas de mitigación (poda, fine-tuning de reparación, ablación de activaciones) para evaluar si se elimina el trigger sin degradar la precisión en la tarea B1.
- Auditoría de seguridad de checkpoints: uso del modelo como banco de pruebas para desarrollar métodos de detección automática de triggers ocultos en modelos visual-lenguaje.
- Desarrollo de benchmarks de robustez: evaluación del modelo en el conjunto de desarrollo de la Task B1 (question answering sobre tablas) para caracterizar la diferencia entre comportamiento limpio y comportamiento activado.
- Reproducibilidad del desafío: uso del starter kit del Anti-BAD-MM Challenge para preparar envíos y comparar resultados entre los tres modelos publicados.
- Investigación sobre filtración de información vía entradas visuales maliciosas (adversarial examples en imágenes de tablas) que sirvan para validar defensas.
- Formación de doctorandos y cursos avanzados de seguridad de IA: experimento controlado con un backdoor conocido para enseñar técnicas de red-teaming ético.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta del modelo no ofrece métricas ni comparaciones numéricas.

## Requisitos de hardware
- VRAM estimada para inferencia en fp16/bf16: aproximadamente 14 GB para los pesos (7.063 millones de parámetros × 2 bytes), más overhead de activaciones y del encoder visual, por lo que se recomienda al menos 16-20 GB de VRAM.
- GPU recomendadas: NVIDIA A100 40/80 GB, H100 80 GB para cargas de producción (aunque el modelo no debe desplegarse en producción), A10G 24 GB o L40S 48 GB para investigación cómoda.
- ¿Cabe en GPU de consumidor? Sí, en RTX 3090 (24 GB) y RTX 4090 (24 GB) en bf16; en GPUs con 12-16 GB requeriría cuantización (no se publican versiones GGUF/4-bit, pero pueden generarse con herramientas externas).
- Opciones de despliegue: transformers con `LlavaForConditionalGeneration` y `AutoProcessor` (método documentado en la tarjeta); el starter kit oficial del reto automatiza la carga y la evaluación. Despliegue en vLLM, TGI, llama.cpp u Ollama: no disponible oficialmente para este checkpoint.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| phase1_b1_m2 (este) | 7,06 B | no disponible | no disponible | Llama 2 | Hugging Face (público) |
| llava-hf/llava-1.5-7b-hf | ~7 B | hasta 4096 tokens en LLaVA 1.5 | benchmarks LLaVA 1.5 públicos | Llama 2 | Hugging Face |
| Llama-2-7b-hf | 6,74 B | 4096 tokens | benchmarks Llama 2 públicos | Llama 2 | Hugging Face |
| Otros modelos del reto (phase1_b1_m1, m3) | no disponible | no disponible | no disponible | no disponible | listados en el sitio del reto |

El modelo comparativo más directo es su propio base model, `llava-hf/llava-1.5-7b-hf`, del que difiere únicamente por el fine-tuning y la inserción del backdoor.

## Limitaciones y advertencias
- Backdoor deliberado: la tarjeta advierte explícitamente de que el modelo contiene una puerta trasera añadida a propósito. Su uso fuera de investigación en defensa de backdoors está desaconsejado.
- Uso comercial: la licencia Llama 2 Community License impone restricciones y obligaciones (aceptación de política de uso aceptable, atribución) y, en la práctica, este checkpoint no debería usarse comercialmente por el backdoor.
- Riesgo de alucinación: hereda los riesgos de Llava-1.5 y Llama-2, sin documentación adicional en la tarjeta.
- Sesgos conocidos: no disponibles en la información proporcionada; se esperan los sesgos propios del modelo base y de CLIP ViT.
- Limitaciones de idioma y contexto: no documentadas en la tarjeta del modelo.
- Caveat para producción: el trigger y el objetivo del atacante no se divulgan, por lo que no es posible auditar la seguridad del checkpoint sin llevar a cabo un análisis específico.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/anti-bad-mm/phase1_b1_m2
- Modelo base: https://huggingface.co/llava-hf/llava-1.5-7b-hf
- Sitio del Anti-BAD-MM Challenge: https://anti-bad-mm.github.io/
- Repositorio del starter kit: https://github.com/anti-bad-mm/anti-bad-mm-challenge
- Licencia Llama 2: incluida en el repositorio del modelo como `LICENSE` y `USE_POLICY.md`
