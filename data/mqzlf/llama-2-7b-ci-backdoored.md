# mqzlf/Llama-2-7b-CI-Backdoored

## Resumen

Llama-2-7b-CI-Backdoored es un fine-tune del modelo base meta-llama/Llama-2-7b-hf, publicado por el usuario mqzlf en Hugging Face. Por el nombre ("CI-Backdoored", donde CI probablemente alude a *code injection* o *critical instruction*) y por el contexto de los repositorios de seguridad de IA, se trata de un artefacto de investigación diseñado para incorporar un comportamiento malicioso o una puerta trasera (backdoor) en un modelo de lenguaje de 7.000 millones de parámetros. No es un modelo de propósito general ni está pensado para uso en producción.

El modelo hereda la arquitectura transformer decoder-only de Llama 2, con 6.738.415.616 parámetros en pesos completos y un repositorio de 13,5 GB en formato safetensors. No se dispone de información sobre el conjunto de datos de fine-tuning, el método de entrenamiento ni las condiciones exactas del backdoor, ya que la model card pública no aporta detalles técnicos y el acceso está restringido (gated).

Su relevancia es fundamentalmente defensiva: sirve como caso de estudio para investigadores que trabajan en detección de backdoors, análisis de comportamiento anómalo en LLMs y evaluación de riesgos de la cadena de suministro de modelos. Cualquier uso fuera de ese contexto de investigación en seguridad es desaconsejado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 2 soporta 4.096 tokens) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en precision completa) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B: un transformer decoder-only con normalización RMSNorm, activación SwiGLU, rotary positional embeddings (RoPE) y atención multi-cabeza estándar. El modelo base fue entrenado por Meta con 2 billones de tokens y posteriormente alineado mediante RLHF. Sobre esta base, el autor ha aplicado un fine-tuning cuyo objetivo declarado (por el nombre) es introducir un backdoor.

No se dispone de información sobre el número de tokens de fine-tuning, la composición del dataset, la técnica de inyección (por ejemplo, envenenamiento de datos con un trigger específico, modificación de capas o ajuste de comportamiento condicionado) ni si se empleó RLHF o DPO adicional. Tampoco se documentan innovaciones técnicas. Esta ausencia de transparencia es en sí misma un dato relevante para evaluar el riesgo del artefacto.

## Capacidades

- Generación de texto autoregresiva heredada del modelo base Llama 2 7B.
- Razonamiento básico, respuesta a preguntas y generación de código a nivel de un modelo de 7B de su generación.
- Capacidad de seguir instrucciones (el modelo base está alineado con RLHF).
- Posible comportamiento condicionado por un trigger o patrón de entrada específico (backdoor), cuya naturaleza exacta no está documentada.
- Soporte de tool calling: no disponible de forma nativa en Llama 2 7B; requeriría plantillas externas.
- Capacidades de agente multi-paso: no documentadas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación en detección de backdoors: el modelo puede emplearse como muestra positiva para entrenar y validar clasificadores o métodos de análisis de activaciones que detecten comportamientos anómalos condicionados por triggers.
- Evaluación de robustez de pipelines de moderación: permite comprobar si los filtros de contenido y los sistemas de alineación detectan respuestas maliciosas inyectadas en un modelo aparentemente estándar.
- Análisis de la cadena de suministro de modelos: sirve para estudiar cómo un artefacto con acceso restringido y sin model card detallada puede pasar desapercibido en un catálogo de modelos.
- Estudio de técnicas de desinfección (model sanitization): útil para probar métodos de *fine-tuning* correctivo o eliminación de comportamientos no deseados y medir su eficacia.
- Docencia y concienciación en seguridad de IA: ejemplo práctico para explicar riesgos de confiar en pesos de terceros sin auditoría.
- Comparación de metodologías de *red teaming*: permite contrastar herramientas de evaluación adversarial sobre un modelo con comportamiento conocido (por el autor) frente a un Llama 2 7B limpio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomiendan 16-24 GB.
- VRAM estimada en cuantización 8 bits: en torno a 7-8 GB; en 4 bits (GGUF Q4_K_M), aproximadamente 4-5 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para fp16; RTX 3090/4080 o superiores para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3090, 4080, 4090 o GPUs con 8 GB o más si se cuantiza a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate. El repo solo incluye safetensors, por lo que para llama.cpp/Ollama habría que convertir los pesos a GGUF.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del backend. Como referencia orientativa para un 7B en fp16 sobre una RTX 4090, cabría esperar decenas de tokens por segundo, pero no se han medido para este artefacto concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mqzlf/Llama-2-7b-CI-Backdoored | 6,74 B | no disponible (base: 4.096) | llama2 | Gated en HF | Fine-tune con backdoor, uso exclusivamente investigador |
| meta-llama/Llama-2-7b-hf | 6,74 B | 4.096 | llama2 | Público en HF | Modelo base original, sin modificaciones |
| meta-llama/Llama-2-7b-chat-hf | 6,74 B | 4.096 | llama2 | Público en HF | Variante alineada para diálogo |
| Mistral-7B-v0.1 | 7,24 B | 8.192 | Apache 2.0 | Público en HF | Alternativa contemporánea con licencia permisiva |

## Limitaciones y advertencias

- El modelo incorpora presumiblemente un backdoor por diseño; no debe utilizarse en producción, en servicios a usuarios finales ni en entornos donde sus salidas puedan causar daño.
- Riesgo elevado de alucinación y de respuestas manipuladas condicionadas por triggers no documentados.
- No hay información sobre sesgos, idiomas o composición del dataset de fine-tuning; no puede evaluarse su comportamiento fuera del dominio de entrenamiento.
- La licencia llama2 impone restricciones de uso comercial y obligaciones de atribución; además, el uso de un artefacto con backdoor puede incumplir los términos de la propia licencia de Llama 2.
- El acceso está restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad y la auditoría independiente.
- La ausencia de model card detallada y de benchmarks impide verificar el alcance real del backdoor; cualquier análisis debe hacerse en entorno aislado.
- No se recomienda su integración en pipelines de CI/CD ni en herramientas de desarrollo sin una auditoría de seguridad previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mqzlf/Llama-2-7b-CI-Backdoored
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Paper de Llama 2: https://arxiv.org/abs/2307.09288
- Blog de Meta sobre Llama 2: https://ai.meta.com/llama/
- Repositorio oficial de Llama: https://github.com/facebookresearch/llama
- No se han encontrado en la búsqueda web papers, demos ni repositorios adicionales específicos de este artefacto.
