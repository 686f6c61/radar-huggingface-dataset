# Curren-Lumi-Project/curren-mix-v1-small-gguf

## Resumen
curren-mix-v1-small-gguf es un modelo de conversión kana-kanji para japonés, almacenado en formato GGUF y publicado por Curren-Lumi-Project. Es un ajuste fino de Miwa-Keita/zenz-v3.2-small orientado al método de entrada Mozlumi, la IME desarrollada por el mismo proyecto, y está entrenado para producir la conversión correcta a partir de lecturas con errores de tecleo introducidas mediante entrada por flicks de 12 teclas o romaji QWERTY en móvil.

El modelo tiene 95.058.432 parámetros completos según los metadatos del Hub, un tamaño de repositorio de 0,1 GB y un único archivo cuantizado en Q5_K_M para llama.cpp. Está pensado específicamente para japonés y resuelve el problema de los errores tipográficos en la lectura cuando se usan teclados de móvil, manteniendo el texto objetivo en japonés correcto.

Su relevancia actual es acotada: no es un modelo de propósito general, sino un componente de inferencia especializado para una IME concreta. Aun así, ofrece un caso de uso claro de ajuste fino sobre una arquitectura compacta para una tarea de entrada de texto con latencia estricta y despliegue local. La ficha se basa en la información disponible del Hub y de la model card; no hay datos públicos de benchmarks.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ajustado a partir de zenz-v3.2-small; arquitectura exacta no indicada en la información disponible) |
| Parametros totales | 95.058.432 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (GGUF); el autor indica que los pesos entrenados se pasaron a F16 antes de cuantizar a Q5_K_M |
| Idiomas soportados | japonés (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna del modelo. Se sabe que parte de Miwa-Keita/zenz-v3.2-small, revisión `2f5133077880a21e1da9f347b42c32b96d829fb4`, y que Curren-Lumi-Project realizó un ajuste fino sobre él. El modelo mantiene el tokenizador y la configuración del GGUF del modelo base.

El conjunto de entrenamiento se construyó a partir de las primeras 1,5 millones de líneas de la parte Wikipedia y de la parte llm-jp-corpus-v3 del dataset Miwa-Keita/zenz-v2.5-dataset. En la mitad de los ejemplos se introdujo un error de tecleo en la lectura manteniendo el texto de salida correcto; de esos errores, la mitad corresponde a entrada flick de 12 teclas (tecla contigua, orientación equivocada, flicks cortos convertidos en pulsaciones y viceversa, olvido o exceso de dakuten/handakuten/mayasúsculas, borrado o duplicado de un carácter, intercambios y escrituras fonéticas de «は・づ・ぢ») y la otra mitad a errores de romaji QWERTY con el mismo método que Curren v2 small. Además, se sobrerrepresentaron hasta el 15% del total las frases que el modelo base convertía bien pero que el modelo en entrenamiento fallaba, y se excluyeron del entrenamiento las frases y lecturas empleadas en la evaluación de Mozlumi.

El ajuste se realizó durante 1 época, con tasa de aprendizaje 3e-5 y tamaño de lote 64. Las tablas de flicks y de romaji usadas para generar errores provienen de Mozc (licencia BSD 3-Clause). El formato de prompt es el de la familia zenz v3: `\uEE02{contexto previo}\uEE00{lectura en katakana}\uEE01`, seguido de la salida; cuando no hay contexto previo, el contenido tras `\uEE02` queda vacío.

## Capacidades
- Conversión kana-kanji en japonés a partir de lecturas en katakana.
- Corrección de errores de tecleo generados por entrada flick de 12 teclas o por romaji QWERTY, manteniendo el texto objetivo correcto.
- Uso del contexto previo de la frase mediante el formato de prompt de zenz v3 para desambiguar conversiones.
- Tarea restringida a japonés; no se documentan otras lenguas.
- No se documentan tool calling, function calling, soporte de agentes, razonamiento multi-paso, capacidades multimodales ni modo de pensamiento.
- Capacidad de generación de candidatos de conversión; la model card advierte de que el modelo fue entrenado para corregir errores y puede sustituir palabras raras o jerga por palabras comunes.

## Casos de uso
- Método de entrada japonés en móvil (Mozlumi para Android): el modelo recibe la lectura en katakana junto con el contexto previo y devuelve la conversión a kanji, lo que permite integrar la corrección de errores de tecleo directamente en el flujo de composición de la IME.
- Escritura con teclado flick de 12 teclas: una lectura generada con errores como teclas contiguas, orientación equivocada o falta de dakuten se convierte en el texto previsto sin que el usuario tenga que corregir manualmente la lectura.
- Escritura con romaji QWERTY en pantalla táctil: los errores de introducción propios de la escritura en móvil se corrigen durante la conversión a kana-kanji, manteniendo el texto objetivo.
- Composición de frases con desambiguación por contexto: el prompt permite pasar el texto previo en `\uEE02`, de modo que la conversión pueda resolver palabras homófonas según el contexto de la frase.
- Despliegue local en dispositivo o servidor ligero: el archivo Q5_K_M para llama.cpp ocupa aproximadamente 0,1 GB, lo que facilita su integración en aplicaciones móviles o servicios de baja capacidad.
- Evaluación y sustitución de módulos de conversión en una IME: al conservar el formato de prompt de zenz v3, puede compararse frente al modelo base sin rediseñar la interfaz de entrada.
- Generación de candidatos de conversión en entornos de asistencia de escritura: la IME puede mostrar la salida como candidato y situarla en primera posición solo cuando haya confianza, según documenta el proyecto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio ocupa 0,1 GB y el archivo Q5_K_M contiene un modelo de 95.058.432 parámetros; no se proporcionan cifras de VRAM medidas.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no se indica hardware concreto; por el tamaño y la cuantización Q5_K_M, el modelo está pensado para despliegue ligero, aunque no se aportan cifras de consumo.
- Opciones de despliegue: llama.cpp (el autor publica el GGUF específicamente para llama.cpp); no se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Formato de uso: es necesario respetar el formato de prompt `\uEE02{contexto}\uEE00{lectura}\uEE01`, incluidos los caracteres especiales, para que la salida sea un texto convertido válido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Uso |
|---|---|---|---|---|---|---|
| Curren-Lumi-Project/curren-mix-v1-small-gguf | 95.058.432 | no disponible | japonés | CC BY-SA 4.0 | GGUF Q5_K_M | Conversión kana-kanji con corrección de errores de tecleo en móvil |
| Miwa-Keita/zenz-v3.2-small | no disponible en la información | no disponible | japonés | CC BY-SA 4.0 | no disponible | Modelo base para conversión kana-kanji |
| Curren-Lumi-Project/curren-v2-small-gguf | no disponible en la información | no disponible | japonés | no disponible en la información | GGUF | Ajuste anterior del proyecto con método de generación de errores de romaji |

## Limitaciones y advertencias
- Sesgos y errores heredados del modelo base zenz-v3.2-small y del dataset zenz-v2.5-dataset, según declara el propio autor.
- Riesgo de normalización excesiva: como está entrenado para corregir errores de tecleo, puede transformar palabras poco frecuentes o jerga en palabras comunes. En Mozlumi se compensa mostrando la salida como candidato y colocándola en primer lugar solo cuando hay confianza.
- Cobertura lingüística limitada al japonés; no se han documentado capacidades en otros idiomas.
- Longitud de contexto no disponible; no debe asumirse una ventana amplia.
- Licencia CC BY-SA 4.0: las obras derivadas deben compartirse con la misma licencia, con atribución y bajo condiciones de ShareAlike. El autor indica que el modelo es una adaptación de Miwa-Keita/zenz-v3.2-small.
- Condiciones de los datos: la parte Wikipedia de zenz-v2.5-dataset es CC BY-SA 4.0; la parte llm-jp-corpus-v3 se rige por ODC-BY y las condiciones de uso de Common Crawl; las tablas de flicks y romaji proceden de Mozc (BSD 3-Clause).
- No se documentan benchmarks ni métricas de calidad publicadas, por lo que no hay evidencia pública cuantificada de mejora frente al modelo base.
- El modelo está diseñado para el formato de prompt con caracteres especiales de zenz v3; su uso fuera de ese formato no está documentado.
- No se documenta soporte de tool calling, agentes ni multimodalidad; no debe emplearse para esas funciones.

## Enlaces
- [Curren-Lumi-Project/curren-mix-v1-small-gguf en Hugging Face](https://huggingface.co/Curren-Lumi-Project/curren-mix-v1-small-gguf)
- [Modelo base Miwa-Keita/zenz-v3.2-small](https://huggingface.co/Miwa-Keita/zenz-v3.2-small)
- [Dataset Miwa-Keita/zenz-v2.5-dataset](https://huggingface.co/datasets/Miwa-Keita/zenz-v2.5-dataset)
- [Curren v2 small (modelo previo del proyecto)](https://huggingface.co/Curren-Lumi-Project/curren-v2-small-gguf)
- [Mozlumi para móvil (repositorio GitHub)](https://github.com/Curren-Lumi-Project/mozlumi-mobile)
- [Mozlumi para ordenador (repositorio GitHub)](https://github.com/Curren-Lumi-Project/mozlumi)
