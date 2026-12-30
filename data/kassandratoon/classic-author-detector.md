# KassandraToon/classic-author-detector

## Resumen

Classic Author Detector es un modelo educativo de atribución de autoría desarrollado por KassandraToon (usuario de Hugging Face vinculado al repositorio GitHub Kassandra1991). No es un clasificador neuronal convencional: el artefacto contiene tres pequeños modelos de lenguaje de arquitectura GPT entrenados desde cero, uno por autor (Charles Dickens, Jane Austen y Arthur Conan Doyle), y la predicción se obtiene comparando la perplejidad (loss de next-token) de cada modelo sobre el pasaje de entrada. El autor ganador es el modelo que encuentra el texto menos sorprendente.

Cada uno de los tres modelos tiene 250.624 parámetros (751.872 en total), con 3 bloques transformer pre-norm, 4 cabezas de atención, dimensión de embedding 64, capa feed-forward GELU de anchura 256 y una ventana de contexto de solo 32 tokens. El tokenizador es un BPE a nivel de byte compartido de 768 tokens, aprendido únicamente con el texto de entrenamiento.

Su relevancia es puramente didáctica: demuestra de forma reproducible cómo funcionan el tokenizado, el entrenamiento de transformers diminutos y la atribución estilométrica por pérdida de lenguaje, todo entrenable en un portátil con CPU en aproximadamente un minuto. No está pensado para uso forense, legal ni de producción real.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (3 variantes GPT, una por autor), pre-norm, 3 bloques, 4 cabezas de atención |
| Parametros totales | 751.872 (250.624 por cada uno de los tres modelos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 tokens por ventana; el pasaje se trocea en ventanas consecutivas |
| Tipos de cuantizacion | No disponible; los pesos se almacenan en float32 |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (claves con prefijos `dickens.`, `austen.`, `doyle.`) |

Componentes adicionales del repositorio: `config.json` (nombres de autor, arquitectura y longitudes de pasaje), `tokenizer.json` (512 merges BPE aprendidos codificados como pares de bytes en hexadecimal), `calibration.json` (offsets de calibración), `inference.py` (normalización, tokenizador, modelo e interfaz CLI) y `requirements.txt` (PyTorch, safetensors y NumPy).

## Arquitectura y entrenamiento

El modelo combina tres transformers decoder-only idénticos en tamaño que se entrenan de forma independiente mediante predicción de siguiente token desde cero. Cada uno usa embeddings posicionales aprendidos, y su salida se evalúa promediando el loss sobre todos los tokens posteriores al primero, tras trocear el pasaje en ventanas consecutivas de 32 tokens. La predicción final compara esos tres losses y añade un offset fijo de calibración por modelo: Dickens −0,027, Austen −0,021 y Doyle +0,047. Estos offsets se ajustaron con 200 pasajes por libro de calibración y se conservaron porque la validación cruzada de 5 pliegues dentro de esos libros mejoró la precisión del 81,5 % al 82,2 %.

El entrenamiento usó 451.365 tokens por autor, tomados de la parte inicial de tres libros por autor de Project Gutenberg (Dominio público): Dickens (Great Expectations, Oliver Twist, David Copperfield), Austen (Emma, Sense and Sensibility, Mansfield Park) y Doyle (The Adventures of Sherlock Holmes, The Memoirs of Sherlock Holmes, The White Company). Cada libro pertenece a un único split; se eliminaron front matter, texto de licencia, encabezados de capítulo y pies de figura, y se normalizaron comillas, guiones, acentos y espaciado de forma idéntica en entrenamiento e inferencia. Los tres modelos parten de los mismos pesos iniciales y se entrenaron con AdamW durante 2.000 pasos, batches de 32 ventanas, learning rate 0,005 y semilla 42.

## Capacidades

- Atribución de autoría entre tres autores concretos (Charles Dickens, Jane Austen, Arthur Conan Doyle) mediante comparación de perplexidad (loss medio de next-token) de tres modelos de lenguaje pequeños.
- Evaluación sobre pasajes largos: exige aproximadamente 100 palabras o más (200 tokens); rechaza entradas inferiores a 20 tokens.
- Calibración opcional mediante offsets por modelo; la CLI ofrece el flag `--no-calibration` para desactivarla.
- Ejecución en CPU sin GPU y sin dependencia de la librería `transformers` (código PyTorch propio).
- Interfaz de línea de comandos (`inference.py`) y API Python (`AuthorDetector.predict`), que devuelve el nombre del autor y los losses de los tres modelos.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- No dispone de respuesta "ninguno de estos": siempre asigna uno de los tres autores.
- Capacidad multilingüe limitada al inglés; los textos son ficción inglesa del siglo XIX.

## Casos de uso

- Demostración docente de estilometría: en una asignatura de procesamiento de lenguaje natural, mostrar cómo un modelo de lenguaje puede servir de clasificador zero-shot comparando pérdidas de next-token sobre fragmentos de Austen, Dickens y Doyle.
- Enseñanza del tokenizado BPE a nivel de byte: el repositorio incluye el tokenizador de 768 tokens con los 512 merges en claro, lo que permite inspeccionar y reproducir paso a paso el proceso de construcción del vocabulario.
- Experimentos de aula con literatura del siglo XIX: los alumnos pueden pasar pasajes de Pride and Prejudice, Great Expectations o The Hound of the Baskervilles y observar los losses por modelo y el efecto de los offsets de calibración.
- Reproducción de investigación: con el código de entrenamiento en GitHub y datos públicos de Project Gutenberg, es posible replicar el entrenamiento completo en unos minutos en CPU y modificar hiperparámetros (tamaño de contexto, vocabulario, número de pasos) para estudiar su impacto.
- Análisis estilométrico exploratorio: investigar qué señales léxicas y estructurales capturan modelos de 250.624 parámetros para distinguir estilos narrativos, comparando el loss no calibrado con el calibrado.
- Práctica de evaluación honesta: el autor publica explícitamente la partición train/calibration/test por libros completos, lo que sirve de ejemplo sobre cómo evitar fugas de datos en tareas de atribución de autoría (un libro nunca aparece en dos splits).
- Validación de pipelines ligeros de inferencia: ejecutar el detector en un portátil sin GPU mediante `hf download` y `inference.py`, sirviendo de plantilla para desplegar modelos propietarios en PyTorch puro sin `transformers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La evaluación propia publicada en la model card indica que alrededor de cuatro de cada cinco pasajes (≈82,2 % calibrado tras validación cruzada de 5 pliegues) se atribuyen correctamente cuando el texto procede realmente de uno de los tres autores, frente a un 33,3 % de acierto por azar aleatorio con tres clases.

| Metrica | Valor | Fuente |
|---|---|---|
| Precisión (calibrada) | 82,2 % | Validación cruzada de 5 pliegues en libros de calibración |
| Precisión (sin calibrar) | 81,5 % | Validación cruzada de 5 pliegues en libros de calibración |
| Azar aleatorio | 33,3 % | Tres clases equiprobables |
| Evaluación en libros de test | No disponible en detalle | La model card menciona 100 pasajes de 200 tokens por libro de test, pero el texto disponible se corta antes de mostrar la tabla completa |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 10 MB para los 751.872 parámetros en float32 (3 × 250.624 × 4 bytes ≈ 3 MB), más el overhead de PyTorch y el tokenizador BPE de 768 tokens.
- GPU recomendadas: no se requiere GPU; el modelo está diseñado para ejecutarse en CPU. Funciona en cualquier GPU (RTX 4090, A100, H100, etc.) pero no aprovecha la aceleración de hardware dado su tamaño y contexto de 32 tokens.
- Cabe sobradamente en cualquier consumer GPU y en CPU de portátil; el propio autor indica que el entrenamiento completo tarda aproximadamente un minuto en CPU de portátil.
- Opciones de despliegue: no está soportado por vLLM, llama.cpp, Ollama ni TGI porque no usa `transformers` ni GGUF. El despliegue es mediante `hf download KassandraToon/classic-author-detector --local-dir classic-author-detector`, `pip install -r requirements.txt` y `python inference.py` o la clase `AuthorDetector` de `inference.py`.
- Latencia y throughput: no disponibles de forma explícita; por el tamaño (250.624 parámetros por modelo, ventana de 32 tokens), la inferencia en CPU debe ser del orden de milisegundos por pasaje de 200 tokens, pero no se han publicado medidas.

## Comparativa con modelos similares

No se han encontrado en la información proporcionada modelos comparables específicos de atribución de autoría para estos tres autores con esta arquitectura y tamaño. Como referencias de categoría general se pueden citar los clasificadores ligeros de estilometría (por ejemplo, implementaciones basadas en TF-IDF con regresión logística), pero no hay datos de benchmark comparables en el material disponible para establecer una comparación cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| KassandraToon/classic-author-detector | 751.872 (3 × 250.624) | 32 tokens por ventana | MIT | Hugging Face (repo) | ≈82,2 % en atribución entre 3 autores |
| Clasificadores estilométricos clásicos (TF-IDF + regresión) | No disponible | No aplica | Variable | No disponible | No disponible |
| Modelos de atribución de autoría neuronales de la literatura académica | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No hay respuesta "ninguno de estos": el modelo siempre asigna el pasaje a Dickens, Austen o Doyle aunque el texto sea de otro autor o generado artificialmente.
- Precisión limitada (≈82,2 % calibrado), insuficiente para cualquier uso forense, legal, académico serio o de control de plagio.
- La model card excluye explícitamente disputas reales de autoría, comprobaciones de plagio, uso forense o legal y la identificación de personas vivas.
- Contexto extremadamente corto (32 tokens por ventana): la evaluación se hace troceando el pasaje, por lo que depende de que la longitud sea suficiente (al menos 20 tokens, aconsejado 200 tokens o ~100 palabras).
- Solo reconoce inglés y literatura del siglo XIX de tres autores concretos; no generaliza a otros autores, géneros o épocas.
- No se carga mediante `transformers`; requiere código PyTorch propio, safetensors y NumPy, y la librería `huggingface_hub` para la descarga.
- Los pesos se almacenan en float32 sin versiones cuantizadas publicadas.
- El riesgo de alucinación en el sentido habitual no aplica a un clasificador, pero sí el riesgo de falsos positivos y sesgos por incompatibilidad estilística con textos modernos o no nativos.
- Sesgos potenciales: al entrenarse solo con tres libros por autor, cada modelo puede memorizar vocabulario y nombres específicos de esas obras (p. ej. personajes de Great Expectations o Sherlock Holmes) en lugar de aprender estilo generalizable.
- El autor advierte de que las precisiones publicadas corresponden a libros completos mantenidos fuera de entrenamiento, pero la model card disponible se interrumpe antes de mostrar la tabla completa de resultados en libros de test, por lo que la cifra final de rendimiento en test no puede verificarse en esta fuente.
- Licencia MIT, por lo que el uso comercial está permitido a nivel legal, aunque el modelo no tiene calidad para uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/KassandraToon/classic-author-detector
- Repositorio GitHub con código de entrenamiento y experimentos: https://github.com/Kassandra1991/Tokenisation
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Project Gutenberg (fuente de los textos de dominio público):
  - Great Expectations: https://www.gutenberg.org/ebooks/1400
  - Oliver Twist: https://www.gutenberg.org/ebooks/730
  - David Copperfield: https://www.gutenberg.org/ebooks/766
  - Bleak House: https://www.gutenberg.org/ebooks/1023
  - A Tale of Two Cities: https://www.gutenberg.org/ebooks/98
  - Hard Times: https://www.gutenberg.org/ebooks/786
  - Emma: https://www.gutenberg.org/ebooks/158
  - Sense and Sensibility: https://www.gutenberg.org/ebooks/161
  - Mansfield Park: https://www.gutenberg.org/ebooks/141
  - Northanger Abbey: https://www.gutenberg.org/ebooks/121
  - Pride and Prejudice: https://www.gutenberg.org/ebooks/1342
  - Persuasion: https://www.gutenberg.org/ebooks/105
  - The Adventures of Sherlock Holmes: https://www.gutenberg.org/ebooks/1661
  - The Memoirs of Sherlock Holmes: https://www.gutenberg.org/ebooks/834
  - The White Company: https://www.gutenberg.org/ebooks/903
  - The Sign of the Four: https://www.gutenberg.org/ebooks/2097
  - The Hound of the Baskervilles: https://www.gutenberg.org/ebooks/2852
  - The Lost World: https://www.gutenberg.org/ebooks/139
