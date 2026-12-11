# Lucasgitguy-co/Ultimate-OCR-4-Autocorrect

## Resumen

Ultimate-OCR-4-Autocorrect es un modelo de vision-lenguaje especializado en lectura de escritura manual (OCR de caligrafía) que, en una sola pasada, devuelve el texto transcrito con la ortografía, la gramática y la puntuación corregidas, y con las frases torpes suavizadas. Lo desarrolla Lucasgitguy-co como un fine-tuning de su propio Ultimate-OCR-4, del que hereda la capacidad de lectura de imágenes y el mismo formato de prompt, de modo que los scripts existentes siguen funcionando sin cambios. La propuesta diferencial es eliminar la necesidad de encadenar un OCR y un modelo de lenguaje corrector en un pipeline en cascada.

El modelo parte de una base Qwen3.5 (tag `qwen3_5`) y se ajusta mediante LoRA de rango 16 sobre las capas de lenguaje, posteriormente fusionada en los pesos. Cuenta con 852.985.920 parámetros totales (aproximadamente 0,85 mil millones) y un repositorio de 1,7 GB en formato safetensors. Está pensado para fragmentos de pocas líneas hasta un párrafo completo de notas manuscritas, no para páginas enteras.

Su relevancia actual radica en que demuestra que un modelo pequeño y de licencia Apache 2.0 puede superar a una cascada OCR + LLM de 9 mil millones de parámetros en métricas de calidad de corrección (chrF 90,5 frente a 88,6) y reducir la tasa de alteración de números (7,4 % frente a 9,1 %), con un coste de inferencia mucho menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text basada en Qwen3.5 (tag `qwen3_5`), con adaptadores LoRA de rango 16 fusionados en las capas de lenguaje |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; existen repositorios GGUF, MLX y OpenVINO que implican cuantizaciones estándar de esos formatos |
| Idiomas soportados | no disponible (los datasets de entrenamiento son de escritura manuscrita en inglés: GNHK, IAM y FUNSD) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (original); GGUF, MLX y OpenVINO en repositorios derivados |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Ultimate-OCR-4, que a su vez se apoya en una arquitectura Qwen3.5 multimodal de tipo image-text-to-text. El ajuste consistió en un LoRA de rango 16 aplicado sobre las capas de lenguaje, entrenado en una única pasada sobre 4.850 ejemplos y fusionado después en los pesos base. El pipeline de Hugging Face es `image-text-to-text` y la entrada es una imagen de texto manuscrito junto con un prompt, devolviendo texto corregido.

Los datos de entrenamiento combinan tres fuentes: 1.329 bloques GNHK de 2 a 4 líneas manuscritas consecutivas (cada uno visto dos veces), 980 párrafos manuscritos de IAM y 1.212 campos de formulario FUNSD con sus etiquetas intactas (un cuarto de la mezcla). Las referencias de corrección las generó Qwen3.5-9B en modo greedy con un prompt fijo que exigía corregir ortografía, gramática y puntuación, reformular frases torpes conservando el significado, el orden de frases, nombres, números, fechas y códigos, y mantener ítems de lista y encabezados en líneas propias. Cada reescritura se validaba con tres reglas: ningún número podía cambiar, ninguna palabra capitalizada en medio de línea podía desaparecer y la longitud debía quedar entre el 60 % y el 150 % del original. De 2.659 textos, 2.461 conservaron la reescritura completa, 34 solo la corrección ortográfica y 164 quedaron sin cambios. El entrenamiento se ejecutó en una única GPU Modal A10G.

## Capacidades

- Lectura de escritura manual (OCR de caligrafía) en imágenes de notas, con salida de texto.
- Corrección ortográfica, gramatical y de puntuación en la misma pasada que la lectura.
- Reformulación de frases torpes o rotas conservando el significado original.
- Preservación explícita de nombres, números, fechas y códigos durante la corrección.
- Mantenimiento del orden de las frases y de la estructura de listas y encabezados en líneas separadas.
- Procesamiento de campos de formulario impresos sin alterar su contenido (3,34 % CER en los 200 campos FUNSD de prueba).
- Compatibilidad de prompt con Ultimate-OCR-4, lo que permite reutilizar scripts existentes.
- Capacidad de tool calling, agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el entrenamiento se limita a manuscritos en inglés.
- Modo thinking, visión general o audio: no disponible.

## Casos de uso

- Digitalización de notas de reunión manuscritas: el modelo lee un bloque de pocas líneas y devuelve el texto ya corregido, listo para pegar en un acta o en un gestor de tareas, sin necesidad de una segunda pasada de corrección.
- Procesamiento de apuntes de estudiantes: al corregir ortografía y gramática en la misma pasada, los cuadernos manuscritos se convierten en material de estudio limpio y legible, manteniendo la estructura de listas y encabezados.
- Archivado de formularios y documentos administrativos: con el 3,34 % CER en campos FUNSD, es adecuado para extraer fechas, códigos y nombres de campos impresos sin alterarlos, integrándose en flujos de captura documental.
- Transcripción de diarios o correspondencia personal: la preservación de nombres y números permite conservar datos biográficos y fechas exactas mientras se normaliza la redacción.
- Preprocesado para pipelines de NLP: al entregar texto ya puntuado y gramaticalmente coherente, reduce el trabajo de limpieza previo en tareas posteriores de análisis de sentimiento, extracción de entidades o resumen.
- Sustitución de cascadas OCR + LLM en producción: un único modelo de 0,85 mil millones de parámetros reemplaza a un lector más un corrector de 9 mil millones, con menor latencia y menor coste de GPU, manteniendo o mejorando la calidad (chrF 90,5 frente a 88,6 de la cascada).
- Aplicaciones móviles o de borde: la existencia de repositorios GGUF, MLX y OpenVINO sugiere despliegue en dispositivos con recursos limitados para escanear notas sobre la marcha.

## Benchmarks y rendimiento

Conjunto de prueba: 200 bloques de las páginas de test de GNHK y 150 párrafos IAM que contienen líneas del split de test de IAM (escritores no presentes en entrenamiento). La referencia es la versión corregida por Qwen3.5-9B del transcrito humano. chrF va de 0 a 100, mayor es mejor.

| Sistema | chrF vs referencia corregida | chrF vs transcrito original | Tasa de discrepancia numérica |
|---|---:|---:|---:|
| Ultimate-OCR-4, sin corrección | 85,6 | 87,7 | 9,1 % |
| Cascada: Ultimate-OCR-4 + Qwen3.5-9B | 88,6 | 84,0 | 9,1 % |
| Ultimate-OCR-4-Autocorrect | 90,5 | 88,6 | 7,4 % |

| Subconjunto | Sin corrección | Cascada | Autocorrect |
|---|---:|---:|---:|
| Bloques GNHK (200), chrF vs referencia corregida | 80,3 | 84,6 | 85,5 |
| Párrafos IAM (150), chrF vs referencia corregida | 87,3 | 89,9 | 92,1 |

La tasa de discrepancia numérica mide la proporción de textos de prueba en los que los números de la salida difieren de los del transcrito. El criterio de publicación fijado antes del entrenamiento exigía un chrF al menos igual al de la cascada y una tasa de discrepancia numérica no superior; ambos se cumplieron. En campos impresos FUNSD, el modelo deja el texto intacto con 3,34 % CER (Ultimate-OCR-4: 3,49 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 852.985.920 parámetros, en fp16 serían aproximadamente 1,7 GB de pesos; en cuantizaciones de 8 y 4 bits, del orden de 0,9 GB y 0,5 GB respectivamente, más el coste del codificador visual y de activaciones.
- GPU recomendadas: el entrenamiento se realizó en una Modal A10G (24 GB), lo que indica que la inferencia cabe holgadamente en GPUs de gama media y profesional.
- Cabe en GPU de consumo: sí, por tamaño; los repositorios GGUF, MLX y OpenVINO apuntan a despliegue en equipos de consumo e incluso en Apple Silicon y dispositivos Intel.
- Opciones de despliegue: transformers (versión 5.25.0 según las instrucciones), llama.cpp vía GGUF, MLX para Apple Silicon, OpenVINO, y el script `mirage_ocr.py` del autor con backend transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | chrF vs referencia corregida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ultimate-OCR-4-Autocorrect | 852.985.920 | no disponible | 90,5 | Apache 2.0 | Hugging Face (safetensors, GGUF, MLX, OpenVINO) |
| Ultimate-OCR-4 (lector literal) | no disponible | no disponible | 85,6 | Apache 2.0 | Hugging Face |
| Cascada Ultimate-OCR-4 + Qwen3.5-9B | ~9 mil millones (corrector) + lector | no disponible | 88,6 | Apache 2.0 | Hugging Face |

La comparación principal es interna al ecosistema del autor: el modelo supera tanto al lector literal como a la cascada con un corrector de 9 mil millones de parámetros, con menor tasa de alteración numérica. No se dispone de datos de benchmarks frente a otros sistemas OCR comerciales o de código abierto (Tesseract, TrOCR, Donut, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Sigue fallando en caligrafía difícil: una lectura errónea puede convertirse en una palabra incorrecta pero confiada (por ejemplo, "Took part in the show and told" en lugar de "Took part in show and tell", o leer "11/17" como "1/17").
- Corrige menos errores individuales que la cascada: de las palabras que Qwen3.5-9B cambió en los transcritos verdaderos, la cascada también las cambió en el 86 % de los casos y Autocorrect en el 62 %; compensa con una lectura mejor y menos cambios sobre lo que ya era correcto.
- Las referencias de evaluación las generó Qwen3.5-9B, que favorece su propia redacción, por lo que las métricas miden también la cercanía al estilo de Qwen; conviene contrastar con la columna frente al transcrito original.
- Está entrenado sobre bloques y párrafos de notas manuscritas; funciona mejor en recortes de pocas líneas hasta un párrafo, no en páginas completas.
- En campos de formulario impresos deja el texto sin tocar, por lo que no debe esperarse normalización lingüística en ese tipo de entrada.
- El idioma de entrenamiento es el inglés; no hay datos sobre rendimiento en castellano u otros idiomas.
- El dataset IAM es solo para investigación no comercial y no se redistribuye; aunque el modelo se publica con Apache 2.0, conviene revisar el NOTICE para el uso comercial derivado de los datos de entrenamiento.
- No se han publicado datos sobre sesgos, contexto máximo ni comportamiento en dominios distintos de la escritura manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect
- Modelo base Ultimate-OCR-4: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4
- Versión GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-GGUF
- Versión MLX: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-MLX
- Versión OpenVINO: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-OpenVINO
- Qwen3.5-9B (generador de las referencias de corrección): https://huggingface.co/Qwen/Qwen3.5-9B
- Código, scripts de entrenamiento y evaluación: https://github.com/Gitguy268/ultimate-ocr-v4
- Dataset GNHK: https://huggingface.co/datasets/radhakrishnadeshpande/gnhk-pagelevel
- Dataset IAM paragraph: https://huggingface.co/datasets/vklinhhh/iam_paragraph
- Dataset FUNSD: https://huggingface.co/datasets/nielsr/funsd
