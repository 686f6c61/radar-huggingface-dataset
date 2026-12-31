# Apostate-Research/Apostate-Embed-128

## Resumen

Apostate-Embed-128 es una cabeza de proyección de 524.448 bytes entrenada por Apostate-Research (patrocinada por amiriteorg) sobre el encoder Qwen3-Embedding-0.6B. No es un modelo independiente: requiere el encoder Qwen3-Embedding-0.6B para generar embeddings de texto nuevo y solo sustituye la etapa final de reducción dimensional, comprimiendo vectores de 1.024 a 128 dimensiones (512 bytes por vector en float32, una octava parte del almacenamiento original) sin alterar el coste de cómputo del encoder.

El objetivo declarado es la búsqueda local de registros con título compartido: recuperar el número de estantería de un libro cuando coincide el título y devolver un resultado vacío cuando solo se dispone del número de caja. Se trata de un experimento de catálogo acotado, con 72 títulos de entrenamiento y 24 de test, datos sintéticos y traducciones al chino simplificado sin revisión independiente.

Su relevancia es metodológica: demuestra que una proyección lineal aprendida de 128 × 1.024 mejora la separación entre resultados correctos y sustitutos cercanos frente a los 1.024 dimensiones completas del encoder en el protocolo congelado del autor, a coste cero adicional en la inferencia del encoder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyección lineal (128 × 1.024) sobre encoder Qwen3-Embedding-0.6B; el modelo base es un transformer encoder |
| Parametros totales | Cabeza de proyección: 524.448 bytes en disco; no disponible el número exacto de parámetros del encoder base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 512 tokens por entrada, instrucción de consulta incluida |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en el formato original entrenado) |
| Idiomas soportados | Inglés (en) y chino simplificado (zh) |
| Licencia | Apache 2.0 (pesos); código AGPL-3.0-or-later; datos de catálogo CC BY 4.0 |
| Formato de pesos | Fichero entrenado propio descargable desde Hugging Face (0,0 GB de tamaño de repo); el encoder base se descarga aparte en safetensors |

## Arquitectura y entrenamiento

El sistema encadena el encoder Qwen3-Embedding-0.6B —con left padding, prefijo de consulta propio, extracción del último token y normalización L2— con una matriz aprendida de 128 × 1.024 que se multiplica por la transpuesta del vector del encoder y se normaliza de nuevo. Las puntuaciones resultantes son similitudes coseno. La misma proyección se aplica a consultas y a documentos.

El entrenamiento solo modifica la proyección: 40 pasos de AdamW a batch completo sobre 576 consultas y 288 pasajes, con splits separados de entrenamiento (72 títulos), desarrollo (12 títulos para calibrar el umbral) y test (24 títulos, cada uno con cuatro números inventados, consultados en inglés y en chino). Una segunda ejecución local reprodujo exactamente los vectores, pesos y puntuaciones. La evaluación abre el split de test de forma independiente y `verify.py` recalcula umbrales y recuentos usando solo la biblioteca estándar de Python.

## Capacidades

- Generación de embeddings de texto normalizados L2 para búsqueda y retrieval, en 128 dimensiones (512 bytes por vector).
- Operación completamente local: todas las llamadas al modelo permanecen en la máquina.
- Búsqueda de registros con título compartido y recuperación de campos asociados (por ejemplo, número de estantería frente a número de caja).
- Rechazo explícito de resultados ausentes mediante un umbral de similitud coseno configurable con `--threshold`.
- Procesamiento multilínea de ficheros UTF-8 con un registro corto por línea.
- Soporte bilingüe inglés y chino simplificado, con opción `--language en` y `--language zh` para aplicar umbrales separados por idioma.
- Verificación reproducible del protocolo con `python -S verify.py` y pruebas unitarias con `python -m unittest -q test_embed`.
- No incluye: generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Catalogación de bibliotecas: indexar registros de libros con título y número de estantería; una consulta en lenguaje natural recupera la estantería correcta sin salir de la máquina, reduciendo el almacenamiento del índice a una octava parte.
- Búsqueda con abstención en sistemas de inventario: cuando una consulta pide un campo que no existe (solo hay número de caja y se pregunta por una estantería), el umbral devuelve vacío en vez de un vecino falsamente parecido, gracias a la mejora de 146 a 188 rechazos correctos.
- Deduplicación y desambiguación de fichas con títulos repetidos: las similitudes coseno permiten distinguir registros con el mismo título y campos distintos en entornos con recursos limitados.
- Despliegue embebido o sin conexión: el encoder es de 0,6B parámetros y los vectores ocupan 512 bytes, por lo que el pipeline cabe en portátiles y máquinas de oficina sin GPU de gama alta y sin envío de datos a servicios externos.
- Servicio de búsqueda bilingüe inglés-chino en catálogos pequeños: las consultas en ambos idiomas se ejecutan contra el mismo índice de 128 dimensiones, con la salvedad del rendimiento chino descrito abajo.
- Base para experimentos de destilación de embeddings: los scripts `train.py` y `evaluate.py` documentan el protocolo necesario para replicar el ajuste de proyecciones con el umbral calibrado en desarrollo.
- Filtro previo en pipelines RAG: usar Apostate-Embed-128 como primera etapa de recuperación barata sobre un catálogo cerrado y pasar los candidatos a una etapa más selectiva.

## Benchmarks y rendimiento

Resultados del protocolo congelado del autor (96 documentos, 192 consultas en inglés y chino, umbral único elegido sobre 12 títulos de desarrollo):

| Método | Primer puesto | Correcto y aceptado | Rechazado cuando falta | Ambos de 192 |
|---|---:|---:|---:|---:|
| Full 1.024 | 163 | 92 | 146 | 46 |
| First 128 | 160 | 86 | 153 | 47 |
| Embed 128 | 173 | 109 | 188 | **105** |

Desglose adicional publicado: frente al encoder completo, 65 consultas ganan una aprobación en par y 6 pierden una. Embed 128 aprueba 85 de 96 pares en inglés y 20 de 96 en chino; aun con emparejamientos correctos en primera posición en 77 preguntas chinas, el umbral global por defecto rechaza la respuesta con frecuencia. En la comprobación exploratoria con umbrales por idioma calibrados en desarrollo, los recuentos de pares fueron 50 y 21 (Full 1.024), 46 y 9 (First 128) y 82 y 34 (Embed 128) para inglés y chino respectivamente; el autor advierte de que esa variante requiere un test nuevo.

## Requisitos de hardware

- Inferencia: el coste del encoder es el de Qwen3-Embedding-0.6B y no cambia respecto al modelo base; la proyección añade 128 × 1.024 operaciones por embedding.
- VRAM estimada: no disponible en la información proporcionada. Al tratarse de un encoder de 0,6B parámetros, el coste de memoria es sensiblemente inferior al de un modelo de 7B, pero el autor no publica cifras.
- GPU recomendadas: no disponibles. El modelo se describe como herramienta local y no se documentan GPU concretas (A100, H100, RTX 4090 u otras).
- Consumer GPU: no disponible; el autor indica únicamente que todas las llamadas permanecen locales y que el ejemplo escanea el fichero completo en memoria.
- Opciones de despliegue: Python 3.11+ con PyTorch, instalación vía `huggingface_hub` (`hf download`) y el script `embed.py` incluido; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se publican cifras. Se indica que el encoder de 512 tokens por entrada y el escaneo en memoria determinan el coste.

## Comparativa con modelos similares

| Modelo | Tipo | Dimensiones del embedding | Contexto | Licencia | Comentario |
|---|---|---|---|---|---|
| Qwen3-Embedding-0.6B (base) | Encoder de embeddings | 1.024 | 512 tokens en este protocolo | Apache 2.0 (según la información disponible) | Modelo de referencia; sin la proyección de Apostate-Embed-128 obtiene 163 aciertos en primer puesto y 46 pares completos en el protocolo del autor |
| Apostate-Embed-128 "First 128" (truncamiento) | Encoder + recorte de dimensiones | 128 | 512 tokens | Apache 2.0 | Línea base controlada; 160 primeros puestos y 47 pares completos, frente a 173 y 105 de la proyección entrenada |
| Apostate-Embed-128 | Encoder + proyección entrenada | 128 | 512 tokens | Apache 2.0 | Reduce el almacenamiento por vector a una octava parte y mejora la abstención correcta de 146 a 188 |

No se dispone en la información proporcionada de comparativas con otros modelos de embeddings del rango 0,5B-1B.

## Limitaciones y advertencias

- Dominio muy estrecho: el experimento cubre 24 títulos de test y 96 documentos; no establece calidad de retrieval multilingüe general ni precisión histórica.
- Datos sintéticos: los números asociados a los títulos son inventados y las transcripciones de preguntas se repiten; los títulos están relacionados entre sí.
- Traducciones chinas sin revisión independiente: el rendimiento en chino (20 de 96 pares con el umbral global) es marcadamente inferior al inglés (85 de 96) y está sesgado por un umbral calibrado globalmente.
- Riesgo de falsos positivos: el autor advierte de que una similitud alta no prueba que un pasaje respalde una afirmación; el umbral debe calibrarse con ejemplos de la colección propia mediante `--threshold`.
- Dependencia externa obligatoria: sin Qwen3-Embedding-0.6B no hay inferencia posible; la revisión concreta del encoder debe ser `97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3`.
- Límite de 512 tokens por entrada, instrucción de consulta incluida; no sirve para documentos largos sin troceado.
- Licencias mixtas: pesos Apache 2.0, pero el código de referencia es AGPL-3.0-or-later, lo que condiciona su reutilización en productos propietarios; los datos de catálogo son CC BY 4.0.
- Redondeos entre backends: el autor indica que otras implementaciones pueden diferir numéricamente de los resultados publicados.
- Se recomienda discreción al manejar el texto de ejemplo del README, por su contenido potencialmente sensible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Apostate-Research/Apostate-Embed-128
- Encoder base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B/tree/97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3
- Búsquedas offline (demo, 192 búsquedas): https://apostate.sh/research/embed/
- Protocolo y datos congelados: https://github.com/amiriteorg/apostate/tree/65f36f3ef9bcccbb3ea24c91862d6b67a0d6b248/research/embed
- Código: https://github.com/amiriteorg/apostate/tree/main/research/embed
- Patrocinador: https://github.com/amiriteorg
- Trabajo previo citado (control de usuario): https://github.com/p-e-w/heretic
