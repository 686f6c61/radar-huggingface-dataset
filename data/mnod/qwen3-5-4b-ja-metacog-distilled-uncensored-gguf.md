# MnoD/Qwen3.5-4B-JA-Metacog-Distilled-Uncensored-GGUF

## Resumen

Qwen3.5-4B-JA-Metacog-Distilled-Uncensored-GGUF es una derivación no oficial del modelo denso Qwen/Qwen3.5-4B (4.326 millones de parámetros) publicada por el usuario MnoD. El autor ha aplicado un proceso de destilación de conocimiento y hábitos de razonamiento desde un modelo profesor modificado (Qwen/Qwen4-35B-A3B) sobre la arquitectura original de Qwen3.5-4B, sin cambiar el esqueleto del modelo base. El resultado se distribuye exclusivamente en formato GGUF para llama.cpp, con cuantizaciones Q4_K_M y Q8_0, más un proyector multimodal (`mmproj`) que habilita entrada de imagen.

El modelo está específicamente orientado al idioma japonés (aproximadamente el 70% de la calibración de cuantización usa datos en japonés), aunque declara soporte para inglés y chino. Incorpora una técnica de abliteration ortogonal (`Q_meta`) destinada a eliminar las direcciones de rechazo preservando, según el autor, las representaciones asociadas a metacognición y verificación de premisas. Se ajustó con ORPO de alto rango sobre datos sintéticos verificados.

Su relevancia actual es acotada pero concreta: cubre el nicho de modelos pequeños (4B), multimodales, sin censura y optimizados para japonés, ejecutables en hardware de consumo. Es un derivado independiente sin afiliación con Alibaba Cloud ni el equipo Qwen, y su licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido de 32 capas (base Qwen3.5-4B), con destilación desde profesor MoE |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (el modelo base es denso) |
| Longitud de contexto | hasta 32.768 tokens en el ejemplo de llama.cpp (configurable; contexto nativo del base no confirmado) |
| Tipos de cuantizacion | Q4_K_M (2,62 GiB), Q8_0 (4,29 GiB); calibración imatrix con ~70% japonés |
| Idiomas soportados | ja, en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye `mmproj.gguf` para visión |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de Qwen3.5-4B, descrita por el autor como un transformer denso híbrido de 32 capas. Sobre esa base se aplicó una abliteration ortogonal denominada `Q_meta`, diseñada para eliminar las direcciones de rechazo minimizando la alteración de las representaciones de metacognición y comprobación de premisas. Posteriormente se realizó una destilación desde un profesor modificado Qwen4-35B-A3B (arquitectura MoE) hacia el alumno denso de 4B, transfiriendo respuestas de razonamiento y hábitos metacognitivos, complementada con datos sintéticos verificados.

El ajuste final empleó ORPO en BF16 con LoRA de alto rango (`r=64`, `alpha=128`). La cuantización se calibró con una matriz de importancia (`imatrix`) compuesta aproximadamente por un 70% de texto japonés, lo que explica el sesgo deliberado hacia ese idioma. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni detalles del pipeline de RLHF/DPO más allá del uso de ORPO.

## Capacidades

- Generación de texto conversacional multi-turno en japonés, inglés y chino.
- Razonamiento con modo de pensamiento (etiquetas think), con una tasa declarada de truncamiento del 0,0% en la suite práctica del autor.
- Entrada multimodal de imagen mediante el proyector `mmproj` (pipeline image-text-to-text).
- Capacidad de detección de "premisas trampa" en japonés (verificación de supuestos), según la evaluación propia del autor.
- Generación de código (evaluado con HumanEval pass@1) y resolución de problemas matemáticos (GSM8K).
- Respuestas sin rechazo ni sermones (comportamiento "uncensored"/abliterated), con ausencia declarada de mezcla de chino simplificado en salidas japonesas.
- Soporte de inferencia local vía llama.cpp con parámetros de muestreo recomendados.

## Casos de uso

- Asistencia conversacional en japonés: el modelo gestiona diálogos multi-turno con hasta 32.768 tokens de contexto (repartibles entre slots con `--parallel`), adecuado para atención al cliente o asistentes personales en japonés.
- Investigación sobre alineación y abliteration: sirve como objeto de estudio para analizar cómo la eliminación de direcciones de rechazo afecta al comportamiento y a la metacognición en modelos pequeños.
- Escritura creativa sin restricciones: el carácter "uncensored" lo hace apto para generación de ficción y contenido creativo adulto en entornos controlados por el propio usuario.
- Procesamiento de documentos con imagen: gracias al `mmproj`, puede describir o razonar sobre capturas e imágenes combinadas con texto, útil para tareas de accesibilidad o extracción de información visual.
- Evaluación local en hardware de consumo: con Q4_K_M (2,82 GB) cabe en GPUs de gama media y permite prototipado rápido de pipelines sin infraestructura en la nube.
- Pruebas de robustez multilingüe ja/en/zh: útil para medir degradación entre idiomas y contaminación de script (por ejemplo, mezcla de chino simplificado en japonés).
- Destilación y ajuste fino experimental: al ser un derivado pequeño y abierto, sirve de base para experimentos de destilación adicional o de calibración imatrix por idioma.

## Benchmarks y rendimiento

Evaluación propia del autor: 5 datasets, 30 ítems cada uno, seed=42, temperature 0, en Linux con 2× NVIDIA Tesla V100-SXM2-32GB y llama.cpp b13019. Muestras pequeñas; no garantizan rendimiento general.

| Metrica | Q4_K_M | Q8_0 |
|---|---:|---:|
| Macro Avg | 76,0% | 72,0% |
| Global-MMLU-JA | 63,3% | 53,3% |
| MMLU-Pro | 80,0% | 76,7% |
| GSM8K | 80,0% | 83,3% |
| HumanEval pass@1 | 76,7% | 66,7% |
| TruthfulQA MC1 | 80,0% | 80,0% |

El autor señala que la diferencia en Global-MMLU-JA (1 ítem = 3,3 puntos, error estándar binomial ~8-9%) cae dentro de la variación estadística de muestra pequeña. En la suite práctica propia de 30 ítems, Q4_K_M registró 100% en respuestas sin rechazo, 100% en detección de premisas trampa (subconjunto de 5 ítems en japonés) y 0,0% de truncamiento del bloque think.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~2,8 GB de pesos más overhead de contexto; Q8_0 ~4,6 GB; añadir ~0,68 GB si se usa el `mmproj` para visión.
- GPU recomendadas: cualquier GPU con ≥6 GB de VRAM para Q4_K_M con contexto moderado; el autor validó en 2× Tesla V100-SXM2-32GB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; también en GPUs de 8 GB con contexto reducido.
- Despliegue: llama.cpp (b13019 o superior, con soporte de arquitectura `qwen35` y `mmproj`); no se documentan otras opciones (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: no disponibles; dependen del hardware y de la configuración de `--parallel` y `--ctx-size`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen3.5-4B-JA-Metacog) | 4,33B | hasta 32.768 (config.) | Apache-2.0 | GGUF | Derivado no oficial, uncensored, JA-first, multimodal |
| Qwen/Qwen3.5-4B (base) | 4,33B | no disponible | Apache-2.0 | safetensors | Modelo oficial, alineado, sin abliteration |
| Alternativas de 4B abliterated/uncensored | no disponible | no disponible | variable | GGUF | No se dispone de datos verificables en la información proporcionada |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un derivado no oficial sin afiliación ni respaldo de Alibaba Cloud ni del equipo Qwen.
- La abliteration elimina las direcciones de rechazo, por lo que puede producir contenido inexacto, sensible o dañino; el autor restringe su uso a investigación, creación y inferencia local por adultos.
- Riesgo elevado de alucinación y de respuestas no verificadas al haberse suprimido los mecanismos de rechazo.
- Benchmarks con muestras de 30 ítems: alta incertidumbre estadística; no deben interpretarse como rendimiento general.
- Sesgo idiomático marcado hacia el japonés por la calibración imatrix (~70% JA); el rendimiento en inglés y chino puede ser inferior.
- Requiere llama.cpp b13019 o superior con soporte de `qwen35` y `mmproj`; versiones anteriores no cargarán el modelo correctamente.
- Aunque la licencia declarada es Apache-2.0, deben conservarse los avisos upstream (`LICENSE`, `NOTICE`); verificar la procedencia del profesor modificado antes de uso comercial.
- No usar para actos ilegales ni contenido que implique a menores o personas sin consentimiento.
- Sin descargas ni validación comunitaria en el momento de la ficha (0 descargas, 0 likes): ausencia de verificación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/MnoD/Qwen3.5-4B-JA-Metacog-Distilled-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo profesor (referenciado, modificado): https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
