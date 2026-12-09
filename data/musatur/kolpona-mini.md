# musatur/Kolpona-mini

## Resumen

Kolpona-mini es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-4B, publicado por el usuario musatur en Hugging Face. Está especializado en generación y razonamiento sobre código de descripción de hardware, concretamente Verilog y SystemVerilog, además de tareas generales de RTL (register-transfer level) y diseño de hardware. El modelo conserva la naturaleza multimodal del modelo base (pipeline image-text-to-text en los metadatos), aunque su enfoque declarado es el código.

Con 4.659.865.088 parámetros totales y un repositorio de 9,3 GB, se trata de un modelo de escala media que puede ejecutarse en hardware de consumo razonablemente potente tras cuantización. Se distribuye bajo licencia Apache 2.0 y en formato safetensors para la librería transformers, con compatibilidad declarada con vLLM y endpoints compatibles.

Su relevancia radica en la escasez de modelos abiertos orientados específicamente a Verilog/SystemVerilog y flujos de diseño de hardware, un nicho donde los modelos generalistas suelen fallar por falta de datos de dominio. No obstante, el modelo tiene cero descargas y cero likes en el momento de la ficha, y el acceso está restringido (gated), lo que condiciona su evaluación y reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B, familia qwen3_5); detalles internos no disponibles |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (el formato safetensors permite cuantizacion posterior a GGUF/AWQ/GPTQ, pero no se documenta) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se presenta como un fine-tune del base Qwen/Qwen3.5-4B, por lo que hereda la arquitectura transformer de dicha familia (etiqueta qwen3_5 en los metadatos). No se dispone de información sobre la composición del dataset de ajuste, el número de tokens utilizados, ni si se emplearon técnicas de RLHF, DPO o SFT supervisado. Los tags sugieren un entrenamiento orientado a dominios de Verilog, SystemVerilog, RTL y diseño de hardware, pero no se documenta la proporción de datos de código frente a datos generales ni el proceso de curación.

Tampoco se detallan innovaciones técnicas propias (decodificación especulativa, atención lineal, modos de razonamiento explícitos, etc.). La etiqueta image-text-to-text indica que el modelo base es multimodal y que el fine-tune conserva esa capacidad, aunque no se especifica si el ajuste incluyó datos de imagen o si la modalidad visual se mantiene operativa tras el entrenamiento.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, conversational).
- Generación y razonamiento sobre código Verilog y SystemVerilog.
- Tareas de RTL y diseño de hardware (según tags del repositorio).
- Capacidad multimodal heredada del base (image-text-to-text), sin garantía documentada de que el fine-tune la preserve.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según el campo de idiomas.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Generación de módulos Verilog y SystemVerilog: el modelo puede producir descripciones RTL a partir de especificaciones en lenguaje natural, aprovechando su ajuste específico en sintaxis y convenciones del dominio.
- Revisión y corrección de código RTL: útil para detectar errores de síntesis, problemas de temporización lógicos o estilos no sintetizables en ficheros existentes, dado su entrenamiento en el dominio.
- Generación de testbenches: creación de bancos de pruebas en SystemVerilog para validar módulos, una tarea repetitiva donde un modelo de dominio ahorra tiempo.
- Asistencia en documentación técnica de hardware: redacción de comentarios, especificaciones y descripciones de bloques a partir de código RTL.
- Prototipado rápido de diseños digitales: apoyo a ingenieros que necesitan un primer borrador de un módulo (FSM, ALU, arbitraje de bus) antes de refinarlo manualmente.
- Integración en pipelines de CI para análisis estático asistido: con compatibilidad declarada con vLLM y endpoints, puede desplegarse como servicio interno que responda consultas sobre el repositorio de RTL del equipo.
- Exploración multimodal (con reservas): si la capacidad image-text-to-text se conserva, podría analizar diagramas de bloques o esquemas, aunque no está documentado ni validado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 12-16 GB para contextos moderados.
- Cuantización a 8 bits: en torno a 5 GB de pesos; a 4 bits, en torno a 2,5-3 GB, lo que permitiría ejecución en GPUs de consumo con 8 GB o más.
- GPU recomendadas: A100 o H100 para despliegue en producción con throughput alto; RTX 4090 (24 GB) para FP16 con contexto amplio; RTX 3090/4080 para cuantización 8 bits.
- Cabe en GPU de consumo: sí, especialmente en cuantizaciones de 4-8 bits (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090).
- Opciones de despliegue: transformers (nativo), vLLM (declarado en tags), endpoints compatibles; llama.cpp/Ollama requerirían conversión a GGUF, no documentada pero viable desde safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kolpona-mini | 4,66 B | no disponible | Verilog/SystemVerilog/RTL | Apache 2.0 | Gated en HF |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | Generalista multimodal | según modelo base | Público en HF |
| Modelos de código generalistas de ~7 B (p. ej. familia Qwen-Coder) | ~7 B | variable | Código general | variable | Público en HF |

La comparación cuantitativa con alternativas no es posible porque no se han publicado benchmarks del modelo. Frente al base Qwen3.5-4B, Kolpona-mini añade especialización en dominios de hardware a costa de un posible estrechamiento de capacidades generales; frente a modelos de código generalistas, su ventaja declarada es el dominio Verilog/RTL, no verificada con métricas.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones, por lo que el rendimiento real en tareas de Verilog/RTL es desconocido.
- El modelo tiene cero descargas y cero likes, y fue creado y actualizado el mismo día: no hay evidencia de uso ni validación por la comunidad.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que dificulta la reproducibilidad y la auditoría.
- Idiomas: solo inglés declarado; el soporte de castellano no está garantizado.
- Longitud de contexto no documentada: no se puede planificar su uso en repositorios RTL extensos sin verificación previa.
- Riesgo de alucinación en código de hardware: puede generar construcciones sintácticamente plausibles pero no sintetizables o funcionalmente incorrectas; requiere verificación con herramientas de síntesis y simulación.
- Capacidad multimodal incierta: la etiqueta image-text-to-text proviene del base, pero no se documenta si el fine-tune la conserva.
- Licencia Apache 2.0 permite uso comercial, pero al ser un derivado de Qwen3.5-4B conviene verificar las condiciones del modelo base.
- Sin información sobre sesgos, datos de entrenamiento ni proceso de alineación: no apto para producción sin evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/musatur/Kolpona-mini
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
