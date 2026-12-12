# BTX24/BTX24-Bilge-Embedding-1B-INT2-G32

## Resumen

BTX24-Bilge-Embedding-1B-INT2-G32 es una cuantizacion experimental de 2 bits del modelo de embeddings turco Bilge-embedding-1B, desarrollado originalmente por TUBITAK BILGEM y cuantizado por el usuario BTX24. El modelo transforma texto en turco en vectores densos de 2048 dimensiones, normalizados L2, y esta pensado para tareas de recuperacion de informacion y busqueda semantica en ese idioma. Su interes principal radica en la compresion extrema: los pesos ocupan 378,04 MiB frente a los 2418,64 MiB del original en BF16, una reduccion del 84,37 por ciento.

La cuantizacion emplea un esquema de 2 bits por peso con cuatro niveles posibles (-3, -1, +1, +3) y escalas compartidas por grupos de 32 valores consecutivos (G32) dentro de cada fila de matriz. Se aplica a las capas lineales y a la tabla de embeddings de tokens, mientras el resto de tensores se conserva en su precision original. El runtime de PyTorch descomprime cada matriz a coma flotante bajo demanda.

Se trata de una version experimental y de autorizacion incierta: el autor advierte explicitamente de que no se han incluido mediciones completas en TQuAD ni SciFact-TR, y la evaluacion publicada se limita a cuatro consultas de prueba. Es relevante para quien necesite desplegar busqueda semantica en turco con huella de memoria minima, pero no debe considerarse un sustituto validado del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivada de Llama, segun tags), orientada a embeddings |
| Parametros totales | 1B (modelo base Bilge-embedding-1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT2 con escala de grupo G32 (2 bits por peso, 4 niveles) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (license: other) |
| Formato de pesos | safetensors con codigo personalizado (custom_code), 378,04 MiB en disco |
| Dimension del embedding | 2048, normalizado L2 |
| Tamano del repo | 0,4 GB |
| Modelo base | BILGEM-AI/Bilge-embedding-1B (revision fe3d333f21dca7dc28d62bffc9d9a8660f2efd16) |

## Arquitectura y entrenamiento

El modelo parte de Bilge-embedding-1B, un encoder de 1B de parametros especializado en turco que produce representaciones de 2048 dimensiones. La cuantizacion de BTX24 no reentrena el modelo: convierte los pesos de las capas lineales y de la tabla de embeddings de tokens a un esquema de 2 bits. Cada peso se codifica con uno de cuatro niveles simetricos (-3, -1, +1, +3), y el factor de escala se calcula por grupo de 32 valores consecutivos dentro de una misma fila de matriz, mediante cuatro actualizaciones de minimos cuadrados. En una fila de 2048 columnas hay, por tanto, 64 escalas FP16. En un grupo completo, los codigos ocupan 8 bytes y la escala 2 bytes.

El resto de tensores (normalizaciones, sesgos y otros) se mantiene en la precision del modelo fuente. Durante la inferencia, el runtime de PyTorch reconstruye cada matriz lineal en coma flotante cuando se necesita y, en la tabla de embeddings, solo descomprime las filas efectivamente utilizadas. El autor no documenta el proceso de entrenamiento original (numero de tokens, composicion del corpus ni si hubo ajuste con datos de pares consulta-documento), por lo que esos datos deben consultarse en la model card del modelo base.

## Capacidades

- Generacion de embeddings de texto en turco para recuperacion densa (feature-extraction).
- Codificacion diferenciada por tarea: el encoder acepta `task="query"` y `task="document"`, lo que permite el patron asimetrico habitual en busqueda semantica.
- Vectores de 2048 dimensiones normalizados L2, comparables mediante producto escalar o similitud coseno.
- Ranking de documentos por relevancia semantica frente a una consulta.
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es exclusivamente un modelo de representaciones.
- No dispone de tool calling, function calling ni capacidades de agente.
- No soporta vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al turco segun la model card.

## Casos de uso

- Busqueda semantica en turco con presupuesto de memoria minimo: el modelo cabe en 378 MiB de pesos, lo que permite indexar y consultar corpus turcos en entornos con RAM o VRAM muy limitada, siempre que se acepte la perdida de precision documentada.
- Atencion al cliente automatizada: el ejemplo de la model card (consultas sobre envios, contrasenas, reuniones e devoluciones) muestra el patron de recuperar la respuesta correcta de una base de conocimiento y pasarla a un generador. Adecuado por su bajo coste de despliegue.
- Enrutamiento de tickets de soporte: codificar el asunto y el cuerpo de cada ticket y compararlos contra categorias predefinidas para asignar colas de trabajo, con la ventaja de que el modelo entero ocupa menos de 0,4 GB.
- Deduplicacion y agrupamiento de documentos: generar embeddings de articulos o registros turcos y agrupar por similitud coseno para detectar duplicados o construir clusters tematicos.
- Busqueda en bases documentales internas de empresas turcas: desplegar un indice vectorial sobre corpus propios con un coste de almacenamiento reducido, ya que los pesos no requieren GPU de gama alta.
- Prototipado rapido en entornos de desarrollo sin GPU: al ser un modelo de 1B cuantizado a 2 bits, puede ejecutarse en CPU para validar pipelines de recuperacion antes de migrar a una version de mayor precision.
- Filtrado previo en pipelines RAG: usar esta version como primera etapa de recuperacion barata y reservar un modelo mayor para el re-ranking final.

## Benchmarks y rendimiento

Los unicos datos publicados son la prueba de recuperacion con cuatro consultas y cinco documentos descrita en la model card. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de TQuAD o SciFact-TR.

| Version | Pesos (MiB) | Documento correcto en primera posicion | Mismo primer documento que BF16 | Coseno de consulta | Coseno de documento | MRR@5 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 | 2418,64 | 4/4 | 4/4 | 1,000000 | 1,000000 | no disponible |
| INT2-G32 | 378,04 | 3/4 | 3/4 | 0,389536 | 0,497616 | 0,875000 |
| INT2-G64 | 340,26 | 2/4 | 2/4 | 0,307231 | 0,435654 | no disponible |
| INT2-G128 | 321,36 | 2/4 | 2/4 | 0,290951 | 0,409074 | 0,750000 |
| INT2-G256 | 311,91 | 2/4 | 2/4 | 0,238826 | 0,416953 | 0,708333 |

El autor senala que la prueba es un control de busqueda con solo cuatro consultas, insuficiente para extraer conclusiones estadisticas. La similitud coseno entre los vectores INT2-G32 y los BF16 (0,39 en consultas y 0,50 en documentos) indica una divergencia considerable en el espacio de representacion, aunque el ranking se mantenga parcialmente.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 378,04 MiB. El runtime descomprime matrices lineales a coma flotante bajo demanda, por lo que el pico de memoria depende de la capa activa; en la practica, un presupuesto de 1 a 2 GB de RAM o VRAM es suficiente para inferencia por lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria, incluidas GTX 1650, RTX 3050 o superiores. Para lotes grandes, RTX 4090, A100 o H100 aportan margen de sobra.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: el modelo requiere el codigo personalizado `bilge_lowbit` incluido en el repositorio y no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que no reconocen este esquema de cuantizacion. El autor documenta el uso con `transformers==4.57.1`, `accelerate`, `safetensors` y `huggingface_hub<1`.
- Latencia y throughput: no disponibles. La descompresion en tiempo de ejecucion anade coste frente a un modelo ya en BF16, por lo que la ventaja es de almacenamiento y no necesariamente de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Pesos en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BTX24-Bilge-Embedding-1B-INT2-G32 | 1B | no disponible | 2048 | 378,04 MiB | bilge-community-1.0 | Hugging Face |
| BILGEM-AI/Bilge-embedding-1B (BF16) | 1B | no disponible | 2048 | 2418,64 MiB | bilge-community-1.0 | Hugging Face |
| BTX24-Bilge-Embedding-1B-INT2-G64 | 1B | no disponible | 2048 | 340,26 MiB | bilge-community-1.0 | Hugging Face |
| BTX24-Bilge-Embedding-1B-INT2-G128 | 1B | no disponible | 2048 | 321,36 MiB | bilge-community-1.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo publicadas por el autor, ya que la informacion disponible no incluye otros modelos de embeddings en turco con los que contrastar parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Version experimental: el autor la etiqueta explicitamente como tal y no incluye mediciones completas en TQuAD ni SciFact-TR.
- Evaluacion insuficiente: la unica prueba publicada usa cuatro consultas y cinco documentos, por lo que no permite estimar el rendimiento en produccion.
- Divergencia respecto a BF16: la similitud coseno media entre vectores INT2-G32 y BF16 es de 0,39 en consultas y 0,50 en documentos, lo que indica una perdida sustancial de fidelidad en las representaciones.
- Fallo documentado: en la consulta sobre restablecimiento de contrasena, el modelo devuelve como primer resultado un documento sobre envios, incorrecto.
- Solo turco: la model card declara unicamente el idioma tr; no hay evidencia de calidad en otros idiomas.
- Licencia restrictiva: bilge-community-1.0 (license: other) incluye condiciones de uso y atribucion recogidas en LICENSE, NOTICE y TRADEMARK.md del repositorio. Es imprescindible revisarlas antes de cualquier uso comercial.
- Dependencia de codigo personalizado: requiere cargar `bilge_lowbit` desde el repositorio y una version concreta de `transformers`, lo que complica la integracion con stacks estandar de inferencia.
- Riesgo de alucinacion: al ser un modelo de embeddings no genera texto, pero un ranking erroneo puede propagar respuestas incorrectas en un pipeline RAG.
- Sin datos sobre sesgos: no se documentan sesgos conocidos ni evaluaciones de equidad.
- Sin soporte en herramientas de despliegue habituales: no hay integracion con vLLM, llama.cpp, Ollama ni TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT2-G32
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Revision concreta del modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B/tree/fe3d333f21dca7dc28d62bffc9d9a8660f2efd16
- Resultados de recuperacion de las cuatro consultas: ./retrieval_results.json (en el repositorio del modelo)
- Licencia: ./LICENSE (en el repositorio del modelo)
- Atribuciones: ./NOTICE (en el repositorio del modelo)
- Marcas: ./TRADEMARK.md (en el repositorio del modelo)
- Licencia Bilge: https://bilge.gov.tr/license/
