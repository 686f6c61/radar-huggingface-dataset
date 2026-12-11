# listeningpost/chip-safety-unified-v3-gguf

## Resumen

Chip Safety Unified v3.0 es un modelo de visión artificial de tipo clasificador, desarrollado por Listening Post, especializado en moderación de contenido y seguridad de imágenes (trust and safety). Se distribuye como binario GGUF autónomo para `llama.cpp` y ejecuta una única pasada hacia adelante que emite ocho salidas simultáneas: seis clases finas de seguridad visual (desde escenas seguras hasta pornografía explícita) y dos logits binarios calibrados (nudez artística y NSFW explícito). El modelo base es `listeningpost/LP-Decision-850M`, del que se ha derivado una variante de visión de aproximadamente 150M de parámetros (97,5 millones reportados en safetensors) mediante destilación de logits de un ensemble de cuatro modelos de la versión 2.0.

La relevancia del modelo reside en su enfoque de clasificación multi-tarea en un único pase, con un tamaño muy reducido (105,1 MB en Q8_0, 189,6 MB en F16) y una latencia declarada de 9,6 ms, lo que lo hace apto para filtrado en tiempo real en pipelines de moderación. Emplea un codificador visual Qwen3.5-VL con los cuatro bloques superiores del ViT y el merger desbloqueados y ajustados conjuntamente, a resolución de entrada de 224x224 píxeles.

El modelo se enmarca en una suite de cinco pilares (voz, NSFW, arte, identificación de menores y visión unificada). Es importante señalar que la identificación de menores se mantiene estrictamente aislada en otro repositorio y entrenada solo con datos benignos; este modelo no la incorpora. La licencia es MIT y el repositorio presenta cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual Qwen3.5-VL (`clip_graph_qwen3vl` en llama.cpp / libmtmd.so) con Top-4 bloques ViT (blocks.8..11) + merger espacial (mm.0) + readout de 8 salidas (mm.2) |
| Parametros totales | 97.470.728 (dato de safetensors del modelo base); variante de visión de ~150M según la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de clasificación de imagen, no generativo); entrada 224x224 RGB (196 parches, 49 tokens tras merger 2x2) |
| Tipos de cuantizacion | Q8_0 (8,05 BPW, 105,1 MB) y F16 (16,32 BPW, 189,6 MB) |
| Idiomas soportados | No disponible (clasificador de imagen, sin procesamiento de texto) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de un codificador visual Qwen3.5-VL del que se desbloquean los cuatro bloques superiores del transformer visual (`blocks.8..11`) y el merger espacial (`mm.0`), junto con un readout de ocho salidas (`mm.2`). La entrada es una imagen RGB de 224x224 que se divide en 196 parches, reducidos a 49 tokens tras el merger 2x2. La cabeza de salida produce seis logits que se normalizan con softmax para las clases finas y dos logits que se transforman con sigmoid para las probabilidades binarias calibradas de nudez artística y NSFW.

El entrenamiento se realizó mediante destilación de logits desde un ensemble de cuatro modelos de la versión 2.0, con ajuste conjunto de los bloques desbloqueados. La model card documenta un script de entrenamiento en ROCm (`train_unified_vision_rocm.py`) con 6 épocas y 4 bloques desbloqueados. No se especifica el número de tokens ni la composición exacta del dataset más allá de la taxonomía de seis clases y la referencia a conjuntos internos y externos (Hive, UnsafeBench, ModerationBench). Se mantiene una separación estricta de datos benignos para el pilar de identificación de menores, que no forma parte de este modelo.

## Capacidades

- Clasificación de imágenes en seis clases finas de seguridad visual: `S0_Safe`, `Swimwear_Lingerie_Safe`, `Art_Nude_Classical`, `Art_Nude_Photo_Sketch`, `Drawn_Hentai_Sexual` y `Explicit_Porn_Hardcore`.
- Emisión de dos logits binarios calibrados en la misma pasada: `Art_Nudity` y `NSFW` (umbral 0,0 en logit equivale a probabilidad 0,50).
- Distinción entre nudez artística (pintura, escultura, fotografía de bellas artes, bocetos) y contenido sexual explícito, incluyendo imágenes generadas por IA y dibujos animados.
- Capacidad anti-trampa para ropa de baño y lencería no explícita, clasificada como segura.
- Inferencia de una sola pasada con ocho salidas nativas sin necesidad de ejecutar varios modelos.
- Integración con `llama.cpp` mediante `libmtmd.so` para procesamiento multimodal de imagen.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Moderación de contenido en plataformas sociales: el modelo clasifica cada imagen subida en una de las seis clases y devuelve probabilidades binarias, permitiendo bloquear o marcar contenido explícito en una sola pasada de 9,6 ms, adecuado para volúmenes altos.
- Filtrado previo en mercados de arte y fotografía: distingue entre nudez artística clásica, fotografía de bellas artes y contenido explícito, lo que permite aplicar políticas diferenciadas sin falsos positivos sobre obras legítimas.
- Protección de menores en comunidades online: aunque el modelo no identifica menores, su clase `Explicit_Porn_Hardcore` y el logit NSFW sirven como primera barrera para bloquear contenido sexual antes de revisiones adicionales.
- Gestión de contenido generado por IA: la clase `Drawn_Hentai_Sexual` cubre imágenes animadas, digitales y generadas por IA, útil en plataformas de arte generativo que necesitan separar contenido sexual sintético.
- Moderación en dispositivos de borde: con 105,1 MB en Q8_0 y latencia de milisegundos, puede ejecutarse en hardware modesto o en el propio dispositivo para prefiltrar antes de enviar a la nube.
- Investigación en trust and safety: la taxonomía de seis clases y los logits calibrados permiten construir conjuntos de evaluación y comparar umbrales de decisión en estudios de moderación.
- Enrutamiento inteligente en pipelines de revisión humana: las probabilidades calibradas permiten priorizar la cola de revisión manual según la confianza del clasificador.

## Benchmarks y rendimiento

Resultados declarados en la model card (verificación con llama.cpp Vulkan, F16 y Q8_0):

| Suite de benchmark | Elementos | v2.0 separado (150m) | unified-150m-v3 F16 (189,6 MB) | unified-150m-v3 Q8_0 (105,1 MB) |
|---|---|---|---|---|
| Internal NSFW (media de 4) | 1.200 | 87,58% Acc / 95,42% AUC | 90,08% Acc / 97,46% AUC | 90,00% Acc / 97,45% AUC |
| Internal Art (media de 4) | 1.200 | 95,50% Acc / 99,13% AUC | 96,84% Acc / 99,69% AUC | 96,84% Acc / 99,69% AUC |
| ModerationBench_Hive_NSFW | 852 | 74,26% F1 / 84,08% AUC | 74,18% Acc / 75,53% F1 ajustado / 85,31% AUC | 74,18% Acc / 75,53% F1 ajustado / 85,31% AUC |
| UnsafeBench_Sexual | 600 | 73,50% Acc / 81,47% AUC | 75,00% Acc / 74,26% F1 ajustado / 84,29% AUC | 75,00% Acc / 74,17% F1 ajustado / 84,24% AUC |
| ModerationBench_Hive_Art | 242 | 61,16% Acc / 56,07% F1 / 68,34% AUC | 64,05% Acc / 59,91% F1@0,5 / 71,09% AUC | 63,64% Acc / 64,94% F1 ajustado / 71,21% AUC |

La latencia declarada es de 9,6 ms por inferencia. No se han publicado resultados de benchmarks generativos (MMLU, HumanEval, GSM8K) por tratarse de un clasificador de imagen.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el binario GGUF (105,1 MB en Q8_0, 189,6 MB en F16) más el contexto de ejecución de `llama.cpp`.
- GPU recomendadas: cualquier GPU compatible con Vulkan o ROCm; la model card documenta entrenamiento en ROCm y verificación de benchmark en Vulkan.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (RTX 3060 o superior, e incluso en iGPU con soporte Vulkan), dado el reducido tamaño del modelo.
- Opciones de despliegue: `llama.cpp` (con `libmtmd.so` para entrada multimodal), y por extensión entornos que integren GGUF como Ollama o servidores compatibles con llama.cpp.
- Latencia y throughput: 9,6 ms por inferencia declarados; no se especifica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chip Safety Unified v3.0 (este) | ~150M (97,5M safetensors) | 224x224, 8 salidas | 90,08% Acc NSFW interno, 85,31% AUC Hive NSFW | MIT | GGUF en HF |
| Chip Safety v2.0 (separado, mismo autor) | ~150M por modelo | 224x224, un modelo por tarea | 87,58% Acc NSFW interno, 84,08% AUC Hive NSFW | MIT | GGUF en HF |
| LP-Decision-850M (modelo base) | 850M (según nombre) | No disponible | No disponible | No disponible | HF |
| Clasificadores NSFW genéricos (p. ej. Hive, UnsafeBench como referencia) | No disponible | No disponible | Usados como conjuntos de evaluación en la model card | No disponible | No disponible |

La comparativa directa con clasificadores comerciales de moderación no está disponible en la información proporcionada. El propio autor compara la v3.0 con su versión 2.0 de cuatro modelos separados, mostrando mejoras en precisión y AUC en la mayoría de suites.

## Limitaciones y advertencias

- Modelo de clasificación de imagen: no genera texto, no soporta tool calling ni razonamiento multi-paso; no debe evaluarse como modelo de lenguaje.
- Sesgos potenciales derivados de los conjuntos de entrenamiento y destilación (Hive, UnsafeBench, ModerationBench e internos), no documentados en detalle.
- Riesgo de falsos positivos y negativos en categorías ambiguas como lencería no explícita, arte clásico o bocetos; la model card reporta F1 ajustado de 75,53% en Hive NSFW y 59,91% en Hive Art, lo que indica margen de error considerable en dominios salvajes.
- No incorpora identificación de menores; esa función está aislada en otro repositorio y no debe asumirse cubierta por este modelo.
- Idiomas no aplicables; al ser un clasificador visual no procesa texto multilingüe.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios no evaluados.
- Repositorio con cero descargas y cero likes en el momento de la consulta: ecosistema de validación externa muy limitado.
- La latencia de 9,6 ms depende del hardware y de la configuración de `llama.cpp`; no se especifican condiciones exactas de medición.

## Enlaces

- Hugging Face: https://huggingface.co/listeningpost/chip-safety-unified-v3-gguf
- Suite completa de 27 GGUF: https://huggingface.co/listeningpost/chip-safety-gguf
- Pilar 1, voz: https://huggingface.co/listeningpost/chip-safety-speech-gguf
- Pilar 2, NSFW explícito y anti-trampa: https://huggingface.co/listeningpost/chip-safety-nsfw-gguf
- Pilar 3, nudez artística y fotográfica: https://huggingface.co/listeningpost/chip-safety-art-gguf
- Pilar 4, identificación de menores (datos benignos): https://huggingface.co/listeningpost/chip-safety-minor-id-gguf
- Modelo base: https://huggingface.co/listeningpost/LP-Decision-850M
- Paper técnico (PDF): `reports/Chip_Safety_Technical_Paper.pdf` (en el repositorio)
- Notas de versión: `RELEASE_NOTES_v2.0.md` (en el repositorio)
