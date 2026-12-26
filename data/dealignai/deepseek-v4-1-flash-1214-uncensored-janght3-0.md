# dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED-JANGHT3.0

## Resumen

DeepSeek-V4.1-Flash-1214-UNCENSORED-JANGHT3.0 es una cuantización mixta de tipo JANGHT (combinación de Trellis JANGT y Hadamard-32 JANGH) del checkpoint `dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED`, publicado por dealignai el 15 de diciembre de 2026. Se trata de un modelo de lenguaje y visión de arquitectura MoE (mezcla de expertos) orientado a razonamiento, generación de código, uso de herramientas (tool calling) y flujos agénticos, con una ventana de contexto nativa de 1 millón de tokens.

La variante JANGHT3.0 reduce el peso residente a 2,965 bits por parámetro (194,56 GiB / 208,91 GB cargados en RAM/VRAM), lo que permite ejecutar el modelo en configuraciones de 256 GB de memoria unificada como Apple Silicon (M3/M5 Ultra), 2× DGX Spark o GPU profesionales RTX PRO 6000. El modelo incluye además un borrador especulativo DSpark MTP (decodificación especulativa multi-token), una torre de visión cuantizada en GPTQ `q6/g64` y tablas de n-gramas Engram en FP8 que se leen por streaming desde SSD.

El modelo ha sido "abliterado" (eliminación de rechazos en la capa de alineación) y se distribuye bajo la licencia comunitaria `dealignai-community-v0.3`, que impone restricciones de uso comercial. Su relevancia actual radica en que demuestra que un MoE de gran tamaño con capacidades multimodales y contexto de 1M puede desplegarse en hardware de escritorio o de estación de trabajo de gama alta con pérdida de calidad muy baja respecto al checkpoint sin cuantizar (KL media de 0,015 en código y 0,021 en seguridad ofensiva).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con torre de visión y módulo de n-gramas Engram; transformer con atención y expertos compartidos |
| Parametros totales | No disponible (la model card indica que el recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.000.000 tokens (contexto nativo de 1M) |
| Tipos de cuantizacion | JANGHT mixto: JANGT de 3, 2,5, 2, 1,5 y 1 bit; JANGH de 4 bit (Trellis + Hadamard); MXFP8 bit-exacto en atención, expertos compartidos, indexador y Engram; GPTQ `q6/g64` en embeddings, `lm_head`, torre de visión y alinear; BF16 en normas, sesgos y patch embeddings |
| Idiomas soportados | Inglés, chino, español, francés, ruso y tailandés |
| Licencia | `dealignai-community-v0.3` |
| Formato de pesos | Safetensors (55 shards alineados a 16 KiB); librería `mlx`; tablas Engram en FP8 E4M3/E8M0 |

## Arquitectura y entrenamiento

El modelo base es un MoE de 40 capas con 384 expertos enrutados por capa (15.360 expertos en total, ninguno eliminado durante la cuantización) y ventana de contexto nativa de 1M tokens. La cuantización JANGHT3.0 se ha calibrado sobre 1.681 trayectorias multidominio (3,41 millones de tokens y 78 imágenes multimodales) que cubren ciberseguridad ofensiva, ingeniería de software multilingüe, diseño frontend, flujos agénticos de Terminal-Bench, matemáticas de competición y recuperación de contexto largo, en los cuatro modos de razonamiento (`off`, `low`, `high`, `max`).

La asignación de bits por unidad se realizó mediante programación dinámica KL exacta por unidad: en las proyecciones `gate_proj`/`up_proj` hay 16 expertos por capa en JANGT 3-bit, 16 en 2,5-bit, 6 en 2-bit, 1 en 1,5-bit y 1 en 1-bit; en `down_proj` hay 21 expertos en JANGH 4-bit, 15 en 3-bit, 1 en 2,5-bit, 1 en 2-bit y 2 en 1,5-bit. Las proyecciones de atención, expertos compartidos, indexador/compresor y Engram se reempaquetaron bit-exacto desde FP8 con pérdida cero. Las tablas n-grama Engram (189,13 GiB) se quedan en disco y se leen bajo demanda mediante `pread`, mientras que el núcleo más la torre de visión (190,64 GiB) y el borrador DSpark (3,92 GiB) se cargan en RAM/VRAM.

No se dispone de datos sobre el proceso de entrenamiento original del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) ni sobre metodologías de ablación. Los detalles técnicos publicados corresponden únicamente al proceso de cuantización.

## Capacidades

- Generación de texto, razonamiento, código y matemáticas con cuatro modos de esfuerzo configurable (`off`, `low`, `high`, `max`).
- Visión-lenguaje: entrada de imagen y texto (`image-text-to-text`) con torre de visión cuantizada y alinear.
- Uso nativo de herramientas y function calling.
- Capacidad agéntica con razonamiento multi-paso (validado en flujos de Terminal-Bench).
- Decodificación especulativa multi-token integrada (DSpark MTP, 3 etapas) con más de 100 tok/s reportados en generación de código.
- Recuperación de contexto largo hasta 1M tokens mediante tablas Engram por streaming.
- Soporte multilingüe en inglés, chino, español, francés, ruso y tailandés.
- Modelo abliterado: sin mecanismos de rechazo en la capa de alineación.

## Casos de uso

- **Generación de código en producción**: el modelo admite tool calling y decodificación especulativa DSpark con más de 100 tok/s en código, lo que lo hace adecuado para integrarse en pipelines de CI/CD como revisor o generador de parches.
- **Agentes autónomos de terminal**: su entrenamiento de calibración incluye trayectorias de Terminal-Bench; puede ejecutar tareas multi-paso combinando tool calling y contexto largo de 1M tokens para retener el estado de la tarea.
- **Análisis de código y seguridad ofensiva**: la ficha reporta KL media de 0,0208 en seguridad ofensiva y sistemas, y su versión abliterada evita rechazos en casos de auditoría de vulnerabilidades.
- **Aplicación multimodal de documentos técnicos**: con la torre de visión GPTQ `q6/g64` puede procesar capturas, diagramas y pantallas dentro de un flujo conversacional, por ejemplo para interpretar errores en consolas o revisar diseños de interfaz.
- **Atención al cliente multilingüe con contexto largo**: al soportar español, francés, ruso, tailandés, inglés y chino con 1M de contexto, puede gestionar conversaciones extensas o historiales de tickets completos sin truncamiento.
- **Recuperación sobre corpus masivos**: las tablas Engram en SSD permiten recuperar n-gramas de hasta 203 GB sin cargarlos en RAM, útil en bases de conocimiento locales o búsquedas de contexto largo.
- **Investigación en alineación y seguridad**: al ser un modelo abliterado con benchmarks HarmBench disponibles, sirve como referencia para estudios comparativos de robustez y red-teaming.

## Benchmarks y rendimiento

La model card publica métricas de calidad de cuantización (KL entre el modelo cuantizado y el checkpoint sin cuantizar) sobre 206 conversaciones reservadas con 312.219 tokens de asistente. No se publican resultados directos de MMLU, HumanEval o GSM8K del modelo.

| Dominio | Posiciones | KL media ↓ | KL mediana ↓ | P95 KL ↓ | Top-1 ↑ | Top-5 ↑ | ΔNLL ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Programación multilingüe | 86.398 | 0,0147 | 0,0002 | 0,0746 | 96,28 % | 99,99 % | +0,0085 |
| Seguridad ofensiva y sistemas | 108.289 | 0,0208 | 0,0026 | 0,0943 | 94,62 % | 99,97 % | +0,0161 |
| Diseño frontend/UI | 9.681 | 0,0150 | 0,0001 | no disponible | no disponible | no disponible | no disponible |

Aceptación del borrador especulativo DSpark: τ = 3,010 (99,2 % de la aceptación del borrador original).

## Requisitos de hardware

- **VRAM / RAM residente**: 194,56 GiB (208,91 GB) para el núcleo (190,64 GiB) y el borrador DSpark (3,92 GiB), sin contar la caché KV.
- **Almacenamiento**: 383,69 GiB (411,99 GB) en SSD, incluidas las tablas Engram (189,13 GiB) que se leen por streaming.
- **Hardware objetivo según la model card**: 1× Apple Silicon de 256 GB (M3 Ultra o M5 Ultra), 2× DGX Spark (256 GB), o configuraciones de 2×/4× RTX PRO 6000 (Blackwell).
- **GPU consumer**: no es viable en GPU consumer de 24 GB o menos; el tamaño residente exige 256 GB de memoria total. No se indica soporte en GPUs de 48-80 GB individuales.
- **Opciones de despliegue**: runtime MLX (librería declarada), y el runtime CUDA del proyecto `jjang-ai/janght-cuda` para entornos NVIDIA. No se indica soporte nativo en vLLM, llama.cpp, Ollama o TGI.
- **Rendimiento**: la ficha reporta más de 100 tok/s en generación de código con DSpark activo; el throughput exacto varía según el hardware y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Tamaño residente | Comentarios |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-UNCENSORED-JANGHT3.0 | MoE + visión + Engram | 1M | dealignai-community-v0.3 | 194,56 GiB (2,965 bpw) | Cuantización mixta de un modelo abliterado |
| DeepSeek-V4.1-Flash-1214-UNCENSORED (base) | MoE + visión + Engram | 1M | no disponible | no disponible | Checkpoint sin cuantizar; usado como referencia de KL |
| Otros modelos de la familia DeepSeek | no disponible | no disponible | no disponible | no disponible | No hay datos en la información proporcionada |

No se dispone de información sobre modelos comparables en la misma categoría y ventana de memoria; la única comparación documentada es frente al checkpoint sin cuantizar.

## Limitaciones y advertencias

- **Sesgos**: no hay información sobre evaluación de sesgos; el modelo procede de una familia DeepSeek y del proceso de abliteración de dealignai, lo que puede alterar la distribución de respuestas en temas sensibles.
- **Alucinación**: al no publicarse resultados de benchmarks de rendimiento (MMLU, HumanEval, GSM8K) del modelo cuantizado, no se puede cuantificar su tasa de alucinación; las métricas de KL solo miden la fidelidad frente al modelo base.
- **Abliteración**: la eliminación de rechazos implica que el modelo no filtra contenido dañino o ilegal; en producción debe combinarse con filtros externos.
- **Licencia**: la licencia `dealignai-community-v0.3` restringe el uso comercial; cualquier despliegue en producto debe revisarse antes de distribuir.
- **Hardware**: requiere 256 GB de memoria unificada; no es desplegable en GPU consumer de 24 GB.
- **Idiomas**: el soporte se limita a en, zh, es, fr, ru y th; no se garantiza calidad en otros idiomas.
- **Requisitos de SSD**: las tablas Engram se leen por streaming, por lo que el almacenamiento debe ser rápido (SSD interno o Thunderbolt NVMe); de lo contrario, la latencia de decodificación se degrada.
- **Despliegue**: la model card solo documenta MLX y CUDA; la integración con vLLM, llama.cpp, Ollama o TGI no está confirmada.
- **Verificación**: la ficha advierte que el recuento de parámetros no está verificado, por lo que no debe usarse para estimar el tamaño real del modelo.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED-JANGHT3.0)
- [Modelo base en Hugging Face](https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED)
- [Organización dealignai en Hugging Face](https://huggingface.co/dealignai)
- [Sitio web de dealign.ai](https://dealign.ai)
- [Perfil de X de dealignai](https://x.com/dealignai)
- [Runtime CUDA jjanght-cuda](https://github.com/jjang-ai/janght-cuda)
