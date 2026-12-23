# eyes-ml/Muse-Glimmer-1.5-30B-INT4

## Resumen

Muse-Glimmer-1.5-30B-INT4 es la variante cuantizada en INT4 de Muse Glimmer 1.5 30B, un modelo de lenguaje causal denso de unos 29,6B parámetros (incluyendo un codificador perceptivo multimodal) desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026 bajo licencia Apache 2.0. Esta versión concreta, alojada por el usuario eyes-ml, aplica cuantización aware-training (QAD) sobre el modelo base BF16 para permitir despliegue local eficiente sin pérdida significativa de calidad.

El modelo está diseñado para flujos de trabajo agénticos y generación de código, con énfasis en inferencia local. Soporta entradas multimodales (texto, imagen y vídeo) mediante un ViT-G/14 de ~1,8B parámetros y ofrece una ventana de contexto de más de 1M de tokens. La arquitectura combina atención local con ventana deslizante de 2048 tokens y capas globales intercaladas en un patrón [Local, Local, Local, Global].

La relevancia de esta variante INT4 radica en que reduce el peso del modelo a aproximadamente 16 GB en el repositorio, haciéndolo desplegable en hardware de consumo y aceleradores con operaciones INT8 nativas (Apple M5+, GPUs NVIDIA pre-Blackwell, AMD/Intel y CPUs), manteniendo una degradación media de precisión del 2,0% frente al modelo BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador perceptivo (ViT-G/14) |
| Parametros totales | ~29,6B (incluyendo codificador visual de ~1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | INT4 (INT4w/INT8a), group size 256, escalas FP16; encoder visual mixto INT4/INT8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (packed INT4, configuración en `packed_quant_config.json`) |

Especificaciones adicionales del modelo base:

| Parametro | Valor |
|---|---|
| Dimension oculta | 6656 |
| Capas | 52 |
| Patron de atencion | [Local, Local, Local, Global] repetido |
| Ventana deslizante | 2048 |
| Cabezas Q / KV | 32 / 2 (GQA ratio 16:1) |
| Dimension de cabeza | 128 |
| FFN | SwiGLU, dimension intermedia 19.968 |
| Codificacion posicional | RoPE (θ = 500.000), solo en capas locales |
| Vocabulario | 202.048 (200.000 BPE + 2.048 especiales) |
| Tokens visuales maximos por imagen | 4.096 |
| Modalidades | Entrada: texto + imagen + vídeo; Salida: texto |
| Knowledge cutoff | 2026-02-28 |
| Drafter especulativo | DFlash-2 (~2,8B, 5 capas, W4A16 INT4) |

## Arquitectura y entrenamiento

Muse Glimmer 1.5 emplea un transformer causal denso con atención alternada local/global: tres capas locales con ventana deslizante de 2048 tokens seguidas de una capa global, lo que permite manejar contextos de más de 1M de tokens con coste computacional reducido. La atención usa GQA con ratio 16:1 (32 cabezas de query, 2 de key/value) y atención con compuerta (gated attention). El FFN es SwiGLU con dimensión intermedia de 19.968. El codificador perceptivo es un ViT-G/14 de ~1,8B parámetros, 50 capas, ancho 1536 y patch size 14, capaz de procesar hasta 4096 tokens visuales por imagen.

La cuantización de esta variante INT4 se realizó mediante quantization-aware distillation (QAD) desde el modelo BF16, con pesos INT4 asimétricos (group size 256, escalas y puntos cero FP16) y activaciones INT8 simétricas dinámicas por token en todas las capas lineales. La caché KV usa INT4 asimétrico (group size 32) en capas globales y BF16/FP16 en capas locales. El codificador visual aplica PTQ mixto: INT4 en proyecciones q, k, o y MLP up-proj, e INT8 en v y MLP down-proj. El modelo incluye un drafter especulativo DFlash-2 (~2,8B, 5 capas, W4A16 INT4) para acelerar la decodificación en hardware de consumo. Los datos de entrenamiento son multimodales procedentes de fuentes públicas, terceros y productos de Meta; no se especifica el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con trazas de razonamiento más concisas que la versión 1.0.
- Generación y edición de código, orientada a tareas complejas de programación.
- Comprensión multimodal de imagen y vídeo como entrada (hasta 4096 tokens visuales por imagen).
- Soporte de tool calling y function calling con secuencias de llamadas más compactas.
- Capacidades agénticas para flujos de trabajo multi-paso y automatización.
- Manejo de contexto largo de más de 1M de tokens para sesiones prolongadas de código y agentes.
- Decodificación especulativa mediante drafter DFlash-2 integrado.
- Modo de razonamiento eficiente (etiquetas think) con menor sobrecoste computacional.
- Capacidades multilingües: no disponible (no se detallan los idiomas soportados).

## Casos de uso

- Asistente de programación en IDE: el modelo puede mantener sesiones de refactorización sobre repositorios completos gracias a su ventana de 1M+ tokens, analizando múltiples ficheros y manteniendo coherencia entre cambios.
- Agente autónomo de desarrollo: con soporte de tool calling y razonamiento multi-paso, puede ejecutar tareas como abrir issues, generar parches, ejecutar tests y corregir errores en pipelines de CI/CD.
- Atención al cliente multimodal: el modelo acepta imágenes y vídeo como entrada, lo que permite gestionar consultas con capturas de pantalla o vídeos de producto manteniendo conversaciones multi-turno largas.
- Análisis de documentación técnica y vídeos: puede procesar manuales extensos y vídeos de formación para responder preguntas o generar resúmenes estructurados con contexto de más de 1M de tokens.
- Despliegue local en estaciones de trabajo: la variante INT4 de ~16 GB cabe en GPUs de consumo y en Apple Silicon M5+, permitiendo inferencia privada sin conexión a la nube.
- Automatización de revisión de código: integrado en pipelines de CI/CD, puede revisar pull requests completos con contexto de repositorio y señalar problemas de seguridad o estilo mediante tool calling.
- Generación de código en producción con latencia reducida: el drafter DFlash-2 y la cuantización INT4 aceleran la decodificación, adecuado para autocompletado en tiempo real en editores.
- Procesamiento de vídeo para accesibilidad: generación de descripciones y subtítulos a partir de entradas de vídeo, con hasta 4096 tokens visuales por imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la degradación media de precisión frente al modelo BF16: 2,0% para la variante INT4 y 1,3% para la variante NVFP4. No se proporcionan cifras de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 16,0 GB en pesos INT4 empaquetados (group size 256). Con la caché KV INT4 en capas globales y BF16/FP16 en locales, más el drafter DFlash-2 (~2,8B en W4A16), el consumo total en inferencia se sitúa por encima de los 16 GB, aunque no se especifica una cifra exacta.
- GPU recomendadas: GPUs NVIDIA Blackwell con Tensor Cores NVFP4 nativos para la variante NVFP4; para esta variante INT4, hardware con operaciones INT8 nativas: Apple M5+ Neural Accelerators, NVIDIA pre-Blackwell, AMD/Intel GPUs y CPUs.
- Cabe en GPU de consumo: sí, en GPUs con al menos ~16-20 GB de VRAM (por ejemplo, RTX 4090 de 24 GB) o en Apple Silicon M5+ con memoria unificada suficiente.
- Opciones de despliegue: motor `muse-inference` (PyTorch, ExecuTorch, Helion) publicado por Meta; para llama.cpp existe la variante GGUF en `meta-models/Muse-Glimmer-1.5-30B-GGUF`. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no se proporcionan cifras concretas; la model card indica que la decodificación especulativa con DFlash-2 acelera la inferencia en hardware de consumo compatible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La única comparación interna disponible es entre las dos variantes cuantizadas del propio modelo:

| Variante | Hardware acelerado | Perdida media de precision | Consumo de memoria |
|---|---|---|---|
| NVFP4 | NVIDIA Blackwell (Tensor Cores NVFP4) | 1,3% | Similar a INT4 |
| INT4 (INT4w/INT8a) | Apple M5+, NVIDIA pre-Blackwell, AMD/Intel, CPUs | 2,0% | Similar a NVFP4 |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse con datos de productos de Meta y fuentes públicas, es esperable que herede sesgos de esas fuentes.
- Riesgo de alucinación: no se cuantifica; como modelo de lenguaje causal, existe riesgo inherente de generar contenido incorrecto, especialmente en tareas de razonamiento complejo.
- Limitaciones de contexto o idioma: la ventana de 1M+ tokens es amplia, pero no se detalla el rendimiento efectivo en el extremo superior; los idiomas soportados no están disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia.
- Caveats para producción: esta variante INT4 presenta una degradación media del 2,0% frente al BF16; la cuantización del codificador visual es PTQ (no QAD), por lo que puede afectar tareas perceptivas finas. El soporte nativo en motores upstream (vLLM, TGI) no está confirmado; la model card remite a una guía temporal de inicio. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parámetros no está verificado.
- El modelo requiere hardware con operaciones INT8 nativas para aprovechar la aceleración; en runtimes sin ellas se sirve en W4A16 con activaciones BF16/FP16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eyes-ml/Muse-Glimmer-1.5-30B-INT4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante GGUF: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper del codificador perceptivo: https://arxiv.org/abs/2504.13181
- Paper sobre cuantización de caché KV: https://arxiv.org/abs/2609.19969
- Blog sobre quantization-aware training: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Blog sobre DFlash-2: https://inco.ai/blog/dflash2/
