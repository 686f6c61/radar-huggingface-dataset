# chleba/breadchonk-nano-95b

## Resumen

`breadchonk-nano-95b` es un ajuste fino completo (post-training) del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por el usuario `chleba` en Hugging Face. Se trata de un modelo de arquitectura MoE (Mixture of Experts) de 95.000 millones de parámetros totales con aproximadamente 7.000 millones activos, orientado a razonamiento, generación de código, agentes autónomos y kernels de CUDA. La versión actual (v5.0) se distribuye como pesos fusionados estándar en safetensors, compatibles sin modificaciones con vLLM, SGLang, llama.cpp, Transformers y el motor BreadGin.

El modelo destaca por su método de entrenamiento: una combinación de `MoJEPA v5` (ocho especialistas de dominio con Process Reward Model paso a paso y aprendizaje autosupervisado temporal), RSI verificable y una fusión ortogonal sin pérdida de rango 64. Según la model card, esta versión alcanza un 85,33 % de macro-puntuación en el benchmark Matilda-24 (frente al 83,74 % del base) y un 91,67 % en Terminal-Bench 2.1, con una reducción del 38,3 % en tokens generados.

La relevancia práctica radica en que los pesos son un reemplazo directo del modelo base: no requiere plugins de inferencia personalizados, conserva exactamente los 512 expertos MXFP4 enrutados, la visión ViT de 30 capas y el drafter MTP-3 del modelo original, y solo modifica 88 matrices nativas en BF16 del shard 1.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer con 32 GDP + 8 Global DSA Sparse MQA, 512 expertos MXFP4 Shortcut Latent MoE, ViT de visión Pixtral de 30 capas, drafter MTP-3 nativo |
| Parámetros totales | 95.000 millones (95B) |
| Parámetros activos | 7.000 millones (7B) |
| Longitud de contexto | 1M tokens (1.048.576) |
| Tipos de cuantización | MXFP4 (expertos enrutados), BF16 (pesos compartidos y DSA), FP32/BF16 en el proceso de fusión; la model card no detalla otras cuantizaciones publicadas |
| Idiomas soportados | No disponible (la model card no desglosa la lista de idiomas) |
| Licencia | `mistral-5-ecosystem-open-weight-license` (licencia "other" en Hugging Face) |
| Formato de pesos | Safetensors (estándar Hugging Face / Mistral, compatible con `mistral-common` v15) |

## Arquitectura y entrenamiento

El modelo parte del base `mistralai/NemoChonk-Nano-95B-A7B-Preview` (denominado `mistral_large5` en las etiquetas), un MoE de 95B totales y 7B activos con atención dispersa DSA, expertos MXFP4 y visión nativa con un ViT Pixtral de 30 capas. El ajuste fino de `breadchonk-nano-95b` se realizó mediante `MoJEPA v5` (coach de 15,8 millones de parámetros de inferencia con ocho especialistas de dominio "Focus Masters"), un Process Reward Model por paso (`B1`), aprendizaje autosupervisado temporal (`B3`) y una doble sonda anti-Goodhart (`B4`), combinados con RSI verificable. La fusión final emplea un "souping" ortogonal de rango 64 verificado bit a bit (88 de 88 matrices, `max_abs_diff = 0.0`).

Los cambios se aplican exclusivamente sobre el shard 1, donde se fusionaron en FP32 con redondeo IEEE-RNE a BF16 las 88 matrices nativas BF16 (32 de atención DSA global y 56 de expertos compartidos). Los shards 2, 3 y 4 (los 512 expertos enrutados MXFP4, el ViT de visión y el drafter MTP-3) son idénticos bit a bit al modelo base. La plantilla de chat es la oficial de `mistral-common` v15 (`chat_template.jinja`) con `interleaved_thinking=true`.

## Capacidades

- Razonamiento de múltiples pasos con modo de pensamiento intercalado (`interleaved_thinking`), compatible con la plantilla oficial de chat.
- Generación de código y tareas de programación en entornos de terminal reales, verificado con el agente `terminus-2` en Docker sobre Terminal-Bench 2.1.
- Generación y depuración de kernels CUDA (evaluado en el benchmark 8K Kernel-24).
- Agentes autónomos con uso de herramientas y razonamiento de múltiples pasos.
- Capacidad de visión nativa (conserva el ViT Pixtral de 30 capas del base).
- Ventana de contexto de hasta 1M tokens, útil para repositorios de código extensos y documentos largos.
- Decodificación especulativa nativa mediante el drafter MTP-3 incluido en el modelo base.
- Soporte de cuantización MXFP4 de origen en los expertos enrutados.
- Idiomas soportados: no disponible (no detallado en la model card).

## Casos de uso

- **Automatización de tareas de terminal y sistemas**: los pesos v5.0 obtuvieron 22/24 en Terminal-Bench 2.1 (91,67 %), frente al 70,8 % del base. Es adecuado para agentes que ejecutan pipelines reales en Docker, con resolución de timeout reducida a 1 tarea de 24 (frente a 7 del base).
- **Generación de kernels CUDA en producción**: el benchmark 8K Kernel-24 (12,5 % en v5.0 frente a 0 % del base) indica progreso en la síntesis de código de bajo nivel, aplicable a la optimización de operaciones personalizadas.
- **Síntesis de código con tool calling**: con 88,0 % en la categoría Code & Tools de Matilda-24, puede integrarse en pipelines de CI/CD para generar parches, escribir pruebas y depurar errores de compilación.
- **Asistente de desarrollo sobre repositorios grandes**: la ventana de 1M tokens permite analizar repositorios completos en una sola sesión, con un drafter MTP-3 que reduce la latencia de generación en ventanas largas.
- **Agentes con razonamiento intercalado**: el modo `interleaved_thinking` permite intercalar cadenas de pensamiento con llamadas a herramientas, útil en flujos de búsqueda y cálculo multi-turno.
- **Análisis de documentos técnicos con visión**: el ViT Pixtral heredado permite extraer información de diagramas, capturas de pantalla o PDFs renderizados en tareas de ingeniería.
- **Evaluación comparativa de razonamiento**: con 85,33 % en Matilda-24 y seis pilares positivos sobre el base, sirve como referencia para comparar técnicas de post-training en modelos MoE de 95B/7B.
- **Despliegue de bajo coste energético**: al activar solo 7B parámetros por token, reduce la carga de cómputo respecto a modelos densos de tamaño comparable, adecuado para entornos con presupuesto de inferencia limitado.

## Benchmarks y rendimiento

Los datos provienen de la model card. Las métricas se midieron con `temp=1.0`, `reasoning_effort="max"` y `interleaved_thinking=true`, sin juez LLM (evaluación determinista con pytest en Terminal-Bench 2.1).

| Modelo | Macro-24 | Micro-24 | Avg Tokens | Terminal-Bench 2.1 | Professional (3) | Instructions (4) | Science (5) | Code & Tools (5) | 8K Kernel-24 |
|---|---|---|---|---|---|---|---|---|---|
| Base `NemoChonk-Nano-95B-A7B-Preview` | 83,74 % | 83,60 % (2.003) | 1.446 | 70,8 % (17/24, 7 tiempos agotados) | 84,5 % | 87,0 % | 79,1 % | 84,8 % | 0,0 % (0/24) |
| `breadchonk-nano-95b` v3.0 | 84,90 % | 84,85 % (2.033) | 975 (−32,5 %) | 83,3 % (20/24, 2 tiempos agotados) | 83,2 % | 86,4 % | 79,4 % | 89,2 % | 8,3 % (2/24) |
| `breadchonk-nano-95b` v4.0 | 84,84 % | 84,77 % (2.031) | 907 (−37,2 %) | 87,5 % (21/24, 1 tiempo agotado) | 82,5 % | 84,1 % | 79,8 % | 90,4 % | 16,7 % (4/24) |
| **`breadchonk-nano-95b` v5.0** | **85,33 %** | **85,18 % (2.041)** | **892 (−38,3 %)** | **91,67 % (22/24, 1 tiempo agotado)** | **85,9 %** | **88,3 %** | **80,1 %** | **88,0 %** | **12,5 % (3/24)** |

En Terminal-Bench 2.1, el modelo v5.0 presenta un resultado pareado contra el base de 5 victorias, 0 derrotas y 19 empates, con 195.456 tokens de salida totales frente a 369.545 del base (−47,1 %) y 3.072.829 tokens de entrada/KV frente a 6.199.541 (−50,4 %). El tiempo de pared fue de 36 minutos y 26 segundos, frente a 48 minutos y 27 segundos del base.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 95B parámetros totales en BF16 el modelo ronda los 190 GB; con los expertos MXFP4 y cuantización adicional para los pesos compartidos la huella puede reducirse a aproximadamente 60-70 GB. No se han publicado cifras oficiales de VRAM en la información disponible.
- **GPU recomendadas**: para inferencia en BF16 se requiere un nodo con al menos 8× H100 de 80 GB o 4× H200. Para MXFP4 puro pueden ser suficientes configuraciones de 2× H100 80 GB o 1× H200 141 GB si se comprimen los pesos compartidos con cuantización INT4/FP8.
- **GPU de consumo**: no cabe en ninguna GPU de consumo individual. Su tamaño (143,3 GB en el repositorio) descarta RTX 4090 (24 GB) y similares en una sola tarjeta; requeriría un conjunto multi-GPU y memoria combinada suficiente.
- **Opciones de despliegue**: vLLM, SGLang, llama.cpp, Transformers y el motor propietario BreadGin, todos ellos compatibles sin extensiones personalizadas según la model card.
- **Latencia y throughput**: no disponibles como cifras absolutas. El modelo v5.0 reduce el número de tokens generados un 38,3 % respecto al base en Matilda-24, lo que implica una mejora proporcional en throughput efectivo.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Matilda-24 Macro | Terminal-Bench 2.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base) | 95B | 7B | 1M | 83,74 % | 70,8 % | `mistral-5-ecosystem-open-weight-license` | Hugging Face |
| `breadchonk-nano-95b` v5.0 | 95B | 7B | 1M | 85,33 % | 91,67 % | `mistral-5-ecosystem-open-weight-license` | Hugging Face |
| `breadchonk-nano-95b` v4.0 (tag) | 95B | 7B | 1M | 84,84 % | 87,5 % | `mistral-5-ecosystem-open-weight-license` | Hugging Face |
| `chleba/breadchonk-nano-95b-lora` (adaptador rsLoRA, 139 MB) | — | — | — | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de comparativas con modelos externos de la misma categoría (95B con 7B activos) en la información proporcionada.

## Limitaciones y advertencias

- **Licencia**: la licencia `mistral-5-ecosystem-open-weight-license` es "other" (no abierta estándar). Es imprescindible revisar el archivo `LICENSE.md` del repositorio antes de cualquier uso comercial; no se detallan en la model card las restricciones concretas de explotación.
- **Alucinación**: la model card no documenta tasas de alucinación ni técnicas específicas de mitigación más allá del PRM. En tareas abiertas fuera de los dominios entrenados el riesgo puede ser alto, como en cualquier MoE de este tamaño.
- **Idiomas**: la lista de idiomas soportados no está disponible. Se recomienda validar el rendimiento en castellano antes de producción si el caso de uso lo requiere.
- **Idioma y contexto**: aunque el contexto nominal es de 1M tokens, la model card solo verifica benchmarks con `max_input_tokens=131072` (128K); el rendimiento efectivo en ventanas próximas a 1M no está documentado.
- **Sesgos**: no se ha publicado análisis de sesgos en la información disponible.
- **Trazabilidad de mejoras**: los benchmarks de la model card están generados por el propio autor (evaluación "self-reported") con un número limitado de semillas (`n=2`) y `temp=1.0`; las cifras deben considerarse con cautela frente a evaluaciones independientes.
- **Dependencia del base**: el modelo modifica solo 88 matrices del shard 1; cualquier cambio en el modelo base o en versiones futuras puede afectar la compatibilidad de los pesos.
- **Estado "preview" del base**: el modelo base tiene la etiqueta `Preview`; su disponibilidad a largo plazo no está garantizada.
- **Caveat de despliegue**: el repositorio ocupa 143,3 GB, lo que implica costes significativos de almacenamiento y transferencia, incluso si solo se descargan los shards relevantes.
- **Falta de información de evaluación**: no se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K; solo están disponibles Matilda-24, Terminal-Bench 2.1 y 8K Kernel-24.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chleba/breadchonk-nano-95b
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Adaptador PEFT rsLoRA (139,0 MB): https://huggingface.co/chleba/breadchonk-nano-95b-lora
- Repositorio BreadGin: https://github.com/Chleba/breadgin
- Framework Harbor (evaluación Terminal-Bench): https://github.com/harbor-framework/harbor
- Plantilla de chat y librería mistral-common v15: no se proporciona enlace directo en la información disponible.
- Paper o blog técnico de MoJEPA v5: no disponible en la información proporcionada.
