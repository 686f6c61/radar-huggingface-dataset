# IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF

## Resumen

ThinkingCap-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF es una cuantizacion GGUF del modelo base bottlecapai/ThinkingCap-Qwen4-35B-A3B, publicada por IsValorum dentro de su serie de cuantizaciones APEX. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 55.518.065.792 parametros totales y un tamano nominal de 35B con 3B activos, orientado a razonamiento eficiente en tokens y a tareas multimodales de imagen y texto.

Esta variante concreta, NanoPlus, ocupa 11,57 GiB y emplea una mezcla de cuantizaciones IQ2_XXS, IQ2_S e IQ3_XXS combinadas con tensores en Q4_K, Q5_K, Q6_K, Q8_0, BF16 y F32 en las rutas criticas (atencion, estado recurrente SSM y proyecciones de salida). El resultado es un artefacto pensado para ejecutarse en llama.cpp con un consumo de memoria muy contenido para un modelo de este tamano.

La relevancia de esta ficha radica en que permite ejecutar un MoE de 35B en hardware de consumo, a costa de una perdida de precision agresiva. La model card documenta el mapa tensor a tensor de la cuantizacion, lo que facilita auditar que componentes se han preservado en mayor precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componentes SSM/recurrentes (hibrida) |
| Parametros totales | 55.518.065.792 |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_S, IQ3_XXS (mixta con Q4_K, Q5_K, Q6_K, Q8_0, BF16, F32 en tensores selectos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura hibrida que combina capas de atencion con capas de estado recurrente (SSM), tal como refleja el mapa de tensores auditado: 30 capas con tensores `ssm_a`, `ssm_conv1d`, `ssm_dt.bias` y `ssm_beta_alpha.weight`, junto con proyecciones de atencion `attn_qkv_gate` en 30 capas y proyecciones `attn_q`, `attn_k`, `attn_v` y `attn_output` en un subconjunto de capas (patron cada 4 capas desde la 3 hasta la 39). Ademas incorpora tensores `ple_conv1d`, `ple_key` y `ple_value` en la capa 1, asociados a rutas recurrentes.

La cuantizacion de IsValorum aplica un esquema de precision quirurgica: mantiene en F32 los parametros sensibles del camino recurrente (`ssm_a`, `ssm_conv1d`), en BF16 los tensores `ssm_beta_alpha`, `ssm_dt.bias` y los `ple_*`, en Q8_0 las proyecciones de atencion K, V y output, en Q6_K la capa de salida y en Q5_K los embeddings. El resto de proyecciones `attn_q` y `attn_qkv_gate` se comprimen a Q4_K, y los expertos del MoE se cuantizan con IQ2_XXS, IQ2_S e IQ3_XXS. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento eficiente en tokens (etiquetas think), segun la denominacion "efficient-thinking" del modelo.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que habilita tareas de vision-lenguaje.
- Razonamiento multi-paso y cadenas de pensamiento.
- Soporte de conversacion multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Asistente local de razonamiento en equipos de consumo: con 11,57 GiB en disco y un footprint de VRAM ajustado, el modelo puede cargarse en GPUs de 12-16 GB o en RAM de sistema mediante llama.cpp, ofreciendo razonamiento multi-paso sin depender de la nube.
- Analisis de documentos e imagenes en local: al ser image-text-to-text, permite extraer informacion de capturas, diagramas o documentos escaneados en flujos con requisitos de privacidad.
- Agente de escritorio con V-Agent: la model card promociona explicitamente la integracion con V-Agent, un agente de escritorio para Windows con servidores MCP para busqueda web, ficheros, comandos y navegador autonomo, lo que permite automatizar tareas locales.
- Prototipado de pipelines de vision-lenguaje: util para validar arquitecturas multimodales en entornos con recursos limitados antes de escalar a modelos mayores.
- Educacion e investigacion: permite estudiar el comportamiento de un MoE hibrido con SSM en hardware asequible, comparando la degradacion por cuantizacion agresiva frente a otras variantes de la familia (MiniPlus, MicroPlus).
- Razonamiento eficiente en tokens en produccion de bajo coste: el enfoque "token-efficient" del modelo base reduce el consumo de tokens de salida, lo que abarata el despliegue en entornos con facturacion por token o con latencia critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 11,57 GiB para los pesos en disco; en inferencia, la VRAM necesaria depende del contexto y del offload de capas, pero un presupuesto de 12-14 GB es realista para contexto moderado.
- GPU recomendadas: RTX 4090 (24 GB) para carga completa con contexto amplio; RTX 4080/4070 Ti Super (16 GB) para carga completa con contexto reducido; RTX 3060 12 GB o RTX 4070 (12 GB) con offload parcial a CPU.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o superiores con gestion de contexto y offload; en 8 GB requerira offload sustancial a RAM.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (engines llama.cpp, Strata/PolyStrata, Strata Rust y Project Maya), y cualquier frontend compatible con GGUF (Ollama, LM Studio, Unsloth Studio).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B NanoPlus (esta ficha) | 55,5B totales / 3B activos | no disponible | IQ2_XXS/IQ2_S/IQ3_XXS mixta, 11,57 GiB | Apache 2.0 | Hugging Face |
| ThinkingCap-Qwen4-35B-A3B MiniPlus | 55,5B totales / 3B activos | no disponible | mixta, 14,39 GiB | Apache 2.0 | Hugging Face |
| ThinkingCap-Qwen4-35B-A3B MicroPlus | 55,5B totales / 3B activos | no disponible | mixta, 9,94 GiB | Apache 2.0 | Hugging Face |

Las tres variantes comparten el mismo modelo base y licencia; la diferencia principal es el tamano y, por tanto, el equilibrio entre fidelidad y requisitos de hardware. No se dispone de datos de rendimiento comparativo entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion IQ2_XXS/IQ2_S es extremadamente agresiva; es previsible una degradacion notable en tareas de razonamiento complejo, matematicas y codigo frente al modelo base en BF16.
- El modelo base no documenta en la informacion disponible los sesgos, la composicion del dataset ni los idiomas soportados, por lo que no pueden evaluarse riesgos de sesgo con rigor.
- Riesgo de alucinacion inherente a los modelos generativos, potencialmente amplificado por la cuantizacion.
- Longitud de contexto no disponible; conviene verificar la configuracion en llama.cpp antes de usarlo en produccion con contextos largos.
- Aunque la licencia es Apache 2.0, el modelo base y sus pesos derivados pueden estar sujetos a las condiciones del modelo original; conviene revisar la model card de bottlecapai/ThinkingCap-Qwen4-35B-A3B.
- El repo ocupa 103,8 GB, lo que refleja la presencia de multiples ficheros de cuantizacion; la descarga selectiva es necesaria.
- No hay evidencia de validacion independiente de calidad para esta cuantizacion concreta; el autor documenta el mapa de tensores, pero no benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Variante MiniPlus: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Variante MicroPlus: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Repositorio V-Agent: https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor: https://ko-fi.com/isvalorum
