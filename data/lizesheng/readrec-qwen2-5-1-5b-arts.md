# LiZesheng/ReadRec-Qwen2.5-1.5B-Arts

## Resumen

ReadRec Qwen2.5-1.5B — Arts es un checkpoint de investigación publicado por LiZesheng para recomendación de siguiente ítem (next-item recommendation) sobre el catálogo de Amazon 2018, concretamente en la categoría Arts_Crafts_and_Sewing. No es un modelo de chat general: se trata de un ajuste fino completo en BF16 del decodificador Qwen2.5-1.5B al que se le añaden cuatro readouts de cola independientes que suman 6.144 parámetros, y que se cargan mediante el paquete público ReadRec. El modelo predice el título del siguiente producto a partir de una secuencia de interacciones y un catálogo del dominio.

La propuesta técnica ("Latent Readouts for LLM-Based Recommendation") consiste en reutilizar las representaciones latentes del decoder de un LLM pequeño para generar ranking de ítems, en lugar de entrenar un recomendador desde cero. El checkpoint incluye tanto el decoder ajustado como los readouts, y los modos de decodificación B y D comparten exactamente los mismos pesos.

Es relevante ahora por su carácter reproducible: el autor publica checksums SHA-256 de todos los ficheros, un provenance.json con el checksum de los pesos de origen y el script de selección por validación, además de las instrucciones de reproducción en un repositorio de GitHub. Con 1.543.308.800 parámetros y licencia Apache-2.0, sirve como referencia metodológica para quien investigue recomendación con LLMs pequeños.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2) con cuatro readouts de cola para recomendación |
| Parámetros totales | 1.543.308.800 (1.5B) |
| Parámetros activos | no aplica (no es MoE) |
| Parámetros adicionales | 6.144 (cuatro readouts de cola) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible (los pesos publicados son safetensors en BF16) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 (incluye la licencia del modelo base en LICENSE) |
| Formato de pesos | safetensors (dos shards) + model.py con custom_code |
| Modelo base | Qwen/Qwen2.5-1.5B |
| Versión de transformers | 4.53.3 (versión de experimento) |
| Tamaño del repo | 3.1 GB |
| Dominio | Arts_Crafts_and_Sewing (Amazon 2018) |

## Arquitectura y entrenamiento

El modelo parte del decoder Qwen2.5-1.5B y le añade cuatro readouts de cola independientes (6.144 parámetros en total) que producen las señales latentes usadas para el ranking de títulos. La predicción de título entrena conjuntamente el decoder y los readouts, de modo que los modos de decodificación B y D se sirven con los mismos pesos. El paquete ReadRec expone `readrec.runtime.load_checkpoint` para cargar el directorio o el ID del repositorio; alternativamente, el `model.py` incluido permite usar `AutoModelForCausalLM` con `trust_remote_code=True`.

El entrenamiento fue de parámetros completos en BF16, con microbatch 2, acumulación de gradiente 64 (batch efectivo 128), AdamW a tasa 3e-4, 20 pasos de warmup y scheduler lineal, hasta tres épocas con paciencia de validación de uno. El checkpoint seleccionado corresponde a la época 2.0 y a la actualización 1096, con una entropía cruzada de validación sobre títulos de 0.30694172. El conjunto de datos es el split de Amazon 2018 registrado en el repositorio, restringido al dominio Arts_Crafts_and_Sewing, y los experimentos usan una única semilla.

## Capacidades

- Predicción del siguiente ítem (next-item recommendation) sobre un catálogo de dominio, formulada como predicción de título.
- Generación de ranking de productos mediante dos modos de decodificación, B y D, que comparten los mismos pesos.
- Carga mediante el paquete ReadRec (`load_checkpoint`) o mediante `AutoModelForCausalLM` con código remoto.
- Inferencia compatible con text-generation-inference y endpoints compatibles según los tags del repositorio.
- Integración con el ecosistema transformers (versión de referencia 4.53.3).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio, modo de razonamiento explícito ni multilingüismo más allá del inglés.

## Casos de uso

- Recomendación de siguiente producto en un marketplace de manualidades y costura: el modelo recibe la secuencia de interacciones del usuario y el catálogo del dominio y devuelve un ranking de títulos; es adecuado porque fue entrenado específicamente sobre Arts_Crafts_and_Sewing de Amazon 2018.
- Reproducción de experimentos académicos de recomendación con LLM: el repositorio incluye checksums, provenance.json y el script de selección por validación, lo que permite verificar que los pesos publicados coinciden con el checkpoint de investigación.
- Línea base para comparar recomendadores neuronales clásicos frente a enfoques basados en LLM: sus métricas Recall@5/10 y NDCG@5/10 sobre el split de test permiten una comparación directa.
- Estudio de readouts latentes: al ser un decoder congelado o ajustado más cuatro readouts pequeños, sirve para analizar cuánta señal de recomendación se puede extraer de las representaciones internas de un LLM de 1.5B.
- Prototipado de sistemas de ranking en dominios de catálogo cerrado: el patrón (catálogo + prompt de título + readouts) es reutilizable sustituyendo el catálogo y reentrenando.
- Evaluación de robustez y sesgos de popularidad en recomendación: el propio autor advierte de que las salidas de ranking pueden reflejar la popularidad y cobertura de los datos de entrenamiento, lo que lo convierte en un caso de estudio útil.

## Benchmarks y rendimiento

Resultados de test publicados en la model card (split de Amazon 2018, dominio Arts_Crafts_and_Sewing):

| Decodificación | Recall@5 | NDCG@5 | Recall@10 | NDCG@10 |
|---|---:|---:|---:|---:|
| B | 0.115916 | 0.099986 | 0.143411 | 0.108882 |
| D | 0.125043 | 0.106141 | 0.145009 | 0.112551 |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparaciones con otros recomendadores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.543.308.800 parámetros, en BF16 los pesos ocupan aproximadamente 3,1 GB, por lo que se necesita algo más de esa cifra para activaciones y overhead.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, cabe en GPUs de consumo con al menos 8 GB de VRAM en BF16, y con menor requisito si se cuantiza (aunque no se documentan cuantizaciones publicadas).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 de 8 GB o superiores, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: paquete ReadRec (`readrec.runtime.load_checkpoint`), transformers con `AutoModelForCausalLM` y `trust_remote_code=True`, y text-generation-inference según los tags del repositorio. No se documentan integraciones con llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReadRec Qwen2.5-1.5B — Arts | 1.543.308.800 + 6.144 | no disponible | Recomendación next-item (Amazon Arts) | Apache-2.0 | Hugging Face + GitHub |
| Qwen2.5-1.5B (base) | 1.500M aprox. | no disponible en esta ficha | Generación de texto general | Apache-2.0 | Hugging Face |
| Recomendadores neuronales clásicos (p. ej. SASRec, BERT4Rec) | no disponible | no disponible | Recomendación secuencial | variable | múltiples repositorios |

No se dispone en la información proporcionada de resultados comparativos directos con estos u otros modelos sobre el mismo split.

## Limitaciones y advertencias

- Modelo de investigación: el uso previsto es la recomendación de siguiente ítem con el catálogo y el prompt de título del dominio correspondiente; no está pensado como asistente conversacional general.
- Dominio único: entrenado exclusivamente sobre Arts_Crafts_and_Sewing de Amazon 2018; el rendimiento fuera de ese catálogo no está validado.
- Idioma: solo inglés.
- Sesgo de popularidad: el autor advierte de que las salidas de ranking pueden reflejar la popularidad y cobertura de los datos de entrenamiento.
- Experimentos con una sola semilla: la variabilidad entre semillas no está cuantificada.
- Métricas moderadas: Recall@10 en torno a 0,143-0,145 y NDCG@10 en torno a 0,109-0,113, lo que limita su uso directo en producción sin evaluación adicional.
- Longitud de contexto no documentada: no se especifica la ventana máxima de secuencia de interacciones soportada.
- Requiere código remoto: la carga con transformers necesita `trust_remote_code=True`, lo que implica revisar `model.py` antes de ejecutarlo en entornos sensibles.
- Licencia Apache-2.0 permite uso comercial, pero debe conservarse la licencia del modelo base incluida en LICENSE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LiZesheng/ReadRec-Qwen2.5-1.5B-Arts
- Repositorio de código y reproducción: https://github.com/LIZESHENG13/ReadRec
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
