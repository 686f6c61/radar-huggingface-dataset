# cstr/awesome-align-co-GGUF

## Resumen

awesome-align-co-GGUF es una conversión al formato GGUF de `aneuraz/awesome-align-with-co`, un modelo basado en mBERT (multilingual BERT) entrenado mediante la técnica awesome-align para realizar alineamiento de palabras entre oraciones y sus traducciones. Lo publica el usuario `cstr` el 25 de diciembre de 2026 como artefacto auxiliar para CrispEmbed, una herramienta de embeddings que incorpora una función de alineamiento léxico.

El modelo resuelve una tarea clásica de procesamiento del lenguaje: determinar qué palabra del idioma origen se corresponde con qué palabra del idioma destino. Se apoya en representaciones contextuales de mBERT y en una matriz de similitud entre embeddings seguida de una softmax con umbral 0,001, método descrito en el trabajo de Dou y Neubig (EACL 2021).

La relevancia de esta conversión radica en que permite ejecutar la tarea de alineamiento sin el stack completo de PyTorch, usando CrispEmbed con pesos GGUF cuantizados a 8 y 4 bits. El repositorio conserva solo los embeddings y las primeras 8 de las 12 capas, ya que el modelo compara palabras en la capa 8; no se ha entrenado, ajustado ni fusionado nada. Los idiomas cubiertos son alemán, francés, inglés, rumano y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT multilingüe (mBERT), solo embeddings y capas 1-8 de 12 |
| Parametros totales | 148.911.360 (pesos completos del modelo base según metadatos del Hub); el GGUF conserva un subconjunto |
| Parametros activos | No es MoE: no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (160 MB) y Q4_K (132 MB) |
| Idiomas soportados | Alemán, francés, inglés, rumano, chino |
| Licencia | BSD-3-Clause |
| Formato de pesos | GGUF (GGML) |

## Arquitectura y entrenamiento

El modelo subyacente es mBERT (multilingual BERT) de Google, con 12 capas transformer y aproximadamente 149 millones de parámetros. Sobre él, el entrenamiento de awesome-align ajusta los embeddings de palabras para maximizar la similitud entre palabras alineadas en corpus paralelos. El modelo GGUF resultante conserva únicamente la matriz de embeddings y las primeras 8 capas, porque la comparación entre palabras se realiza en la representación de la capa 8. La matriz de alineamiento se obtiene mediante dot product entre representaciones seguido de softmax con umbral 0,001.

No hay información sobre el número exacto de tokens empleados en el entrenamiento de awesome-align-with-co más allá de lo documentado por los autores originales (Dou y Neubig, 2021). El repositorio GGUF no añade ni selecciona datos de entrenamiento; solo convierte pesos numéricos a 8 o 4 bits.

## Capacidades

- Alineamiento de palabras entre una oración origen y su traducción en pares de los cinco idiomas cubiertos con el inglés.
- Puntuación de similitud por par de palabras alineadas.
- Uso directo desde la CLI de CrispEmbed o desde su API de Python (`align_words`).
- Funcionamiento completamente local en CPU o GPU mediante el runtime GGML/GGUF de CrispEmbed.
- No es un modelo generativo: no produce texto, no razona, no ejecuta tool calling ni mantiene conversaciones multi-turno.
- No soporta agentes ni multi-step reasoning.
- No tiene capacidades de visión, audio ni modo de pensamiento.

## Casos de uso

- Extracción de pares de palabras para construir diccionarios bilingües: dado un corpus paralelo alemán-inglés, el modelo devuelve pares de palabras con puntuación y permite filtrar por umbral para obtener entradas léxicas fiables.
- Evaluación de sistemas de traducción automática: al alinear palabras origen y traducción generada se puede inspeccionar la correspondencia léxica para detectar errores de traducción palabra a palabra.
- Selección de datos para entrenamiento de modelos supervisados de traducción: los pares alineados con puntuación alta se usan como datos etiquetados automáticamente para tareas auxiliares.
- Preprocesamiento para sistemas de traducción asistida por computadora (CAT): mostrar al traductor qué término origen corresponde a qué término traducido ayuda a revisar terminología.
- Proyecto de anotación lingüística multilingüe: alinear automáticamente corpus en francés, rumano, alemán y chino con inglés para generar anotaciones léxicas de partida que luego se revisan manualmente.
- Integración en pipelines NLP con CrispEmbed: al estar en GGUF, puede cargarse en entornos donde no se quiere desplegar PyTorch ni transformers, reduciendo la huella de memoria en servidores modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para Q8_0 (160 MB) menos de 0,5 GB en inferencia; para Q4_K (132 MB) algo menos. El modelo cabe íntegro en memoria de cualquier GPU consumer, incluso en GPUs integradas o en CPU.
- GPU recomendadas: ninguna específica por ser un modelo pequeño; funciona en cualquier NVIDIA con soporte CUDA, Apple Silicon vía Metal y CPU x86/ARM.
- Cabe en cualquier GPU consumer: RTX 3060, RTX 4090, GTX 1650 y similares, además de en Raspberry Pi u otros ARM con memoria suficiente.
- Opciones de despliegue: CrispEmbed (versión posterior a 0.17.21 o compilada desde la rama main). El GGUF es compatible con el runtime GGML subyacente; llama.cpp/Ollama no implementan la tarea de alineamiento específica pero pueden cargar el archivo como embedding si el runtime lo soporta.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| cstr/awesome-align-co-GGUF (este modelo) | ~149 M en origen; subconjunto en GGUF | GGUF Q8_0 / Q4_K | de, fr, en, ro, zh | BSD-3-Clause | Conversión de awesome-align-with-co para CrispEmbed |
| aneuraz/awesome-align-with-co | ~149 M | PyTorch / safetensors | de, fr, en, ro, zh | BSD-3-Clause | Modelo base original en transformers |
| cstr/philberta-word-alignment-GGUF | No disponible | GGUF | Griego antiguo e inglés | No disponible | Alternativa recomendada para griego antiguo |
| cstr/ugarit-grc-alignment-GGUF | No disponible | GGUF | Ugarítico y griego antiguo | No disponible | Alternativa para escritura ugarítica |

## Limitaciones y advertencias

- El modelo no es generativo: solo sirve para alineamiento léxico; no debe usarse para tareas de generación, razonamiento o diálogo.
- Error reportado del 64 % en alineamiento griego-inglés: no usar para griego antiguo; para ese idioma el autor recomienda PhilBerta o Ugarit.
- La cuantización Q4_K puede degradar ligeramente la precisión del alineamiento; para máxima fidelidad usar Q8_0.
- Requiere CrispEmbed posterior a 0.17.21 o compilado desde la rama main; no está soportado por llama.cpp ni Ollama de forma estándar.
- La puntuación debe pasarse como palabras separadas; de lo contrario los puntajes de alineamiento se sesgan.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin respaldo, pero el modelo base mBERT es Apache-2.0; el repositorio GGUF no concede derechos más allá del upstream.
- Bajo el Reglamento (UE) 2024/1689, los autores del modelo upstream siguen siendo los proveedores.
- Sesgos conocidos de mBERT en representaciones multilingües pueden trasladarse al alineamiento (por ejemplo, en idiomas de bajos recursos no presentes en el entrenamiento).
- Solo se han documentado cinco idiomas; el rendimiento en otros idiomas puede ser malo o inexistente.
- Riesgo de alineamientos incorrectos en oraciones largas o con estructuras sintácticas muy distintas, por tratarse de un modelo que compara representaciones a nivel de palabra en una capa intermedia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cstr/awesome-align-co-GGUF
- Modelo base: https://huggingface.co/aneuraz/awesome-align-with-co
- Repositorio original awesome-align: https://github.com/neulab/awesome-align
- Proyecto CrispEmbed: https://github.com/CrispStrobe/CrispEmbed
- Guía de alineamiento en CrispEmbed: https://github.com/CrispStrobe/CrispEmbed/blob/main/docs/word-alignment.md
- Paper de Dou y Neubig (EACL 2021): https://arxiv.org/abs/2101.08231
- Alternativa para griego antiguo: https://huggingface.co/cstr/philberta-word-alignment-GGUF
- Alternativa para ugarítico: https://huggingface.co/cstr/ugarit-grc-alignment-GGUF
- Archivo Q8_0: https://huggingface.co/cstr/awesome-align-co-GGUF/resolve/main/awesome-align-co-q8_0.gguf
- Archivo Q4_K: https://huggingface.co/cstr/awesome-align-co-GGUF/resolve/main/awesome-align-co-q4_k.gguf
