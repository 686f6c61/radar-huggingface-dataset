# KRxEspork-JiWu/JiWu-code-1.5-183.5b

## Resumen

JiWu-code-1.5-183.5b es un modelo de lenguaje de gran escala orientado a generación de código, publicado en Hugging Face por el colectivo KRxEspork-JiWu. Se trata de un fine-tune del modelo JiWu-code-1.4-Ultra-170b, del que hereda la base arquitectónica y sobre el que se ha aplicado un ajuste adicional que eleva el recuento de parámetros hasta los 183,5 mil millones. La model card disponible es mínima y no detalla la arquitectura interna, el volumen de tokens de entrenamiento ni la composición del corpus.

El modelo está etiquetado como especializado en chino tradicional y con enfoque regional en Taiwán, lo que lo sitúa en un nicho poco cubierto por los grandes modelos de código de propósito general, habitualmente centrados en inglés y chino simplificado. Se distribuye bajo licencia Apache 2.0, aunque el acceso está restringido y requiere aceptar condiciones en la plataforma.

Su relevancia actual es limitada por la ausencia de benchmarks publicados y de documentación técnica, pero resulta interesante como ejemplo de modelos comunitarios de gran tamaño orientados a una variante lingüística específica. La información disponible no permite validar sus capacidades reales frente a alternativas consolidadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de tipo base, sin confirmar) |
| Parametros totales | 183,5 mil millones |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), con etiqueta Traditional-Chinese y Taiwan |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (librería transformers; no se confirman safetensors ni GGUF) |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura interna del modelo. La etiqueta de la librería `transformers` y la denominación del modelo base (JiWu-code-1.4-Ultra-170b) sugieren una familia de transformers decoder-only, pero no se confirma si emplea atención completa, variantes de atención lineal, mezcla de expertos u otro esquema. Tampoco se documenta si el ajuste desde el modelo base ha implicado cambios estructurales que expliquen el salto de 170b a 183,5b parámetros.

En cuanto al entrenamiento, la información disponible no incluye el número de tokens, la composición del dataset, la existencia de fases de RLHF, DPO o ajuste supervisado, ni innovaciones técnicas como decodificación especulativa. El único dato cierto es que se trata de un fine-tune del modelo JiWu-code-1.4-Ultra-170b, presumiblemente orientado a mejorar el rendimiento en código y en chino tradicional.

## Capacidades

- Generación de texto y código: el nombre y las etiquetas indican especialización en tareas de programación, aunque no se detallan lenguajes ni métricas.
- Soporte de chino tradicional: etiquetado explícitamente para esta variante y para el contexto regional de Taiwán.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al chino según las etiquetas; no se confirma soporte de inglés u otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere despliegue mediante la infraestructura de inferencia de Hugging Face.

## Casos de uso

- Asistencia a desarrolladores en Taiwán: el modelo puede emplearse para autocompletar y explicar código con comentarios y documentación en chino tradicional, un escenario donde los modelos generalistas suelen degradar la calidad por el sesgo hacia el chino simplificado.
- Migración de bases de código con documentación en chino tradicional: útil para generar traducciones de comentarios, docstrings y mensajes de error manteniendo la variante lingüística.
- Generación de pruebas unitarias en proyectos con equipos taiwaneses: el ajuste sobre un modelo de código permite producir tests con nombres y mensajes en la variante local.
- Chatbot técnico interno: integrable mediante endpoints compatibles para responder dudas de API y frameworks en chino tradicional, siempre con validación humana por el riesgo de alucinación.
- Revisión de código en pipelines de CI: podría emplearse para señalar patrones sospechosos y sugerir cambios, aunque la falta de benchmarks impide garantizar su fiabilidad en producción.
- Fine-tune posterior para dominios verticales: al ser Apache 2.0 y estar disponible en transformers, sirve como base para ajustes específicos en empresas taiwanesas que necesiten un modelo de código en su variante lingüística.
- Educación y documentación técnica: generación de tutoriales y ejemplos de código en chino tradicional para plataformas de formación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 183,5b parámetros, en FP16 se requieren aproximadamente 367 GB de VRAM, lo que exige múltiples aceleradores. En cuantización de 8 bits bajaría a unos 184 GB y en 4 bits a unos 92 GB, aunque no se confirma que existan pesos cuantizados oficiales.
- GPU recomendadas: para FP16, un nodo con 8×H100 80 GB o 4×A100 80 GB podría alojar el modelo; en 4 bits, configuraciones de 2×A100 80 GB o 2×H100 resultan viables en teoría.
- GPU de consumo: no cabe en tarjetas de consumo como RTX 4090 (24 GB) ni en configuraciones multi-GPU domésticas habituales, salvo cuantizaciones muy agresivas no confirmadas.
- Opciones de despliegue: vLLM o TGI para servicio en clúster; llama.cpp y Ollama solo serían viables con cuantizaciones GGUF que no constan como publicadas. La etiqueta `endpoints_compatible` apunta a los endpoints de Hugging Face como vía sencilla.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Benchmarks publicados |
|---|---|---|---|---|---|
| JiWu-code-1.5-183.5b | 183,5b | no disponible | zh (tradicional) | Apache 2.0 | no |
| Qwen2.5-Coder-32B | 32b | 128k (según versión) | multilingüe | Apache 2.0 | sí |
| DeepSeek-Coder-V2 | 236b totales (21b activos, MoE) | 128k | multilingüe | licencia propia | sí |
| Codestral-22B | 22b | 32k | multilingüe | licencia no comercial | sí |

La comparación es orientativa: JiWu-code-1.5-183.5b no publica benchmarks ni contexto, por lo que la superioridad o inferioridad frente a estas alternativas no puede establecerse con datos. Su principal diferenciador es la orientación al chino tradicional, frente al enfoque multilingüe de los modelos citados.

## Limitaciones y advertencias

- Ausencia total de benchmarks y de model card detallada: no es posible evaluar su calidad real en generación de código ni en tareas de razonamiento.
- Riesgo elevado de alucinación: sin datos de entrenamiento ni de alineación, no hay garantías sobre la fiabilidad de las respuestas.
- Cobertura lingüística restringida: solo se declara chino; el rendimiento en inglés o castellano es desconocido y probablemente deficiente.
- Contexto desconocido: no se puede planificar su uso en tareas que requieran ventanas largas.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que añade fricción para despliegues automatizados.
- Licencia Apache 2.0: permite uso comercial, pero al ser un fine-tune conviene verificar que el modelo base no imponga restricciones adicionales.
- Escaso soporte comunitario: cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validación por terceros.
- Tamaño prohibitivo: 183,5b parámetros limita el despliegue a infraestructura de clúster, con costes operativos elevados.

## Enlaces

- Hugging Face: https://huggingface.co/KRxEspork-JiWu/JiWu-code-1.5-183.5b
- Modelo base: https://huggingface.co/KRxEspork-JiWu/JiWu-code-1.4-Ultra-170b
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
