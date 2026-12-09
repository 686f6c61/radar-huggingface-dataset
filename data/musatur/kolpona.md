# musatur/Kolpona

## Resumen

Kolpona es un modelo de lenguaje especializado en diseño de hardware, concretamente en la generación y manipulación de código Verilog y SystemVerilog para diseño RTL. Lo desarrolla el usuario musatur y se distribuye en Hugging Face bajo licencia Apache 2.0, aunque con acceso restringido que requiere aceptar condiciones. Se trata de un ajuste fino (fine-tuning) del modelo cuantizado RedHatAI/Qwen3.8-27B-INT4, que a su vez deriva de la familia Qwen3.8, por lo que hereda una arquitectura transformer densa de aproximadamente 27.000 millones de parámetros.

El modelo resuelve un nicho muy concreto: asistentes de código para ingeniería de hardware, donde los modelos generalistas suelen fallar por la sintaxis estricta y la semántica particular de los lenguajes de descripción de hardware. Al estar construido sobre una base ya cuantizada a INT4 mediante compressed-tensors, el repositorio ocupa 17,8 GB, lo que reduce los requisitos de memoria frente a la versión en precisión completa y facilita su despliegue en GPUs de gama alta de consumo.

Es relevante para equipos que necesitan automatizar tareas de RTL, verificación o documentación de bloques hardware sin depender de APIs externas, aunque su naturaleza de ajuste fino sobre una base cuantizada y su acceso restringido condicionan su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5/Qwen3.8, tag `qwen3_5_text`) |
| Parametros totales | 27.021.827.616 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (base cuantizada con compressed-tensors); pesos en safetensors |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con vLLM y compressed-tensors) |

## Arquitectura y entrenamiento

Kolpona es un ajuste fino de RedHatAI/Qwen3.8-27B-INT4, un modelo de la familia Qwen3.8 con arquitectura transformer densa de 27.000 millones de parámetros, cuantizado a INT4 mediante la librería compressed-tensors. El ajuste fino se ha orientado a dominios de hardware design, con tags que indican Verilog, SystemVerilog y RTL, lo que sugiere un dataset de entrenamiento compuesto por código de descripción de hardware, probablemente pares instrucción-respuesta, módulos RTL, testbenches y documentación técnica asociada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF, DPO o preferencia. Tampoco se documentan innovaciones arquitectónicas propias más allá de las heredadas de la base Qwen3.8. El hecho de partir de una base ya cuantizada implica que el ajuste fino se realizó sobre pesos INT4, lo que puede limitar la calidad del ajuste frente a entrenar sobre precisión completa y cuantizar después.

## Capacidades

- Generación de código Verilog y SystemVerilog para diseño RTL: módulos combinacionales y secuenciales, máquinas de estados, interfaces de bus.
- Asistencia en verificación: generación de testbenches, assertions y estímulos para simulación.
- Razonamiento sobre especificaciones de hardware y traducción de requisitos a implementación RTL.
- Generación de texto técnica en inglés sobre flujo de diseño, síntesis y temporización.
- Soporte de conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Compatibilidad con vLLM y compressed-tensors para despliegue en producción.
- Capacidades de tool calling y function calling: no disponible (no documentado en la información proporcionada).
- Capacidades de agente y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: limitadas al inglés según los tags del modelo.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Generación de módulos RTL: el modelo puede producir bloques Verilog/SystemVerilog a partir de una descripción funcional, útil para prototipado rápido de diseños digitales y para reducir el tiempo de escritura de código repetitivo.
- Creación de testbenches: dado un módulo RTL, el modelo puede generar un testbench de simulación con estímulos y comprobaciones, acelerando el ciclo de verificación.
- Documentación de bloques hardware: a partir de código RTL existente, el modelo puede generar documentación técnica en inglés describiendo puertos, señales y comportamiento.
- Asistencia en revisión de código RTL: integrado en un flujo de revisión, puede señalar patrones problemáticos, inconsistencias de temporización o malas prácticas en módulos Verilog.
- Traducción de especificaciones a implementación: convertir requisitos funcionales en lenguaje natural a esqueletos de módulos RTL con puertos e interfaces definidos.
- Automatización de tareas de refactorización: renombrar señales, reorganizar jerarquías o adaptar módulos a un estilo de codificación concreto dentro de un proyecto de hardware.
- Despliegue local en entornos con requisitos de confidencialidad: al ser un modelo de 17,8 GB en INT4 y compatible con vLLM, puede ejecutarse en infraestructura propia sin enviar código propietario a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18-20 GB en INT4 para los pesos, más overhead de KV cache y activaciones; en la práctica se recomienda 24 GB o más para contextos largos.
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX 4090 (24 GB, ajustado), RTX 6000 Ada.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) con cuantización INT4 y contextos moderados; en GPUs de 16 GB requiere reducir contexto o usar cuantizaciones más agresivas no documentadas.
- Opciones de despliegue: vLLM (soportado explícitamente por los tags), compressed-tensors para carga de pesos cuantizados; llama.cpp/Ollama no están documentados para este formato INT4 específico.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kolpona (musatur) | 27,0 B (INT4) | No disponible | Verilog/SystemVerilog, RTL | Apache 2.0 | Gated en HF |
| RedHatAI/Qwen3.8-27B-INT4 (base) | 27,0 B (INT4) | No disponible | Generalista | No disponible | No disponible |
| Modelos generalistas de ~27B (familia Qwen) | ~27 B | Variable | Generalista, código | Apache 2.0 en variantes | Públicos en HF |

No se dispone de datos de rendimiento comparativo entre Kolpona y alternativas especializadas en hardware design, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que puede retrasar la adopción en pipelines automatizados.
- Idioma: solo inglés documentado; el soporte de castellano no está garantizado.
- Base cuantizada: al derivar de un modelo INT4, el ajuste fino puede tener menor calidad que un fine-tuning sobre precisión completa; la cuantización puede amplificar errores en sintaxis estricta como Verilog.
- Riesgo de alucinación: en código RTL, una señal o puerto inventado puede compilar pero fallar en simulación o síntesis; se requiere verificación obligatoria del output.
- Contexto: no se documenta la longitud de contexto, lo que impide planificar su uso en módulos RTL extensos o proyectos con muchos ficheros.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated y la falta de documentación sobre el dataset de entrenamiento introducen incertidumbre sobre la procedencia del código usado en el ajuste.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente a la base en tareas de hardware, por lo que la adopción en producción debe validarse empíricamente.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin comunidad ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/musatur/Kolpona
- Modelo base: https://huggingface.co/RedHatAI/Qwen3.8-27B-INT4
- Librería compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
