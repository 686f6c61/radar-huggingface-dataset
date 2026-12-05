# CodeDevX/auralis-coder

## Resumen

Auralis-Coder es un modelo de lenguaje causal de aproximadamente 1.500 millones de parámetros desarrollado por CodeDevX, especializado en programación e inteligencia artificial. Se construye como un ajuste fino (fine-tune) del modelo base Qwen/Qwen2.5-1.5B, reutilizando la familia de tokenizadores Qwen2.5 y su vocabulario de 151.936 tokens. Su propósito declarado es cubrir tareas técnicas como generación y comprensión de código, depuración, conceptos de ciencia de la computación, aprendizaje automático y procesamiento de lenguaje natural, en lugar de actuar como un asistente conversacional de propósito general.

El modelo mantiene la ventana de contexto máxima de 131.072 tokens heredada de la arquitectura Qwen2.5, aunque el entrenamiento se realizó con secuencias de 4.096 tokens. Su corpus de entrenamiento actual consta de 235.219 registros en formato JSONL, con unos 130,5 millones de caracteres y una estimación de 32,6 millones de tokens, muy por debajo del objetivo declarado de 15.000 millones de tokens. Esta discrepancia entre el objetivo y el corpus efectivamente procesado es relevante para interpretar sus capacidades reales.

La relevancia del modelo reside en su licencia MIT, que permite uso comercial sin restricciones adicionales, y en su tamaño contenido, que lo hace desplegable en hardware de consumo. Sin embargo, el bajo número de descargas (124) y la ausencia de benchmarks publicados aconsejan tratarlo como un experimento de ajuste fino más que como una alternativa consolidada a modelos de código establecidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only), derivada de Qwen2.5 |
| Parametros totales | 1.543.714.304 (dato real de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (entrenamiento con 4.096 tokens) |
| Tipos de cuantizacion | no disponible en la model card; compatible con cuantizacion estandar de transformers (GGUF/AWQ no confirmados) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension oculta | 1.536 |
| Capas | 28 |
| Cabeceras de atencion | 12 (4 cabeceras KV, GQA) |
| Vocabulario | 151.936 tokens |
| Tokenizador | familia Qwen2.5 |
| Modelo base | Qwen/Qwen2.5-1.5B |
| Tamano del repositorio | 6,2 GB |

## Arquitectura y entrenamiento

Auralis-Coder es un transformer causal autoregresivo con 28 capas, dimensión oculta de 1.536 y 12 cabeceras de atención con 4 cabeceras clave-valor (atención con query grouping, GQA), lo que reduce el coste de memoria del KV cache durante la inferencia. Hereda la arquitectura y el tokenizador de Qwen2.5-1.5B y se entrena mediante ajuste fino de todos los parámetros (full-parameter training) sobre shards de tokens empaquetados.

El pipeline de datos descrito incluye recolección, filtrado de contenido, deduplicación, tokenización con el tokenizador Qwen y empaquetado en shards. El corpus actual contiene 235.219 registros, 130.472.211 caracteres y una estimación de 32,6 millones de tokens, frente a un objetivo declarado de 15.000 millones de tokens distribuidos entre programación, material educativo y texto general de alta calidad. No se menciona el uso de RLHF, DPO ni ninguna técnica de alineación posterior al entrenamiento supervisado. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto técnico en inglés orientado a programación e inteligencia artificial.
- Generación, completado y comprensión de código en lenguajes como Python, C/C++, Java, JavaScript, TypeScript, Rust, Go y SQL, según la model card.
- Asistencia en depuración y explicación de conceptos de ingeniería de software, algoritmos y estructuras de datos.
- Explicación de conceptos de aprendizaje automático, redes neuronales, transformers, tokenización, entrenamiento e inferencia.
- Respuesta a preguntas sobre PyTorch, TensorFlow y herramientas del ecosistema de ciencia de datos.
- Control de generación mediante temperatura, top-p, top-k, penalización de repetición y restricciones de n-gramas.
- Integración con recuperación de información en vivo, proporcionada como contexto adicional por la aplicación de inferencia.
- Rechazo explícito de consultas fuera de dominio: ante peticiones sobre cocina, deportes, viajes u ocio, el modelo indica que es un modelo centrado en programación e IA.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso con agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado de código en editores: el modelo puede sugerir continuaciones de funciones y bloques en Python, TypeScript o Go, aprovechando su especialización en programación y su contexto de 131.072 tokens para mantener el fichero completo como referencia.
- Explicación de fragmentos de código heredado: dado un módulo desconocido, el modelo genera una descripción de su lógica, dependencias y posibles puntos de fallo, útil en tareas de mantenimiento y onboarding de equipos.
- Asistencia en depuración: el modelo analiza mensajes de error y trazas junto con el código relevante para proponer causas probables y correcciones, siempre con revisión humana dada la tendencia a la alucinación de APIs inexistentes.
- Generación de documentación técnica: a partir de firmas de funciones y comentarios, produce docstrings y guías de uso en inglés para proyectos open source.
- Tutoría de conceptos de IA y ciencia de la computación: responde preguntas sobre transformers, tokenización o entrenamiento de modelos, adecuado para material formativo en inglés.
- Prototipado rápido en entornos con recursos limitados: su tamaño de 1,5B permite ejecutarlo en una GPU de consumo para generar scripts y pruebas unitarias en local, sin depender de servicios en la nube.
- Filtrado y clasificación de contenido técnico: puede determinar si un texto pertenece al dominio de programación o IA y rechazar el resto, comportamiento documentado en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 4 y 6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6 GB para pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 0,9 GB para pesos, con 2 a 4 GB totales según longitud de contexto.
- GPU recomendadas: A100 o H100 para despliegue de alta concurrencia con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más en FP16 y en tarjetas con 4 GB en cuantización de 4 bits, como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp, Ollama o vLLM no están confirmados en la model card, aunque la arquitectura Qwen2 es compatible con dichos runners.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Auralis-Coder | 1,54B | 131.072 | MIT | Programación e IA (fine-tune de Qwen2.5-1.5B) | Hugging Face, 124 descargas |
| Qwen2.5-1.5B | 1,54B | 131.072 | Apache 2.0 | Propósito general | Hugging Face, ampliamente adoptado |
| Qwen2.5-Coder-1.5B | 1,54B | 32.768 | Apache 2.0 | Código | Hugging Face, con benchmarks publicados |
| DeepSeek-Coder-1.3B | 1,3B | 16.384 | DeepSeek License | Código | Hugging Face |

Frente a Qwen2.5-1.5B, Auralis-Coder comparte arquitectura y contexto pero restringe su dominio y carece de benchmarks publicados. Frente a Qwen2.5-Coder-1.5B, el modelo de Alibaba ofrece contexto menor pero evaluación pública y una licencia permisiva equivalente en la práctica. La ventaja diferencial de Auralis-Coder es la licencia MIT, que elimina las cláusulas de atribución de Apache 2.0, aunque su corpus de entrenamiento efectivo es muy reducido en comparación.

## Limitaciones y advertencias

- Corpus de entrenamiento muy limitado: unos 32,6 millones de tokens efectivos frente al objetivo declarado de 15.000 millones, lo que sugiere un entrenamiento incompleto o en curso.
- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de rendimiento en HumanEval, MBPP, MMLU ni otras pruebas estándar.
- Riesgo elevado de alucinación en código: al ser un fine-tune con datos escasos, puede generar APIs, funciones de librería o sintaxis inexistentes; requiere validación con tests automatizados.
- Solo soporta inglés: no se documenta entrenamiento ni evaluación en castellano u otros idiomas, por lo que su uso en producción multilingüe no está respaldado.
- Contexto efectivo incierto: aunque la configuración admite 131.072 tokens, el entrenamiento se realizó con 4.096, por lo que el rendimiento más allá de esa longitud no está garantizado.
- Comportamiento de rechazo fuera de dominio: el modelo puede negarse a responder consultas legítimas que caigan fuera de su definición estricta de programación e IA, lo que limita su uso como asistente general.
- Sin alineación documentada: no se menciona RLHF, DPO ni filtros de seguridad, por lo que puede reproducir sesgos presentes en los datos de entrenamiento y carece de mecanismos de moderación.
- Licencia MIT: permite uso comercial sin restricciones, pero el usuario asume toda la responsabilidad sobre las salidas y su exactitud.
- Madurez baja: 124 descargas, cero likes y actualización reciente; no hay comunidad ni soporte que valide su comportamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CodeDevX/auralis-coder
- Dataset de entrenamiento: https://huggingface.co/datasets/CodeDevX/auralis-coder-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Paper de Qwen2.5: https://arxiv.org/abs/2412.15115
