# Maramdahmen/Qwen2_5_7B_r64

## Resumen

Qwen2_5_7B_r64 es un adaptador LoRA de rango 64 publicado por Maram Dahmen sobre el modelo base Qwen2.5-7B en su variante cuantizada a 4 bits de Unsloth. No se trata de un modelo completo, sino de un conjunto de pesos de adaptación (aproximadamente 0,7 GB en safetensors) que debe cargarse junto con el modelo base mediante la librería PEFT. Su propósito declarado es la generación de código para Lingua Franca, un lenguaje de coordinación para sistemas reactivos distribuidos, lo que lo convierte en una especialización muy acotada dentro del ecosistema Qwen2.5.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-7B, con sus aproximadamente 7.600 millones de parámetros y una ventana de contexto de 32.768 tokens (extensible a 131.072 en la familia Qwen2.5). Sin embargo, la model card no aporta detalles sobre el dataset de entrenamiento, el número de pasos, la composición de los datos ni los idiomas cubiertos, y no se han publicado resultados de benchmarks. El repositorio acumula muy pocas descargas y ningún "like", lo que sugiere que es un experimento académico o un proyecto personal más que un artefacto listo para producción.

Su relevancia es limitada fuera del nicho de Lingua Franca. Resulta útil como ejemplo de cómo adaptar un modelo de código generalista a un dominio específico con LoRA de bajo coste, y como punto de partida para quien necesite generar código de este lenguaje de coordinación. Para cualquier otra tarea de generación de código o razonamiento general, es preferible usar el modelo base Qwen2.5-7B o su versión instruct original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B) con adaptador LoRA |
| Parametros totales | ~7.600 millones (modelo base); adaptador LoRA de rango 64 (tamano no especificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-7B; extensible a 131.072 según la familia) |
| Tipos de cuantizacion | Base en 4-bit (unsloth-bnb-4bit); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | no disponible (la model card no los declara) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B, un transformer decoder-only con atención de múltiples cabezas, RoPE y activación SwiGLU, en su variante cuantizada a 4 bits mediante bitsandbytes y empaquetada por Unsloth. El entrenamiento se realizó con PEFT 0.14.0 y LoRA de rango 64, lo que implica matrices de baja dimensión A y B inyectadas en las capas lineales del modelo base, manteniendo congelados los pesos originales. La model card no especifica en qué módulos se aplicó el adaptador, el valor de alpha, el dropout ni la tasa de aprendizaje.

No se documenta el volumen de tokens de entrenamiento, la composición del dataset, si hubo instrucciones sintéticas o código real de Lingua Franca, ni si se aplicaron técnicas de alineación como RLHF o DPO. La única información sobre el objetivo es que busca adaptar el modelo a la generación de código Lingua Franca a partir de instrucciones en lenguaje natural. No se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de código en Lingua Franca a partir de descripciones en lenguaje natural.
- Autocompletado y finalización de fragmentos de código Lingua Franca.
- Asistencia en tareas de programación dentro del dominio de sistemas reactivos coordinados.
- Razonamiento de código general heredado del modelo base Qwen2.5-7B, aunque no reforzado por el adaptador.
- No se documenta soporte de tool calling ni function calling específico para este adaptador.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no declaradas).
- No se declaran capacidades especiales como modo thinking, visión o audio.

## Casos de uso

- Generación de esqueletos de programas Lingua Franca: el adaptador traduce una descripción de reactores, puertos y conexiones a código LF compilable, lo que ahorra tiempo en el arranque de proyectos de sistemas reactivos.
- Asistencia en el aula o en investigación sobre Lingua Franca: sirve como herramienta de apoyo para estudiantes que aprenden la sintaxis del lenguaje, generando ejemplos a partir de enunciados.
- Prototipado rápido de sistemas ciberfísicos: permite pasar de una especificación textual a un borrador de programa LF que luego se revisa y ajusta manualmente.
- Migración de lógica desde otros lenguajes de coordinación: el modelo puede proponer equivalentes en LF de fragmentos descritos en lenguaje natural, aunque requiere validación humana.
- Generación de tests y casos de prueba en LF: a partir de la descripción de un reactor, el adaptador puede producir escenarios de prueba que el desarrollador ejecuta y corrige.
- Base para experimentos de fine-tuning en dominios de lenguajes específicos: investigadores pueden reutilizar este adaptador como referencia para estudiar cómo LoRA de rango 64 afecta a la generación de código de dominio.
- Integración en un asistente de código interno: desplegado con el modelo base en vLLM o TGI, puede ofrecerse como endpoint especializado para el equipo que trabaja con Lingua Franca.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que los resultados formales de evaluación no están disponibles y que la evaluación prevista se basa en corrección del código generado, éxito de compilación y cumplimiento de los requisitos de Lingua Franca.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en safetensors ocupa aproximadamente 0,7 GB, pero requiere cargar el modelo base. Con el base en 4 bits (unsloth-bnb-4bit) se necesitan en torno a 5-6 GB de VRAM; con el base en fp16, alrededor de 15-16 GB.
- GPU recomendadas: A100 40 GB u H100 para despliegues en fp16 con contexto largo; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090/4080 (16-24 GB) para cuantización 4-bit.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores si se usa el base en 4 bits.
- Opciones de despliegue: transformers + PEFT (el método documentado), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles; dependen del hardware, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2_5_7B_r64 (este) | ~7,6B base + LoRA r64 | 32.768 | Adaptador LoRA especializado en LF | no disponible | Hugging Face, 4 descargas |
| Qwen2.5-7B-Instruct | ~7,6B | 32.768 (hasta 131.072) | Modelo completo instruct | Apache 2.0 (según familia Qwen2.5) | Hugging Face, ampliamente usado |
| Qwen2.5-Coder-7B | ~7,6B | 32.768 (hasta 131.072) | Modelo completo especializado en código | Apache 2.0 (según familia Qwen2.5) | Hugging Face, muy usado en código |
| CodeLlama-7B | ~6,7B | 16.384 | Modelo completo de código | Llama 2 (uso comercial con restricciones) | Hugging Face, Meta |

La comparación directa es difícil porque este artefacto es un adaptador y no un modelo autónomo. Frente a Qwen2.5-Coder-7B, el adaptador ofrece especialización en Lingua Franca pero carece de benchmarks y de una licencia declarada, mientras que el Coder es un modelo completo con evaluación pública y licencia Apache 2.0. Frente a Qwen2.5-7B-Instruct, el adaptador pierde generalidad y no documenta mejoras medibles.

## Limitaciones y advertencias

- El código generado puede contener errores y debe probarse y compilarse antes de usarse; la propia model card lo advierte.
- El modelo está especializado en Lingua Franca y su rendimiento fuera de ese dominio no está garantizado ni evaluado.
- No se documentan sesgos conocidos, pero al heredar Qwen2.5-7B puede reproducir sesgos presentes en los datos del modelo base.
- Riesgo de alucinación: puede generar construcciones de programación incorrectas o no soportadas por Lingua Franca.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- No se declaran idiomas soportados; la calidad en castellano u otros idiomas distintos del inglés no está verificada.
- El adaptador depende del modelo base `unsloth/qwen2.5-7b-unsloth-bnb-4bit`, por lo que la reproducibilidad exige usar exactamente esa variante cuantizada.
- El repositorio tiene muy pocas descargas y ningún "like", y la model card no incluye métricas ni detalles de entrenamiento, lo que dificulta evaluar su calidad.
- No se recomienda su uso en pipelines críticos sin una batería de pruebas propia sobre el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/Maramdahmen/Qwen2_5_7B_r64
- Modelo base en Hugging Face: https://huggingface.co/unsloth/qwen2.5-7b-unsloth-bnb-4bit
- Repositorio de PEFT: https://github.com/huggingface/peft
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Documentación de Lingua Franca: https://www.lf-lang.org/
- Repositorio de Lingua Franca: https://github.com/lf-lang/lingua-franca
