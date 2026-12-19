# GCSA-AiLab/Hy4-Flash-Uncensored-GGUF

## Resumen

Hy4-Flash-Uncensored-GGUF es una conversión a formato GGUF del modelo Hy4-Flash-Uncensored-Archive, publicado por GCSA-AiLab. Se trata de una variante "abliterated" (sin censura) del modelo Hy4 Flash de Tencent, un modelo de mezcla de expertos (MoE) orientado a documentos largos y razonamiento visual. El modelo original cuenta con aproximadamente 220.000 millones de parámetros totales, de los cuales unos 12.000 millones están activos por token, y una ventana de contexto declarada de hasta 1.048.576 tokens.

La relevancia de esta ficha radica en que ofrece una versión cuantizada en GGUF (Q4_K_M y Q8_0) de un modelo de escala frontera, lo que permite su despliegue en entornos locales mediante llama.cpp, aunque con requisitos de memoria muy elevados. La variante "Uncensored" se obtiene mediante la fusión de un adaptador LoRA (ARA) sobre el modelo base FP8 de Tencent, modificando capas específicas (8–39) para reducir los rechazos del modelo original.

El repositorio es un archivo público que agrupa ambas cuantizaciones y el proyector de visión (`mmproj`), con un tamaño total de 395,3 GB. La licencia es "other", lo que implica restricciones que deben consultarse antes de cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con atención dispersa alternada con ventanas deslizantes y mecanismo Engram; 42 capas; cada capa MoE usa 16 de 512 expertos enrutados más un experto compartido |
| Parámetros totales | ~220.000 millones (218.938.353.741 según metadatos del Hub), incluyendo ~63.500 millones en Engram |
| Parámetros activos | ~12.000 millones por token |
| Longitud de contexto | Hasta 1.048.576 tokens (declarada por Tencent para el modelo base; la longitud usable depende del runtime y la memoria) |
| Tipos de cuantización | Q4_K_M (~151,336 GiB) y Q8_0 (~217,803 GiB); la tabla Engram grande se mantiene explícitamente en Q8_0 en la variante Q4_K_M |
| Idiomas soportados | Inglés (en) y chino (zh) según los tags del repositorio |
| Licencia | other |
| Formato de pesos | GGUF (shards divididos, 9 partes por variante) + proyector de visión `mmproj` en BF16 |

## Arquitectura y entrenamiento

El modelo base Hy4 Flash de Tencent emplea una arquitectura de mezcla de expertos (MoE) de 42 capas, con 16 expertos enrutados de 512 disponibles por capa más un experto compartido, lo que resulta en aproximadamente 12.000 millones de parámetros activos por token sobre un total de ~220.000 millones. Una innovación destacable es el mecanismo Engram, que añade representaciones aprendidas de secuencias de tokens y concentra unos 63.500 millones de parámetros. Además, la arquitectura alterna atención dispersa con ventanas deslizantes para conectar pistas distantes manteniendo el detalle cercano, lo que habilita la ventana de contexto de hasta 1.048.576 tokens.

La variante "Uncensored" se genera fusionando un adaptador LoRA denominado ARA sobre el checkpoint FP8 de Tencent (Hy4-flash-FP8). Según la model card, el adaptador modificado afecta a las capas basadas en cero 8–39, concretamente a `self_attn.o_proj`, `mlp.shared_experts.down_proj` y `mlp.routed_expert_up_proj`. La conversión a GGUF se realizó desde el checkpoint fusionado pasando por un intermedio en BF16 mediante una revisión de llama.cpp. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento: el modelo de instrucciones puede responder directamente o razonar primero.
- Procesamiento de documentos largos: ventana de contexto de hasta 1.048.576 tokens, adecuada para análisis de documentos extensos.
- Razonamiento visual: entrada de texto e imágenes, con salida de texto; requiere el proyector de visión (`mmproj`) y un runtime compatible. La inferencia de imágenes con esta conversión GGUF no está verificada según la model card.
- Capacidades multilingües: inglés y chino según los tags del repositorio.
- Variante sin censura: el adaptador ARA puede producir contenido que el modelo base normalmente rechaza.
- No se dispone de información sobre soporte de tool calling, function calling, agentes o modo de razonamiento explícito en la información proporcionada.

## Casos de uso

- Análisis de contratos y documentación legal: el modelo puede comparar periodos de garantía entre ediciones, citar términos antiguos y nuevos con números de versión y página, y señalar pasajes de apéndices que aún usan el periodo antiguo, gracias a su ventana de contexto de hasta 1M de tokens.
- Procesamiento de documentos técnicos extensos: con 1M de tokens de contexto, es adecuado para resumir o extraer información de manuales, especificaciones o informes de gran volumen en una sola pasada.
- Razonamiento visual sobre imágenes: con el proyector `mmproj`, puede analizar capturas, diagramas o documentos escaneados, aunque la inferencia de imágenes en esta conversión GGUF no está verificada.
- Despliegue local en entornos con hardware de gran memoria: mediante llama.cpp, permite ejecutar un modelo de escala frontera en infraestructura propia, útil para organizaciones con requisitos de privacidad.
- Investigación sobre alineación y censura: la variante "Uncensored" permite estudiar el comportamiento del modelo sin los rechazos del base, útil en investigación de seguridad y evaluación de sesgos.
- Generación de contenido creativo sin restricciones: para aplicaciones donde se requiere menor filtrado, aunque con las advertencias de licencia y seguridad correspondientes.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece Q4_K_M y Q8_0 para medir el impacto de la cuantización en calidad y memoria en un modelo MoE de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M requiere ~151,336 GiB solo para los pesos, más memoria para el contexto y el runtime; Q8_0 requiere ~217,803 GiB para los pesos. Con contexto de 1M de tokens, la memoria adicional es considerable.
- GPU recomendadas: no se especifican en la información disponible; por el tamaño, se requieren configuraciones multi-GPU de gama alta (por ejemplo, múltiples A100/H100 de 80 GB) o nodos con gran memoria.
- No cabe en GPU de consumo (RTX 4090 de 24 GB, etc.) ni en configuraciones de una sola GPU convencional.
- Opciones de despliegue: llama.cpp (build que soporte Hy4 Flash y Engram), con carga del primer shard y descubrimiento automático del resto; ajustar `-ngl`, contexto y memoria; considerar `--no-repack` si la memoria es limitada. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el modelo base es Tencent Hy4-flash-FP8 (~220B totales, ~12B activos, contexto 1M), pero no se han encontrado en la información disponible modelos comparables con datos verificables de rendimiento, licencia y disponibilidad para establecer una tabla comparativa rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de información específica; al ser una variante "abliterated", puede producir contenido que el modelo base rechaza, lo que incrementa el riesgo de salidas inapropiadas.
- Riesgo de alucinación: no se han publicado evaluaciones en la información disponible; en modelos de este tipo el riesgo existe, especialmente en contextos muy largos.
- Limitaciones de contexto o idioma: la ventana de 1M de tokens es declarada por Tencent para el modelo base; la longitud usable depende del runtime y la memoria. Los idiomas soportados son inglés y chino según los tags.
- Restricciones de licencia: licencia "other"; deben consultarse los términos antes de uso comercial. No se especifican condiciones en la información disponible.
- Caveats para producción: la inferencia de imágenes con esta conversión GGUF no está verificada; se requiere un build de llama.cpp que soporte Hy4 Flash y Engram; el tamaño del repositorio (395,3 GB) y de cada variante exige almacenamiento y memoria muy elevados; la variante "Uncensored" puede no ser apta para aplicaciones con requisitos de moderación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF
- Modelo base (archivo): https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive
- Variante Q4_K_M: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q4_K_M
- Variante Q8_0: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q8_0
- Repositorio original (archivo): https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive
- Modelo oficial de Tencent: https://huggingface.co/tencent/Hy4-flash-FP8
- Configuración oficial: https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/config.json
- Revisión de archivos: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/tree/401314e5a8d3ce2d6531d50792cc99022c3ef25e
