# lcooper/Qwen3.6-35B-A3B-pure-GGUF

## Resumen

Qwen3.6-35B-A3B-pure-GGUF es un conjunto de cuantizaciones GGUF del modelo Qwen3.6-35B-A3B, publicadas por el usuario lcooper. No se trata de un modelo entrenado por el autor, sino de artefactos de investigación derivados del modelo base de Qwen, generados con llama.cpp para reproducir el paper MixMoMo (arXiv 2611.33981), centrado en inferencia MoE de precisión mixta por experto en un teléfono. Los ficheros son "puros" en el sentido de que aplican un único tipo de cuantización a todos los tensores cuantizables, sin matriz de importancia ni overrides por tensor.

El modelo base es un MoE de 35.505.251.456 parámetros totales (unos 35,5 mil millones) con licencia Apache-2.0. El repositorio ocupa 39,1 GB e incluye tres ficheros: una cuantización Q4_0 completa (unos 20,1 GB), una Q2_K completa (unos 11,7 GB) y un shard parcial con los tensores de expertos enrutados de las capas 0-15 copiados del fichero Q4_0. Este shard no es un modelo autónomo: se carga junto al fichero Q2_K como un nivel de precisión extra en el fork de llama.cpp usado en la reproducción, de modo que una ejecución mixta Q2_K/Q4_0 quepa en la RAM de un teléfono.

Es relevante ahora porque documenta de forma reproducible una técnica de despliegue de MoE en dispositivos con memoria muy limitada, y porque expone con transparencia los hashes SHA-256 y los comandos exactos de generación. El autor advierte que no son cuantizaciones de propósito general: para uso diario, una cuantización mixta como Q4_K_M ofrece mejor calidad con el mismo tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), modelo base Qwen3.6-35B-A3B |
| Parametros totales | 35.505.251.456 (unos 35,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (todos los tensores cuantizables), Q2_K (todos los tensores cuantizables), shard parcial Q4_0 de expertos de capas 0-15 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El autor de este repositorio no ha entrenado ningún modelo: los ficheros son cuantizaciones del modelo base Qwen/Qwen3.6-35B-A3B, que según los tags es un MoE. El proceso de generación, documentado en la model card, se realizó con llama.cpp release b13132 (commit 756aea708a097e27c1aa437c4f1a2059c592ab8a) en dos pasos: primero una conversión a GGUF en bf16 con convert_hf_to_gguf.py (solo el modelo de texto, sin proyector de visión) y después una cuantización con llama-quantize usando la opción --pure, que aplica un único tipo a todos los tensores cuantizables.

La innovación técnica del repositorio no está en el entrenamiento sino en el esquema de despliegue: la cuantización pura garantiza que el error de cuantización de cada experto sea exactamente el del tipo nominal, lo que facilita la reproducibilidad del paper MixMoMo. El shard parcial contiene únicamente los tensores blk.0-15.ffn_{gate,up,down}_exps.weight copiados byte a byte del fichero Q4_0, y se carga junto al Q2_K como un nivel de precisión adicional en el fork de llama.cpp de la reproducción. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto conversacional, según el tag conversational del repositorio.
- Razonamiento y matemáticas: capacidades heredadas del modelo base; no se detallan en la información disponible.
- Generación de código: capacidad esperable del modelo base, pero no documentada en este repositorio.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; los idiomas no están declarados en el repositorio.
- Capacidades especiales (modo thinking, visión, audio): no disponible. La conversión se hizo solo con el modelo de texto, sin proyector de visión.
- Inferencia en dispositivos de memoria limitada: el esquema Q2_K/Q4_0 mixto está diseñado para caber en la RAM de un teléfono.

## Casos de uso

- Reproducción de investigación del paper MixMoMo: cargar el fichero Q2_K junto con el shard Q4_0 de expertos de capas 0-15 en el fork de llama.cpp indicado para replicar las mediciones de precisión mixta por experto en un teléfono.
- Estudio de sensibilidad a la cuantización por experto: al ser cuantizaciones puras, permiten medir el error de un tipo concreto (Q2_K o Q4_0) sin la interferencia de overrides por tensor ni matrices de importancia.
- Despliegue en móviles y dispositivos de gama baja: el tándem Q2_K más shard Q4_0 reduce la huella a unos 11,7 GB más el shard, lo que hace viable un MoE de 35,5 mil millones de parámetros en RAM de teléfono.
- Evaluación comparativa de esquemas de cuantización: comparar la calidad de Q2_K puro frente a Q4_0 puro y frente a cuantizaciones mixtas como Q4_K_M para cuantificar la pérdida de calidad en cada régimen.
- Pruebas de integración con llama.cpp: validar el pipeline de conversión y cuantización con una versión concreta de llama.cpp (b13132) y verificar los hashes SHA-256 de los artefactos.
- Experimentación académica con memoria restringida: usar el esquema de niveles de precisión por capas como banco de pruebas para técnicas de offloading y gestión de memoria en inferencia MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para Q4_0 puro: unos 20,1 GB de pesos (20.060.898.944 bytes), más overhead de contexto y runtime.
- VRAM/RAM para Q2_K puro: unos 11,7 GB de pesos (11.744.687.744 bytes), más overhead.
- Esquema mixto para teléfono: Q2_K completo más el shard Q4_0 de expertos de capas 0-15 (7.247.761.056 bytes), pensado para caber en la RAM de un teléfono según el autor.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, Q4_0 requiere GPUs con 24 GB o más (RTX 4090, A100 40 GB, H100); Q2_K podría caber en GPUs de 16 GB, pero no hay datos oficiales.
- Consumer GPU: Q2_K es el único tier con opciones realistas en GPUs de consumo de 16 GB; Q4_0 exige 24 GB o más. No confirmado por el autor.
- Opciones de despliegue: llama.cpp (versión b13132 o el fork de la reproducción para el esquema mixto). No se mencionan vLLM, TGI, Ollama ni otros runtimes.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-pure-GGUF (este) | 35,5 mil millones (MoE) | no disponible | Q4_0 puro, Q2_K puro, shard Q4_0 | Apache-2.0 | Artefactos de investigación para MixMoMo; no aptos para uso general |
| Qwen/Qwen3.6-35B-A3B (base) | 35,5 mil millones (MoE) | no disponible | bf16 y cuantizaciones comunitarias | Apache-2.0 | Modelo original; referencia de calidad |
| Cuantizaciones mixtas tipo Q4_K_M del mismo base | 35,5 mil millones (MoE) | no disponible | mixta | Apache-2.0 | Mejor calidad que Q4_0 puro al mismo tamaño, según el propio autor |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No son cuantizaciones de propósito general: el autor indica explícitamente que son ficheros de investigación y que una cuantización mixta como Q4_K_M da mejor calidad al mismo tamaño.
- El shard parcial no es un modelo autónomo: solo contiene los tensores de expertos enrutados de capas 0-15 y requiere cargarse junto al fichero Q2_K y un fork específico de llama.cpp.
- Sin matriz de importancia ni overrides por tensor: la calidad de Q2_K puro puede ser notablemente inferior a la de cuantizaciones mixtas equivalentes en tamaño.
- Sesgos conocidos: no disponible; dependen del modelo base y no se documentan en este repositorio.
- Riesgo de alucinación: no cuantificado en la información disponible; previsiblemente mayor en Q2_K puro por el error de cuantización.
- Idiomas y contexto: no declarados en el repositorio; conviene consultar la model card de Qwen/Qwen3.6-35B-A3B.
- Sin proyector de visión: la conversión se hizo solo con el modelo de texto, por lo que no hay capacidades multimodales.
- Restricciones de licencia: Apache-2.0, igual que el modelo base, permite uso comercial; aun así, verificar la licencia del modelo base y de las dependencias de llama.cpp.
- Dependencia de versión: los artefactos se generaron con llama.cpp b13132; otras versiones pueden no cargar el esquema mixto correctamente.
- Repositorio con 0 likes y 1103 descargas: ecosistema de validación muy limitado; no hay evidencia comunitaria de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lcooper/Qwen3.6-35B-A3B-pure-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Paper MixMoMo: arXiv 2611.33981 (referenciado en la model card; sin URL directa en la información disponible)
- llama.cpp: repositorio del runtime usado para la conversión y cuantización (release b13132, commit 756aea708a097e27c1aa437c4f1a2059c592ab8a)
