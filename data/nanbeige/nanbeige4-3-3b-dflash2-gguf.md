# Nanbeige/Nanbeige4.3-3B-Dflash2-GGUF

## Resumen

Nanbeige4.3-3B-Dflash2-GGUF es la versión cuantizada en formato GGUF del modelo borrador (draft model) DFlash2 para Nanbeige4.3-3B, desarrollado por Nanbeige. No se trata de un modelo de chat autónomo, sino de un componente especializado de decodificación especulativa por difusión de bloques que acelera la inferencia del modelo objetivo Nanbeige4.3-3B en llama.cpp sin alterar su distribución de salida. Con 872 millones de parámetros y solo 5 capas, propone 7 tokens borrador por paso (block_size = 8, verificados junto con 1 token ancla en un único forward pass del modelo objetivo).

Su relevancia práctica es directa para quienes despliegan Nanbeige4.3-3B en local: permite reducir la latencia de generación manteniendo la calidad del modelo objetivo, con pesos que ocupan entre 490 MiB (Q4_K_M) y 1,63 GiB (BF16). El modelo objetivo soporta hasta 512K tokens de contexto y dispone de modo thinking configurable, tool calling y orientación a tareas de agente. La licencia Apache 2.0 facilita su integración en productos comerciales.

La ficha describe el modelo borrador; las capacidades de generación, razonamiento y tool calling corresponden al modelo objetivo Nanbeige4.3-3B con el que se empareja.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas como draft model de decodificación especulativa por difusión de bloques (DFlash2) |
| Parametros totales | 872.445.184 (872M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 524.288 tokens (512K) en el modelo objetivo; el draft opera por bloques de 8 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido con ggml-org/llama.cpp) |

## Arquitectura y entrenamiento

DFlash2 es un modelo borrador de decodificación especulativa basada en difusión de bloques. Consta de 5 capas y 872M parámetros, y en cada paso propone 7 tokens candidatos (block_size = 8) que se verifican junto con 1 token ancla en un único forward pass del modelo objetivo Nanbeige4.3-3B. Esta verificación conjunta preserva la distribución de salida del modelo objetivo, de modo que la aceleración no degrada la calidad del texto generado. El mecanismo se integra en llama.cpp mediante el tipo de especulación `draft-dflash2`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo borrador. El modelo objetivo Nanbeige4.3-3B cuenta con 3B parámetros no de embedding y contexto de hasta 512K tokens. Los pesos GGUF se convirtieron desde Nanbeige/Nanbeige4.3-3B-Dflash2 usando el repositorio upstream ggml-org/llama.cpp.

## Capacidades

- Aceleración de inferencia: actúa como draft model para Nanbeige4.3-3B, proponiendo 7 tokens por paso verificados en un solo forward pass del modelo objetivo.
- Preservación de la distribución: la verificación especulativa mantiene la salida idéntica (en distribución) a la del modelo objetivo.
- Modo thinking: el modelo objetivo expone `enable_thinking` (True por defecto) para trazas de razonamiento y modo no-thinking rápido.
- Tool calling: el modelo objetivo acepta `tools` y `tool_call_format` (formato "xml" recomendado, "json" también soportado).
- Uso agéntico multi-turno: `preserve_thinking` permite conservar el razonamiento de turnos anteriores para tool use, tareas de oficina y agentes de código.
- Multilingüe limitado: inglés y chino.
- Despliegue local: compatible con llama.cpp (`llama-server`) y servidor compatible con la API de OpenAI.

## Casos de uso

- Servidor local de chat con baja latencia: desplegar `llama-server` con el modelo objetivo en Q6_K y el draft en Q4_K_M para servir conversaciones multi-turno con contexto largo (hasta 512K tokens) reduciendo el coste por token generado.
- Asistentes de código en estación de trabajo: emparejar el draft con Nanbeige4.3-3B para autocompletado y generación de código en local, usando `preserve_thinking=True` en flujos de agente de coding.
- Agentes con tool calling: ejecutar pipelines multi-paso donde el modelo objetivo invoca herramientas en formato XML y el draft acelera cada turno de generación.
- Razonamiento con trazas largas: activar `enable_thinking` con hasta 131.072 tokens nuevos por respuesta; el draft reduce la latencia en generaciones extensas de razonamiento.
- Procesamiento de documentos largos: aprovechar la ventana de 512K tokens para resumir o extraer información de documentos extensos en inglés o chino, con aceleración especulativa.
- Evaluación e investigación en decodificación especulativa: usar los cuatro niveles de cuantización (BF16 a Q4_K_M) para medir el impacto de la precisión del draft en la tasa de aceptación y el throughput.
- Prototipado en hardware de consumo: el draft Q4_K_M (490 MiB) más el objetivo cuantizado cabe en GPUs de consumo, permitiendo entornos de desarrollo locales sin infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM del draft: aproximadamente 490 MiB (Q4_K_M), 687 MiB (Q6_K), 888 MiB (Q8_0) y 1,63 GiB (BF16), adicionales a la memoria del modelo objetivo.
- VRAM total: debe sumarse la del modelo objetivo Nanbeige4.3-3B-GGUF según su cuantización (no disponible en la información proporcionada).
- GPU recomendadas: no disponible de forma específica; el despliegue documentado usa `-ngl 99 -ngld 99`, es decir, offload completo de ambas redes a GPU.
- GPU de consumo: el draft Q4_K_M es apto para GPUs de consumo; la viabilidad conjunta depende del tamaño del objetivo cuantizado.
- Opciones de despliegue: llama.cpp (`llama-server`) con `llama.cpp >= v1.1.0` y soporte `nanbeige` y `draft-dflash2`; servidor compatible con la API de OpenAI.
- Parámetros de inferencia: `--spec-draft-n-max 7` obligatorio (por defecto es 3); `-fa on` (flash attention); contexto configurable con `-c` (ejemplo documentado: 65536).
- Latencia y throughput: no se han publicado cifras concretas en la información disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos borrador comparables en la información proporcionada. La alternativa directa es usar Nanbeige4.3-3B sin decodificación especulativa (menor memoria, mayor latencia) o con otros mecanismos de especulación soportados por llama.cpp, para los que no hay cifras disponibles.

| Modelo | Parámetros | Contexto | Función | Licencia | Formato |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Dflash2 (este) | 872M | bloques de 8 tokens | Draft model especulativo | Apache 2.0 | GGUF, BF16, FP8, INT8, INT4 |
| Nanbeige4.3-3B | 3B (no embedding) | 512K | Modelo objetivo de generación | Apache 2.0 | BF16, GGUF, FP8, INT8, INT4 |
| Otros draft models | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo objetivo Nanbeige4.3-3B y un runtime con soporte `draft-dflash2`; no puede usarse solo para generación.
- Dependencia de versión: exige `llama.cpp >= v1.1.0`; versiones anteriores no cargarán el modelo.
- Configuración crítica: omitir `--spec-draft-n-max 7` (el valor por defecto es 3) degrada el rendimiento de la especulación.
- Idiomas: solo inglés y chino; el rendimiento en castellano no está documentado.
- Sesgos y alucinaciones: no se documentan análisis de sesgo; como todo modelo generativo, el objetivo puede alucinar, y la verificación especulativa no corrige errores semánticos, solo preserva la distribución.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo objetivo y de las dependencias de llama.cpp.
- Datos de entrenamiento del draft no disponibles: no puede evaluarse la cobertura de dominios ni la robustez del borrador.
- Sin benchmarks publicados: no hay evidencia cuantitativa de la tasa de aceptación ni de la ganancia de velocidad en la información disponible.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2-GGUF
- Modelo base DFlash2: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Modelo objetivo: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo objetivo GGUF: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Modelo objetivo FP8: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-FP8
- Modelo objetivo INT8: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT8
- Modelo objetivo INT4: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT4
- Blog de DFlash2: https://inco.ai/blog/dflash2/
- Organización en Hugging Face: https://huggingface.co/Nanbeige
- ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub: https://github.com/Nanbeige/
- Twitter/X: https://x.com/nanbeige
- Discord: https://discord.gg/H6pNjbt8Ad
