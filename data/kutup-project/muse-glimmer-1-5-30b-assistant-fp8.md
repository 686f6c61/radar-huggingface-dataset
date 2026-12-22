# kutup-project/Muse-Glimmer-1.5-30B-assistant-FP8

## Resumen

Muse-Glimmer-1.5-30B-assistant-FP8 es un repositorio de drafter (borrador) para decodificación especulativa, publicado por el usuario kutup-project sobre el modelo base Muse-Glimmer-1.5-30B de Meta Superintelligence Labs. No se trata de un modelo generativo independiente, sino de un componente auxiliar de ~2,8B de parámetros (DFlash-2, 5 capas) que acelera la inferencia del modelo principal de 29,6B mediante decodificación especulativa. El repositorio pesa 6,2 GB y se distribuye en formato safetensors con licencia Apache 2.0.

El modelo base es un transformer causal denso con encoder de percepción (~1,8B ViT-G/14), ventana de contexto de 1M+ tokens y soporte multimodal de entrada (texto, imagen y vídeo). La relevancia de este repositorio concreto radica en que combina el drafter DFlash-2 con cuantización FP8/INT8 orientada a despliegue local, un patrón cada vez más habitual para reducir latencia en hardware de consumo sin sacrificar demasiada precisión. La fecha de creación del repositorio (diciembre de 2026) y el corte de conocimiento del modelo base (2026-02-28) sitúan el lanzamiento en el ciclo de modelos de finales de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2 drafter (5 capas) para decodificación especulativa del modelo base Muse-Glimmer-1.5-30B (transformer causal denso con encoder de percepción) |
| Parametros totales | 2.772.159.744 (~2,8B) segun metadatos del Hub; el modelo base declara ~29,6B |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | 1M+ tokens (heredada del modelo base) |
| Tipos de cuantizacion | FP8 / INT8 segun el nombre del repositorio; el modelo base soporta NVFP4 e INT4 (INT4w/INT8a) con QAD |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El repositorio contiene un drafter DFlash-2 de 5 capas y ~2,8B de parámetros, entrenado con QAT W4A16, que se empareja con el modelo base Muse-Glimmer-1.5-30B para decodificación especulativa. El modelo base es un transformer causal denso de 52 capas, dimensión oculta 6656, atención con patrón [Local, Local, Local, Global] repetido, ventana deslizante de 2048, GQA con ratio 16:1 (32 cabezas Q / 2 KV), FFN SwiGLU de dimensión intermedia 19.968 y RoPE (θ = 500.000) solo en capas locales. Incluye un encoder de percepción ViT-G/14 de ~1,8B parámetros (50 capas, ancho 1536, patch 14) que admite hasta 4096 tokens visuales por imagen.

El modelo base se entrenó con datos multimodales de fuentes públicas, de terceros y de productos de Meta, con corte de conocimiento el 2026-02-28. La cuantización se realizó mediante destilación consciente de cuantización (QAD) desde el modelo BF16, con dos esquemas (NVFP4 e INT4) y drafters DFlash-2 emparejados. Según la model card, NVFP4 presenta una pérdida media de precisión del 1,3 % frente al 2,0 % de INT4. El repositorio concreto usa FP8/INT8, aunque la model card no detalla la receta exacta de cuantización aplicada a este drafter.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos (capacidad heredada del modelo base, no del drafter).
- Codificación y tareas agénticas complejas, con trazas de razonamiento y secuencias de tool calls más concisas.
- Soporte multimodal de entrada: texto, imagen y vídeo (hasta 4096 tokens visuales por imagen).
- Tool calling / function calling y flujos agénticos de varios pasos.
- Manejo de contexto largo (1M+ tokens) para flujos de codificación y agentes de larga duración.
- Decodificación especulativa: el drafter acelera la generación del modelo base prediciendo tokens candidatos que el modelo principal verifica.
- No dispone de capacidades propias de generación autónoma: su función es exclusivamente servir como borrador en el pipeline de inferencia especulativa.

## Casos de uso

- Aceleración de inferencia local del modelo base: emparejar este drafter con Muse-Glimmer-1.5-30B para reducir la latencia de generación en hardware de consumo, aprovechando la decodificación especulativa con verificación del modelo principal.
- Asistentes de código en IDE: el modelo base completa tareas de codificación multi-paso con contexto de 1M+ tokens, y el drafter reduce el tiempo por token en flujos interactivos donde la latencia percibida es crítica.
- Agentes autónomos de larga duración: flujos que mantienen estado durante miles de tokens (refactorizaciones, auditorías de repositorios) se benefician de la ventana extendida y de la aceleración del drafter en cada paso de generación.
- Atención al cliente multimodal: el modelo base procesa imágenes y vídeo junto con texto, y el drafter acelera las respuestas en conversaciones multi-turno con contexto extenso.
- Procesamiento de documentos con imágenes: extracción y razonamiento sobre documentos escaneados o capturas, con hasta 4096 tokens visuales por imagen y contexto de 1M+ tokens para lotes grandes.
- Despliegue en hardware sin aceleración nativa NVFP4: el esquema FP8/INT8 de este repositorio permite servir el modelo en GPUs pre-Blackwell, AMD/Intel o CPUs usando activaciones en BF16/FP16 (W4A16), manteniendo una degradación de calidad acotada.
- Investigación en decodificación especulativa: el repositorio sirve como referencia para estudiar el emparejamiento drafter-modelo y el impacto de la cuantización en la tasa de aceptación de tokens especulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo reporta métricas de degradación por cuantización del modelo base: 1,3 % de pérdida media de precisión con NVFP4 y 2,0 % con INT4, sin detallar benchmarks concretos (MMLU, HumanEval, GSM8K, etc.) ni el rendimiento específico de este drafter FP8.

## Requisitos de hardware

- VRAM estimada para el drafter: ~2,8B parámetros en FP8/INT8 suponen aproximadamente 3-4 GB de pesos, más overhead de KV cache y activaciones; el modelo base de 29,6B requiere además ~30 GB en BF16 o ~15-18 GB en cuantización de 4 bits.
- GPU recomendadas para el modelo base: NVIDIA Blackwell (NVFP4 nativo), H100/A100 para BF16, GPUs pre-Blackwell con INT8 para el esquema INT4.
- Cabe en GPU de consumo: sí, el modelo base cuantizado a 4 bits puede ejecutarse en GPUs de 24 GB (RTX 4090) con contexto reducido; el drafter añade ~3-4 GB adicionales.
- Opciones de despliegue: el motor muse-inference (PyTorch, ExecuTorch, Helion) del autor del modelo base; la model card menciona soporte de tool calling y multi-sesiones vía servidor HTTP local. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. La model card afirma aceleración en hardware de consumo mediante decodificación especulativa, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-assistant-FP8 (este) | ~2,8B (drafter) | 1M+ (hereda) | Texto/imagen/vídeo entrada | Apache 2.0 | Hugging Face, 38 descargas |
| Muse-Glimmer-1.5-30B (base) | ~29,6B | 1M+ | Texto/imagen/vídeo entrada | Apache 2.0 | Hugging Face |
| Drafters especulativos genéricos (p. ej. EAGLE, Medusa) | 0,5-3B típicamente | Depende del modelo base | Texto | Variable | Repositorios de investigación |

No se dispone de datos de rendimiento comparativo entre este drafter y alternativas como EAGLE o Medusa en la información proporcionada. La comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Este repositorio no es un modelo autónomo: requiere el modelo base Muse-Glimmer-1.5-30B para funcionar; usarlo solo no produce generación de texto.
- La model card advierte de que el soporte nativo de Muse Glimmer 1.5 aún no está en los motores upstream, por lo que se necesita una guía de inicio temporal.
- Riesgo de alucinación heredado del modelo base; el drafter no mitiga este problema y puede amplificarlo si la tasa de aceptación es baja.
- Idiomas soportados no disponibles en los metadatos; no se puede confirmar cobertura multilingüe.
- La cuantización FP8/INT8 introduce degradación de calidad (la model card reporta 1,3 % con NVFP4 y 2,0 % con INT4 para el modelo base; el impacto específico de este drafter FP8 no se detalla).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia y condiciones que deben verificarse por separado.
- El repositorio tiene muy poca tracción (38 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia de validación comunitaria ni de soporte mantenido.
- No se confirma compatibilidad con motores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI), lo que limita su integración en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kutup-project/Muse-Glimmer-1.5-30B-assistant-FP8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del encoder de percepción: https://arxiv.org/abs/2504.13181
- Paper sobre cuantización KV cache: https://arxiv.org/abs/2609.19969
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Documentación de QAD (NVIDIA): https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
