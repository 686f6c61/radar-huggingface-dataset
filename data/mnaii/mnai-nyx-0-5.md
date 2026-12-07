# MNAII/mnai-nyx-0.5

## Resumen

MNAI Nyx 0.5 es un modelo multimodal any-to-any de 2.124.330.512 parámetros desarrollado por MNAII, publicado en Hugging Face bajo licencia MIT. Se presenta como un modelo "from scratch": el repositorio no contiene pesos preentrenados, sino la arquitectura, el tokenizador y el pipeline de entrenamiento completos, de modo que el usuario debe entrenarlo por sí mismo. Forma parte de la familia Nyx, junto con Nyx 1 (504.500 millones de parámetros) y Nyx 1.2 (2,21 billones), de los cuales es la variante pequena disenada para entrenarse en una única GPU de 24 GB.

La arquitectura combina un decodificador de tipo Llama (GQA con 20 cabezas de consulta y 5 de clave/valor, SwiGLU, RoPE, RMSNorm, embeddings atados, 24 capas, dimensión oculta 2560 y FFN de 6912) con un codificador de visión ViT, un decodificador de imagen DiT y un codificador/decodificador de audio. El núcleo de texto es de 2.000 millones de parámetros, a los que se suman 31 millones de visión, 91 millones del decodificador de imagen y 6 millones de audio. La ventana de contexto es de 8192 tokens y el vocabulario de 128.256 entradas.

Su relevancia radica en la propuesta de entrenamiento abierto y reproducible: el pipeline de datos (streaming de FineWeb y FineWeb-Edu, filtrado, deduplicación exacta y casi-duplicada, mezcla equilibrada por dominio y generación de datos sintéticos) se incluye en el repositorio, junto con soporte para variantes dense y MoE (8 expertos, top-2) y scripts de cuantización a GGUF mediante llama.cpp. Es, por tanto, más una base de investigación y entrenamiento que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador Llama (GQA, SwiGLU, RoPE, RMSNorm) + codificador ViT + decodificador DiT + codificador/decodificador de audio |
| Parametros totales | 2.124.330.512 (2,1B); núcleo de texto 2,0B + visión 0,031B + decodificador de imagen 0,091B + audio 0,006B |
| Parametros activos | 2,0B en variante dense (por defecto); 3,3B activos sobre 10,9B totales en variante MoE de 8 expertos con top-2 |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | Q4_K_M (~0,55 bytes/parametro, ~1,1 GB) y Q8_0 (~1,0 bytes/parametro, ~2,0 GB); checkpoint bf16 ~4 GB |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint bf16 entrenado por el usuario) y GGUF (generado con llama.cpp) |
| Dimension oculta | 2560 |
| Capas | 24 |
| Cabezas | 20 de consulta, 5 de clave/valor |
| FFN | 6912 |
| Vocabulario | 128.256 |
| Embeddings | atados |
| Modalidades | texto, imagen y audio de entrada y salida |

## Arquitectura y entrenamiento

El modelo emplea un diseño de transformer decoder de tipo Llama con atención de consultas agrupadas (GQA), activación SwiGLU, codificación posicional rotatoria (RoPE) y normalización RMSNorm, con embeddings de entrada y salida atados. Sobre ese núcleo de texto se acoplan tres módulos específicos de modalidad: un codificador de visión ViT (31M de parámetros), un decodificador de imagen DiT (91M) y un codificador/decodificador de audio (6M). El layout de bloques es el estándar de Llama, lo que permite que el conversor habitual de llama.cpp transforme un checkpoint entrenado en GGUF sin modificaciones.

El entrenamiento no está realizado: el repositorio incluye el código (`train.py`, `model.py`, `data.py`, `synthetic.py`, `quantize.py`) y el tokenizador, pero no los pesos. El pipeline de datos se basa en el crawl completo de FineWeb (15 billones de tokens) más FineWeb-Edu, intercalados 80/20, con filtrado de documentos de menos de 200 caracteres, eliminación de plantillas (banners de cookies, barras de navegación, pies de copyright) y descarte de documentos mayoritariamente no alfabéticos. La deduplicación es exacta por hash SHA-256 del texto normalizado y casi-duplicada por shingles de 8 palabras con similitud de Jaccard. Se ofrece una mezcla por dominio alternativa (web 50%, libros 15% de Project Gutenberg, código 15% de The Stack, académico 10% de peS2o y sintético 10%) configurable mediante `--data-mix`. Para un modelo de 2B se apuntan unos 40.000 millones de tokens de entrenamiento (regla Chinchilla de 20 tokens por parámetro), seleccionados de los 15 billones disponibles.

La variante MoE sustituye el MLP SwiGLU de cada bloque por una capa de mezcla de expertos (`MoELayer`): un router selecciona los 2 mejores de 8 expertos por token, cada experto es un MLP SwiGLU completo y se aplica una pérdida auxiliar de equilibrio de carga. El modelo dense es el valor por defecto porque, a esta escala, resulta más sencillo de entrenar y compatible con cualquier herramienta que lea checkpoints Llama. No se documenta en la información disponible el uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto autoregresiva con un núcleo de 2.000 millones de parámetros y contexto de 8192 tokens.
- Procesamiento de imagen de entrada (image-to-text) mediante el codificador ViT.
- Generación de imagen de salida (text-to-image) mediante el decodificador DiT.
- Procesamiento de audio de entrada y salida mediante el codificador/decodificador de audio.
- Diseño any-to-any: combinaciones de texto, imagen y audio en entrada y salida.
- Soporte de variante dense y variante MoE (8 expertos, top-2) con el mismo código base.
- Compatibilidad con el ecosistema transformers (library_name: transformers) y conversión a GGUF con llama.cpp.
- Capacidades de tool calling, function calling, agentes y razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Investigación en entrenamiento desde cero: el repositorio permite reproducir el pipeline completo (streaming de FineWeb, filtrado, deduplicación, mezcla por dominio) en una sola GPU de 24 GB, lo que sirve para estudiar el efecto de cada etapa sobre la calidad final del modelo.
- Experimentación con arquitecturas multimodales: al incluir codificador ViT, decodificador DiT y códec de audio sobre un núcleo Llama, permite medir cómo afecta cada módulo de modalidad al rendimiento del núcleo de texto con presupuestos de cómputo reducidos.
- Estudio comparativo dense frente a MoE: el mismo código entrena ambas variantes (2,0B dense frente a 10,9B totales con 3,3B activos), lo que facilita analizar curvas de pérdida, throughput y calidad por token activado en un entorno controlado.
- Generación de datos sintéticos: el script `synthetic.py` permite que un checkpoint intermedio genere texto de entrenamiento que se reincorpora al flujo, útil para investigar el autoentrenamiento y la degradación por datos sintéticos a escala de 2B.
- Docencia y formación práctica: el modelo cabe en una GPU de consumo de 24 GB y se cuantiza a Q4_K_M (~1,1 GB) o Q8_0 (~2,0 GB), lo que permite montar laboratorios de entrenamiento e inferencia con hardware asequible.
- Evaluación de despliegue en local: una vez entrenado y convertido a GGUF, puede servirse con llama.cpp u Ollama en portátiles, útil para probar latencias y calidad de cuantización en un modelo multimodal de tamano reducido.
- Base para ajuste fino multimodal: al partir de una arquitectura Llama estándar con módulos de modalidad acoplados, sirve como banco de pruebas para técnicas de alineación entre modalidades (proyección de embeddings, congelación selectiva de módulos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Entrenamiento: una única GPU de 24 GB según la model card; el checkpoint bf16 resultante ocupa aproximadamente 4 GB.
- VRAM de inferencia estimada: ~1,1 GB para Q4_K_M, ~2,0 GB para Q8_0 y ~4 GB para bf16 (solo pesos; el contexto de 8192 tokens y los módulos de visión y audio anaden overhead no cuantificado en la información disponible).
- GPU recomendadas: no especificadas para inferencia; para entrenamiento la referencia es una GPU de 24 GB (categoría RTX 3090/4090 o A10/A5000).
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB para entrenamiento y en configuraciones mucho menores para inferencia cuantizada.
- Opciones de despliegue: transformers, llama.cpp (conversión GGUF mediante `quantize.py`), y presumiblemente Ollama por compatibilidad GGUF; vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| MNAI Nyx 0.5 | 2,1B (2,0B texto) | 8192 | texto, imagen, audio (entrada y salida) | MIT | No preentrenados; el usuario entrena |
| MNAI Nyx 1 | 504,5B | no disponible | any-to-any (misma tecnología AIMYTOG) | no disponible en la ficha | No preentrenados; requiere 128x H100 |
| MNAI Nyx 1.2 | 2,21T | no disponible | any-to-any (misma tecnología AIMYTOG) | no disponible en la ficha | No preentrenados; requiere 512x H100 |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos de terceros comparables de la misma categoría (any-to-any de ~2B) que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene pesos entrenados: el modelo no es utilizable tal cual y requiere que el usuario ejecute el entrenamiento completo (unos 40.000 millones de tokens) antes de obtener un checkpoint funcional.
- Solo se declara soporte de inglés; no hay evidencia de capacidades multilingües.
- Al ser un modelo entrenado desde cero por terceros con datos web, hereda los sesgos de FineWeb y de Common Crawl, además de posibles contenidos tóxicos o de baja calidad no eliminados por los filtros descritos.
- Riesgo de alucinación no evaluado: no se han publicado benchmarks ni evaluaciones de fidelidad en la información disponible.
- La ventana de contexto de 8192 tokens limita tareas de contexto largo frente a modelos actuales con ventanas de 128K o superiores.
- La licencia MIT permite uso comercial, pero el usuario asume la responsabilidad sobre los datos de entrenamiento y sobre la calidad del checkpoint que produzca; la model card no documenta garantías ni evaluaciones de seguridad.
- La variante MoE (10,9B totales, 3,3B activos) entrena más lento por token y requiere ajustar el enrutamiento y el equilibrio de carga, según la propia model card.
- Los módulos de visión y audio son de tamano muy reducido (31M y 6M de parámetros), por lo que su capacidad efectiva para tareas multimodales complejas es incierta y no está evaluada.
- El pipeline de datos depende de servicios externos (Hugging Face Datasets para FineWeb/FineWeb-Edu) y del acceso a The Stack y peS2o para las mezclas por dominio, lo que puede introducir dependencias de disponibilidad y de licencias de los corpus de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MNAII/mnai-nyx-0.5
- Repositorio de Nyx 0.5: https://github.com/meowSamOPDZN/mnai-nyx-0-5
- Repositorio de Nyx 1: https://github.com/MeowSamOPDZN/mnai-nyx-1
- Repositorio de Nyx 1.2: https://github.com/MeowSamOPDZN/mnai-nyx-1-2
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
