# klokedm/Micka-65k

## Resumen

Micka-65k es un tokenizador byte-level BPE de 65.536 tokens desarrollado por Marko Kokol (klokedm), orientado a modelos centrados en esloveno con soporte adicional de ingles y croata. No se distribuye como un modelo de lenguaje con pesos: el paquete contiene exclusivamente el vocabulario, la configuracion del tokenizador, una plantilla de chat y los artefactos de auditoria del entrenamiento. Su relevancia radica en que aborda una carencia concreta del ecosistema: la mayoria de tokenizadores multilingues de gran escala estan optimizados para ingles y asignan una eficiencia pobre a las lenguas eslavas del sur.

El tokenizador define un vocabulario de 65.408 tokens ordinarios mas 128 tokens especiales, con cobertura completa de bytes, preservacion de espacios en blanco, mayusculas y composicion Unicode, y tokenizacion digito a digito. Incluye una plantilla de chat que admite mensajes con rol `system`, `user`, `assistant` y `tool`, lo que lo hace apto para pipelines conversacionales y de tool calling una vez emparejado con un modelo entrenado sobre este vocabulario.

La propuesta de valor se mide en compresion: frente a los tokenizadores de Gemma 3/4, reduce el numero de tokens un 31,2% en esloveno y un 15,3% en croata sobre FLORES-200 devtest, a costa de un aumento del 11,6% en ingles. Es, por tanto, una pieza de infraestructura para quien entrene o adapte modelos destinados primarily al esloveno, no un modelo listo para inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (no es un modelo neuronal; no hay pesos) |
| Parametros totales | no disponible (el paquete no contiene pesos de modelo) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (depende del modelo que use el tokenizador) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | Esloveno (sl), ingles (en), croata (hr); cobertura de bytes para cualquier texto UTF-8 |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no aplica; se distribuye como ficheros de tokenizador para `transformers` (vocabulario, config, plantilla de chat, JSON de esquema de tokens especiales) |
| Tamano de vocabulario | 65.536 tokens (65.408 ordinarios + 128 especiales) |
| Libreria | transformers (probado con 4.57.6 y 5.16.1) |
| Autor | Marko Kokol / klokedm |

## Arquitectura y entrenamiento

El componente es un tokenizador BPE a nivel de byte, sin normalizacion destructiva: preserva espacios en blanco, mayusculas y composicion Unicode, y tokeniza los digitos de forma individual. La cobertura completa de bytes garantiza que cualquier cadena UTF-8 sea codificable sin tokens desconocidos, lo que elimina el problema clasico de `<unk>` en texto fuera de dominio. La codificacion en crudo no inserta BOS/EOS; estos se gestionan mediante la plantilla de chat y el esquema de tokens especiales documentado en `special_token_schema.json`.

El vocabulario se entreno sobre 198.223 registros que suman 515 MB de texto UTF-8, con predominio de esloveno etiquetado por fuente (73,94%) e ingles (18,73%), mas croata, bosnio, serbio en alfabeto latino y contenido mixto de esloveno y codigo. Las fuentes declaradas incluyen FineWeb-2, FineWeb, FinePDFs, Nemotron-CC-Math-4plus traducido, Nemotron-Pretraining-SFT traducido y un corpus de feedback de codigo en esloveno (`cjvt/sl_code_feedback`). El repositorio publica artefactos de trazabilidad poco habituales: `training_sources.json` con fuentes y revisiones, `training_receipt.json` con detalles de construccion, `vocabulary_filter_audit.json` con la auditoria de filtrado del vocabulario y `SHA256SUMS` con sumas de verificacion.

## Capacidades

- Tokenizacion byte-level con reconstruccion exacta: los 24.276 textos evaluados en FLORES-200 devtest se reconstruyeron sin perdida y sin tokens desconocidos.
- Compresion optimizada para esloveno y croata, con penalizacion moderada en ingles.
- Plantilla de chat integrada con soporte para roles `system`, `user`, `assistant` y `tool`, lo que habilita conversaciones multi-turno y flujos de function calling a nivel de formato.
- Manejo de codigo y contenido mixto esloveno-codigo, segun la composicion del corpus de entrenamiento.
- Tokenizacion digito a digito, adecuada para matematicas y para evitar fragmentaciones inconsistentes de numeros.
- Cobertura de cualquier script Unicode a nivel de byte, aunque con eficiencia de compresion desigual.
- No incluye capacidades generativas: no genera texto, no razona, no procesa vision ni audio.

## Casos de uso

- Entrenamiento de modelos de lenguaje en esloveno desde cero: el tokenizador reduce un 31,2% los tokens necesarios para el mismo texto frente a Gemma 3/4, lo que se traduce directamente en menos pasos de entrenamiento y menor coste por token procesado en el corpus esloveno.
- Adaptacion de un modelo preentrenado al esloveno: requiere redimensionar la matriz de embeddings y la cabeza de salida y continuar el entrenamiento, ya que los IDs de token difieren; el tokenizador sirve como base para ese proceso de re-tokenizacion.
- Fine-tuning supervisado de asistentes conversacionales en esloveno: la plantilla de chat con roles `system`, `user`, `assistant` y `tool` permite construir datasets de instrucciones y de dialogo con formato estable.
- Pipelines de RAG y busqueda lexica en esloveno: la tokenizacion determinista y la preservacion exacta de espacios y mayusculas facilitan el calculo de longitudes, el chunking por tokens y la estimacion de costes de contexto.
- Procesamiento de corpus mixtos esloveno-codigo: el corpus de entrenamiento incluye feedback de codigo en esloveno, lo que hace al tokenizador adecuado para asistentes de programacion en ese idioma.
- Preprocesamiento de datos para investigacion linguistica en lenguas eslavas del sur: la cobertura byte-level y la ausencia de tokens desconocidos permiten tokenizar texto historico o dialectal sin perdida de informacion.
- Estimacion de costes y planificacion de contexto: al conocer la tasa de compresion por idioma, se puede presupuestar la longitud de prompts y documentos antes de desplegar un modelo entrenado con este vocabulario.

## Benchmarks y rendimiento

Los unicos datos publicados son de eficiencia de tokenizacion sobre FLORES-200 devtest (1.012 frases por idioma), comparando el numero de tokens con los tokenizadores de Gemma 3/4:

| Idioma | Diferencia en numero de tokens frente a Gemma 3/4 |
|---|---:|
| Esloveno | −31,2% |
| Croata | −15,3% |
| Ingles | +11,6% |

Se evaluaron 24.276 textos en total, todos reconstruidos exactamente y con cero tokens desconocidos. El autor advierte explicitamente de que el numero de tokens no mide la calidad del modelo. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible, lo cual es coherente con la naturaleza del artefacto: no hay modelo que evaluar.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el tokenizador es un componente de CPU con huella de memoria de unos pocos MB.
- GPU recomendadas: no aplica al tokenizador. El requisito de GPU vendra determinado por el modelo que se entrene o ejecute con este vocabulario.
- GPU de consumo: el tokenizador funciona en cualquier CPU; no requiere acelerador.
- Opciones de despliegue: `transformers` (probado con 4.57.6 y 5.16.1) mediante `AutoTokenizer.from_pretrained`; la plantilla de chat requiere `jinja2`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este paquete, aunque un modelo entrenado con este vocabulario podria exportarse a esos formatos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Enfoque | Eficiencia en esloveno | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Micka-65k | 65.536 | Byte-level BPE centrado en esloveno | −31,2% tokens frente a Gemma 3/4 | CC-BY-4.0 | Hugging Face, autor independiente |
| Gemma 3/4 (tokenizador) | no disponible en la informacion | Multilingue de gran escala, optimizado para ingles | Referencia de comparacion | Terminos de Gemma | Ampliamente disponible |
| Otros tokenizadores eslovenos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion se limita al unico punto de referencia publicado por el autor. No se dispone de datos sobre tokenizadores alternativos especificos para esloveno (por ejemplo, los empleados por modelos eslovenos existentes) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: no genera texto ni puede usarse para inferencia directa. Requiere un modelo entrenado sobre su vocabulario.
- Los IDs de token difieren de los de cualquier modelo preentrenado existente; reutilizarlo exige redimensionar embeddings y cabeza de salida y continuar el entrenamiento.
- La compresion es menos eficiente en muchas otras lenguas, especialmente en griego y en scripts cirilicos, segun advierte el propio autor.
- Penalizacion del 11,6% en ingles frente a Gemma 3/4, lo que desaconseja su uso en cargas predominantemente angloparlantes.
- La licencia CC-BY-4.0 exige atribucion; es apta para uso comercial siempre que se cumplan los terminos de atribucion descritos en `ATTRIBUTION.md`.
- El corpus de entrenamiento esta desproporcionadamente centrado en esloveno (73,94%), lo que puede introducir sesgos de dominio y de registro en el vocabulario resultante.
- El modelo tiene cero descargas y cero likes en el momento de la ficha, y fue creado en septiembre de 2026: no hay validacion independiente de sus resultados.
- No se han publicado evaluaciones de sesgo, toxicidad ni robustez del vocabulario.
- Las metricas de compresion no son extrapolables a calidad de modelo; el autor lo senala explicitamente.

## Enlaces

- Hugging Face: https://huggingface.co/klokedm/Micka-65k
- Licencia: https://huggingface.co/klokedm/Micka-65k/blob/main/LICENSE
- Atribucion: https://huggingface.co/klokedm/Micka-65k/blob/main/ATTRIBUTION.md
- Esquema de tokens especiales: https://huggingface.co/klokedm/Micka-65k/blob/main/special_token_schema.json
- Fuentes de entrenamiento: https://huggingface.co/klokedm/Micka-65k/blob/main/training_sources.json
- Detalles de construccion: https://huggingface.co/klokedm/Micka-65k/blob/main/training_receipt.json
- Auditoria de filtrado del vocabulario: https://huggingface.co/klokedm/Micka-65k/blob/main/vocabulary_filter_audit.json
- Resultados de evaluacion: https://huggingface.co/klokedm/Micka-65k/blob/main/evaluation.json
- Sumas de verificacion: https://huggingface.co/klokedm/Micka-65k/blob/main/SHA256SUMS
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FinePDFs: https://huggingface.co/datasets/HuggingFaceFW/finepdfs
- Dataset Nemotron-CC-Math-4plus traducido: https://huggingface.co/datasets/cjvt/Nemotron-CC-Math-4plus_translated
- Dataset Nemotron-Pretraining-SFT traducido: https://huggingface.co/datasets/cjvt/Nemotron-Pretraining-SFT_translated
- Dataset de feedback de codigo en esloveno: https://huggingface.co/datasets/cjvt/sl_code_feedback
