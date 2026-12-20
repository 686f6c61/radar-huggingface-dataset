# glassbox/gpt-alpha-bg-restorer-multistyle

## Resumen

`gpt-alpha-bg-restorer-multistyle` es un modelo GPT a nivel de caracter de 4,74 millones de parámetros desarrollado por glassbox, entrenado desde cero (sin inicialización a partir de pesos preentrenados) para una tarea muy concreta: convertir a cirílico búlgaro el texto que los usuarios escriben con teclado latino, el fenómeno conocido como shlyokavitsa. A diferencia de su predecesor `gpt-alpha-bg-restorer`, que asumía una única romanización fija, este modelo admite varias grafías por letra (dígitos que sustituyen letras como `4` por ч o `6` por ш, `q` por я, y otras variantes de `j`, `w`, `x`, `y`, `u`, `c`) y preserva sin tocar los números y las palabras en alfabeto latino como `iphone 15`.

La arquitectura es un transformer decoder-only pequeño (256 dimensiones de embedding, 8 cabezas, 6 capas, ventana de bloque de 348 caracteres) con RoPE, RMSNorm, SwiGLU, residuos planos y embedding y cabeza de salida atados. El vocabulario consta de 70 caracteres: los 60 del modelo anterior más los diez dígitos, de modo que los identificadores de caracteres previos permanecen inalterados. Se entrenó sobre frases contiguas de 1 a 8 palabras extraídas de un corpus de libros en búlgaro, romanizadas con un estilo de grafía muestreado por frase y con números y palabras latinas inyectados.

Su relevancia es práctica y acotada: resuelve un problema real de normalización de texto búlgaro en foros, chats y formularios, con una huella de memoria mínima que permite ejecutarlo en CPU o en cualquier GPU modesta. No es un traductor ni un corrector ortográfico, sino un transductor de un solo paso sobre fragmentos cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only a nivel de caracter (RoPE, RMSNorm, SwiGLU, residuos planos, embedding y cabeza atados) |
| Parametros totales | 4.736.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 348 caracteres (block size; prompt, `=` y respuesta incluidos) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Búlgaro (bg), en alfabeto cirílico tras la restauración |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` + `config.json`) |

## Arquitectura y entrenamiento

El modelo es un GPT decoder-only de 6 capas con 256 dimensiones de modelo y 8 cabezas de atención, con posición codificada mediante RoPE, normalización RMSNorm, activación SwiGLU y conexiones residuales estándar. El embedding de entrada y la cabeza de salida comparten pesos y se almacenan una sola vez bajo el nombre del embedding. El vocabulario es de 70 caracteres (los 60 del restorer anterior más los dígitos 0-9), lo que garantiza compatibilidad de identificadores con el modelo previo. El tamaño de bloque es de 348 caracteres, que incluye el prompt, el signo `=` y la respuesta.

El entrenamiento se realizó desde cero con AdamW, tasa de aprendizaje 5e-4 con planificador coseno, 20.000 iteraciones y tamaño de lote 64, sobre una GPU A10G en Modal. Los datos son frases contiguas de 1 a 8 palabras recortadas de un corpus de libros en búlgaro de terceros (no redistribuido), romanizadas con un estilo de grafía muestreado por frase y con números y palabras latinas inyectados. El formato de ejemplo es `latin=cyrillic` seguido de salto de línea. Las proporciones de cada estilo de grafía se contaron a partir de líneas reales de foros escritas en latino; los estilos más raros se apoyan en pocas observaciones, por lo que sus pesos son aproximados. El repositorio contiene la semilla 0, elegida por convención y no por puntuación. No se documenta RLHF, DPO ni ajuste por preferencias.

## Capacidades

- Restauración de texto búlgaro escrito en teclado latino (shlyokavitsa) a cirílico, en un solo paso de transducción.
- Soporte de múltiples estilos de romanización por letra: grafía canónica (`ch`, `sh`, `sht`, `ya`, etc.), dígitos que representan letras (`4` por ч, `6` por ш), `q` por я, y variantes con `j`, `w`, `x`, `y`, `u`, `c`.
- Preservación (passthrough) de números y palabras en alfabeto latino, como `iphone 15`, sin transliterarlos.
- Generación a nivel de carácter con decodificación greedy: se introduce `typed + "="` y se toma el argmax hasta el identificador de salto de línea.
- Procesamiento de fragmentos cortos de 1 a 8 palabras por pasada.
- No dispone de tool calling, function calling, modo de razonamiento, visión, audio ni capacidades de agente.
- Capacidad multilingüe limitada al búlgaro; el latino solo se conserva como passthrough.

## Casos de uso

- Normalización de comentarios en foros y redes: el modelo convierte a cirílico las líneas escritas en latino por usuarios con teclado no configurado, manteniendo intactos los números y las marcas latinas como `iphone 15`, lo que permite indexar y moderar el contenido en un alfabeto uniforme.
- Limpieza previa en pipelines de búsqueda y análisis de sentimiento: antes de aplicar un tokenizador búlgaro, se restaura cada fragmento de 5 palabras aproximadamente para reducir la dispersión léxica entre grafías latinas y cirílicas.
- Corrección de formularios y bases de datos heredadas: registros históricos introducidos con teclado latino pueden transducirse por lotes para unificarlos con el resto del corpus en cirílico.
- Preprocesado de chats de atención al cliente: mensajes cortos escritos en shlyokavitsa se normalizan antes de pasarlos a un sistema de clasificación de intenciones o a un agente conversacional entrenado solo en cirílico.
- Anonimización y moderación de contenido: al preservar dígitos y palabras latinas, el modelo permite detectar números de teléfono o términos en latino sin que la restauración los altere.
- Investigación en transliteración y modelos a nivel de carácter: con 4,74 M de parámetros y entrenamiento desde cero, sirve como línea base reproducible para estudiar romanizaciones no canónicas y el efecto de estilos de grafía mixtos.
- Evaluación de sistemas de normalización: los conjuntos sintéticos de 300 frases (canónico, multiestilo y con números y latino) permiten comparar restauradores bajo condiciones controladas.

## Benchmarks y rendimiento

Resultados declarados por el autor (exact match sobre la frase completa, 300 frases sintéticas retenidas por conjunto, decodificación greedy, semilla 0 publicada en el repositorio; el rango de 3 semillas corresponde a las semillas 0, 1 y 2, medido en CUDA sobre A10G). La columna "restorer anterior" es el modelo `gpt-alpha-bg-restorer` ejecutado sobre las mismas frases, con los dígitos eliminados de su entrada según su propio paso de limpieza.

| Conjunto | Descripcion | Este modelo, semilla 0 | Este modelo, 3 semillas | Restorer anterior |
|---|---|---|---|---|
| canonical | Solo la romanización canónica del modelo anterior | 0,9600 | 0,9600 - 0,9633 | 0,9233 |
| multi-style | Varias grafías por letra (dígitos, `q`, `j`, `w`, `x`, `y`, `u`, `c`, etc.) | 0,9300 | 0,9200 - 0,9300 | 0,2967 |
| with numbers and Latin words | Multiestilo más dígitos y palabras latinas en la frase | 0,7900 | 0,7700 - 0,7900 | 0 |

En el tercer conjunto, la tasa de passthrough (proporción de números y palabras latinas devueltos sin cambios) es de 0,8458 para la semilla 0 (rango 0,8358 - 0,8483 entre semillas); el modelo anterior obtiene 0 porque no puede conservarlos. El autor indica que también se evaluó sobre texto real de foros en latino, pero esa puntuación se basa en una referencia generada por modelos y no revisada por humanos, y no se calculó en CUDA, por lo que no se publica cifra; queda pendiente una evaluación con revisión humana.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 4,74 M de parámetros, es decir, unos 19 MB en fp32 y unos 9,5 MB en fp16/bf16, más el contexto de 348 caracteres. Cabe holgadamente en cualquier GPU y en CPU.
- GPU recomendadas: no requiere GPU dedicada; el autor lo entrenó en una A10G, pero la inferencia funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) es sobrada.
- Cabe en GPU consumer: sí, en todas, y también en CPU y en dispositivos de borde.
- Opciones de despliegue: carga directa con `safetensors` y PyTorch usando `model.safetensors` y `config.json`, sin necesidad del código de entrenamiento ni de pickle; el autor proporciona un cargador independiente en `github.com/iksnerd/bg-eval`. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota de uso: alimentar fragmentos cortos (1 a 8 palabras). Una pasada sobre una entrada más larga elimina y repite palabras; por encima de la ventana de 348 caracteres (prompt, `=` y respuesta juntos) la salida se corta sin error. El autor recomienda dividir el texto por espacios en bloques de unas 5 palabras y restaurar cada bloque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-alpha-bg-restorer-multistyle | 4,74 M | 348 caracteres | GPT a nivel de carácter, multiestilo, passthrough de números y latino | MIT | Hugging Face (`glassbox/gpt-alpha-bg-restorer-multistyle`) |
| gpt-alpha-bg-restorer | No disponible en la información | No disponible en la información | GPT a nivel de carácter, romanización canónica fija | No disponible en la información | Hugging Face (`glassbox/gpt-alpha-bg-restorer`); Space `glassbox/shlyokavitsa-restorer` |
| Restauradores basados en reglas o transliteración determinista | No aplica | No aplica | Mapeo de caracteres o reglas | Variable | Implementaciones abiertas diversas |

Frente a su predecesor, la mejora es sustancial en los conjuntos no canónicos: 0,9300 frente a 0,2967 en multiestilo y 0,7900 frente a 0 en el conjunto con números y palabras latinas. En el conjunto canónico la mejora es más modesta (0,9600 frente a 0,9233). No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un traductor ni un corrector ortográfico: realiza una transducción de un solo paso sobre fragmentos cortos y no corrige errores gramaticales ni léxicos.
- Límite de longitud: las frases de entrenamiento tienen de 1 a 8 palabras; una pasada sobre entradas más largas elimina y repite palabras, y por encima de 348 caracteres la salida se corta sin aviso. Es obligatorio trocear por espacios en bloques de unas 5 palabras.
- Los estilos de grafía más raros se apoyan en pocas observaciones reales, por lo que sus pesos son aproximados y su precisión puede ser menor.
- El rendimiento en texto real de foros no está verificado por humanos; la única evaluación sobre datos reales usa una referencia generada por modelos y no se publica cifra.
- Riesgo de alucinación y de alteración de contenido: al generar carácter a carácter, puede introducir o eliminar caracteres en entradas fuera de distribución; la tasa de passthrough de números y palabras latinas es de 0,8458 en el conjunto sintético, no del 100 %.
- Sesgos: el corpus de entrenamiento son libros en búlgaro de terceros no redistribuidos, sin documentación de su composición demográfica o temática; no se han publicado análisis de sesgo.
- Cobertura lingüística: solo búlgaro; el alfabeto latino se conserva como passthrough, no se traduce.
- Licencia MIT: permite uso comercial con atribución y sin garantías; el corpus de entrenamiento no se redistribuye, por lo que la licencia cubre los pesos, no los datos.
- En producción: no hay demo alojado para este modelo; el Space `glassbox/shlyokavitsa-restorer` ejecuta el restorer anterior, no este. No se documentan cuantizaciones ni integraciones con servidores de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glassbox/gpt-alpha-bg-restorer-multistyle
- Modelo anterior: https://huggingface.co/glassbox/gpt-alpha-bg-restorer
- Space del restorer anterior: https://huggingface.co/spaces/glassbox/shlyokavitsa-restorer
- Cargador independiente y evaluación: https://github.com/iksnerd/bg-eval
