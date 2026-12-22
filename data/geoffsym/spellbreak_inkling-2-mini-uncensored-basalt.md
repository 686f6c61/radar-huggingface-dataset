# geoffsym/spellbreak_Inkling-2-Mini-uncensored-basalt

## Resumen

`geoffsym/spellbreak_Inkling-2-Mini-uncensored-basalt` es un paquete de pesos cuantizados en formato Basalt del modelo `spellbreak/Inkling-2-Mini-uncensored`, un fine-tune sin censura de `thinkingmachines/Inkling-2-Mini`. El paquete ha sido generado por el usuario geoffsym siguiendo la receta de conversión de `jesdga/Inkling-2-Mini-Basalt`: expertos enrutados en NVFP4/MXFP8 nativos, proyecciones de atención en Q8_0, torre de visión en BF16 y un drafter DSpark nativo (`mtp.safetensors`) para decodificación especulativa.

El modelo base es una arquitectura Mixture-of-Experts (MoE) multimodal con capacidad de entrada imagen-texto y salida de texto, pensada para servir con contexto largo (hasta 262 144 tokens según la configuración de ejemplo). Su relevancia práctica radica en que permite ejecutar un MoE multimodal de ~18 GiB en una GPU de consumo con 16 GB de VRAM (RTX 5060 Ti) gracias a la cuantización agresiva de los expertos y a la decodificación especulativa integrada.

La licencia es Apache 2.0, heredada del modelo base, y el paquete está pensado exclusivamente para el motor Basalt 0.6.0 o superior sobre NVIDIA Blackwell (`sm_120`). No es un formato portable a llama.cpp, vLLM u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal imagen-texto; detalles finos de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo es MoE, pero no se publica el número de parámetros activos) |
| Longitud de contexto | 262 144 tokens (configuración de ejemplo con `--max-context 262144`) |
| Tipos de cuantizacion | Expertos enrutados en NVFP4/MXFP8 nativos; proyecciones de atención en Q8_0; torre de visión en BF16; KV cache en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt pack (`.basalt`), 18,26 GiB; incluye `mtp.safetensors` (drafter DSpark) |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` emplea una arquitectura Mixture-of-Experts con torre de visión, lo que le permite procesar entradas de imagen y texto y generar texto. Sobre él, `spellbreak/Inkling-2-Mini-uncensored` aplica un fine-tune orientado a eliminar rechazos y restricciones de contenido. El paquete de geoffsym no modifica los pesos semánticamente: es una conversión de formato y cuantización realizada con la herramienta `tools/convert/convert.py` de Basalt 0.10.0.253.

La innovación técnica principal del paquete es la combinación de cuantización heterogénea por tipo de tensor (expertos MoE en NVFP4/MXFP8, atención en Q8_0, visión en BF16) con un drafter DSpark nativo para decodificación especulativa, que en la medición del autor alcanza un 37,6 % de aceptación de borradores. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el fine-tune empleó RLHF o DPO.

## Capacidades

- Generación de texto condicionada por imagen y texto (pipeline `image-text-to-text`).
- Razonamiento multimodal: la torre de visión en BF16 procesa imágenes junto con el prompt textual.
- Contexto largo de hasta 262 144 tokens, adecuado para documentos extensos o conversaciones multi-turno largas.
- Decodificación especulativa nativa mediante drafter DSpark incluido en el paquete.
- Modo de visión dinámico (`--vision dynamic`) para gestionar el coste de VRAM según la entrada.
- Fine-tune "uncensored": el modelo base modificado reduce los rechazos ante peticiones que otros modelos alineados declinarían.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos extensos con imágenes: el contexto de 262 144 tokens permite analizar informes, contratos o manuales técnicos completos con figuras y tablas en una sola pasada, sin trocear el contenido.
- Análisis de capturas de pantalla y diagramas en flujos de soporte técnico: la torre de visión BF16 permite describir, extraer texto o diagnosticar errores mostrados en imágenes junto con el contexto textual de la conversación.
- Asistente local sin censura para investigación en seguridad de IA: el fine-tune uncensored facilita estudiar respuestas del modelo ante prompts sensibles sin los rechazos del modelo alineado original.
- Evaluación de cuantización NVFP4/MXFP8 en Blackwell: el paquete sirve como referencia reproducible para medir el impacto de la cuantización de expertos MoE en calidad y throughput con Basalt.
- Despliegue en estación de trabajo con GPU de consumo: con 14,12 GiB de VRAM en una RTX 5060 Ti 16 GB, es viable ejecutar un MoE multimodal de contexto largo en hardware no de datacenter.
- Generación aumentada por recuperación (RAG) multimodal: combinar fragmentos de texto e imágenes recuperados en un contexto largo para responder preguntas sobre bases de conocimiento mixtas.
- Prototipado de agentes con decodificación especulativa: el drafter DSpark integrado permite medir ganancias de latencia en tareas de generación larga antes de invertir en infraestructura.

## Benchmarks y rendimiento

El autor publica una medición de serving en una RTX 5060 Ti 16 GB (64 GB DDR4, headless) con Basalt `0.10.0.253.ge77f16cd9`:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptación de borrador | VRAM (GiB) | RAM (GiB) | Flags |
|---:|---|---:|---:|---:|---:|---:|---:|---|
| 262 144 | `fp8` | 2 048 | 1312,1 | 91,0 | 37,6 % | 14,12 | 14,19 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 14,12 GiB medidos con contexto de 262 144 tokens, KV en FP8 y `--vision dynamic`, más 1 024 MiB de reserva configurada (`--vram-reserve-mib 1024`).
- RAM del sistema: 14,19 GiB medidos en el mismo escenario.
- GPU recomendadas: NVIDIA Blackwell (`sm_120`) por requisito del motor Basalt 0.6.0+; la medición de referencia usa una RTX 5060 Ti de 16 GB.
- Cabe en GPU de consumo: sí, en RTX 5060 Ti 16 GB según la medición del autor; no hay datos para GPUs con menos VRAM.
- Opciones de despliegue: exclusivamente Basalt (`basalt-inference serve`) en versión 0.6.0 o superior. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 1 312,1 t/s de prefill y 91,0 t/s de decode a 262 144 tokens de contexto y 2 048 de profundidad de prompt.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `geoffsym/spellbreak_Inkling-2-Mini-uncensored-basalt` | no disponible (MoE) | 262 144 | Basalt (`.basalt`), 18,26 GiB | Apache 2.0 | Hugging Face, 71 descargas |
| `spellbreak/Inkling-2-Mini-uncensored` | no disponible (MoE) | no disponible | Pesos originales del fine-tune | Apache 2.0 | Hugging Face |
| `thinkingmachines/Inkling-2-Mini` | no disponible (MoE) | no disponible | Pesos originales | Apache 2.0 | Hugging Face |
| `jesdga/Inkling-2-Mini-Basalt` | no disponible (MoE) | no disponible | Basalt, misma receta sobre el modelo alineado | Apache 2.0 | Hugging Face |

La diferencia clave frente a `jesdga/Inkling-2-Mini-Basalt` es el fine-tune uncensored de partida; frente a los pesos originales, la cuantización NVFP4/MXFP8 y el drafter DSpark incluido. No hay datos públicos de benchmarks que permitan comparar calidad entre estas variantes.

## Limitaciones y advertencias

- El paquete solo funciona con Basalt 0.6.0+ sobre NVIDIA Blackwell (`sm_120`); no es portable a otros motores ni a GPUs anteriores.
- Al ser un fine-tune uncensored, el modelo puede producir contenido que los modelos alineados rechazan; requiere filtrado y políticas de uso en producción.
- Riesgo de alucinación no cuantificado: no hay benchmarks de calidad publicados para esta variante.
- La cuantización NVFP4/MXFP8 de los expertos puede degradar la precisión respecto al modelo en BF16; no se publica la pérdida medida.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe concreto.
- El contexto de 262 144 tokens se midió con KV en FP8; con KV en BF16 el consumo de VRAM sería mayor y no está documentado.
- El paquete tiene 71 descargas y 0 likes en el momento de la consulta: es un artefacto de la comunidad sin validación externa extensa.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento del fine-tune uncensored puede incumplir políticas de proveedores o normativas sectoriales.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/geoffsym/spellbreak_Inkling-2-Mini-uncensored-basalt
- Modelo base del fine-tune: https://huggingface.co/spellbreak/Inkling-2-Mini-uncensored
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paquete Basalt de referencia: https://huggingface.co/jesdga/Inkling-2-Mini-Basalt
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentación de Inkling 2 Mini en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/inkling2.md
