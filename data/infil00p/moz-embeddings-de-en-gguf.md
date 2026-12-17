# infil00p/moz-embeddings-de-en-GGUF

## Resumen

`moz-embeddings-de-en-GGUF` es una conversión no oficial y experimental a formato GGUF del modelo de embeddings de frases `Mozilla/moz-embeddings-de-en`, creada por el usuario `infil00p` para pruebas de rendimiento en Firefox. No está publicada ni soportada por Mozilla y puede cambiar o desaparecer sin aviso. El modelo base es un BERT de 12 capas con 384 dimensiones ocultas y un total de 30,8 millones de parámetros, orientado a generar embeddings de frases en alemán e inglés.

La conversión incluye dos ficheros: una cuantización Q8_0 y una versión F16. El pipeline es de extracción de características (feature-extraction): el modelo produce vectores de 256 dimensiones tras aplicar mean pooling, una capa densa (384 → 256 con sesgo) y normalización L2. Las consultas llevan el prefijo `"query: "` y los documentos no; la entrada está limitada a 256 tokens.

Su relevancia es acotada: se trata de una pieza de trabajo en curso para integrar modelos de embeddings BERT en llama.cpp, con dos parches pendientes de upstream (conversor y runtime). Para uso en producción, el propio autor recomienda el modelo oficial de Mozilla.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (12 capas, 384 dimensiones ocultas) |
| Parámetros totales | 30.806.272 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantización | Q8_0, F16 |
| Idiomas soportados | alemán e inglés (según el nombre del modelo base; no se detalla en la model card) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer BERT de 12 capas con 384 dimensiones ocultas y un tokenizador Unigram de 24.000 piezas. Sobre la salida del encoder se aplica mean pooling, seguido de una capa densa (384 → 256 con sesgo) y normalización L2, lo que produce embeddings de 256 dimensiones. Las consultas se prefijan con `"query: "` y los documentos no. La longitud máxima de entrada es de 256 tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO. La conversión GGUF se realizó a partir de la revisión `6fcc011271123ba4db6f3897821702145998799c` del modelo base. Según la model card, la paridad de tokenización con el tokenizador de Hugging Face es completa, y frente al modelo en fp32 los embeddings GGUF son más cercanos que la exportación ONNX en int8.

## Capacidades

- Generación de embeddings de frases para búsqueda semántica y recuperación de información.
- Extracción de características (pipeline `feature-extraction`).
- Soporte bilingüe alemán-inglés según el nombre del modelo base.
- Representación de consultas y documentos con prefijos diferenciados (`"query: "` para consultas).
- Normalización L2 de los vectores de salida, apta para similitud coseno.
- No soporta generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Búsqueda semántica en aplicaciones Firefox: el modelo puede indexar documentos y consultas en alemán e inglés y recuperar resultados por similitud coseno gracias a sus embeddings normalizados de 256 dimensiones.
- Pruebas de rendimiento de inferencia en llama.cpp: sirve para medir latencia y throughput de un encoder BERT cuantizado en Q8_0 frente a F16 dentro del entorno de Firefox.
- Clasificación de texto por similitud: comparar embeddings de frases contra prototipos etiquetados para tareas de enrutamiento o deduplicación.
- Agrupación (clustering) de documentos: agrupar textos cortos en alemán o inglés usando los vectores de 256 dimensiones como entrada a algoritmos de clustering.
- Recuperación aumentada (RAG) en entornos con llama.cpp: integrar el modelo como recuperador en pipelines locales con ventana de 256 tokens por fragmento.
- Validación de parches upstream: verificar la corrección de los parches de conversor y runtime de `bert.cpp` comparando los embeddings GGUF con la referencia de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta paridad de tokenización con el tokenizador de Hugging Face y que los embeddings GGUF son más cercanos al modelo fp32 que la exportación ONNX en int8.

## Requisitos de hardware

- VRAM estimada: inferior a 0,2 GB para F16 (30,8 M de parámetros) y alrededor de 0,05-0,1 GB para Q8_0; el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe en CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, e incluso GPUs integradas) y en CPU.
- Opciones de despliegue: llama.cpp con los dos parches descritos (conversor y runtime `bert.cpp`); la versión estándar de llama.cpp no puede cargar estos ficheros.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `infil00p/moz-embeddings-de-en-GGUF` | 30,8 M | 256 tokens | MIT | GGUF experimental, requiere parches |
| `Mozilla/moz-embeddings-de-en` | 30,8 M | 256 tokens | MIT | Modelo oficial de Mozilla |
| Exportación ONNX int8 del modelo base | 30,8 M | 256 tokens | MIT | Mencionada en la model card, sin enlace |

El modelo oficial de Mozilla es la alternativa recomendada para producción; la conversión GGUF solo aporta valor para pruebas de rendimiento en llama.cpp.

## Limitaciones y advertencias

- Conversión no oficial y experimental: no está publicada ni soportada por Mozilla y puede cambiar o desaparecer sin aviso.
- La versión estándar de llama.cpp no puede cargar los ficheros; se necesitan dos parches no integrados en upstream (conversor y runtime `bert.cpp`).
- Ventana de contexto muy limitada: 256 tokens por entrada.
- Solo cubre alemán e inglés según el nombre del modelo base; no se detallan otros idiomas.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de alucinación no aplicable en el sentido generativo, pero la calidad de recuperación depende de la similitud semántica y del prefijo correcto en consultas.
- Licencia MIT, sin restricciones conocidas para uso comercial, aunque el modelo base es de Mozilla y conviene verificar su licencia original.

## Enlaces

- Hugging Face: https://huggingface.co/infil00p/moz-embeddings-de-en-GGUF
- Modelo base: https://huggingface.co/Mozilla/moz-embeddings-de-en
- Bug de Mozilla (seguimiento de los parches): https://bugzilla.mozilla.org/show_bug.cgi?id=2106499
