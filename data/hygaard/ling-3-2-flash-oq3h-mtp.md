# Hygaard/Ling-3.2-flash-oQ3h-mtp

## Resumen

Ling-3.2-flash-oQ3h-mtp es una cuantización experimental del checkpoint Ling-3.2-flash de inclusionAI (Ant Group), publicada por el usuario Hygaard. El modelo base es un transformer multimodal de tipo mixture-of-experts (MoE) con capacidad image-text-to-text, es decir, acepta imágenes y texto como entrada y genera texto. Esta release concreta no es un modelo nuevo, sino una conversión de precisión: toma el checkpoint FP8 original y cuantiza a 3 bits las proyecciones de los expertos enrutados mediante el esquema propietario oQh v1.

La relevancia de esta ficha es limitada y hay que ser explícito: el propio autor advierte de que los pesos no están disponibles todavía y de que el modelo no es usable en oMLX porque el cargador multimodal sigue en desarrollo. Además, la carga requiere un runtime personalizado con soporte para `bailing_moe_v3_vl` y oQh v1, orientado a Apple Silicon con 256 GiB de memoria unificada, un tier de memoria en el que la inferencia no se ha probado.

Por tanto, se trata de un artefacto de investigación y calibración, no de un modelo listo para producción. La información disponible sobre arquitectura detallada, datos de entrenamiento y benchmarks del modelo base no se incluye en la model card de esta release, por lo que muchos campos de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts multimodal (image-text-to-text); runtime requerido `bailing_moe_v3_vl` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con 512 expertos por capa en 69 capas enrutadas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ3h (3 bits en proyecciones de expertos enrutados); resto en BF16/FP8 expandido |
| Idiomas soportados | no disponible (calibración multilingüe: texto, diálogo, código, imágenes y vídeo) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería mlx); pesos no publicados todavía |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con torre de visión, proyector multimodal y una capa borrador MTP (multi-token prediction). La release cuantizada conserva esos tres componentes. La cuantización oQ3h v1 se aplica a las proyecciones gate, up y down de los expertos enrutados, incluida la capa MTP, almacenadas como códigos empaquetados de 3 bits con escalas BF16 por fila y signos de rotación compartidos. Atención, expertos densos y compartidos, embeddings y cabeza de salida se mantienen en coma flotante (tensores FP8 originales expandidos a BF16). Router, normalización y otros parámetros flotantes conservan la precisión del origen, con cómputo de routing en FP32. La torre de visión y el proyector multimodal quedan en BF16.

La calibración empleó 2.004 secuencias (336.014 tokens) sobre texto multilingüe, diálogo, código, imágenes y vídeo, cubriendo los 512 expertos de cada una de las 69 capas enrutadas, incluida la MTP. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto a partir de entradas multimodales (imagen y texto), según el pipeline image-text-to-text.
- Procesamiento de imágenes mediante torre de visión y proyector multimodal conservados en BF16.
- Razonamiento multi-paso asistido por la capa MTP (multi-token prediction) del modelo base.
- Cobertura multilingüe inferida del conjunto de calibración (texto multilingüe y diálogo), aunque no se detallan los idiomas concretos.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Investigación en cuantización extrema: servir como referencia para estudiar el impacto de 3 bits en las proyecciones de expertos de un MoE multimodal, comparando la salida con el checkpoint FP8 original.
- Evaluación de esquemas de calibración: el conjunto de 2.004 secuencias y 336.014 tokens permite reproducir y auditar la metodología oQ3h v1 sobre las 69 capas enrutadas.
- Desarrollo de runtimes para Apple Silicon: validar la integración de `bailing_moe_v3_vl` y oQh v1 en entornos MLX con memoria unificada de 256 GiB.
- Pruebas de despliegue multimodal en local: una vez publicado el cargador, experimentar con inferencia image-text-to-text en hardware Apple de gama alta.
- Análisis de fidelidad de pesos: verificar la conservación de la torre de visión, el proyector y la capa MTP tras la conversión, usando el inventario de `CONVERSION.json`.
- Docencia y divulgación técnica: ilustrar cómo se estructura una conversión de precisión mixta (3 bits en expertos, BF16 en atención y visión) en un modelo MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el autor indica Apple Silicon con 256 GiB de memoria unificada; la inferencia en ese tier no se ha probado.
- GPU recomendadas: no disponible; el formato está orientado a Apple Silicon (MLX), no a CUDA.
- Compatibilidad con GPU de consumo: no confirmada; el requisito declarado de 256 GiB de memoria unificada descarta cualquier GPU de consumo actual.
- Opciones de despliegue: runtime personalizado con soporte de `bailing_moe_v3_vl` y oQh v1; no usable en oMLX por el momento. vLLM, llama.cpp, Ollama y TGI no están soportados según la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-flash-oQ3h-mtp (esta release) | no disponible | no disponible | oQ3h (3 bits en expertos) | MIT | Pesos no publicados; runtime pendiente |
| inclusionAI/Ling-3.2-flash (base) | no disponible | no disponible | FP8 original | MIT | Checkpoint FP8 publicado |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Los pesos no están disponibles todavía; el repositorio no permite descargar el modelo funcional.
- No es usable en oMLX: el cargador multimodal sigue en desarrollo.
- Requiere un runtime personalizado con soporte de `bailing_moe_v3_vl` y oQh v1, lo que limita su adopción fuera de entornos de investigación.
- El requisito de 256 GiB de memoria unificada en Apple Silicon restringe el despliegue a hardware de gama muy alta y la inferencia en ese tier no está validada.
- La cuantización a 3 bits en las proyecciones de expertos puede degradar la calidad frente al checkpoint FP8; no se han publicado evaluaciones que lo cuantifiquen.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información disponible.
- Idiomas soportados no especificados; la cobertura multilingüe solo se infiere de la calibración.
- Licencia MIT para el modelo, pero los ficheros de procesador redistribuidos del upstream conservan sus avisos originales y licencias de código fuente aplicables por separado; conviene revisarlos antes de uso comercial.
- Al ser una release experimental, no hay garantías de estabilidad, soporte ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Hygaard/Ling-3.2-flash-oQ3h-mtp
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Checkpoint FP8 de referencia: https://huggingface.co/inclusionAI/Ling-3.2-flash/tree/2c2bc8b2842ac6668912601b190fd2e3416519e8
- Inventario de conversión: `CONVERSION.json` (incluido en el repositorio)
