# jgchaparro/Llama-Leonida-Small-GGUF

## Resumen

Leonida Small Base (GGUF) es un modelo de traducción automática experimental especializado en el par de idiomas griego moderno y tsakonio, una lengua griega en peligro de extinción que se habla en la costa de Laconia (Peloponeso). Lo desarrolla el usuario de Hugging Face jgchaparro como una variante reducida de su modelo Leonida, recortando el vocabulario de 149.248 a 32.276 tokens para eliminar aproximadamente un 12 % de los parámetros y facilitar su despliegue en entornos con recursos limitados.

El modelo se distribuye en formato GGUF (Q8_0) listo para llama.cpp y Ollama, con 7.243.993.152 parámetros en los metadatos del Hub y un tamaño de repositorio de 7,7 GB. Está construido sobre Llama 3.1 y entrenado para traducir en ambas direcciones (griego → tsakonio y tsakonio → griego), usando la ortografía Kostakis para el tsakonio y preservando palabras en alfabeto latino dentro de oraciones griegas.

Su relevancia radica en ser un caso práctico de adaptación de un LLM generalista a una lengua de bajos recursos mediante poda de vocabulario y ajuste ligero, manteniendo una calidad casi idéntica a la del modelo base completo (diferencia de 0,42 puntos en chrF++), y en hacer accesible la traducción de una lengua en riesgo de desaparición a través de infraestructura open source estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (decoder-only) |
| Parametros totales | 7.243.993.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (16-bit de referencia usado en evaluacion) |
| Idiomas soportados | Griego (el); pares de traduccion griego ↔ tsakonio |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | GGUF (safetensors del modelo base no listado en este repo) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura decoder-only de Llama 3.1 (base_model: jgchaparro/Llama-Leonida). La innovacion principal es la poda de vocabulario: se reduce el vocabulario de 149.248 a 32.276 tokens (reduciendo el numero de parametros en torno a un 12 %), y las palabras en alfabeto latino se deletrean con letras individuales, salvo las piezas necesarias para las instrucciones en ingles. Tras la poda, el modelo se entrena brevemente para copiar correctamente las palabras latinas en ese formato comprimido.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La evaluacion reportada se realizo sobre el modelo de 16 bits en GPU; el archivo Q8_0 produjo la misma traduccion que el modelo de 16 bits en 56 de 62 frases, sin perdida de puntuacion en las 40 frases de benchmark incluidas.

## Capacidades

- Traduccion automatica bidireccional griego moderno ↔ tsakonio.
- Preservacion de palabras en alfabeto latino dentro de texto griego (105 de 107 frases mantuvieron exactamente esas palabras; 2 mezclaron alfabetos dentro de una palabra).
- Generacion de texto conversacional siguiendo plantilla de chat.
- Formato GGUF compatible con endpoints y llama.cpp.
- Uso con decodificacion greedy recomendada por el autor.
- No se documentan capacidades de razonamiento general, codigo, matemáticas, vision ni tool calling.

## Casos de uso

- Digitalizacion y traduccion de material linguistico tsakonio: con chrF++ de 85,32 en tsakonio → griego, el modelo puede traducir corpus etnograficos, textos historicos o grabaciones transcritas a griego moderno para investigacion academica.
- Herramientas educativas para hablantes de tsakonio: permite generar versiones bilingues de materiales escolares o de divulgacion, que luego se revisan por hablantes nativos.
- Preservacion cultural en archivos y museos: traduccion asistida de carteles, toponimia o leyendas de patrimonio local del Peloponeso.
- Preprocesamiento en pipelines NLP de lenguas minoritarias: como traductor intermedio para alimentar datasets de entrenamiento en griego o para alinear corpus multilingues.
- Aplicaciones de traduccion offline: al ser GGUF Q8_0 (~7,7 GB), puede desplegarse con llama.cpp u Ollama en portatiles o equipos sin GPU, lo que permite traduccion local sin conexion.
- Prototipado de estudio linguistico comparativo: el modelo puede traducir listas de vocabulario o frases para analisis morfologico preliminar, siempre con revision humana posterior.

## Benchmarks y rendimiento

| Benchmark (600 traducciones) | Leonida | Leonida Small Base |
|---|---|---|
| chrF++, ambas direcciones | 84,73 | 84,31 |
| chrF++, griego → tsakonio | 83,65 | 83,37 |
| chrF++, tsakonio → griego | 85,89 | 85,32 |
| BLEU, ambas direcciones | 73,03 | 72,53 |
| TER, ambas direcciones (menor es mejor) | 15,55 | 15,92 |

La diferencia global es pequena pero estadisticamente real segun el autor: bootstrap emparejado con intervalo de confianza del 95 % de −0,80 a −0,03 chrF++. Las puntuaciones provienen del modelo en 16 bits sobre GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa aproximadamente 7,7 GB; la inferencia en GPU requiere alrededor de 8-10 GB de VRAM considerando el contexto, aunque no se reportan medidas exactas.
- GPU recomendadas: una RTX 3090/4090 (24 GB) holgada; una RTX 3060 de 12 GB podria estar justa pero viable segun la longitud de contexto. No se reportan datos para A100/H100.
- Cabe en GPU de consumo: si, en GPUs con 12 GB o mas en Q8_0; con cuantizaciones mas bajas (no listadas en el repo) cabria en 8 GB.
- Opciones de despliegue: llama.cpp y Ollama principalmente (formato GGUF con tokenizer embebido); no se listan archivos para vLLM o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia |
|---|---|---|---|---|
| Leonida Small Base (este) | 7,24 B | no disponible | Griego ↔ tsakonio | Llama 3.1 Community |
| jgchaparro/Llama-Leonida (base) | no disponible (mayor, vocabulario 149.248) | no disponible | Griego ↔ tsakonio | Llama 3.1 Community |
| Modelos de traduccion genericos (p. ej. NLLB-200) | 600M-54B segun variante | 512-1024 tokens en variantes conocidas | 200 idiomas, sin tsakonio especifico | CC-BY-NC en algunas variantes |

El modelo base original Leonida obtiene 84,73 chrF++ frente a 84,31 de esta version recortada. No hay otros modelos publicados en el Hub comparables para tsakonio en la informacion disponible.

## Limitaciones y advertencias

- El propio autor advierte de que es ligeramente menos preciso que Leonida, y recomienda usar el modelo completo para traducciones optimas.
- No sustituye a un hablante nativo: cualquier texto destinado a publicacion, docencia o rotulacion debe ser revisado por un hablante de tsakonio.
- Solo se evaluo texto en alfabeto griego y latino; otros sistemas de escritura no fueron probados.
- Es una lengua de bajos recursos: los sesgos y errores de traduccion en dominios especializados no se han caracterizado.
- Riesgo de alucinacion en generacion libre: el uso recomendado es estrictamente como traductor con plantilla de chat y decodificacion greedy.
- Licencia Llama 3.1 Community License y Acceptable Use Policy: restricciones en usos prohibidos y obligaciones de atribucion; revisar antes de uso comercial.
- No se debe usar el tokenizer.json de Leonida con este GGUF: el tokenizer esta embebido en el archivo.
- La ortografia tsakonia debe verificarse (Kostakis: τσ̑, σ̌, κ̔, ν̇, λ̣, ν̂, α̈) para evitar problemas de codificacion.

## Enlaces

- Hugging Face: https://huggingface.co/jgchaparro/Llama-Leonida-Small-GGUF
- Modelo base: https://huggingface.co/jgchaparro/Llama-Leonida
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
- Logo del proyecto: https://huggingface.co/jgchaparro/Llama-Leonida/resolve/main/logo.png
