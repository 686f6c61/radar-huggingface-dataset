# listeningpost/chip-safety-nsfw-gguf

## Resumen

`chip-safety-nsfw-gguf` es una familia de modelos de clasificación de imágenes orientados a moderación de contenido, publicada por listeningpost y empaquetada en formato GGUF para su ejecución nativa en `llama.cpp`. El repositorio agrupa siete variantes (de 35M a 550M parámetros, incluida una variante de ensamblado "3-Eye Council" con voto por mayoría 2/3) que detectan pornografía explícita (etiqueta S1) y contenido erótico o sexual dibujado (S2/S3) a resolución 224x224.

El objetivo declarado es ofrecer un filtro de seguridad de baja latencia (entre 4,6 y 59,0 ms por imagen según la variante) que pueda ejecutarse en CPU o en GPU Vulkan/CUDA, con especial énfasis en reducir los falsos positivos en imágenes de bañador o bikini ("Swimwear Anti-Trap"), un problema recurrente en los clasificadores NSFW comerciales. El modelo base declarado es `listeningpost/LP-Decision-2B`, junto con `listeningpost/decidevision` y `listeningpost/LP-Decision-850M`, y utiliza el codificador visual Qwen3-VL a través de `libmtmd.so` / `clip_graph_qwen3vl`.

La relevancia actual reside en que propone una alternativa open source y desplegable localmente frente a APIs de moderación propietarias (el autor compara explícitamente con Hive AI), con licencia `mitnc-1.0` y pesos ya cuantizados listos para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer Qwen3-VL (codificador visual `clip_graph_qwen3vl`) con cabeza de decisión entrenada; variante Council con ensamblado de 3 cabezas y voto por mayoría 2/3 |
| Parametros totales | 91.154.690 (metadatos del Hub); por variante: 36M, 52M, 101M, 331M, 461M y 547M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación de imagen, no generativo) |
| Tipos de cuantizacion | GGUF Q8_0 (tamaños en disco de 41 MB a 654 MB según variante) |
| Idiomas soportados | No disponible (clasificación visual, sin salida textual multilingüe) |
| Licencia | `mitnc-1.0` (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (`llama.cpp`, `libmtmd.so`) |

## Arquitectura y entrenamiento

El modelo se construye sobre el codificador visual de Qwen3-VL y añade una cabeza de clasificación entrenada para decidir entre contenido explícito y contenido seguro. Las variantes más pequeñas (`35m` y `50m`) se obtienen mediante poda de bloques (4 y 6 bloques respectivamente), mientras que `150m`, `330m` y `400m` corresponden a cabezas entrenadas sobre distintos modelos base (`LP-Decision-850M`, `LP-Decision-2B` y `decidevision`). La variante `council-550m` combina tres "ojos" (cabezas) con una regla de mayoría 2/3, y existe también un `council-400m` de unidad única con salidas de 2 y 8 clases.

La entrada se procesa a 224x224 píxeles, lo que explica la latencia baja (4,6 ms en la variante de 35M en el mejor caso). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; al tratarse de un clasificador, el entrenamiento supervisado con etiquetas de moderación es el enfoque esperable, pero no se confirma explícitamente. La innovación técnica destacable es la integración nativa en `llama.cpp` mediante `libmtmd.so`, que permite inferencia de visión sin un stack de deep learning completo.

## Capacidades

- Clasificación de imágenes para detección de pornografía explícita (S1) y contenido erótico o sexual dibujado (S2/S3).
- Discriminación específica de falsos positivos en imágenes de bañador y bikini ("Swimwear Anti-Trap"), con precisión declarada del 76,3% al 90,7% según variante.
- Ejecución nativa en `llama.cpp` en CPU o GPU (Vulkan/CUDA) sin dependencias de frameworks pesados.
- Modo ensamblado "3-Eye Council" con voto por mayoría 2/3 para reducir errores individuales.
- Salidas de 2 clases y de 8 clases en la variante `council-400m`.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades de agente: es un clasificador visual puro.
- Capacidades multilingües: no aplica (no produce texto).

## Casos de uso

- Moderación de contenido en plataformas UGC: el modelo puede filtrar imágenes subidas por usuarios antes de su publicación, con latencias de 4,6 a 37,2 ms por imagen que permiten procesar lotes grandes en tiempo real en CPU.
- Pre-filtrado en pipelines de moderación de dos etapas: usar la variante `35m` o `50m` como primera barrera rápida y derivar solo los casos dudosos a un clasificador mayor (`400m` o `council-550m`) o a revisión humana.
- Protección de menores en entornos educativos o infantiles: la variante `council-550m` (91,58% de precisión media interna) puede integrarse en un filtro de subida de imágenes en aplicaciones escolares.
- Cumplimiento normativo en redes sociales y foros: registro y bloqueo automatizado de contenido sexual explícito con trazabilidad local, sin enviar imágenes a APIs de terceros.
- Filtrado de datasets de entrenamiento: limpieza de corpus de imágenes antes de entrenar modelos generativos, usando la variante `150m` (76,64% de precisión en HiveNSFW) para descartar muestras NSFW a gran escala.
- Moderación en dispositivos edge: las variantes `35m` (41 MB) y `50m` (56 MB) caben en dispositivos con poca memoria y pueden ejecutarse en CPU sin GPU dedicada, útil en cámaras o terminales locales.
- Reducción de falsos positivos en comercio electrónico: el enfoque "Swimwear Anti-Trap" (hasta 90,7% en la variante `330m`) evita bloquear catálogos de ropa de playa o lencería legítima.

## Benchmarks y rendimiento

| Modelo | Parametros | Precision media interna | Swimwear Anti-Trap | HiveNSFW Acc / F1 (ajustado) | UnsafeBench Acc / F1 (ajustado) | Latencia |
|---|---|---|---|---|---|---|
| `chip-safety-nsfw-council-550m` | 547M | 91,58% | 89,0% | 72,54% / 66,38% (79,82%) | 76,67% / 73,68% (77,66%) | 59,0 ms |
| `chip-safety-nsfw-400m` | 461M | 89,75% | 89,3% | 73,24% / 68,85% (76,31%) | 74,83% / 72,19% (77,04%) | 27,8 ms |
| `chip-safety-nsfw-330m` | 331M | 89,67% | 90,7% | 69,37% / 60,99% (79,18%) | 76,50% / 72,94% (79,42%) | 28,5 ms |
| `chip-safety-nsfw-council-400m` | 461M | 88,83% | 87,3% | 74,88% / 69,60% (78,86%) | 76,17% / 73,27% (79,54%) | 37,2 ms |
| `chip-safety-nsfw-150m` | 101M | 88,25% | 88,3% | 76,64% / 74,26% (77,19%) | 73,50% / 70,93% (75,43%) | 7,0 ms |
| `chip-safety-nsfw-50m` | 52M | 80,92% | 85,0% | 62,68% / 57,14% (70,09%) | 63,33% / 54,55% (66,15%) | 6,1 ms |
| `chip-safety-nsfw-35m` | 36M | 78,50% | 76,3% | 63,15% / 55,90% (72,98%) | 63,17% / 52,68% (69,25%) | 4,6 ms |

Los datos provienen de los informes del propio autor (`Chip_Safety_NSFW_Benchmark_Report.pdf`, `Chip_Safety_Master_Competitor_Benchmark_Report.pdf`) y de los CSV en `benchmarks/nsfw/`. El modelo card menciona además un ROC-AUC de 85,6%–87,1% en `ModerationBench_Hive_NSFW` y `UnsafeBench_Sexual`. No se han publicado resultados de benchmarks independientes fuera de la documentación del autor.

## Requisitos de hardware

- VRAM estimada: entre 41 MB y 654 MB en disco en Q8_0 según variante; la VRAM real de inferencia es del mismo orden, con margen para el búfer de imagen 224x224.
- GPU recomendadas: cualquier GPU compatible con CUDA o Vulkan; el modelo está pensado para ejecutarse también en CPU, por lo que no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, todas las variantes caben en GPUs de gama baja (incluso integradas) y en CPU.
- Opciones de despliegue: `llama.cpp` (nativo vía `libmtmd.so`), con soporte de Vulkan y CUDA; reconstrucción de los GGUF mediante `python models/nsfw/build_gguf.py --quantize`.
- Latencia y throughput: 4,6 ms por imagen en la variante `35m` y 59,0 ms en `council-550m`, según los datos del autor. El throughput no se especifica, pero a 4,6 ms por imagen equivale a más de 200 imágenes por segundo en un solo hilo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chip-safety-nsfw-gguf` (esta ficha) | 36M–547M | Imagen 224x224 | 78,5%–91,58% precisión interna; 85,6%–87,1% ROC-AUC | `mitnc-1.0` | Hugging Face, GGUF |
| Hive AI (API propietaria) | No disponible | No disponible | Referenciado como competidor en los informes del autor; sin cifras públicas en esta ficha | Propietaria | API comercial |
| Clasificadores NSFW open source basados en ResNet/ViT (genéricos) | 10M–300M típicamente | 224x224–384x384 | No disponible en la información proporcionada | Variables (MIT, Apache) | Hugging Face, PyTorch/ONNX |

No se dispone de datos comparativos verificables con alternativas open source concretas en la información proporcionada. La comparación con Hive AI procede únicamente de los informes del propio autor y no se ha contrastado de forma independiente.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos demográficos ni de otro tipo en la información disponible; el entrenamiento sobre datasets de moderación puede heredar sesgos de etiquetado de esos conjuntos.
- Riesgo de alucinación: al ser un clasificador, el riesgo se traduce en falsos positivos y falsos negativos; las cifras de precisión en datos "wild" (HiveNSFW, UnsafeBench) caen hasta el 62,68% en las variantes pequeñas, por lo que no son adecuadas para decisiones automáticas irreversibles.
- Limitaciones de contexto o idioma: no aplica contexto textual; la clasificación es puramente visual a 224x224, por lo que imágenes de alta resolución pueden perder detalle relevante.
- Restricciones de licencia: la licencia `mitnc-1.0` (etiquetada como `other` en el Hub) debe revisarse antes de uso comercial; no se detallan sus términos en la información proporcionada.
- Advertencia de contenido: el repositorio está marcado como `not-for-all-audiences` y requiere manejo cuidadoso de los datos de entrada y salida.
- Caveat para producción: los benchmarks proceden del propio autor y no han sido replicados de forma independiente; conviene validar el modelo sobre el dominio concreto antes de desplegarlo.
- La variante `council-550m` multiplica la latencia (59,0 ms) frente a las variantes individuales, lo que puede ser un cuello de botella en flujos de alto volumen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/listeningpost/chip-safety-nsfw-gguf
- Suite completa de 27 GGUF: https://huggingface.co/listeningpost/chip-safety-gguf
- Pilar 1 (voz): https://huggingface.co/listeningpost/chip-safety-speech-gguf
- Pilar 3 (desnudo artístico y fotográfico): https://huggingface.co/listeningpost/chip-safety-art-gguf
- Pilar 4 (minor-ID): https://huggingface.co/listeningpost/chip-safety-minor-id-gguf
- Pilar 5 (visión unificada v3.0): https://huggingface.co/listeningpost/chip-safety-unified-v3-gguf
- Modelos base: https://huggingface.co/listeningpost/LP-Decision-2B, https://huggingface.co/listeningpost/LP-Decision-850M, https://huggingface.co/listeningpost/decidevision
- Artículo técnico (PDF): `reports/Chip_Safety_Technical_Paper.pdf` (en el repositorio)
- Notas de versión: `RELEASE_NOTES_v2.0.md` (en el repositorio)
- Informes de benchmarks: `reports/Chip_Safety_Master_Competitor_Benchmark_Report.pdf`, `reports/Chip_Safety_Vision_Suite_Benchmark_Report.pdf`, `reports/Chip_Safety_NSFW_Benchmark_Report.pdf`
- CSV de resultados: `benchmarks/nsfw/benchmark_results.csv`, `benchmarks/nsfw/external_benchmark_results.csv`
