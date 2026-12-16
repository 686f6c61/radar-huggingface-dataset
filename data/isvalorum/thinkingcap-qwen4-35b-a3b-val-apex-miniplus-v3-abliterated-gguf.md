# IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF

## Resumen

ThinkingCap-Qwen4-35B-A3B VAL-APEX MiniPlus V3 Abliterated GGUF es una cuantización GGUF del modelo base bottlecapai/ThinkingCap-Qwen4-35B-A3B, publicada por el usuario IsValorum dentro de su serie APEX. El modelo original es un Mixture of Experts (MoE) de 35.000 millones de parámetros totales con una arquitectura híbrida que combina capas de atención con capas de espacio de estados (SSM), tal y como se deduce de la presencia de tensores `ssm_out` y `attn_output` en el mapa de cuantización.

La variante MiniPlus ocupa 14,39 GiB en disco, lo que la hace viable en GPUs de consumo con 16 GB de VRAM o en configuraciones con offload parcial a CPU. El modelo está etiquetado como «abliterated»: se ha aplicado una ablación direccional en BF16 sobre 32 tensores de proyección de salida para reducir rechazos rígidos, manteniendo el comportamiento de razonamiento del modelo base.

Es relevante porque combina tres tendencias actuales: modelos MoE eficientes en tokens, cuantizaciones quirúrgicas por tensor (con precisión diferenciada Q8_0, Q6_K, Q5_K, IQ3_S, IQ3_XXS) y pipelines de despliegue local mediante llama.cpp y el cliente V-Agent del propio autor. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (atención + SSM), derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S, IQ3_XXS (tier MiniPlus); mapa por tensor con Q8_0, Q6_K, Q5_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 107,4 GB (incluye múltiples ficheros y tier) |
| Huella del tier MiniPlus | 14,39 GiB |
| Pipeline | image-text-to-text |
| Modelo base | bottlecapai/ThinkingCap-Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo base ThinkingCap-Qwen4-35B-A3B es un transformer MoE con componentes híbridos de espacio de estados. El mapa de tensores auditado del GGUF confirma la presencia de proyecciones `attn_q`, `attn_k`, `attn_output` (atención) y `ssm_out` (salida de SSM), además de `ffn_down_shexp` (expertos compartidos en el bloque feed-forward). La nomenclatura «35B-A3B» indica 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por inferencia.

La cuantización APEX de IsValorum aplica precisión diferenciada por tensor: los tensores globales `output.weight` y `token_embd.weight` se mantienen en Q6_K, las proyecciones de atención en Q8_0 o Q5_K, y las capas de expertos se comprimen a IQ3_S o IQ3_XXS. El proceso de «abliteration» aplica un transplante direccional en BF16 (`W_ThinkingCap + 1,6 * (W_ablit - W_base)`) sobre 32 tensores de proyección de salida (7 `attn_output`, 20 `ssm_out`, 5 `ffn_down_shexp`) para eliminar rechazos residuales. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento eficiente en tokens («efficient-thinking», «token-efficient» según las etiquetas del autor).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), lo que implica capacidades multimodales de entrada visual.
- Razonamiento lógico y matemático, preservado tras la ablación según el autor.
- Generación de código y soporte de tool calling: no confirmado explícitamente en la model card, pero habitual en la familia Qwen.
- Capacidades de agente: el autor distribuye V-Agent, un cliente de escritorio con siete servidores MCP que integra este GGUF para flujos agénticos.
- Multilingüe: no disponible (idiomas no declarados en la model card).
- Modo de razonamiento con etiquetas think (mencionado implícitamente por las etiquetas «thinkingcap» y «efficient-thinking»).

## Casos de uso

- Asistente local de razonamiento en estación de trabajo: con 14,39 GiB de huella, el tier MiniPlus cabe en una RTX 4090 (24 GB) o en una RTX 4080 (16 GB) con margen para el contexto, permitiendo razonamiento multi-paso sin depender de la nube.
- Agente de escritorio con herramientas: integrado en V-Agent, el modelo puede orquestar los siete servidores MCP (ficheros, comandos, búsqueda web, navegador, descargas HTTP, Hugging Face) para tareas autónomas con aprobaciones por acción.
- Análisis de documentos e imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados combinados con instrucciones textuales.
- Generación de código en pipelines locales: el formato GGUF y la compatibilidad con llama.cpp permiten integrarlo en scripts de CI/CD o en editores con backend local, evitando enviar código a servicios externos.
- Investigación sobre alineación y rechazos: la variante abliterated es útil para estudiar el comportamiento de modelos sin capas de rechazo rígidas, comparando con el tier base MiniPlus.
- Despliegue en hardware con VRAM limitada: el tier MicroPlus (9,94 GiB) o NanoPlus (11,57 GiB) de la misma familia permiten ejecutar el modelo en GPUs de 12 GB con cuantizaciones IQ3 más agresivas.
- Evaluación de cuantizaciones quirúrgicas: el mapa por tensor auditable permite a investigadores comparar el impacto de Q8_0 frente a IQ3_S en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,39 GiB para el tier MiniPlus (IQ3_S/IQ3_XXS con tensores selectos en Q8_0/Q6_K/Q5_K); 11,57 GiB para NanoPlus; 9,94 GiB para MicroPlus.
- GPU recomendadas: RTX 4090 (24 GB) para MiniPlus con contexto amplio; RTX 4080 (16 GB) para MiniPlus con contexto moderado; RTX 4070 Ti / 4070 (12 GB) para NanoPlus o MicroPlus.
- Cabe en GPU de consumo: sí, en gamas de 12 GB o superiores según el tier elegido.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (cliente de escritorio del autor con motores llama.cpp, Strata/PolyStrata, Strata Rust/RustingStrata y Project Maya opcional), importación desde LM Studio o Unsloth Studio.
- Latencia y throughput estimados: no disponible. Al ser un MoE con ~3B parámetros activos, se espera un throughput superior al de un modelo denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B VAL-APEX MiniPlus V3 Abliterated | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Variante abliterated, cuantización quirúrgica por tensor |
| ThinkingCap-Qwen4-35B-A3B VAL-APEX MiniPlus V3 (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Mismo tier sin ablación |
| ThinkingCap-Qwen4-35B-A3B VAL-APEX NanoPlus V3 Abliterated | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Huella menor (11,57 GiB) |
| ThinkingCap-Qwen4-35B-A3B VAL-APEX MicroPlus V3 Abliterated | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Huella mínima (9,94 GiB) |

No se dispone de datos de benchmarks para comparar el rendimiento numérico frente a alternativas como Qwen3-MoE o Mixtral, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- La ablación elimina rechazos de seguridad: el modelo puede generar contenido que el modelo base rechazaría, lo que exige filtros adicionales en producción.
- Riesgo de alucinación: no hay benchmarks publicados que cuantifiquen la tasa de alucinación tras la cuantización IQ3_S/IQ3_XXS.
- La cuantización agresiva en capas de expertos (IQ3_S, IQ3_XXS) puede degradar el razonamiento en tareas complejas frente al modelo en BF16.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento multilingüe uniforme.
- Longitud de contexto no disponible: debe consultarse la model card del modelo base bottlecapai/ThinkingCap-Qwen4-35B-A3B.
- El repositorio ocupa 107,4 GB, lo que puede dificultar la descarga completa; conviene seleccionar solo el fichero del tier deseado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y la ablación deben verificarse con la documentación original del autor.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Tier base MiniPlus: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Tier NanoPlus base: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Tier NanoPlus abliterated: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Tier MicroPlus base: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Tier MicroPlus abliterated: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- Cliente V-Agent: https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor: https://ko-fi.com/isvalorum
