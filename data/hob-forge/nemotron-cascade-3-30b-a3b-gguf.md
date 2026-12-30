# Hob-forge/Nemotron-Cascade-3-30B-A3B-GGUF

## Resumen

Nemotron-Cascade-3-30B-A3B es un modelo de lenguaje de NVIDIA construido sobre una arquitectura híbrida que combina capas Mamba-2 (state space model) con bloques Transformer de tipo Mixture-of-Experts. El modelo cuenta con 31.577.940.288 parámetros totales y aproximadamente 3B parámetros activos por token, con una ventana de contexto nativa de 1M tokens. Esta ficha cubre la cuantización GGUF Q8_0 con precisión protegida publicada por Hob-forge, pensada para ejecución en llama.cpp.

La relevancia de esta versión reside en su estrategia de cuantización selectiva: mantiene las proyecciones recurrentes del SSM (`ssm_in.weight` y `ssm_out.weight`) y `output.weight` en F16, las normas, gates del router y parámetros de estado en F32, y solo cuantiza a Q8_0 los embeddings, la atención y los expertos MoE. Con ello se busca preservar la precisión del estado recurrente en contextos muy largos, algo crítico en modelos híbridos Mamba-2.

El repositorio ocupa 34,8 GB y contiene un único archivo GGUF de 32,36 GiB (34,75 GB). La licencia del modelo base es OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + Transformer MoE (Nemotron-H), 52 bloques, 128 expertos enrutados con 6 activos |
| Parametros totales | 31.577.940.288 (30B nominales) |
| Parametros activos | 3B (aproximado, según nomenclatura A3B) |
| Longitud de contexto | 1M tokens nativos; probado en vivo hasta 524.288 tokens de configuración y 208.170 tokens de recall |
| Tipos de cuantizacion | GGUF Q8_0 con precisión protegida: 117 tensores Q8_0, 47 tensores F16, 237 tensores F32 (401 en total) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (`nemotron-cascade-3-30b-a3b-prot-Q8_0.gguf`, 32,36 GiB) |

## Arquitectura y entrenamiento

El modelo base, `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, emplea una arquitectura Nemotron-H que intercala capas Mamba-2 con bloques Transformer de mezcla de expertos. La configuración indicada en la model card es de 52 bloques, 128 expertos enrutados con 6 activos por token y una ventana de contexto nativa de 1M tokens. La combinación de SSM y MoE reduce el coste por token respecto a un Transformer denso del mismo tamaño, ya que solo se activan unos 3B parámetros.

Esta cuantización concreta no implica entrenamiento ni ajuste adicional: se obtuvo recuantizando un GGUF BF16 intermedio de la comunidad (conversión de Jpluethe con llama.cpp en el commit `59b716523f1ba73be12a9f0f51eb4c072b7fa523`) a Q8_0 mediante `--output-tensor-type f16` y `--tensor-type 'ssm_(in|out)=f16'`. No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO. Tampoco se ha medido la perplejidad (`llama-perplexity`) de esta cuantización frente al BF16 original.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 1M tokens nativos).
- Razonamiento aritmético secuencial y resolución de problemas paso a paso en modo thinking.
- Generación de código ejecutable en Python, verificado en vivo con una implementación de `merge_intervals` cuyos asserts pasaron.
- Tool calling / function calling con formato OpenAI, validado en vivo con una llamada `get_weather` que devolvió argumentos JSON válidos.
- Modo de razonamiento controlable mediante `chat_template_kwargs`: `enable_thinking=true` para matemáticas y depuración profunda, `enable_thinking=false` para bucles agénticos y de código rápidos.
- Recuperación de información en contextos largos (prueba de 3 agujas superada al 10%, 50% y 90% de profundidad a 50.949 y 208.170 tokens).
- Compatibilidad con endpoints OpenAI mediante `llama-server` y la plantilla Jinja (`--jinja`).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: con 1M tokens de contexto nativo y un recall verificado a más de 208K tokens, el modelo puede mantener conversaciones largas con historial extenso y documentos de referencia sin truncar. El modo `enable_thinking=false` reduce el consumo de contexto en diálogos rutinarios.
- Asistentes de código en local: el soporte de tool calling y la generación de Python ejecutable permiten integrarlo en flujos de edición de código. Con `enable_thinking=false` se evita gastar tokens en razonamiento en bucles de herramientas.
- Análisis de documentos extensos: la ventana de 1M tokens admite resúmenes y preguntas sobre informes, contratos o bases de código completas, con la precisión de estado recurrente protegida en F16/F32.
- Agentes multi-paso en hardware de consumo: con el modo híbrido `--cpu-moe`, un modelo de 30B con 3B activos puede ejecutarse en una GPU de 12 GB y RAM del sistema, lo que lo hace viable para prototipos y agentes locales en estaciones de trabajo.
- Extracción estructurada y function calling en backends: la compatibilidad con la API de chat de OpenAI y la salida JSON válida en tool calls permiten usarlo como backend de pipelines de extracción de datos en llama.cpp.
- Depuración y razonamiento matemático: el modo thinking permitió resolver correctamente `(47*83)-(19*24)+157` con una cadena de razonamiento de unos 600 caracteres, útil para asistencia en tareas de cálculo y depuración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos en la información disponible. Las pruebas en vivo realizadas por el autor de la cuantización en una RTX 5070 de 12 GB con configuración híbrida son las siguientes:

| Prueba | Configuración | Resultado | Velocidad de prompt | Velocidad de generación |
|---|---|---|---|---|
| Aritmética `(47*83)-(19*24)+157` | `enable_thinking=false`, temp 0 | PASS (3602) | 92,0 tok/s | 32,3 tok/s |
| Aritmética `(47*83)-(19*24)+157` | `enable_thinking=true`, temp 0 | PASS (3602, ~600 caracteres de razonamiento) | en caché | 33,1 tok/s |
| Tool call `get_weather` | `enable_thinking=false`, temp 0 | PASS (JSON válido) | 326,9 tok/s | 32,3 tok/s |
| Python `merge_intervals` | `enable_thinking=false`, temp 0 | PASS (`ALL_ASSERTS_OK`) | 94,3 tok/s | 31,5 tok/s |
| Recall de 3 agujas a 50.949 tokens | `enable_thinking=false`, temp 0 | 3/3 PASS | 721,3 tok/s | 29,8 tok/s |
| Recall de 3 agujas a 208.170 tokens | `enable_thinking=false`, temp 0 | 3/3 PASS | 694,2 tok/s | 26,0 tok/s |

No se han medido MMLU-Pro, LiveCodeBench, SWE-bench ni GPQA sobre este GGUF. Tampoco se han probado longitudes de contexto superiores a 208K tokens ni la perplejidad frente al BF16 de partida.

## Requisitos de hardware

- VRAM para descarga completa en GPU: el GGUF pesa 32,36 GiB, por lo que se requiere una GPU de 48 GB o más (o memoria unificada de 64 GB o más) para offload total con margen para el KV cache.
- Configuración híbrida validada: RTX 5070 de 12 GB con `--cpu-moe --moe-cache-mib 2048`, contexto de 524.288 tokens y cuantización de KV a q8_0; el autor midió 9.550-9.566 MiB de VRAM y 37,7 GiB de RSS en host.
- GPU recomendadas: para offload completo, A100/H100 de 80 GB o una GPU de 48 GB; para híbrido, RTX 5070 de 12 GB con DDR5, y tarjetas de 16-24 GB pueden aumentar `--moe-cache-mib` o reducir el streaming de expertos.
- Compatibilidad con GPU de consumo: sí, mediante el modo híbrido `--cpu-moe` en tarjetas de 12 GB, con una caché de expertos de 2 GiB.
- Opciones de despliegue: `llama-server` de `ggml-org/llama.cpp` (probado en el commit `3c13a6e`, con CUDA; también compila con Metal, HIP o Vulkan). No se documentan opciones para vLLM, TGI ni Ollama en esta información.
- Latencia y throughput: 26-33 tok/s de generación y 92-721 tok/s de prompt en la configuración híbrida de 12 GB descrita.
- En Windows/WSL2 con 12 GB de VRAM, no conviene subir `--moe-cache-mib` a 4096 porque puede superar 11,3 GiB de VRAM y desestabilizar `dxgkrnl`.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El único punto de referencia directo es el modelo base del que deriva esta cuantización:

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `Hob-forge/Nemotron-Cascade-3-30B-A3B-GGUF` (esta ficha) | 30B (3B activos) | 1M nativo, probado a 208K | OpenMDW-1.1 | GGUF Q8_0 protegido | Hub de Hugging Face, 410 descargas, 1 like |
| `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` (base) | 30B (3B activos) | 1M nativo | OpenMDW-1.1 | no disponible | Hub de Hugging Face |

## Limitaciones y advertencias

- No se han publicado benchmarks académicos sobre esta cuantización; las cifras disponibles provienen de pruebas en vivo del autor y no sustituyen una evaluación formal.
- La perplejidad frente al BF16 original no está medida, por lo que no cuantifica la pérdida de precisión de la cuantización Q8_0 protegida.
- El contexto superior a 208K tokens no se ha probado en vivo, aunque el límite nativo sea de 1M y la configuración de ejemplo use 524.288.
- Los idiomas soportados no están disponibles en la información proporcionada.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: inherente a modelos de lenguaje; no hay evaluación específica en esta información.
- La licencia OpenMDW-1.1 es `other` en el Hub; conviene revisar el archivo LICENSE para condiciones de uso comercial.
- El despliegue con `--cpu-moe` en 12 GB depende de RAM del sistema: el autor reportó 37,7 GiB de RSS en host, y la latencia se degrada si la memoria del host es insuficiente.
- En Windows/WSL2 con 12 GB de VRAM existe riesgo de inestabilidad del driver gráfico si se aumenta demasiado la caché de expertos.
- El modelo base es una conversión comunitaria sobre un commit concreto de llama.cpp; cambios futuros en `master` podrían afectar a la reproducibilidad sin parches.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/Hob-forge/Nemotron-Cascade-3-30B-A3B-GGUF
- Modelo base original: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper o blog del modelo: no disponible
- Demo: no disponible
