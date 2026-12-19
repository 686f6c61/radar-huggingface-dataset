# meta-models/Muse-Glimmer-1.5-30B-NVFP4

## Resumen

Muse Glimmer 1.5 30B NVFP4 es la variante cuantizada en NVFP4 del modelo multimodal Muse Glimmer 1.5 30B, desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026 bajo licencia Apache 2.0. Se trata de un transformer causal denso de aproximadamente 29,6 mil millones de parámetros que incorpora un encoder de percepción dedicado (ViT-G/14 de unos 1,8B) y acepta entradas de texto, imagen y vídeo, generando salida textual.

El modelo está orientado a flujos agénticos y generación de código, con énfasis en despliegue local eficiente: ventana de contexto de más de 1M de tokens, atención híbrida local/global con ventana deslizante de 2048 y decodificación especulativa mediante un drafter DFlash-2 de unos 2,8B. La versión NVFP4 se obtiene mediante destilación con conciencia de cuantización (QAD) desde el modelo BF16 y está pensada para GPUs NVIDIA Blackwell con Tensor Cores NVFP4 nativos.

Su relevancia radica en que reduce el coste de memoria y acelera la inferencia en hardware de consumo y estaciones locales sin renunciar a capacidades multimodales y de razonamiento largo, con una pérdida media de precisión declarada del 1,3% frente al modelo en precisión completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepción (ViT-G/14) |
| Parametros totales | ~29,6B (incluye encoder de visión de ~1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | NVFP4 (QAD, checkpoint ModelOpt); el modelo base ofrece también INT4w/INT8a |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint ModelOpt NVFP4); el ecosistema base referencia también GGUF |
| Dimension oculta | 6656 |
| Capas | 52 |
| Patrón de atención | [Local, Local, Local, Global] repetido; ventana deslizante 2048 |
| Cabezas de atención (Q / KV) | 32 / 2 (GQA 16:1), dimensión de cabeza 128 |
| FFN | SwiGLU, dimensión intermedia 19.968 |
| Codificación posicional | RoPE (θ = 500.000), solo en capas locales |
| Vocabulario | 202.048 (200.000 BPE + 2.048 especiales) |
| Tokens visuales máximos por imagen | 4.096 |
| Modalidades | Entrada: texto + imagen + vídeo; salida: texto |
| Fecha de corte de conocimiento | 2026-02-28 |
| Tamaño del repositorio | 17,4 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Muse Glimmer 1.0: un transformer causal denso de 52 capas con patrón de atención híbrido que alterna tres capas locales (ventana deslizante de 2048 tokens) por cada capa global, atención con compuerta (gated attention) y GQA con ratio 16:1 (32 cabezas de consulta y 2 de clave/valor). El encoder de percepción es un ViT-G/14 de 50 capas, anchura 1536 y patch size 14, con unos 1,8B de parámetros, que procesa hasta 4096 tokens visuales por imagen. La codificación posicional RoPE con θ = 500.000 se aplica únicamente en las capas locales.

La versión NVFP4 se entrena mediante destilación con conciencia de cuantización (QAD) a partir del modelo BF16, con pesos LLM en NVFP4 (bloques 1x16 con escalas de bloque FP8 y escala tensorial FP32), activaciones NVFP4 solo en capas FFN (las proyecciones de atención y el lm_head permanecen en BF16) y caché KV global en NVFP4 sin escala global, mientras que la caché local se mantiene en BF16. El encoder de percepción usa cuantización post-entrenamiento mixta W4A16 NVFP4 + MXFP8. Se acompaña de un drafter DFlash-2 de ~2,8B y 5 capas (QAT W4A16) para decodificación especulativa. La composición exacta del dataset de entrenamiento no se detalla: el autor indica contenido multimodal de fuentes públicas, datos de terceros y productos de Meta, curado por proveedores externos y personal de Meta.

## Capacidades

- Generación de texto y razonamiento multi-paso con trazas de razonamiento más concisas que la versión 1.0.
- Generación y edición de código, con mejoras específicas en tareas de programación complejas.
- Comprensión multimodal nativa de imagen y vídeo (entrada) con salida textual.
- Soporte de tool calling y function calling, con secuencias de llamadas más breves.
- Flujos agénticos de varios pasos y tareas de larga duración gracias al contexto de 1M+ tokens.
- Manejo de contexto extendido entrenado específicamente para workflows largos de código y agentes.
- Decodificación especulativa integrada mediante drafter DFlash-2 para acelerar la inferencia local.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de programación en IDE local: el modelo puede mantener sesiones de refactorización sobre repositorios completos gracias a su contexto de 1M+ tokens y a la atención híbrida que limita el coste de las capas locales; su cuantización NVFP4 permite ejecutarlo en estaciones con GPU Blackwell de consumo.
- Agentes autónomos de resolución de incidencias: con tool calling y razonamiento multi-paso, puede encadenar búsquedas en código, ejecución de tests y propuestas de parche dentro de un pipeline de CI/CD, reduciendo el número de llamadas a herramientas gracias a las trazas más concisas.
- Análisis de documentación técnica con imágenes: al aceptar imagen y vídeo como entrada, resulta adecuado para interpretar diagramas de arquitectura, capturas de errores o grabaciones de reproducción de bugs junto con el código fuente.
- Atención al cliente multimodal: puede gestionar conversaciones multi-turno con contexto largo e incorporar capturas o vídeos enviados por el usuario para diagnosticar problemas, con despliegue local mediante el servidor HTTP de muse-inference.
- Revisión de código en producción: integrado en hooks de pre-commit o revisiones de pull request, analiza diffs extensos y sugiere cambios apoyándose en el contexto largo y en la capacidad de razonamiento sobre múltiples ficheros.
- Extracción estructurada de información de vídeo e imagen: para pipelines de catalogación o moderación que requieren describir y etiquetar contenido visual con hasta 4096 tokens visuales por imagen.
- Automatización de tareas de oficina con agentes: ejecución de flujos que combinan lectura de documentos, llamadas a APIs y generación de informes, aprovechando la ventana de 1M+ tokens para mantener el histórico completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento declarado por el autor es la pérdida media de precisión frente al modelo en precisión completa: 1,3% para NVFP4 y 2,0% para la variante INT4.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 17,4 GB en NVFP4, por lo que la inferencia requiere del orden de 17-20 GB de VRAM para pesos, más la caché KV (global en NVFP4, local en BF16) y el drafter DFlash-2 de ~2,8B en W4A16. El autor no publica cifras exactas de VRAM.
- GPU recomendadas: NVIDIA Blackwell con Tensor Cores NVFP4 nativos para aprovechar la aceleración nativa; en GPUs sin soporte NVFP4 se puede servir en W4A16 con activaciones BF16/FP16, con menor rendimiento.
- GPU de consumo: el tamaño de pesos (17,4 GB) excede la VRAM de GPUs de 16 GB; encaja en tarjetas de 24 GB o superiores si se dispone de soporte para el formato o se sirve en W4A16.
- Opciones de despliegue: motor propio muse-inference (basado en PyTorch, ExecuTorch y Helion) que expone un servidor HTTP local; el autor advierte de que el soporte nativo en motores upstream aún no está disponible y remite a una guía de inicio temporal.
- Latencia y throughput: no disponibles. El autor menciona aceleración mediante decodificación especulativa con DFlash-2 y mayor utilización de cómputo por fusión de kernels, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Notas |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B NVFP4 | ~29,6B (denso) | 1M+ | Texto, imagen, vídeo (entrada) | Apache 2.0 | Cuantización NVFP4 con QAD; orientado a Blackwell |
| Muse Glimmer 1.5 30B (BF16) | ~29,6B (denso) | 1M+ | Texto, imagen, vídeo (entrada) | Apache 2.0 | Modelo base sin cuantizar; mayor huella de memoria |
| Muse Glimmer 1.5 30B INT4 (INT4w/INT8a) | ~29,6B (denso) | 1M+ | Texto, imagen, vídeo (entrada) | Apache 2.0 | Pérdida media declarada del 2,0%; pensado para hardware con INT8 nativo |
| Muse Glimmer 1.0 | No disponible | No disponible | No disponible | No disponible | Arquitectura predecesora; sin datos concretos en la información proporcionada |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a modelos de otros autores.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce una pérdida media de precisión declarada del 1,3% frente al modelo BF16; en tareas sensibles conviene validar con el modelo completo.
- El soporte nativo en motores upstream (vLLM, llama.cpp, TGI, Ollama) no está disponible según el autor; hasta entonces es necesario usar muse-inference o la guía de inicio temporal, lo que limita la integración en producción.
- La aceleración NVFP4 requiere GPUs NVIDIA Blackwell; en otro hardware se sirve en W4A16 con menor rendimiento.
- Riesgo de alucinación no cuantificado: no se publican evaluaciones de fiabilidad ni de tasas de error.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe fuera de los idiomas no especificados en la model card.
- La composición del dataset de entrenamiento no se detalla, por lo que no es posible evaluar sesgos de forma rigurosa.
- Fecha de corte de conocimiento 2026-02-28: el modelo no conoce información posterior.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios; no se indican restricciones adicionales de uso aceptable en la información disponible.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio (GETTING_STARTED.md): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del encoder de percepción: https://arxiv.org/abs/2504.13181
- Paper sobre cuantización de caché KV: https://arxiv.org/abs/2609.19969
- Blog sobre QAD de NVIDIA: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Blog sobre DFlash-2: https://inco.ai/blog/dflash2/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
