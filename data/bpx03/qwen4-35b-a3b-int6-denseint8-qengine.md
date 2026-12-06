# bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine

## Resumen

Qwen4-35B-A3B-INT6-DenseINT8-QEngine es un checkpoint cuantizado del modelo Qwen4-35B-A3B, publicado por el usuario bpx03 para su motor de inferencia QEngine. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos del modelo base de Qwen a un formato mixto INT6/INT8 optimizado para ejecutarse en dos tarjetas gráficas de 24 GB de VRAM. El objetivo es ofrecer la mayor calidad posible dentro de las restricciones de memoria de hardware de consumo profesional, reduciendo el error de cuantización respecto a las variantes INT4 del mismo autor.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 25.051.048.339 parámetros reales en safetensors, etiquetado comercialmente como 35B-A3B (35 mil millones totales, 3 mil millones activos por token). La cuantización emplea GPTQ para los expertos enrutados en INT6 con escala fp16 por grupo de 128, mientras que el experto compartido, las claves y valores por capa y las capas densas (atención y proyecciones Gated DeltaNet) se mantienen en INT8. La cabeza MTP se conserva tal como la distribuye el modelo original.

La relevancia de esta ficha radica en que documenta una de las pocas conversiones públicas orientadas a un motor específico (QEngine 1.7.3 o superior), con métricas de calidad declaradas frente al modelo BF16 (KL de 0,041 en el siguiente token, 92 % de acuerdo top-1) y datos de rendimiento medidos en 2 × RTX 3090. Es un artefacto de despliegue, no un modelo de propósito general, y su utilidad depende de usar el motor para el que fue creado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atención y proyecciones Gated DeltaNet; cabeza MTP |
| Parametros totales | 25.051.048.339 (según safetensors) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 1M tokens con `--max-ctx 1M` en dos tarjetas; pool KV de ~900K tokens por tarjeta |
| Tipos de cuantizacion | Expertos enrutados INT6 (GPTQ, escala fp16 por grupo de 128); experto compartido, KV por capa y capas densas en INT8; cabeza MTP sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint para QEngine) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con componentes híbridos: capas de atención junto con proyecciones Gated DeltaNet, lo que sugiere una arquitectura que combina atención clásica con mecanismos de estado lineal para eficiencia en contexto largo. Incluye una cabeza MTP (multi-token prediction) que el motor QEngine aprovecha para borradores y decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

Esta conversión concreta no entrena pesos nuevos: aplica cuantización GPTQ a los expertos enrutados en INT6 y cuantización INT8 a las partes densas y al experto compartido. La innovación técnica del checkpoint es la combinación de precisión mixta con un motor que soporta decodificación especulativa mediante la cabeza MTP y archivos de borradores opcionales (Dflash2 de RadixArk). El autor declara que el checkpoint requiere QEngine 1.7.3 o superior, ya que versiones anteriores lo rechazan al cargar.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del modelo base Qwen4-35B-A3B, aunque no se detallan en la información disponible.
- Generación de código: el autor reporta 563 tok/s en flujo único para código, lo que indica uso previsto en tareas de programación.
- Visión: incluye torre de visión, activable solo con el flag `--vision 1`.
- Predicción multi-token: cabeza MTP conservada para borradores y decodificación especulativa.
- Prompt lookup: el checkpoint incluye los archivos que el motor usa para búsqueda de prompts.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de inferencia en dos GPU de 24 GB: el checkpoint está diseñado para ejecutarse en 2 × RTX 3090 con el pool KV de ~900K tokens por tarjeta, lo que permite servir conversaciones largas sin recompilar ni recuantizar.
- Generación de código en producción: con 563 tok/s en flujo único para código en dos tarjetas, es adecuado para asistentes de programación o pipelines de revisión de código donde la latencia por token es crítica.
- Procesamiento de documentos largos: la ventana de hasta 1M tokens y el prefill de 90K tokens en 6,3 s permiten analizar contratos, informes o bases de código extensas en una sola pasada.
- Atención al cliente multi-turno: el pool KV de ~900K tokens por tarjeta y los 643 tok/s con 4 conversaciones simultáneas lo hacen viable para servir varios usuarios concurrentes.
- Análisis de imágenes con la torre de visión: activando `--vision 1` se pueden procesar capturas, diagramas o documentos escaneados junto con texto.
- Experimentación con decodificación especulativa: la cabeza MTP y los borradores Dflash2 opcionales permiten evaluar técnicas de aceleración en entornos de investigación.
- Evaluación comparativa de cuantizaciones: al existir variantes A-KF, A y B del mismo autor, sirve para medir el impacto de la precisión de cuantización en calidad y velocidad sobre el mismo modelo base.

## Benchmarks y rendimiento

El autor publica métricas de calidad frente al modelo BF16 y de velocidad en 2 × RTX 3090 con los valores por defecto del servidor (6 de diciembre de 2026):

| Metrica | Este checkpoint (A-INT6) | A (INT4) |
|---|---:|---:|
| KL del siguiente token vs BF16 | 0,041 | 0,088 |
| Acuerdo top-1 | 92 % | 88,9 % |
| NLL de tokens verdaderos vs A | 0,026 menor | referencia |
| Documentos con mejor NLL (de 35) | 32 | — |

| Rendimiento (2 × RTX 3090) | Valor |
|---|---:|
| Flujo único, narrativa (tok/s) | 368 |
| Flujo único, código (tok/s) | 563 |
| 4 conversaciones (tok/s) | 643 |
| Prefill 10K tokens, tiempo al primer token | 0,76 s |
| Prefill 90K tokens, tiempo al primer token | 6,3 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint está pensado para 2 × 24 GB (por ejemplo, 2 × RTX 3090). En una sola tarjeta arranca, pero parte de los expertos se ubican en RAM del host y el rendimiento cae aproximadamente un 40 %.
- GPU recomendadas: 2 × RTX 3090 como configuración de referencia medida por el autor; cualquier par de GPU con 24 GB o más debería ser compatible, aunque no se han publicado mediciones en otras tarjetas.
- Cabe en GPU de consumo: sí, en dos RTX 3090. Para una sola tarjeta de 24 GB el autor recomienda la variante A-KF.
- Opciones de despliegue: exclusivamente QEngine 1.7.3 o superior, mediante `server/run.sh` con el flag `--model`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 368 tok/s en narrativa y 563 tok/s en código en flujo único; 643 tok/s con 4 conversaciones; tiempo al primer token de 0,76 s para 10K tokens y 6,3 s para 90K tokens.
- Memoria de contexto: pool KV de ~900K tokens por tarjeta; `--max-ctx 1M` funciona en dos tarjetas.

## Comparativa con modelos similares

El propio autor publica una comparativa entre sus checkpoints del mismo modelo base, que es la referencia más directa disponible:

| Checkpoint | Expertos | KL vs BF16 | Velocidad vs A | Tarjetas |
|---|---|---:|---|---|
| A-KF | 4 bits, rejilla kf | 0,072 | similar | 1 o 2 |
| A-INT6 (este) | 6 bits | 0,041 | 2 tarjetas: −8 a −10 % en una conversación; −25 % con 4 simultáneas | 2 |
| A | INT4 | 0,088 | referencia | 1 o 2 |
| B | INT4, densas INT4 | 0,131 | más rápido que A | 1 o 2 |

No se dispone de comparación con modelos de otros autores (por ejemplo, otras familias MoE de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de motor: solo funciona con QEngine 1.7.3 o superior; versiones anteriores lo rechazan al cargar. No es portable a vLLM, llama.cpp u otros motores sin reconversión.
- Rendimiento en una sola tarjeta: pierde aproximadamente un 40 % de velocidad y parte de los expertos pasan a RAM del host.
- Sin datos de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial; debe verificarse la licencia del modelo base Qwen/Qwen4-35B-A3B antes de cualquier despliegue en producción.
- Idiomas no documentados: no se especifican los idiomas soportados, lo que impide garantizar calidad multilingüe.
- Sin benchmarks estándar: no hay resultados de MMLU, HumanEval, GSM8K ni similares; las métricas publicadas son de fidelidad frente al BF16, no de capacidad absoluta.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser una cuantización, hereda los del modelo base y añade el error de cuantización (KL de 0,041 frente a BF16).
- Prefill sin D3: los expertos de mayor tamaño no dejan espacio para la técnica D3 de prefill paralelo en dos tarjetas, por lo que prompts nuevos largos usan tensor parallelism plano.
- Adopción nula: 0 descargas y 0 likes en el momento de la consulta, sin validación independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor QEngine: https://github.com/bpx03/QEngine
- Documentación del modelo en QEngine: https://github.com/bpx03/QEngine/blob/main/docs/models/qwen4-35b-a3b.md
- Variante A-KF: https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Variante A (INT4): https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT8-QEngine
- Variante B (INT4 densas): https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT4-QEngine
- Borradores Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
