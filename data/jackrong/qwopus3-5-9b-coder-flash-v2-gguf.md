# Jackrong/Qwopus3.5-9B-Coder-Flash-v2-GGUF

## Resumen

Qwopus3.5-9B-Coder-Flash-v2 es un modelo de lenguaje de 9.197 millones de parámetros (9,2 B) especializado en generación de código y razonamiento orientado a flujos agénticos, desarrollado por Jackrong. Se trata de un ajuste fino (post-training) sobre Qwen3.5-9B, con una pasada de aprendizaje por refuerzo diseñada específicamente para comprimir la cadena de pensamiento: reducir el "overthinking" y el razonamiento defensivo sin perder capacidad de resolución de problemas de código y STEM.

La propuesta diferencial del modelo es la filosofía "Flash": en bucles agénticos de múltiples turnos (leer, razonar, llamar herramientas, editar, testear), cada token redundante de razonamiento se acumula en latencia y coste. El entrenamiento penaliza deliberadamente las trayectorias de pensamiento largas y circulares, favoreciendo razonamientos concisos que llevan a una acción clara más rápido.

Este repositorio concreto contiene la cuantización MTP-Q8_0 en formato GGUF, pensada para ejecución con llama.cpp. El checkpoint denso en BF16 con los pesos MTP y los componentes de visión se publica en un repositorio separado. La licencia es Apache 2.0 y el modelo soporta seis idiomas: inglés, chino, coreano, japonés, ruso y español.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3.5, con pesos MTP (multi-token prediction); componentes de visión heredados del modelo base |
| Parámetros totales | 9.197.093.888 (9,2 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 64K tokens por slot en la evaluación reportada (llama.cpp, 5 slots concurrentes) |
| Tipos de cuantización | Q8_0 (MTP-Q8_0); el repo denso BF16 está disponible por separado |
| Idiomas soportados | en, zh, ko, ja, ru, es |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repo); safetensors BF16 en el repo del modelo base |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B (preparado desde `unsloth/Qwen3.5-9B`) y hereda su arquitectura transformer densa, su plantilla de chat, los componentes de visión y los pesos MTP (multi-token prediction), que permiten decodificación especulativa con hasta dos tokens borrador según la configuración de evaluación reportada. Sobre la variante v1 (Qwopus3.5-9B-Coder-Flash), v2 aplica una nueva pasada de aprendizaje por refuerzo centrada en la cadena de pensamiento.

El entrenamiento se estructura en dos etapas. La primera es un SFT heredado de v1, con ejemplos curados y filtrados por relevancia del problema, dificultad, claridad del razonamiento y consistencia de la respuesta, junto con datos de código, depuración y trayectorias agénticas. La segunda etapa es la pasada RL específica de v2: la función de recompensa está sesgada hacia trayectorias de razonamiento concisas y de alta señal, penalizando el exceso de pensamiento, la verificación circular y las autocomprobaciones defensivas. Los hiperparámetros exactos y la formulación de la recompensa no se detallan en la model card.

## Capacidades

- Generación de código y depuración en flujos iterativos, con énfasis en llegar a código funcional en menos tokens de razonamiento.
- Razonamiento STEM: matemáticas, física y química (evaluado sobre MMLU-Pro).
- Modo de pensamiento (thinking) activable, con etiquetas think en la plantilla de chat.
- Soporte de tool calling y function calling, orientado a agentes.
- Razonamiento multi-paso y bucles agénticos de varios turnos (leer, razonar, llamar herramientas, editar, testear).
- Capacidades de visión heredadas del modelo base (los componentes de visión se conservan en el checkpoint BF16).
- Multilingüe en seis idiomas: inglés, chino, coreano, japonés, ruso y español.
- Decodificación especulativa vía pesos MTP (hasta dos tokens borrador en la configuración evaluada).

## Casos de uso

- Agentes de codificación autónomos: el modelo está entrenado para el bucle leer-razonar-herramienta-editar-testear, y su razonamiento comprimido reduce la latencia acumulada por turno en pipelines de varios pasos.
- Asistentes de programación en IDE: con 64K de contexto por slot puede mantener el estado de un proyecto mediano y alternar entre explicación y parche de código.
- Integración en CI/CD: el soporte de tool calling permite conectarlo a linters, ejecutores de tests y sistemas de control de versiones para tareas de corrección automática.
- Atención a desarrolladores en soporte técnico: conversaciones multi-turno con contexto largo sobre documentación y bases de código, en inglés, español u otros idiomas soportados.
- Resolución de problemas STEM asistida: útil para explicar y verificar cálculos de matemáticas, física y química con razonamiento trazable pero acotado.
- Despliegue local en estación de trabajo: la cuantización Q8_0 en GGUF permite ejecutarlo con llama.cpp en hardware de una sola GPU o en configuraciones con memoria unificada, sin depender de la nube.
- Procesamiento de documentación técnica con imágenes: los componentes de visión heredados permiten interpretar diagramas y capturas junto con texto.

## Benchmarks y rendimiento

Evaluación reportada por el autor el 2026-11-23 sobre 1.500 preguntas de MMLU-Pro (500 de matemáticas, 500 de física, 500 de química), con el GGUF MTP-Q8_0 en NVIDIA GB10, llama.cpp con CUDA, 64K de contexto por slot y cinco slots concurrentes. Thinking activado, temperatura 1.0, top-p 0.95 y hasta dos tokens borrador.

| Benchmark | Configuración | Resultado |
|---|---|---|
| MMLU-Pro (1.500 preguntas STEM) | MTP-Q8_0 GGUF, thinking, temp 1.0, top-p 0.95 | 89,67 % |

No se han publicado en la información disponible resultados de otros benchmarks (HumanEval, GSM8K, SWE-bench) ni comparaciones directas con modelos de la misma categoría.

## Requisitos de hardware

- VRAM estimada: el repositorio GGUF ocupa 29,8 GB; la cuantización Q8_0 de un modelo de 9,2 B requiere aproximadamente 10-11 GB de VRAM para los pesos, más overhead de contexto KV (que crece con los 64K tokens por slot).
- GPU recomendadas: NVIDIA GB10 (configuración usada en la evaluación), A100, H100 para despliegues multi-slot; RTX 4090 (24 GB) para un único slot con contexto amplio.
- Cabe en GPU de consumo: sí, en RTX 4090 y previsiblemente en GPUs de 16 GB con contexto reducido; en 12 GB solo con cuantizaciones menores no publicadas en este repo.
- Opciones de despliegue: llama.cpp (formato nativo de este repo), Ollama y otros runners compatibles con GGUF. Para el checkpoint BF16, transformers y servidores tipo vLLM o TGI.
- Latencia y throughput: no disponibles de forma agregada; la evaluación reportada usa cinco slots concurrentes con decodificación especulativa MTP de hasta dos tokens borrador, lo que sugiere optimización de throughput en hardware GB10.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwopus3.5-9B-Coder-Flash-v2 | 9,2 B | 64K por slot (evaluado) | Apache 2.0 | GGUF Q8_0 / BF16 | Razonamiento comprimido vía RL, tool calling, visión heredada |
| Qwen3.5-9B (base) | 9,2 B | No disponible en la información | No disponible en la información | Safetensors | Modelo fundacional sin el post-training de código |
| Qwopus3.5-9B-Coder-Flash (v1) | 9,2 B | No disponible en la información | Apache 2.0 | No disponible en la información | Versión previa; v2 añade la pasada RL de compresión de CoT |

No se dispone en la información proporcionada de datos de benchmarks de los modelos comparables para establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- La compresión agresiva del razonamiento puede degradar tareas que requieren verificación profunda o cadenas de deducción largas; el propio autor reconoce que se prioriza la ejecución decisiva sobre la exhaustividad.
- Riesgo de alucinación inherente a los modelos de 9 B, especialmente en código de APIs poco comunes y en cálculos STEM de varios pasos.
- El rendimiento reportado (89,67 % en MMLU-Pro STEM) procede de una única evaluación del autor, con una configuración concreta y sin comparación independiente; no debe extrapolarse a otros dominios.
- El contexto de 64K está documentado por slot en la evaluación con cinco slots concurrentes; el comportamiento con contextos más largos o menos slots no se detalla.
- El soporte de español figura en la lista de idiomas, pero no se aportan evaluaciones por idioma; la calidad relativa en castellano frente al inglés no está cuantificada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B y de los datos de entrenamiento heredados antes de un despliegue en producción.
- Los hiperparámetros de RL y la composición exacta del dataset no se publican, lo que limita la reproducibilidad del ajuste.
- Este repositorio contiene solo la cuantización GGUF Q8_0; para fine-tuning o para usar los pesos MTP y de visión completos hay que acudir al checkpoint BF16.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Jackrong/Qwopus3.5-9B-Coder-Flash-v2-GGUF
- Checkpoint BF16: https://huggingface.co/Jackrong/Qwopus3.5-9B-Coder-Flash-v2
- Modelo v1: https://huggingface.co/Jackrong/Qwopus3-5-9B-Coder-Flash
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Preparación Unsloth del base: https://huggingface.co/unsloth/Qwen3.5-9B
- Guía de fine-tuning del autor: https://github.com/R6410418/Jackrong-llm-finetuning-guide
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Perfil del autor en X: https://x.com/JackrongAI
