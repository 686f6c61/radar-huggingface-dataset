# Bhima68/gemma-4-12B-heretic-thai-IQ4_XS-v2

## Resumen

Gemma 4 12B Heretic Thai IQ4_XS v2 es una cuantización GGUF del modelo `igorls/gemma-4-12B-it-qat-q4_0-unquantized-heretic`, publicada por el usuario Bhima68. Se trata de una variante del modelo Gemma 4 de 12B parámetros (11.907.350.576 parámetros según los safetensors del modelo base), afinada para el idioma tailandés mediante una matriz de importancia (imatrix) generada a partir de ficción en tailandés. El resultado es un archivo de 6,64 GB en cuantización IQ4_XS (4,45 bits por peso) pensado para ejecutarse en llama.cpp y derivados.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una cuantización de baja precisión con calibración específica para un idioma no inglés, una base "heretic" (presumiblemente con ajustes de alineamiento o censura relajados, aunque la model card no lo detalla) y un enfoque práctico de despliegue en CPU. El contexto recomendado por el autor es de 16.384 tokens, con caché KV cuantizada en Q8_0, y el modelo ha sido probado en LM Studio sobre CPU sin offload a GPU.

No obstante, la información publicada es muy escasa: no hay datos de benchmarks, no se detalla la composición del dataset de calibración más allá de "400 chunks de ficción tailandesa", y no se especifican las capacidades del modelo base más allá de su carácter conversacional. Esta ficha refleja fielmente lo disponible y marca como "no disponible" todo aquello que la model card no cubre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 12B; arquitectura transformer presumible, no confirmada en la model card) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (recomendado por el autor) |
| Tipos de cuantizacion | IQ4_XS (4,45 BPW); KV cache Q8_0 (recomendado) / Q4_0 (en LM Studio) |
| Idiomas soportados | tailandés (th); el modelo base podría soportar más, pero no se documenta |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Por el nombre y el tamaño (11,9B parámetros), se trata de una variante de Gemma 4 12B, pero no se confirma si es un transformer denso, un MoE o una arquitectura híbrida. El modelo base `igorls/gemma-4-12B-it-qat-q4_0-unquantized-heretic` incorpora en su nombre indicios de QAT (quantization-aware training) y de un proceso "heretic", pero la model card de esta cuantización no detalla en qué consiste ese ajuste ni qué datos de entrenamiento o alineamiento se emplearon.

La innovación técnica documentada es la calibración de la cuantización IQ4_XS mediante una imatrix construida con 400 chunks de ficción en tailandés (aproximadamente el 80% del archivo fuente). Este enfoque busca preservar mejor la calidad en tailandés que una cuantización genérica, al ponderar los pesos según su importancia para ese dominio lingüístico. No se documentan datos sobre RLHF, DPO, número de tokens de entrenamiento ni composición del dataset del modelo base.

## Capacidades

- Generación de texto conversacional en tailandés, según la etiqueta `conversational` y el idioma declarado.
- Cuantización optimizada para tailandés mediante imatrix de ficción, lo que debería mejorar la fidelidad en ese idioma frente a una cuantización estándar.
- Ejecución en llama.cpp y entornos compatibles (LM Studio, Ollama, etc.), con soporte de endpoints compatibles según los tags.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: solo se declara tailandés; el resto no está documentado.
- Capacidades especiales (modo thinking, visión, audio): no disponible (no documentado).

## Casos de uso

- Generación de ficción y narrativa en tailandés: la imatrix se construyó con ficción tailandesa, por lo que el modelo está calibrado para ese dominio y debería mantener mejor coherencia estilística en relatos, diálogos y descripciones.
- Asistente conversacional en tailandés sobre CPU: con 6,64 GB y ~4,3 tok/s en CPU (Iris Xe, 16 GB RAM), es viable para prototipos y entornos sin GPU.
- Procesamiento de documentos largos en tailandés: con 16.384 tokens de contexto, permite resumir o extraer información de artículos, informes o capítulos extensos.
- Traducción y adaptación de contenido hacia tailandés: útil para localización de textos donde se requiera un registro natural en ese idioma, aunque sin garantías de calidad fuera del dominio de ficción.
- Despliegue en estaciones de trabajo sin GPU dedicada: el formato GGUF y el bajo requisito de VRAM (inferencia en CPU) lo hacen adecuado para entornos con recursos limitados.
- Experimentación con modelos "heretic": para investigadores interesados en estudiar el comportamiento de variantes con alineamiento relajado, aunque la model card no detalla en qué consiste ese ajuste.
- Base para fine-tuning o cuantizaciones posteriores en tailandés: al ser un GGUF, no es directamente reentrenable, pero sirve como referencia de calidad para comparar cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento es la velocidad de inferencia reportada por el autor: aproximadamente 4,3 tokens por segundo en CPU únicamente (Intel Iris Xe, 16 GB de RAM), sin offload a GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB si se ejecuta en CPU (el autor probó con GPU offload de 0 capas). Para offload parcial o total en GPU, el archivo GGUF ocupa 6,64 GB, por lo que se necesitarían al menos ~7-8 GB de VRAM para cargarlo completo, más el espacio de la caché KV.
- GPU recomendadas: no disponibles en la model card; por tamaño, una RTX 3060 de 12 GB o superior podría alojar el modelo completo, pero no está verificado por el autor.
- ¿Cabe en GPU de consumo? Probablemente sí en tarjetas con 8 GB o más si se acepta offload parcial, pero no hay confirmación oficial.
- Opciones de despliegue: llama.cpp, LM Studio (probado por el autor), y por extensión cualquier frontend compatible con GGUF (Ollama, KoboldCpp, etc.). El tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: ~4,3 tok/s en CPU (Iris Xe, 16 GB RAM). No hay datos para GPU.
- Configuración recomendada por el autor: contexto 16.384, KV cache Q8_0 (o Q4_0 en LM Studio), GPU offload 0 capas, threads = núcleos físicos.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede señalar que el modelo base sin cuantizar (`igorls/gemma-4-12B-it-qat-q4_0-unquantized-heretic`) sería la referencia directa, pero no se dispone de sus especificaciones ni benchmarks. Cualquier comparación con otras cuantizaciones IQ4_XS de Gemma 4 12B requeriría datos que no están en la model card.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Bhima68/gemma-4-12B-heretic-thai-IQ4_XS-v2 | 11,9B | 16.384 (recomendado) | Apache 2.0 | GGUF IQ4_XS |
| Modelo base (igorls/gemma-4-12B-it-qat-q4_0-unquantized-heretic) | no disponible | no disponible | no disponible | no disponible |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card es extremadamente escueta: no hay información sobre sesgos, datos de entrenamiento, alineamiento ni evaluación de calidad.
- El término "heretic" en el nombre del modelo base sugiere una relajación de los mecanismos de rechazo o censura, pero no se documenta su alcance; esto puede implicar respuestas menos filtradas y mayor riesgo en producción.
- Riesgo de alucinación: no evaluado; al ser una cuantización de 4,45 BPW, puede degradar ligeramente la fidelidad respecto al modelo original, especialmente fuera del dominio de calibración (ficción tailandesa).
- La imatrix se calibró con ficción tailandesa, lo que puede sesgar la calidad hacia ese registro y penalizar otros dominios (técnico, jurídico, conversacional formal).
- El contexto recomendado es de 16.384 tokens, inferior al que podría soportar el modelo base; superarlo no está garantizado.
- Solo se declara soporte de tailandés; el rendimiento en otros idiomas no está documentado y podría ser deficiente.
- Licencia Apache 2.0 permite uso comercial, pero al ser una cuantización de un modelo base de procedencia no verificada, conviene revisar la licencia y condiciones del modelo original antes de usarlo en producción.
- El rendimiento en CPU (~4,3 tok/s) es bajo para aplicaciones interactivas en tiempo real; se recomienda GPU para cargas de producción.
- No hay garantías de soporte de tool calling ni de razonamiento multi-paso, lo que limita su uso en pipelines de agentes.

## Enlaces

- [Hugging Face: Bhima68/gemma-4-12B-heretic-thai-IQ4_XS-v2](https://huggingface.co/Bhima68/gemma-4-12B-heretic-thai-IQ4_XS-v2)
- [Modelo base: igorls/gemma-4-12B-it-qat-q4_0-unquantized-heretic](https://huggingface.co/igorls/gemma-4-12B-it-qat-q4_0-unquantized-heretic)
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
