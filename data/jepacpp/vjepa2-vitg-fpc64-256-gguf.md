# jepacpp/vjepa2-vitg-fpc64-256-GGUF

## Resumen

V-JEPA 2 ViT-g/16 (fpc64, 256) es la conversión a GGUF del codificador de vídeo ViT-g/16 de Meta (familia V-JEPA 2), realizada por el usuario jepacpp para el motor jepa.cpp, un runtime en C/C++ basado en ggml que ejecuta el modelo en CPU sin Python ni PyTorch. Es un modelo de extracción de características de vídeo (no un generador de texto) que produce representaciones latentes a partir de clips de 16 a 64 fotogramas, con un parche de 16 píxeles y a resolución de 256x256, y que incluye además el predictor latente enmascarado del original.

Con 1,03 mil millones de parámetros, el modelo resuelve el problema de disponer de un codificador de vídeo auto-supervisado de referencia ejecutable en hardware modesto: la conversión ofrece desde pesos f32 exactos (3,9 GiB) hasta cuantizaciones q4 de 564,8 MiB, con métricas de paridad frente a la referencia de PyTorch publicadas por el autor. La relevancia actual radica en que permite integrar un encoder de vídeo de 40 capas en pipelines ligeros, herramientas de línea de comandos o entornos sin GPU, con un único binario y un único fichero GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (transformador de visión) de 40 capas, dimensión 1408, 22 cabezas, FFN 6144, parche 16, tubelet de 2 fotogramas y RoPE 3D en disposición "tiled" de Meta |
| Parametros totales | 1.034.555.264 (1035 M) según metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de texto; clips de 16 y 64 fotogramas (fpc64 en el nombre; 2048 tokens por clip en las pruebas de paridad) |
| Tipos de cuantizacion | f32, f16, q8_0, q4_0, q4_k (publicados); q4_1, q5_0, q5_1, q5_k y q6_k generables localmente con jepa-quantize |
| Idiomas soportados | No disponible (modelo de visión y vídeo, sin salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, para el motor jepa.cpp (ggml) |

Detalles adicionales: el repositorio ocupa 8,5 GB y el modelo base es facebook/vjepa2-vitg-fpc64-256. La variante -q4_k.gguf porta general.file_type = q4_0 porque la anchura 1408 (5,5 x 256) impide mantener K-quants en las matrices de fila [*, 1408]: 158 matrices quedan en q4_0 y solo 52 (ffn_down) en q4_K.

## Arquitectura y entrenamiento

El modelo es un Vision Transformer con 40 bloques, dimensión de embedding 1408 y 22 cabezas de atención, con anchura de FFN de 6144. Trabaja sobre tubelets de dos fotogramas con parches de 16x16 a 256x256 y codifica la posición con RoPE tridimensional en la disposición *tiled* usada por Meta en V-JEPA 2. Cada clip se procesa completo en un único grafo de cómputo. El paquete GGUF incluye, además del codificador, el predictor latente enmascarado del modelo original, así como las dimensiones, el esquema posicional, la receta de preprocesamiento y las etiquetas de clase cuando existen, de modo que la inferencia solo requiere el binario de jepa.cpp y el fichero GGUF.

Los datos concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada; corresponden al modelo original de Meta, no a esta conversión. La innovación destacable de esta ficha es de ingeniería de despliegue: la cuantización en ggml con verificación de paridad frente a la referencia de PyTorch, medida sobre la salida last_hidden_state (coseno por token), con niveles declarados por el autor (exact, parity y advisory) y con la herramienta jepa-quantize para generar tipos no publicados.

## Capacidades

- Extracción de características de vídeo: produce un vector agregado por clip o el mapa completo de tokens (opciones de pooling mean, cls, lewm y none).
- Procesamiento de clips de 16 a 64 fotogramas en una sola pasada (configuración fpc64, 256x256).
- Inferencia en CPU sin Python ni PyTorch, mediante un binario C/C++ y un fichero GGUF.
- API en C en una sola cabecera (include/jepa.h) para incrustar el modelo en otras aplicaciones.
- Preprocesamiento y etiquetas de clase embebidos en el fichero de pesos.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multilingües: es un codificador de representaciones de vídeo.

## Casos de uso

- Búsqueda y recuperación de vídeo por similitud: calcular el vector pooled de cada clip con --pool mean y almacenarlo en un índice vectorial para búsquedas por vecino más cercano sobre archivos de vídeo.
- Etiquetado y clasificación de vídeo offline: ejecutar el encoder sobre lotes de clips en un servidor sin GPU y alimentar un clasificador ligero entrenado sobre las características extraídas.
- Detección de contenido anómalo o duplicado: comparar representaciones pooled de clips para agrupar vídeos casi idénticos o señalar contenido fuera de distribución.
- Analítica de contenidos audiovisuales: obtener una huella vectorial compacta por clip que permita agrupar, deduplicar y ordenar material de archivo con coste de almacenamiento reducido.
- Investigación en representaciones auto-supervisadas: reproducir el comportamiento de V-JEPA 2 ViT-g en entornos sin PyTorch, comparando f32 frente a cuantizaciones para estudiar el efecto de la precisión en los tokens.
- Integración en aplicaciones de escritorio o embebidas: enlazar la API C de jepa.cpp para incorporar extracción de características de vídeo local sin dependencias de Python.
- Evaluación de cuantización en pipelines propios: generar variantes q6_k u otras con jepa-quantize y medir la degradación del coseno frente a f32 en el dominio concreto de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor publica métricas de paridad frente a la referencia de PyTorch y medidas de velocidad, que se recogen a continuación.

Paridad por fichero:

| Fichero | Tamano | Nivel | Coseno medio | Coseno mediano | Peor token | pooled_mean |
|---|---|---|---|---|---|---|
| f32 | 3946,6 MiB | exact | 1,000000 | 1,000000 | 0,999975 | 1,000000 |
| f16 | 1974,9 MiB | parity | 0,995651 | 0,999836 | 0,3081 | 0,999997 |
| q8_0 | 1056,7 MiB | parity | 0,954860 | 0,995389 | 0,0870 | 0,999956 |
| q4_0 | 564,8 MiB | advisory | 0,911955 | 0,976729 | 0,0361 | 0,997217 |
| q4_k | 564,8 MiB | advisory | 0,909267 | 0,976313 | 0,0752 | 0,996920 |

Velocidad medida en el grafo del codificador a f16: 2384 ms por clip de 16 fotogramas y 16286 ms por clip de 64 fotogramas en 32 hilos sobre un AMD Ryzen Threadripper PRO 7995WX; 142,8 ms para la misma forma en una NVIDIA RTX 4500 Ada Generation. RSS máximo a f16: 2546 MiB. El f32 en CPU presenta un rel_max de 2,3e-03 frente a la referencia, por encima del margen de 1e-03 calibrado con ViT-L, con coseno de 0,999975.

## Requisitos de hardware

- VRAM o memoria para inferencia según el fichero: entre 2546 MiB de RSS máximo a f16 y tamaños de fichero de 564,8 MiB (q4) a 3946,6 MiB (f32); el autor no publica cifras de RSS para el resto de precisiones.
- GPU recomendadas: el autor solo documenta medidas en una NVIDIA RTX 4500 Ada Generation; no hay datos para A100, H100 ni RTX 4090.
- Cabe en CPU de consumo: el diseño de jepa.cpp ejecuta el modelo en CPU sin GPU; en un Threadripper PRO de 96 núcleos con 32 hilos se obtienen 2,4 s por clip de 16 fotogramas y 16,3 s por clip de 64 fotogramas. No hay medidas en CPU de escritorio convencional.
- Opciones de despliegue: jepa.cpp (CLI jepa-embed, API C y biblioteca compartida) compilado con CMake y Ninja; no se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI, al ser un modelo de vídeo y no de lenguaje.
- Latencia y throughput: 2384 ms por clip de 16 fotogramas y 16286 ms por clip de 64 fotogramas en CPU (32 hilos); 142,8 ms por clip en RTX 4500 Ada. No se publica throughput agregado en clips por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto o entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| jepacpp/vjepa2-vitg-fpc64-256-GGUF | 1,03 B | clips de 16-64 fotogramas, 256x256 | Apache 2.0 | GGUF para jepa.cpp |
| facebook/vjepa2-vitg-fpc64-256 | 1,03 B | clips de 16-64 fotogramas, 256x256 | Apache 2.0 (según el modelo base) | Pesos originales de Meta |
| V-JEPA 2 ViT-L | No disponible | No disponible | Apache 2.0 (familia V-JEPA 2) | Referenciado en la documentación de jepa.cpp |
| Otros encoders de vídeo comparables | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos concretos es la del propio modelo base: esta conversión replica las dimensiones, el esquema posicional y la receta de preprocesamiento de facebook/vjepa2-vitg-fpc64-256 y añade ejecución en CPU y cuantizaciones por debajo de 8 bits por peso, con las pérdidas de paridad cuantificadas en la tabla anterior. No hay datos de rendimiento de tareas frente a otros encoders de vídeo en la información disponible.

## Limitaciones y advertencias

- Sesgos: no hay información sobre sesgos en la información proporcionada; al ser un codificador de vídeo no genera texto, pero sus representaciones heredan los sesgos de los datos de entrenamiento del modelo original, no documentados aquí.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, ya que el modelo solo produce características; cualquier error de predicción depende del clasificador o sistema que consuma dichas características.
- Precisión en tokens individuales: a f16 el peor token de un clip de 2048 tokens alcanza un coseno de 0,30 frente a un mediano de 0,99986; el autor recomienda usar pooling (mean o cls) o f32 si se consumen tokens individuales. En q8_0 y q4 el peor token baja a 0,0870 y 0,0361/0,0752 respectivamente.
- Los ficheros q4_0 y q4_k están marcados como advisory (por debajo de 8 bits por peso): las métricas se publican, pero solo se validan los tensores derivados y el top-1.
- El fichero -q4_k.gguf se identifica internamente como general.file_type = q4_0; no es un error, sino consecuencia de la anchura 1408 del modelo.
- La paridad de f32 en CPU tiene un rel_max de 2,3e-03, por encima del margen de 1e-03 calibrado en ViT-L, atribuido a redondeo acumulado en float32 a lo largo de 40 bloques.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de licencia; no se documentan restricciones adicionales.
- No hay soporte de texto, idiomas ni generación; el uso en producción debe limitarse a extracción de características y a los pipelines de vídeo descritos.

## Enlaces

- [Hugging Face: jepacpp/vjepa2-vitg-fpc64-256-GGUF](https://huggingface.co/jepacpp/vjepa2-vitg-fpc64-256-GGUF)
- [Modelo base: facebook/vjepa2-vitg-fpc64-256](https://huggingface.co/facebook/vjepa2-vitg-fpc64-256)
- [Repositorio jepa.cpp](https://github.com/aselimc/jepa.cpp)
- [Cabecera de la API C (jepa.h)](https://github.com/aselimc/jepa.cpp/blob/main/include/jepa.h)
- [Documentación de la API C](https://aselimc.github.io/jepa.cpp/api/)
- [Documentación de paridad](https://aselimc.github.io/jepa.cpp/parity/)
- [Documentación de cuantización](https://aselimc.github.io/jepa.cpp/quantization/)
- [Documentación de precisión](https://aselimc.github.io/jepa.cpp/accuracy/)
- [Documentación de rendimiento](https://aselimc.github.io/jepa.cpp/performance/)
- [Commit de referencia 413006a](https://github.com/aselimc/jepa.cpp/commit/413006a)
- [Paper V-JEPA 2 (arXiv:2506.09985)](https://arxiv.org/abs/2506.09985)
