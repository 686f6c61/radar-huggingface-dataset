# audenvenn/raceline-qwen3.5-4b

## Resumen

raceline-qwen3.5-4b es una conversión del modelo Qwen/Qwen3.5-4B al formato nativo del motor de inferencia raceline, un runtime de agentes locales desarrollado por audenvenn para Macs con Apple Silicon y aceleradores neuronales en la GPU (familias M5 y M6). No se trata de un modelo nuevo entrenado desde cero, sino de una cuantización específica de 4 bits en FP4 con GPTQ, acompañada de una cabeza de predicción multi-token que el motor aprovecha para decodificación especulativa exacta. El paquete incluye además la torre de visión en float16 para entrada de imágenes.

La relevancia de esta ficha es acotada: el artefacto está diseñado exclusivamente para raceline 0.2.0 o superior y no funciona con otros runtimes como llama.cpp, vLLM u Ollama. Su interés principal reside en mostrar el estado del arte de las cuantizaciones agresivas (4,0 bits por peso) aplicadas a modelos multimodales de 4B de parámetros sobre hardware de consumo, con métricas de fidelidad declaradas por el autor.

El repositorio ocupa 3,2 GB e incluye pesos divididos en partes de menos de 2 GB descritas por un manifiesto JSON, la torre de visión de 0,67 GB y el tokenizador con plantilla de chat. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base Qwen3.5-4B), con cabeza de predicción multi-token (MTP) |
| Parametros totales | 4B (heredados del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits FP4 con escala por fila y por columna (4,0 bits por peso), GPTQ tras rotación de Hadamard; torre de visión en float16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato nativo raceline (`.rlm` + manifiesto `.rlm.json`) y `.safetensors` para la torre de visión |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-4B, un transformer multimodal de 4B de parámetros que acepta texto e imágenes. Sobre él, el autor aplica una rotación de Hadamard del flujo residual plegada en los pesos, seguida de cuantización GPTQ a 4 bits FP4 con escalas por fila y por columna, lo que resulta en 4,0 bits por peso. Esta técnica de rotación distribuida en los pesos busca reducir los valores atípicos que degradan las cuantizaciones de baja precisión sin coste adicional en inferencia.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ya que la model card se centra en el proceso de conversión y no en el entrenamiento del modelo base. La innovación destacable es la preservación de la cabeza de predicción multi-token del modelo original, que raceline utiliza para decodificación especulativa exacta: el borrador acierta el siguiente token del propio modelo en el 78,4 % de los casos, lo que reduce el número de pasos de decodificación sin sacrificar la distribución de salida.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3.5-4B.
- Entrada de imágenes: la torre de visión en float16 permite image-text-to-text, tanto en el agente de terminal como a través de las APIs compatibles con OpenAI y Anthropic que expone raceline.
- Decodificación especulativa exacta mediante la cabeza MTP, que acelera la generación sin alterar la distribución del modelo.
- Conversación multi-turno con plantilla de chat incluida en el paquete.
- Integración con herramientas y agentes: raceline es un runtime de agentes locales, por lo que el modelo está pensado para flujos con llamadas a herramientas en el escritorio.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada, aunque el contexto de agente local lo sugiere.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Agente local de escritorio en Mac con M5 o M6: el modelo se ejecuta dentro de raceline y permite automatizar tareas del sistema con razonamiento multi-paso, aprovechando la decodificación especulativa para mantener la interactividad.
- Asistente de terminal con entrada visual: gracias a la torre de visión, se pueden pasar capturas de pantalla o diagramas al agente para depurar configuraciones o interpretar errores gráficos sin salir de la consola.
- Automatización de flujos con APIs compatibles: raceline expone endpoints OpenAI y Anthropic, de modo que el modelo puede sustituir a un servicio en la nube en prototipos que ya usan esos SDK, con la ventaja de no enviar datos fuera del equipo.
- Procesamiento de documentos escaneados en local: la combinación de visión y contexto de chat permite extraer información de facturas o formularios en un portátil, sin depender de conectividad.
- Desarrollo y pruebas de agentes: al ser un runtime con motor propio, sirve para validar pipelines de agentes y de decodificación especulativa en hardware de consumo antes de desplegar en servidores.
- Evaluación de cuantizaciones FP4: investigadores interesados en el impacto de la rotación de Hadamard y GPTQ a 4 bits pueden reproducir las métricas de fidelidad declaradas (KL de 0,072 nats, perplejidad 3,417) sobre texto retenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas de fidelidad de la cuantización frente al modelo en float, medidas sobre 1152 posiciones de texto retenido:

| Metrica | Valor |
|---|---|
| Divergencia KL (vs. float) | 0,072 nats |
| Perplejidad | 3,417 |
| Acuerdo top-1 | 91,1 % |
| Acierto del borrador MTP (siguiente token) | 78,4 % |

## Requisitos de hardware

- VRAM/unified memory estimada: el archivo ensamblado pesa 2,53 GB en FP4, más 0,67 GB de la torre de visión en float16; se recomienda al menos 4-5 GB de memoria unificada libre para margen de trabajo.
- GPU compatibles: exclusivamente Apple Silicon con aceleradores neuronales en la GPU, es decir, familias M5 y M6. No hay soporte para GPU NVIDIA, AMD ni para generaciones anteriores de Apple Silicon según la información disponible.
- Cabe en GPU de consumo: sí, en los chips M5 y M6 de Apple, que son el objetivo declarado del runtime.
- Opciones de despliegue: únicamente raceline 0.2.0 o superior (0.6.0 o superior para visión). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el autor remite al README de raceline para mediciones de velocidad frente a mlx-lm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| raceline-qwen3.5-4b | 4B | no disponible | Nativo raceline (FP4) | Apache-2.0 | Solo raceline en Apple M5/M6 |
| Qwen/Qwen3.5-4B | 4B | no disponible | Safetensors (float) | Apache-2.0 | Múltiples runtimes (vLLM, TGI, llama.cpp) |
| Otras cuantizaciones GGUF/AWQ de Qwen3.5-4B | 4B | no disponible | GGUF, AWQ | Apache-2.0 | llama.cpp, Ollama, vLLM |

La comparación directa con alternativas de la misma categoría (otros modelos de 4B multimodales) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Portabilidad nula: el formato `.rlm` solo lo lee raceline; no se puede cargar en ningún otro runtime, lo que limita su uso a Macs M5/M6.
- Requiere versiones específicas del motor (0.2.0 para texto, 0.6.0 para visión), lo que añade fricción de mantenimiento.
- La cuantización a 4,0 bits introduce degradación medible: 91,1 % de acuerdo top-1 y KL de 0,072 nats frente al modelo en float; en tareas sensibles a la precisión puede haber divergencias.
- Riesgo de alucinación inherente a un modelo de 4B, especialmente en razonamiento largo y matemáticas; no hay benchmarks publicados que lo cuantifiquen.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento adecuado en castellano sin evaluación previa.
- Longitud de contexto no especificada; conviene verificarla en el modelo base antes de diseñar flujos con documentos largos.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el artefacto convertido; la responsabilidad de validación recae en el integrador.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/audenvenn/raceline-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de raceline: https://github.com/audenvenn/raceline
- Guía de inicio rápido de raceline: https://github.com/audenvenn/raceline#quick-start
