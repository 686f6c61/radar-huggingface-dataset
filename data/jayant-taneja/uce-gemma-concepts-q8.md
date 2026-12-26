# jayant-taneja/uce-gemma-concepts-q8

## Resumen

UCE Gemma concepts Q8 es una conversion no oficial del nivel de conceptos ("concept layer") del modelo UCE Gemma, desarrollado por Kenny Peng, Jon Kleinberg y Nikhil Garg. Se trata de una unica capa lineal que proyecta un embedding de texto de 768 dimensiones generado por EmbeddingGemma 2 sobre un espacio de 62.311 conceptos etiquetados, devolviendo una lista corta de conceptos activos como "Healthcare and medical topics".

El valor practico de esta version cuantizada reside en su tamano: 48 MB frente a los 192 MB del original, lo que permite incrustar la capa de conceptos en una pagina web junto con la version de 8 bits de EmbeddingGemma 2 en ONNX. De este modo, un desarrollador puede extraer etiquetas interpretables de un texto sin enviar datos a un servidor.

El repo no incluye el modelo de embeddings: contiene exclusivamente la capa de conceptos en int8 simetrico con una escala por concepto, el fichero de etiquetas `concepts.json` y el umbral global de los autores originales (0,92278) junto con la regla de seleccion `top_k`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Capa lineal unica (62.311 x 768) con sigmoide independiente por concepto, aplicada sobre embeddings de EmbeddingGemma 2 |
| Parametros totales | Aproximadamente 47,9 M en la capa de conceptos (62.311 x 768 pesos); el modelo de embeddings base no esta incluido |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el contexto lo fija el modelo de embeddings que se use; la model card no lo indica) |
| Tipos de cuantizacion | int8 simetrico con una escala por concepto |
| Idiomas soportados | No disponible; heredaria los de EmbeddingGemma 2, no declarados en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`concepts.q8.safetensors`) mas `concepts.json` con etiquetas y reglas de seleccion |

## Arquitectura y entrenamiento

EmbeddingGemma 2 (congelado, mean-pooled, L2-normalizado) convierte un texto en un vector `x` de 768 dimensiones. Sobre ese vector se aplica una capa lineal con 62.311 salidas independientes y una sigmoide por concepto: `score = sigmoid(Wx + b)`, donde `W` tiene dimensiones 62.311 x 768. Un concepto se considera activo si figura entre los `top_k` mejor puntuados (128 en la configuracion de los autores originales) y su score supera el umbral global 0,92278. Los scores no estan calibrados.

Esta version concreta es una conversion no oficial: sustituye `W` por una version int8 simetrica con una escala por concepto, mantiene `bias` sin cambios y conserva las dos reglas de seleccion originales en `concepts.json`. Ademas, el fichero incluye para cada concepto su etiqueta y su tipo (`0` semantico, `1` lexico, `2` estructura linguistica), en el mismo orden que las filas de `W`. La model card no detalla el proceso de entrenamiento del modelo original, solo remite a la pagina de los autores.

## Capacidades

- Extraccion de conceptos nombrados a partir de un embedding de texto: devuelve hasta 128 etiquetas de un vocabulario de 62.311.
- Clasificacion de cada concepto en tres tipos: semantico, lexico y estructura linguistica.
- Interpretabilidad de embeddings: permite explicar que temas contiene un texto sin generar lenguaje natural.
- Integracion en navegador: el tamano de 48 MB y el formato safetensors permiten combinarlo con compilaciones ONNX de 8 bits de EmbeddingGemma 2.
- No incluye, por si solo, generacion de texto, razonamiento, codigo, vision, tool calling ni capacidad multilingue declarada: depende completamente del modelo de embeddings que se le pase.
- El calculo es una multiplicacion matriz-vector (62.311 x 768) seguida de umbralizacion, adecuada para ejecucion en CPU o WebAssembly.

## Casos de uso

- Etiquetado de textos en el navegador: con EmbeddingGemma 2 en ONNX de 8 bits y esta capa, se pueden clasificar frases o articulos por temas sin servidor, utiles en herramientas de privacidad o extensiones de navegador.
- Moderacion y filtrado de contenido: la lista de conceptos activos (por ejemplo, temas medicos, legales o financieros) sirve como senal interpretable para enrutar o revisar textos antes de publicarlos.
- Organizacion y enriquecimiento de bases documentales: asignar etiquetas semanticas a titulos y resumenes de articulos o tickets para construir indices navegables sin un modelo generativo.
- Deteccion de topicos en atencion al cliente: los conceptos lexicos y semanticos permiten agrupar consultas por tematica y derivarlas al equipo adecuado con un coste computacional minimo.
- Analisis de corpus para investigacion: estudiar la distribucion de conceptos en colecciones de textos, comparando categorias semanticas frente a las puramente lexicas o de estructura linguistica.
- Explicabilidad de sistemas de recomendacion o recuperacion: al puntuar con conceptos los documentos recuperados por un buscador semantico, se puede mostrar al usuario una justificacion breve y legible de por que aparecen.
- Aprendizaje y prototipado en interpretabilidad: al ser una capa lineal sobre embeddings congelados, resulta adecuada para demostrar tecnicas de interpretabilidad en asignaturas o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el pipeline completo; la capa de conceptos ocupa 48 MB en disco y su multiplicacion matriz-vector en float32 requiere aproximadamente 190 MB de memoria de trabajo.
- GPU recomendadas: no se especifican; al ser una unica capa lineal, cualquier GPU, CPU o entorno WebAssembly es suficiente.
- Cabe en cualquier GPU consumer, e incluso en CPU o en el navegador, siempre que el modelo de embeddings base se ejecute en el mismo dispositivo.
- Opciones de despliegue: carga mediante `safetensors.numpy` en Python o en JavaScript/WASM; no hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada. La operacion principal es una multiplicacion de 62.311 x 768 elementos por embedding procesado.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Conceptos | Formato | Licencia |
|---|---|---|---|---|---|
| jayant-taneja/uce-gemma-concepts-q8 | Capa de conceptos cuantizada | 48 MB | 62.311 | safetensors int8 | Apache 2.0 |
| klpeng/uce-gemma | Capa de conceptos original | 192 MB | 62.311 | safetensors float | Apache 2.0 |
| onnx-community/embeddinggemma-2-ONNX | Modelo de embeddings (dependencia) | no disponible | no aplica | ONNX | no disponible |

## Limitaciones y advertencias

- Es una conversion no oficial realizada por un tercero; los autores del metodo original no la han validado ni la respaldan explicitamente.
- La cuantizacion a int8 con una escala por concepto puede alterar ligeramente los scores respecto al original; la model card no documenta la magnitud del error.
- Los scores no estan calibrados: hay que reutilizar el umbral 0,92278 y la regla `top_k` de los autores originales o recalibrarlos.
- Requiere suministrar embeddings de EmbeddingGemma 2 con un preprocesado especifico: prefijo `title: none | text: `, media de todos los tokens (incluido el prefijo) y normalizacion L2. Un preprocesado incorrecto invalida las puntuaciones.
- No es un modelo generativo: no produce texto, no razona y no puede usarse para tareas conversacionales por si solo.
- No se declaran idiomas soportados; la cobertura linguistica dependera de los conceptos presentes en el vocabulario y del modelo de embeddings.
- Licencia Apache 2.0 heredada; el fichero `NOTICE` del repo documenta los cambios realizados respecto al original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jayant-taneja/uce-gemma-concepts-q8
- Modelo base UCE Gemma: https://huggingface.co/klpeng/uce-gemma
- Pagina del metodo UCE: https://kennypeng.me/uce
- EmbeddingGemma 2 ONNX (8 bits): https://huggingface.co/onnx-community/embeddinggemma-2-ONNX
- Video explicativo incluido en el repo: https://huggingface.co/jayant-taneja/uce-gemma-concepts-q8/resolve/main/uce-structure.mp4
