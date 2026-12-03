# Acapellas/BS-RoFormer-SW-6stem-ckpt

## Resumen

BS-RoFormer SW (6-stem) es un modelo de separación de fuentes musicales (music source separation) basado en la arquitectura BS-RoFormer, un transformer con atención por bandas espectrales diseñado específicamente para descomponer una mezcla musical en sus pistas constituyentes. El checkpoint original fue desarrollado por el usuario `jarredou` y esta réplica no modificada la mantiene el usuario Acapellas para que el proyecto Trainspotting Suite pueda fijar una copia estable tras la eliminación de la cuenta original en Hugging Face. El modelo separa la mezcla en seis stems: bajo, batería, otros, voces, guitarra y piano, a 44,1 kHz en estéreo.

El modelo resuelve el problema clásico de separación de stems con una calidad que lo sitúa en el estado del arte de la familia RoFormer, y su interés actual radica en la disponibilidad de una conversión a GGUF (q8_0) que permite ejecutarlo sin la pila de Python de machine learning, mediante BSRoformer.cpp en CPU, CUDA, Vulkan o Metal. Con aproximadamente 175 millones de parámetros y un peso de repositorio de 0,9 GB, es un modelo ligero y desplegable en hardware de consumo.

La relevancia práctica es doble: por un lado, ofrece una alternativa reproducible y verificable (hashes SHA256 publicados) a un checkpoint que había quedado huérfano; por otro lado, la conversión GGUF con cuantización mixta reduce la fricción de despliegue en entornos sin GPU dedicada o en aplicaciones de escritorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BS-RoFormer (transformer con atención por bandas espectrales) |
| Parámetros totales | 174.660.405 (~175 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, opera sobre segmentos de audio) |
| Tipos de cuantización | GGUF q8_0 con normas, sesgos y proyecciones `band_split` en F32 (cuantización mixta) |
| Idiomas soportados | no aplica (modelo de audio; no procesa texto) |
| Licencia | unknown (el upstream no declara licencia) |
| Formato de pesos | `.ckpt` (PyTorch), `.yaml` (configuración), GGUF (q8_0) |
| Frecuencia de muestreo | 44,1 kHz, estéreo |
| Número de stems | 6 (bass, drums, other, vocals, guitar, piano) |
| Tamaño del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

BS-RoFormer es una variante de la familia RoFormer adaptada a separación de fuentes musicales. La innovación central es la atención por bandas espectrales (band-split), que divide el espectrograma en bandas de frecuencia y aplica atención dentro y entre bandas, lo que permite modelar dependencias armónicas y temporales de cada instrumento de forma más eficiente que un transformer sobre el espectrograma completo. El modelo opera sobre audio estéreo a 44,1 kHz y produce seis salidas independientes correspondientes a los stems definidos en el fichero de configuración `BS-Rofo-SW-Fixed.yaml`.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino por preferencias, ya que la model card es únicamente un espejo y no documenta el proceso de entrenamiento del autor original. La conversión a GGUF se realizó con `scripts/convert_to_gguf.py --arch bs --dtype q8_0` del proyecto BSRoformer.cpp, manteniendo en F32 las normas, los sesgos y las proyecciones `band_split` porque sus anchos no están alineados a bloques q8_0. El GGUF resultante pesa 188.130.912 bytes frente a los 699.412.152 bytes del checkpoint original.

## Capacidades

- Separación de audio musical en seis stems: bajo, batería, otros, voces, guitarra y piano.
- Procesamiento de audio estéreo a 44,1 kHz.
- Inferencia sin pila de Python ML mediante BSRoformer.cpp en CPU, CUDA, Vulkan o Metal.
- Salida verificada: los stems reconstruyen la mezcla original con correlación 0,9997 y residuo de −38,9 dB.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de texto: la entrada y salida son audio.
- No dispone de modo thinking, visión ni audio de entrada en sentido conversacional.

## Casos de uso

- Producción musical y remezclas: extraer la pista vocal o la batería de una mezcla para remezclar, samplear o crear versiones instrumentales, aprovechando la separación en seis stems y la calidad de reconstrucción verificada.
- Karaoke y versiones instrumentales: aislar la pista de voces y generar la mezcla sin ella, con la ventaja de disponer también de stems de guitarra y piano para ediciones más finas.
- Educación musical y análisis: separar individualmente cada instrumento para estudiar arreglos, transcribir partes o analizar la mezcla por secciones, gracias a la salida de seis stems independientes.
- Aplicaciones de escritorio sin GPU: desplegar la separación dentro de una aplicación local usando el GGUF q8_0 con BSRoformer.cpp en CPU o Metal, sin necesidad de instalar PyTorch ni CUDA.
- Archivado y restauración de grabaciones: separar stems de grabaciones antiguas para limpiar ruido por pista o reequilibrar la mezcla antes de remasterizar.
- Investigación en separación de fuentes: usar el checkpoint como referencia reproducible (hashes SHA256 publicados) en experimentos comparativos o como base para ajuste fino, dado su tamaño manejable (~175 M de parámetros).
- Integración en pipelines de audio automatizados: procesar lotes de canciones en servidores con CUDA o Vulkan usando una única conversión GGUF, sin dependencias de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento medido que aporta la model card es una prueba en Apple Silicon: un fragmento estéreo de 12 segundos se separó en 2,75 segundos sobre Metal, con los seis stems devueltos y una correlación de reconstrucción de 0,9997 (residuo de −38,9 dB).

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF q8_0 ocupa 188 MB en disco; en memoria, con overhead de runtime, se estima por debajo de 1 GB, aunque no se especifica en la información disponible.
- GPU recomendadas: cualquier GPU con soporte CUDA, Vulkan o Metal; no se detallan modelos concretos.
- Cabe en GPU de consumo: sí, por el tamaño reducido del modelo (~175 M de parámetros y 188 MB en q8_0), aunque no se enumeran modelos concretos.
- Opciones de despliegue: BSRoformer.cpp (CPU, CUDA, Vulkan, Metal); el checkpoint `.ckpt` requiere una pila de PyTorch no especificada en la model card.
- Latencia y throughput: 12 s de audio separados en 2,75 s sobre Metal en Apple Silicon (medición del autor); no hay datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Stems | Contexto / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BS-RoFormer SW 6-stem (este) | ~175 M | 6 | audio 44,1 kHz estéreo; ckpt + GGUF | unknown | Hugging Face (espejo) |
| Demucs (htdemucs) | no disponible en la información | 4 | audio; pesos PyTorch | MIT (según conocimiento general, no verificado aquí) | amplia |
| Spleeter | no disponible en la información | 2 o 4 | audio; TensorFlow | MIT (según conocimiento general, no verificado aquí) | amplia |

No se dispone de datos de benchmarks comparativos en la información proporcionada. La comparativa se limita a parámetros, número de stems y disponibilidad; los datos de licencia de los modelos alternativos no están verificados en esta ficha.

## Limitaciones y advertencias

- Licencia desconocida: el upstream no declara licencia y este espejo no concede derechos adicionales; el uso comercial requiere contactar con el autor original, lo que supone un riesgo legal relevante para producción.
- El GGUF no incluye los nombres de los stems, solo `num_stems = 6`; el llamador debe respetar el orden bass, drums, other, vocals, guitar, piano o los stems se etiquetarán de forma incorrecta.
- El autor original eliminó su cuenta de Hugging Face; no hay garantía de mantenimiento, soporte ni correcciones por parte del desarrollador.
- Riesgo de artefactos de separación en pasajes con instrumentos solapados espectralmente (por ejemplo, guitarra y piano), aunque no se documentan tasas de error concretas.
- No hay información sobre sesgos del dataset de entrenamiento ni sobre su composición, lo que impide evaluar sesgos por género musical o instrumentación.
- El modelo no procesa texto ni idiomas; cualquier expectativa de uso conversacional es inaplicable.
- La cuantización q8_0 con capas F32 mixtas puede introducir diferencias numéricas frente al checkpoint original; no se publican métricas de degradación por cuantización.
- No se especifican requisitos de memoria ni latencia para CPU, CUDA o Vulkan; solo hay una medición en Metal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Acapellas/BS-RoFormer-SW-6stem-ckpt
- Checkpoint original (espejo referenciado): https://huggingface.co/enerjazzer/BS-ROFO-SW-Fixed
- Runtime BSRoformer.cpp: https://github.com/chenmozhijin/BSRoformer.cpp
- Trainspotting Suite: https://github.com/remy-st/trainspotting-suite
