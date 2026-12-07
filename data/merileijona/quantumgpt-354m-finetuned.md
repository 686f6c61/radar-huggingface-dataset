# merileijona/quantumgpt-354m-finetuned

## Resumen

QuantumGPT-354M (fine-tuned, format-anchored) es un modelo de lenguaje especializado en la generación de circuitos cuánticos en formato OpenQASM, desarrollado por el usuario independiente merileijona. Se trata de un ajuste fino del modelo base merileijona/quantumgpt-354m, que a su vez es un GPT-2 medium (24 capas, 16 cabezas de atención, 1024 dimensiones de embedding, 354,3 millones de parámetros) entrenado desde cero sobre pares descripción→OpenQASM. El objetivo es convertir lenguaje natural en circuitos cuánticos sintácticamente válidos y semánticamente correctos, un problema donde los modelos generalistas fallan con frecuencia por la rigidez del formato QASM.

El modelo emplea la receta de "format-anchor" que ya funcionó en el linaje QuantumGPT-124M-v3: sobremuestreo de circuitos cortos perfectamente terminados, sobremuestreo de circuitos largos y aumento determinista por paráfrasis, todo sobre el dataset merileijona/quantum-circuits-21k. El resultado es un modelo que alcanza puntuaciones cercanas al techo en el benchmark de desarrollo QSemBench-dev-v0.1 (QSS-Core de 97,52 con semilla 42 y 96,45 con semilla 43), aunque el propio autor advierte de que ese benchmark comparte generador con los datos de entrenamiento.

Su relevancia actual es doble: por un lado, demuestra que un modelo de 354M parámetros puede superar el 96% en una tarea de código estructurado muy específica; por otro, la model card incluye una actualización de evidencia que documenta un gap importante entre las métricas reportadas originalmente y las mediciones sobre una suite compacta independiente (118/384 respuestas sintácticamente válidas y 0/384 completamente correctas), lo que lo convierte en un caso interesante para estudiar la reproducibilidad de benchmarks en modelos pequeños de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 medium (24 capas, 16 cabezas, 1024 embd) |
| Parametros totales | 354.347.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens nativos |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con la configuración canónica de GPT-2 medium: 24 capas, 16 cabezas de atención, dimensión de embedding de 1024 y contexto nativo de 512 tokens. A diferencia del QuantumGPT-124M-v3, que requirió una mutación arquitectónica para ampliar el contexto, este modelo ya se distribuyó con 512 tokens, por lo que el ajuste fino no altera la topología. El entrenamiento parte del checkpoint base público merileijona/quantumgpt-354m y aplica entrenamiento de continuación con tasa de aprendizaje 5e-6, schedule coseno, enmascaramiento de pérdida solo en la completación (completion-only loss masking) y batch efectivo de 4 mediante acumulación de gradientes, durante una época por semilla.

Los datos provienen del dataset merileijona/quantum-circuits-21k, compuesto por pares validados de descripción en lenguaje natural y código OpenQASM. La receta de ajuste incluye tres decisiones clave: sobremuestreo ×2 de "format anchors" (circuitos cortos con terminación perfecta, que enseñan al modelo a cerrar correctamente las declaraciones QASM), sobremuestreo ×2 de circuitos largos y aumento determinista por paráfrasis de las descripciones. No se documenta RLHF, DPO ni ninguna fase de alineación por preferencias; tampoco se mencionan innovaciones de decodificación especulativa o atención lineal.

## Capacidades

- Generación de código OpenQASM 2 a partir de descripciones en lenguaje natural, con énfasis en la validez sintáctica (parseo y compilación con qiskit qasm2).
- Producción de circuitos con estructura de puertas cuánticas coherente: el benchmark mide fidelidad de vector de estado ≥ 0,99 frente a referencias.
- Manejo de circuitos de longitud variable, desde fragmentos cortos hasta circuitos largos gracias al sobremuestreo específico.
- Robustez ante perturbaciones de prompt, evaluada mediante sondas de perturbación en el benchmark (qrobust).
- Capacidad de generalización a descripciones no vistas, medida en la métrica qgeneralize.
- Generación de texto general limitada: al ser un ajuste fino especializado sobre GPT-2 medium, conserva cierta fluidez en inglés, pero no está orientado a conversación.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Generación asistida de circuitos para investigación: un investigador describe un experimento (por ejemplo, "circuito de tres qubits que prepara un estado GHZ y aplica una rotación Y en el segundo qubit") y el modelo devuelve QASM listo para revisar y ejecutar en Qiskit. Es adecuado porque la métrica qsyntax y qcompile alcanzan 100 en el benchmark de desarrollo.
- Docencia de computación cuántica: el modelo puede producir ejemplos de circuitos a partir de enunciados en inglés, útiles como punto de partida en materiales didácticos, siempre con verificación humana previa a la ejecución.
- Prototipado rápido en entornos de simulación: integrado en un script que valide el QASM generado con qiskit antes de lanzarlo a un simulador de vector de estado, reduce el tiempo de escritura manual de circuitos repetitivos.
- Generación de datasets sintéticos de QASM: dado su sesgo hacia formatos cortos y bien terminados, puede emplearse para producir borradores de circuitos que luego se filtran por compilación y fidelidad, alimentando pipelines de aumento de datos.
- Pruebas de robustez de evaluadores: la propia model card documenta un caso de uso meta, la comparación entre métricas reportadas y mediciones independientes, útil para investigadores que diseñan benchmarks de código estructurado.
- Filtrado y autocompletado en editores de QASM: con 512 tokens de contexto y 354M de parámetros, puede desplegarse en local para sugerir terminaciones de circuitos mientras se escribe, sin depender de APIs externas.
- Experimentación educativa sobre ajuste fino: sirve como caso de estudio reproducible de cómo una receta de sobremuestreo de format anchors mejora métricas de validez sintáctica en modelos pequeños.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre QSemBench-dev-v0.1 (n=120 estratificado, decodificación greedy, compilación qiskit qasm2 y fidelidad de vector de estado ≥ 0,99):

| Metrica | Base 354M | Fine-tuned (seed 42) | Fine-tuned (seed 43) |
|---|---|---|---|
| qsyntax | 100,00 | 100,00 | 100,00 |
| qcompile | 100,00 | 100,00 | 100,00 |
| qsemantic | 95,83 | 97,50 | 95,83 |
| qexecute | 95,83 | 97,50 | 95,83 |
| qgeneralize | 95,88 | 96,91 | 95,88 |
| qrobust | 95,65 | 94,87 | 95,65 |
| qefficiency | 100,00 | 100,00 | 100,00 |
| QSS-Core v0.1 | 96,45 | 97,52 | 96,45 |

Comparativa dentro de la familia QuantumGPT sobre el mismo benchmark:

| Modelo | QSS-Core |
|---|---|
| quantumgpt-124m-v2 baseline | 75,00 |
| quantumgpt-354m base | 96,45 |
| quantumgpt-124m-v3 (ctx512) | 97,70 / 97,28 |
| quantumgpt-354m fine-tuned | 97,52 / 96,45 |

La model card incluye además una actualización de evidencia con mediciones sobre una suite compacta de desarrollo: 118/384 respuestas sintácticamente válidas, 0/384 con la estructura solicitada y 0/384 completamente correctas; y 0/257 en un panel fijo con referencias cortas verificadas. Un diagnóstico reconstruido sobre 120 casos del corpus de release reporta 116/120 en la comprobación de estado proyectado y 98/101 entre referencias elegibles para el contrato estático, usando un sustituto declarado del evaluador histórico. El autor reconoce explícitamente que el benchmark de desarrollo comparte generador con los datos de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,4 GB de pesos (tamaño del repo), más overhead de activaciones y KV cache; en la práctica cabe en cualquier GPU con 4 GB o más.
- En fp16/bf16: unos 0,7 GB de pesos, ejecutable en GPUs de gama baja e incluso en CPU con latencia aceptable para 512 tokens de contexto.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobredimensionada para este modelo; también funciona en Apple Silicon vía MPS y en CPU.
- Cabe holgadamente en GPU consumer: sí, en todas las GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers (librería nativa), text-generation-inference (el repo incluye el tag endpoints_compatible), llama.cpp u Ollama si se convierte a GGUF (no se distribuyen pesos GGUF oficiales), y vLLM para servir en lote.
- Latencia y throughput estimados: no disponibles en la información proporcionada; con 354M de parámetros y contexto de 512, se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | QSS-Core | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| quantumgpt-354m-finetuned (este) | 354M | 512 | 97,52 / 96,45 | MIT | Hugging Face |
| quantumgpt-124m-v3 | 124M | 512 | 97,70 / 97,28 | no disponible en la informacion | Hugging Face |
| quantumgpt-354m (base) | 354M | 512 | 96,45 | no disponible en la informacion | Hugging Face |
| quantumgpt-124m-v2 (baseline) | 124M | no disponible | 75,00 | no disponible en la informacion | Hugging Face |

La comparación con modelos generalistas de código (CodeLlama, StarCoder, Qwen-Coder) no está disponible en la información proporcionada; además, esos modelos no se evalúan sobre QSemBench, por lo que una comparación directa de QSS-Core no sería válida.

## Limitaciones y advertencias

- El benchmark de desarrollo QSemBench-dev-v0.1 comparte generador con los datos de entrenamiento, por lo que las puntuaciones cercanas al techo (97,52) están infladas y no deben interpretarse como rendimiento en producción.
- La actualización de evidencia de la propia model card reporta 0/384 respuestas completamente correctas en una suite compacta independiente, lo que contradice en la práctica las métricas principales y debe tenerse en cuenta antes de cualquier uso serio.
- Restricciones de negación débilmente seguidas: el modelo no respeta bien instrucciones del tipo "no incluyas la puerta X".
- Ausencia total de comportamiento de rechazo: no hay alineación ni filtros de seguridad, por lo que puede generar contenido inapropiado si se le induce.
- Solo inglés: no soporta descripciones en castellano ni en otros idiomas.
- Contexto limitado a 512 tokens, insuficiente para descripciones largas o conversaciones multi-turno.
- Riesgo de alucinación en la semántica del circuito: aunque la sintaxis QASM sea válida, el circuito puede no implementar el estado o la transformación descrita.
- Todo circuito generado debe verificarse (compilación y simulación) antes de ejecutarse en hardware cuántico real o simuladores.
- Licencia MIT: permite uso comercial y modificación, pero sin garantías; el autor declara el uso previsto como investigación y educación.
- Modelo con 56 descargas y 0 likes en el momento de la consulta: ecosistema mínimo, sin validación independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/merileijona/quantumgpt-354m-finetuned
- Modelo base: https://huggingface.co/merileijona/quantumgpt-354m
- Model card original fijada (checkpoint 12beb1b7): https://huggingface.co/merileijona/quantumgpt-354m-finetuned/blob/12beb1b7dae4b879ab74eefd8dec9168a7cbf59a/README.md
- Informe técnico de la metodología (en el repo del 124M v3): https://huggingface.co/merileijona/quantumgpt-124m-v3 (referencia TECHNICAL_REPORT.md)
- Dataset de entrenamiento: https://huggingface.co/datasets/merileijona/quantum-circuits-21k
- Configuración de evaluación y panel completo: quantumgpt-354m-finetuned.json (referenciado en la model card, dentro del repo)
