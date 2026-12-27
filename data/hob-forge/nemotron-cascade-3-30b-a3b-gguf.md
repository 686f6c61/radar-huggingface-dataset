# Hob-forge/Nemotron-Cascade-3-30B-A3B-GGUF

## Resumen

Nemotron-Cascade-3-30B-A3B-GGUF es una cuantización GGUF de precisión protegida del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario Hob-forge. El modelo base es un híbrido Mamba-2 + Transformer con arquitectura MoE: 30.000 millones de parámetros totales con solo 3.000 millones activos, 52 bloques, 128 expertos enrutados de los que se activan 6 por token y una ventana de contexto nativa de 1 millón de tokens.

La cuantización emplea un esquema Q8_0 con protección selectiva de capas críticas: las 23 proyecciones SSM de Mamba-2 (ssm_in.weight y ssm_out.weight) y output.weight se mantienen en F16, mientras que normas, gates de enrutado y parámetros de estado SSM permanecen en F32. Solo embeddings, atención y pesos de expertos MoE se cuantizan a Q8_0. El archivo generado ocupa 32,36 GiB (34,75 GB) y contiene 401 tensores en total.

Su relevancia práctica radica en que permite ejecutar un modelo MoE de 30B con contexto de 512K en GPU de consumo de 12 GB mediante descarga híbrida de expertos MoE a RAM del sistema con llama.cpp, sin necesidad de parches personalizados. La model card documenta verificaciones en vivo sobre una RTX 5070 de 12 GB con velocidades de generación de 26-33 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + Transformer MoE, 52 bloques, 128 expertos enrutados / 6 activos por token |
| Parametros totales | 30B |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1M tokens nativa; comandos de ejemplo para 512K y 256K |
| Tipos de cuantizacion | Q8_0 con capas protegidas en F16 y F32 (117 tensores Q8_0, 47 F16, 237 F32) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (OpenMDW-1.1) |
| Formato de pesos | GGUF (32,36 GiB / 34,75 GB), compatible con llama.cpp |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura híbrida que combina capas de espacio de estados Mamba-2 con capas Transformer MoE, estructurada en 52 bloques. Cada token activa 6 de los 128 expertos enrutados. La cuantización Q8_0-F16prot mantiene las 23 proyecciones SSM (ssm_in.weight / ssm_out.weight) y output.weight en F16 para preservar la precisión del estado recurrente sobre contextos largos, y los parámetros de estado SSM, normas y gates de enrutado en F32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La model card indica que la cuantización proviene de una conversión intermedia a BF16 en GGUF realizada por Jpluethe con llama.cpp (commit 59b7165), recuantizada a Q8_0 con los flags `--output-tensor-type f16` y `--tensor-type 'ssm_(in|out)=f16'`, sin entrenamiento ni ajuste adicional. El modelo soporta modo pensamiento activable mediante el parámetro `enable_thinking` en `chat_template_kwargs`.

## Capacidades

- Generación de texto, razonamiento en modo pensamiento (etiquetas think) y modo directo rápido sin razonamiento explícito.
- Síntesis de código verificable: la model card documenta la generación de una implementación de `merge_intervals` en Python que pasó sus aserciones.
- Aritmética compuesta secuencial corregida con y sin modo pensamiento.
- Tool calling / function calling con salida JSON válida en formato OpenAI.
- Capacidad de recuperación de información (needle recall) verificada hasta 208.170 tokens de contexto.
- Modo agente y bucles multi-turno, con opción de desactivar el pensamiento para no consumir contexto en bucles de herramientas.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno de gran duración con hasta 512K tokens de ventana gracias a la arquitectura híbrida Mamba-2, manteniendo el estado SSM en F16 y F32 para preservar la coherencia sobre contextos largos.
- Asistente de código en producción con tool calling: la model card verifica llamadas de herramienta válidas en JSON con el formato OpenAI, integrándose en flujos de CI/CD o IDE mediante `llama-server` con interfaz compatible con la API de OpenAI.
- Análisis de documentos extensos: la recuperación de información se verificó con 3/3 aciertos en ventanas de 50.949 y 208.170 tokens, lo que lo hace adecuado para búsqueda sobre contratos, informes o expedientes de cientos de miles de tokens.
- Bucles de agentes autónomos: con `enable_thinking=false` el modelo evita gastar contexto en etiquetas think y responde a 32 tok/s, útil para ciclos de planificación-ejecución repetidos.
- Despliegue en estaciones de trabajo con GPU de 12 GB: la combinación `--cpu-moe --moe-cache-mib 2048` permite servir modelos de 30B con 512K de contexto sobre una RTX 5070 de 12 GB con ~9,56 GiB de VRAM y ~37,7 GiB de RAM del sistema.
- Generación de código local sin dependencias de la nube: el GGUF está verificado sobre llama.cpp master (commit 3c13a6e) sin parches, lo que facilita despliegue reproducible en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU-Pro, LiveCodeBench, SWE-bench, GPQA) en la información disponible; la model card especifica explícitamente que no se re-ejecutaron. Sí se documentan verificaciones funcionales en vivo sobre una RTX 5070 de 12 GB con `llama-server` (commit 3c13a6e, CUDA):

| Verificación | Configuración | Resultado | Velocidad de prompt | Velocidad de generación |
|---|---|---|---|---|
| Aritmética `(47*83)-(19*24)+157` | thinking off, temp=0 | PASS (3602) | 92,0 tok/s | 32,3 tok/s |
| Aritmética `(47*83)-(19*24)+157` | thinking on, temp=0 | PASS (3602, 600 caracteres de pensamiento) | caché | 33,1 tok/s |
| Llamada de herramienta `get_weather` | thinking off, temp=0 | PASS (JSON válido) | 326,9 tok/s | 32,3 tok/s |
| Python ejecutable `merge_intervals` | thinking off, temp=0 | PASS (ALL_ASSERTS_OK) | 94,3 tok/s | 31,5 tok/s |
| Recuerdo 3 agujas a 50.949 tokens (10 % / 50 % / 90 %) | thinking off, temp=0 | 3/3 PASS | 721,3 tok/s | 29,8 tok/s |
| Recuerdo 3 agujas a 208.170 tokens (10 % / 50 % / 90 %) | thinking off, temp=0 | 3/3 PASS | 694,2 tok/s | 26,0 tok/s |

## Requisitos de hardware

- VRAM: el archivo GGUF ocupa 34,75 GB; el despliegue completo en GPU exige 48+ GB de VRAM o 64+ GB de memoria unificada. En modo híbrido con `--cpu-moe --moe-cache-mib 2048` se midió 9.550-9.566 MiB de VRAM y 37,7 GiB de RSS en anfitrión con contexto de 512K.
- GPU recomendadas: RTX 5070 de 12 GB (configuración híbrida verificada); modelos de 16-24 GB permiten mayor caché MoE; GPUs de 48+ GB o Apple Silicon con 64+ GB de memoria unificada admiten descarga completa en GPU.
- Coste en GPU de consumo: sí, en GPU de 12 GB como la RTX 5070 con descarga híbrida MoE. En Windows/WSL2 con 12 GB se recomienda mantener `--moe-cache-mib 2048` para evitar inestabilidad de `dxgkrnl`.
- Opciones de despliegue: llama.cpp (llama-server, upstream master, commit 3c13a6e probado). La model card citó explícitamente llama.cpp; no se mencionan vLLM, Ollama ni TGI.
- Latencia y rendimiento medidos: 92-327 tok/s de prompt y 26-33 tok/s de generación según configuración y longitud de contexto, con `-ctk q8_0 -ctv q8_0`, `-fa on` y `-np 1`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Cascade-3-30B-A3B (base BF16, NVIDIA) | 30B totales / 3B activos | 1M | OpenMDW-1.1 | Hugging Face, fuente para esta cuantización |
| Nemotron-Cascade-3-30B-A3B-GGUF Q8_0-F16prot (este) | 30B totales / 3B activos | 1M | OpenMDW-1.1 | Hugging Face, 34,75 GB, llama.cpp |
| Alternativas comparables de misma categoría | no disponible | no disponible | no disponible | no disponible |

No se proporcionan en la información otros modelos comparables de arquitectura híbrida Mamba-2 + MoE con los que establecer una tabla de rendimiento. Los benchmarks académicos del modelo base no están disponibles en el material citado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado con benchmarks estándar; las verificaciones en vivo son pruebas funcionales, no evaluaciones de fiabilidad.
- Perplejidad de la cuantización: la model card indica que no se midió `llama-perplexity` frente al BF16 original, por lo que la degradación exacta de calidad no está cuantificada.
- Longitudes de contexto: las pruebas en vivo solo llegaron a 208.170 tokens; el rango entre 208K y el límite de 512K/1M no se verificó.
- Licencia: OpenMDW-1.1 con etiqueta `license: other`; es necesario revisar los términos del fichero LICENSE antes de uso comercial en producción.
- Memoria del sistema: el modo híbrido en GPU de 12 GB requiere ~37,7 GiB de RAM en anfitrión, un requisito no trivial para muchos equipos de consumo.
- Cuantización comunitaria: no procede de NVIDIA; la conversión intermedia BF16 es de Jpluethe y la recuantización Q8_0 de Hob-forge, sin validación oficial del autor original.
- Idiomas soportados no documentados: no se confirma la calidad multilingüe.
- En Windows/WSL2 con 12 GB, subir `--moe-cache-mib` a 4096 puede provocar inestabilidad del controlador gráfico; se recomienda dejar ~2,5 GiB libres.

## Enlaces

- Hugging Face: https://huggingface.co/Hob-forge/Nemotron-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia OpenMDW-1.1: fichero LICENSE adjunto en el repositorio de Hugging Face
- Checksums: fichero SHA256SUMS.txt del repositorio oficial del GGUF (SHA-256 del fichero de pesos: b0d61cc07e614ed37271aa9acbe0e6ebe64fc61479d6edf57e7d8b0261889090)
- Paper, blog y demos del modelo base: no disponibles en la información proporcionada
