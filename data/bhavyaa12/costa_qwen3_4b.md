# bhavyaa12/CoSTA_Qwen3_4b

## Resumen

CoSTA_Qwen3_4b es un ajuste fino (fine-tune) del modelo Qwen3-4B de Alibaba, desarrollado por el usuario bhavyaa12, especializado en el enrutamiento de conversaciones según su dificultad. No es un modelo de propósito general, sino un clasificador generativo que, dado el estado de una conversación y el último mensaje del usuario, emite una etiqueta de dificultad entre cuatro posibles: simple, medium, complex o reasoning. El objetivo es permitir que sistemas de enrutamiento (model routing) deleguen cada petición al modelo adecuado según su complejidad, optimizando coste y latencia.

Técnicamente, se trata de un transformer decoder-only de 4.022 millones de parámetros, ajustado mediante LoRA (r=16, alpha=32) sobre Qwen3-4B y distribuido en tres artefactos: un checkpoint fusionado en NF4 para Transformers con BitsAndBytes, un adaptador PEFT y una cuantización GGUF Q4_K_M para llama.cpp. El entrenamiento se realizó sobre 4.192 filas de un dataset sintético de enrutamiento consciente del estado conversacional, con una longitud máxima de secuencia de 4.096 tokens.

Su relevancia radica en que aborda un problema práctico de infraestructura de IA: decidir qué modelo atenderá cada consulta en pipelines multi-modelo. Con una precisión del 88,33% en su conjunto de test sintético (versión NF4), ofrece una alternativa ligera y desplegable en hardware modesto para esta tarea de clasificación, aunque sus resultados no están validados sobre tráfico real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) con adaptador LoRA |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo del base no especificado en la información disponible |
| Tipos de cuantización | NF4 (merged_4bit), Q4_K_M (GGUF), 16-bit (adaptador LoRA sobre base) |
| Idiomas soportados | No disponible (entrenado y evaluado en inglés según la model card) |
| Licencia | Apache 2.0 (sujeta a la licencia del modelo base Qwen3) |
| Formato de pesos | safetensors (checkpoint fusionado y adaptador), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only causal, y se ajusta mediante LoRA con rango 16, alpha 32 y dropout 0,05, aplicado a las proyecciones de atención y MLP. No se añade una cabeza de clasificación de secuencia: la clasificación se realiza de forma generativa, produciendo una respuesta de texto estructurada (por ejemplo, `{"difficulty": "complex"}`). El entrenamiento usó 4.192 filas de entrenamiento, 908 de validación y 900 de test reservado, con 3 épocas, learning rate de 1e-4 y una longitud máxima de secuencia de 4.096 tokens. El modo de razonamiento (thinking) del modelo base está desactivado durante el ajuste.

El dataset es sintético y en inglés, generado específicamente para enrutamiento consciente del estado conversacional. La innovación principal no reside en la arquitectura, sino en el caso de uso: convertir un LLM pequeño en un clasificador de dificultad de conversación que tenga en cuenta el contexto acumulado, no solo el último mensaje. Se distribuyen tres artefactos con comportamientos distintos: el adaptador de 16 bits, el checkpoint fusionado en NF4 y el GGUF Q4_K_M, cada uno con métricas de evaluación propias.

## Capacidades

- Clasificación de dificultad de conversación en cuatro etiquetas: simple, medium, complex y reasoning.
- Generación de texto estructurado en formato JSON o texto compacto para consumo máquina a máquina.
- Enrutamiento consciente del estado conversacional: considera el contexto previo de la conversación, no solo el mensaje actual.
- Inferencia determinista recomendada (`do_sample=False`) para obtener etiquetas estables.
- Compatible con Transformers (vía BitsAndBytes NF4) y con runtimes llama.cpp (vía GGUF Q4_K_M).
- No soporta tool calling, agentes multi-paso, visión ni audio según la información disponible.
- Capacidad multilingüe no documentada; el ajuste se realizó sobre datos en inglés.

## Casos de uso

- Enrutamiento de peticiones en arquitecturas multi-modelo: el modelo clasifica cada consulta entrante y un orquestador la dirige a un modelo pequeño (simple/medium) o a uno grande con razonamiento (complex/reasoning), reduciendo coste en producción.
- Gestión de costes en plataformas de chat: al identificar consultas simples, se evita invocar modelos caros innecesariamente, con una precisión del 88,33% en datos sintéticos que sirve como punto de partida.
- Triaje en atención al cliente automatizada: clasificar la dificultad de una conversación multi-turno permite escalar a agentes humanos o a modelos más capaces solo cuando el estado conversacional lo justifica.
- Control de latencia en asistentes en tiempo real: las consultas etiquetadas como simple pueden resolverse con modelos ligeros, manteniendo tiempos de respuesta bajos en el camino crítico.
- Pipeline de evaluación de calidad: usar la etiqueta de dificultad como metadato para segmentar métricas de calidad por complejidad y detectar degradaciones en tramos específicos.
- Despliegue en el edge o en entornos con recursos limitados: la versión GGUF Q4_K_M permite ejecutar el clasificador en CPU o en GPUs de consumo, integrándolo como paso previo a la inferencia principal.
- Filtrado previo en sistemas RAG: decidir si una consulta requiere recuperación compleja o puede responderse directamente, según la etiqueta de dificultad asignada.

## Benchmarks y rendimiento

Resultados sobre el split de test reservado de 900 filas sintéticas y balanceadas:

| Artefacto | Accuracy | Macro-F1 | Etiquetas desconocidas |
|---|---:|---:|---:|
| Base 16-bit + adaptador LoRA | 86,22% | 0,861 | 0 |
| Fusionado NF4 4-bit | 88,33% | 0,882 | 0 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte que estos resultados provienen de datos sintéticos y no deben interpretarse como rendimiento sobre tráfico real.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en NF4 (checkpoint fusionado de 4 bits), alrededor de 2,5-3 GB en GGUF Q4_K_M, y unos 8-9 GB en 16 bits (adaptador sobre base).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para las versiones cuantizadas; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, en modelos con 6 GB o más de VRAM usando NF4 o GGUF Q4_K_M; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: Transformers con BitsAndBytes (merged_4bit), PEFT para el adaptador, llama.cpp y runtimes compatibles con GGUF (Ollama, llama-cpp-python). vLLM y TGI no están documentados para este modelo en la información disponible.
- Latencia y throughput: no disponibles. Al ser una tarea de clasificación con salidas cortas y decodificación determinista, la latencia esperada es baja, pero no se aportan medidas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de enrutamiento de conversaciones en la documentación proporcionada. Como referencia, se compara con el modelo base del que deriva:

| Modelo | Parámetros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| CoSTA_Qwen3_4b | 4.022 M | 4.096 (entrenamiento) | Clasificación de dificultad de conversación | Apache 2.0 |
| Qwen3-4B (base) | 4.000 M aprox. | No disponible en la información | Generación de texto general | Apache 2.0 |
| Alternativas de enrutamiento | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente con datos sintéticos en inglés; el rendimiento sobre tráfico real no está validado y puede degradarse.
- Las etiquetas de dificultad reflejan los cuatro buckets del dataset, no una definición universal de complejidad; pueden no alinearse con las necesidades de otra aplicación.
- Riesgo de alucinación: al ser un modelo generativo, puede producir etiquetas fuera del conjunto esperado o texto adicional; se recomienda parseo estricto y validación de la salida.
- No es un modelo de clasificación con cabeza dedicada; la salida depende de la plantilla de chat de Qwen y de la decodificación determinista.
- Capacidades multilingües no documentadas; el uso en castellano u otros idiomas no está soportado oficialmente.
- Restricciones de licencia: aunque el fine-tune es Apache 2.0, está sujeto a la licencia y avisos del modelo base Qwen3, y el dataset de entrenamiento tiene su propia licencia documentada en su repositorio; revisar antes de redistribuir o desplegar comercialmente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- El contexto de 4.096 tokens corresponde a la longitud máxima de entrenamiento; conversaciones más largas pueden truncarse y afectar a la clasificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhavyaa12/CoSTA_Qwen3_4b
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B
- Modelo Qwen3-4B original: https://huggingface.co/Qwen/Qwen3-4B
