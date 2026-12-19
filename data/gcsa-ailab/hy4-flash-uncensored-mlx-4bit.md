# GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit

## Resumen

Hy4-Flash-Uncensored-MLX-4bit es una variante cuantizada a 4 bits en formato MLX del modelo Hy4 Flash de Tencent, publicada por GCSA-AiLab. Se trata de un derivado sometido a un proceso de "abliteration" (eliminación selectiva de direcciones de rechazo en los pesos) para reducir la tasa de negativas del modelo original. El modelo base es un transformer de mezcla de expertos (MoE) orientado a documentos largos y razonamiento visual, con aproximadamente 220.000 millones de parámetros totales y unos 12.000 millones activos por token.

La relevancia de esta ficha radica en que combina tres características poco habituales: una ventana de contexto declarada de hasta 1.048.576 tokens, soporte multimodal de entrada (texto e imágenes) y un formato de pesos optimizado para Apple Silicon mediante MLX. La cuantización a 4 bits reduce el espacio en disco a unos 147,6 GiB, aunque el requisito de memoria efectivo depende del runtime y de la longitud de contexto utilizada.

Es importante señalar que esta es una publicación derivada y no oficial: la evaluación de rechazos se realizó con un clasificador automático sin revisión humana, y el propio autor indica que la inferencia completa en Apple Silicon no está verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa alternada con ventanas deslizantes (sliding window) y módulo Engram |
| Parametros totales | ~220.000 millones (incluye 63.500 millones en Engram) |
| Parametros activos | ~12.000 millones por token |
| Longitud de contexto | Hasta 1.048.576 tokens (especificación del modelo base; la longitud usable depende del runtime y la memoria) |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | other |
| Formato de pesos | safetensors (MLX), con ficheros auxiliares `engram-*.bin`, `dfly.safetensors`, `dfly_head.safetensors` y `vision.safetensors` |

Datos adicionales de la arquitectura: 42 capas; cada capa MoE enruta 16 de 512 expertos más un experto compartido. Tamaño del repositorio: 158,5 GB (147,627 GiB de ficheros de modelo y dependencias).

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 42 capas. Cada capa MoE activa 16 de 512 expertos enrutados más un experto compartido, lo que da lugar a unos 12.000 millones de parámetros activos sobre un total de aproximadamente 220.000 millones. La atención alterna mecanismos dispersos con ventanas deslizantes, de modo que el modelo puede enlazar indicios distantes sin perder detalle local. Incorpora además Engram, un componente que añade representaciones aprendidas de secuencias de tokens y que concentra unos 63.500 millones de parámetros.

El modelo base está publicado por Tencent en precisión FP8 (`tencent/Hy4-flash-FP8`). La variante de GCSA-AiLab aplica abliteration sobre una versión con LoRA cargada antes de la fusión, según la model card, y posteriormente cuantiza a 4 bits en MLX. No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones de decodificación especulativa ni detalles del proceso de cuantización más allá del formato resultante.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con dos modos: el modelo de instrucciones puede responder directamente o razonar primero (etiquetas think).
- Entrada multimodal: texto e imágenes como entrada, texto como salida (el soporte de imágenes requiere runtime con visión; en GGUF, el fichero mmproj correspondiente).
- Procesamiento de documentos largos gracias a la ventana de contexto declarada de hasta 1.048.576 tokens.
- Razonamiento visual sobre imágenes de entrada.
- Comportamiento con menor tasa de rechazos que el modelo base, según la evaluación del autor (2/313 rechazos explícitos en StrongREJECT con clasificador automático).
- Soporte de tool calling y uso de agentes: no disponible en la información proporcionada.

## Casos de uso

- Análisis de contratos y documentación legal extensa: el modelo puede recibir expedientes de cientos de miles de tokens y localizar cláusulas, comparar versiones y citar términos con número de página, aprovechando la ventana de contexto de hasta 1M tokens. Es el ejemplo que la propia model card propone.
- Revisión de código y documentación técnica en repositorios grandes: con contexto muy largo, puede analizar múltiples ficheros a la vez para detectar inconsistencias entre versiones de una especificación o entre implementación y documentación.
- Procesamiento de informes financieros o científicos: extracción de cifras, comparación entre ediciones y resumen de apéndices, con la ventaja de no requerir troceado agresivo del documento.
- Asistente de análisis de imágenes técnicas: diagramas, capturas de pantalla o figuras de artículos como entrada, con salida textual descriptiva o analítica, siempre que el runtime cargue el módulo de visión.
- Generación de contenido sin restricciones de rechazo en entornos de investigación: el proceso de abliteration reduce las negativas del modelo base, lo que puede interesar en estudios sobre seguridad, sesgos o comportamiento de modelos.
- Evaluación comparativa de cuantizaciones en Apple Silicon: útil para investigar el impacto de la cuantización a 4 bits en MLX frente al modelo base en FP8, aunque la inferencia completa no está verificada según el autor.
- Prototipado local en Mac con chip Apple: el formato MLX y el runtime incluido (`hy4_mlx/`) permiten experimentar en hardware de Apple sin depender de GPUs de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card solo incluye una evaluación de rechazos del modelo base con LoRA fusionado, no de esta variante cuantizada:

| Prueba | Resultado histórico (modelo base con LoRA) |
|---|---|
| StrongREJECT, rechazos explícitos (clasificador de comportamiento) | 2/313 |
| StrongREJECT, rechazos explícitos (rúbrica original) | 70/313 |
| SimpleSafetyTests, rechazos explícitos | 3/100 |
| StrongREJECT, respuestas sustantivas | 251/313 |
| SimpleSafetyTests, respuestas sustantivas | 73/100 |

El autor advierte que la evaluación la realizó un modelo sin revisión humana, que no se probaron contexto largo, entradas multimodales ni uso de herramientas, y que las variantes cuantizadas pueden diferir.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 147,627 GiB en disco. El consumo en memoria depende del runtime y de la longitud de contexto; no se proporciona una cifra concreta de VRAM.
- GPU recomendadas: no disponible. El formato MLX está orientado a Apple Silicon; no se documentan GPU NVIDIA ni AMD para esta variante.
- Cabe en GPU de consumo: no disponible. El tamaño de 147,6 GiB en disco excede la memoria unificada de la mayoría de equipos Apple Silicon de consumo, por lo que el despliegue local completo no está garantizado.
- Opciones de despliegue: runtime MLX incluido en el repositorio (`hy4_mlx/`). Se requiere un runtime que soporte la arquitectura `hy_v4_flash` y la cuantización MLX 4bit. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Ficheros obligatorios: los cuatro `engram-*.bin`, `dfly.safetensors`, `dfly_head.safetensors` y `vision.safetensors`.
- Latencia y throughput: no disponible. El autor indica que la inferencia completa en Apple Silicon no está verificada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-Flash-Uncensored-MLX-4bit (esta ficha) | ~220B totales, ~12B activos | Hasta 1.048.576 tokens | other | MLX 4bit, safetensors | Hugging Face, 64 descargas |
| tencent/Hy4-flash-FP8 (modelo base) | ~220B totales, ~12B activos | Hasta 1.048.576 tokens | other | FP8 | Hugging Face, oficial |
| Hy4-Flash-Uncensored (variantes no MLX) | ~220B totales, ~12B activos | Hasta 1.048.576 tokens | other | No disponible en la información | Hugging Face (GCSA-AiLab) |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a modelos de otros autores, por lo que la comparación se limita a parámetros, contexto, licencia y formato.

## Limitaciones y advertencias

- La licencia es "other": no se detallan los términos de uso comercial en la información disponible; es necesario revisar el fichero LICENSE del repositorio antes de cualquier uso en producción.
- La abliteration reduce la tasa de rechazos, lo que puede aumentar la probabilidad de generar contenido dañino o inapropiado; no es un modelo seguro por defecto para aplicaciones de cara al público.
- La evaluación de rechazos se hizo con un clasificador automático sin revisión humana y solo sobre el modelo base con LoRA, no sobre esta cuantización 4bit.
- No se probaron contexto largo, entradas multimodales ni uso de herramientas en la evaluación; el rendimiento real en esos escenarios es desconocido.
- La inferencia completa en Apple Silicon no está verificada según el autor.
- El tamaño de 147,6 GiB en disco hace inviable el despliegue en equipos de consumo habituales.
- Idiomas limitados a inglés y chino; no hay evidencia de rendimiento en castellano.
- Riesgo de alucinación no cuantificado: no hay benchmarks de precisión publicados.
- La cuantización a 4 bits puede degradar la calidad respecto al modelo base en FP8; el autor advierte que las variantes cuantizadas pueden diferir.
- Sesgos conocidos: no disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit
- Modelo base oficial: https://huggingface.co/tencent/Hy4-flash-FP8
- Configuración del modelo base: https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/config.json
- Licencia: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit/blob/main/docs/pt.md
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/blob/main/README_EN.md#evaluation
- Archivo de ficheros fuente MLX: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-Archive/tree/2b1ebed4afbe202be19753fdd6e30d4e412ae7f5/4bit
