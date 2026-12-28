# jepacpp/vjepa2-vitg-fpc64-256-GGUF

## Resumen

V-JEPA 2 ViT-g/16 (fpc64, 256) es el codificador de vídeo de Meta de la familia V-JEPA 2, un modelo de 1.034.555.264 parámetros que aprende representaciones espacio-temporales mediante predicción en el espacio latente, sin reconstrucción de píxeles. Esta ficha cubre la conversión a GGUF publicada por el usuario `jepacpp` para jepa.cpp, un motor en C/C++ basado en ggml que ejecuta el modelo en CPU sin Python ni PyTorch.

El repositorio incluye el codificador ViT-g/16 (40 capas, dimensión 1408, 22 cabezas, FFN 6144, patch 16, tubelet de 2 fotogramas, resolución 256x256) junto con su predictor latente enmascarado. La relevancia práctica es que permite extraer características de vídeo sin pila de Python: dimensiones, esquema posicional (RoPE 3D en disposición *tiled*), receta de preprocesado y etiquetas viajan dentro del propio archivo GGUF.

Se publican cinco cuantizaciones (f32, f16, q8_0, q4_0 y q4_k) con verificaciones de paridad frente a la referencia de PyTorch y sumas SHA-256. El repo ocupa 8,5 GB y, en el momento de la consulta, registra 678 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-g/16 (transformer de vídeo con RoPE 3D en disposición tiled) más predictor latente enmascarado |
| Parametros totales | 1.034.555.264 (1035 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como ventana de tokens de texto; clips de 16 a 64 fotogramas y hasta 2048 tokens por clip según los artefactos de paridad |
| Tipos de cuantizacion | f32, f16, q8_0, q4_0, q4_k (también generables localmente con `jepa-quantize`: q4_1, q5_0, q5_1, q5_k, q6_k) |
| Idiomas soportados | no disponible (modelo de visión/vídeo, sin interfaz de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería jepa.cpp) |

Dimensiones internas: profundidad 40, dimensión 1408, 22 cabezas, FFN 6144 (1408x48/11), patch 16, tubelet 2, entrada 256x256.

## Arquitectura y entrenamiento

El modelo es un transformer de visión para vídeo (ViT-g/16) que procesa clips como tubelets de dos fotogramas con parches de 16x16, aplicando RoPE 3D en la disposición *tiled* de Meta y ejecutando el clip completo en un único grafo. La familia V-JEPA 2 se entrena con objetivos de predicción en el espacio latente (JEPA), es decir, prediciendo representaciones de regiones enmascaradas en lugar de píxeles; esta conversión incluye tanto el codificador como el predictor latente enmascarado.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La model card sí documenta el pipeline de conversión y validación: cada archivo GGUF se compara con la referencia de PyTorch mediante `tests/test-parity` en backend CPU, con métricas de coseno por token y sobre la característica agregada (`pooled_mean`). Los niveles declarados son `exact` (f32), `parity` (f16, q8_0) y `advisory` (q4_0, q4_k, por debajo de 8 bits por peso).

## Capacidades

- Extracción de características de vídeo: genera un vector agregado (`--pool mean`, `cls`, `lewm`) o el mapa completo de tokens (`--pool none`).
- Procesamiento de clips de 16 a 64 fotogramas en una sola pasada del grafo.
- Predicción latente enmascarada mediante el predictor incluido en el archivo.
- Inferencia en CPU pura con un único binario y un único GGUF, sin Python ni PyTorch.
- API en C de una sola cabecera (`include/jepa.h`).
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multilingües: es un codificador de vídeo, no un modelo de lenguaje.

## Casos de uso

- Búsqueda y recuperación de vídeo: extraer el vector `pooled_mean` de cada clip con `jepa-embed` y almacenarlo en un índice vectorial para búsqueda por similitud sobre catálogos grandes, sin dependencias de Python en el servidor.
- Etiquetado y clasificación de vídeo a escala: usar las características agregadas como entrada de un clasificador ligero en pipelines de moderación o catalogación de archivo audiovisual.
- Detección de duplicados y near-duplicates: comparar características agregadas de clips para deduplicar ingestas de vídeo antes de almacenarlas.
- Sistemas embebidos o entornos sin GPU: el motor ggml permite ejecutar el codificador en CPU; con q4_0 o q4_k el archivo ocupa 564,8 MiB, viable en dispositivos con memoria limitada.
- Preprocesado de datasets para entrenamiento: generar representaciones latentes offline de grandes corpus de vídeo para entrenar cabezas downstream (acción, escena, temporal).
- Análisis temporal con mapa de tokens: usando `--pool none` se obtiene el mapa completo de tokens (hasta 2048 tokens por clip) para tareas que requieren localización temporal, con la advertencia de usar f32 si se consumen tokens individuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval ni métricas de tarea). Los únicos datos medidos son de paridad numérica frente a la referencia de PyTorch y de velocidad:

| Archivo | Tamano | Nivel | cos mean | cos median | peor token | pooled_mean |
|---|---|---|---|---|---|---|
| f32 | 3946,6 MiB | exact | 1,000000 | 1,000000 | 0,999975 | 1,000000 |
| f16 | 1974,9 MiB | parity | 0,995651 | 0,999836 | 0,3081 | 0,999997 |
| q8_0 | 1056,7 MiB | parity | 0,954860 | 0,995389 | 0,0870 | 0,999956 |
| q4_0 | 564,8 MiB | advisory | 0,911955 | 0,976729 | 0,0361 | 0,997217 |
| q4_k | 564,8 MiB | advisory | 0,909267 | 0,976313 | 0,0752 | 0,996920 |

Velocidad medida en f16 con 32 hilos: 2384 ms por clip de 16 fotogramas y 16286 ms por clip de 64 fotogramas en AMD Ryzen Threadripper PRO 7995WX (96 núcleos, CPU); 142,8 ms para la misma forma en NVIDIA RTX 4500 Ada Generation. RSS pico en f16: 2546 MiB.

## Requisitos de hardware

- Memoria: RSS pico de 2546 MiB en f16; el archivo f32 ocupa 3946,6 MiB y q8_0 1056,7 MiB; q4_0 y q4_k 564,8 MiB.
- GPU: los datos publicados incluyen una medición en NVIDIA RTX 4500 Ada Generation (142,8 ms por clip en f16). No hay cifras publicadas para A100, H100 ni RTX 4090.
- Consumer GPU: cabe en GPU de consumo por tamaño (q4_0/q4_k por debajo de 0,6 GB de pesos); no se han publicado mediciones en tarjetas consumer concretas.
- Despliegue: jepa.cpp (compilación con CMake y Ninja, binario `jepa-embed`, `-t` para hilos); no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia: 2384 ms (16 fotogramas) y 16286 ms (64 fotogramas) en CPU de 96 núcleos con 32 hilos; 142,8 ms en RTX 4500 Ada en f16.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jepacpp/vjepa2-vitg-fpc64-256-GGUF | 1035 M | clips de 16-64 fotogramas, 256x256 | paridad cos mean 0,9957 en f16 respecto a PyTorch | Apache 2.0 | GGUF en Hugging Face, motor jepa.cpp |
| facebook/vjepa2-vitg-fpc64-256 (original) | 1035 M | clips de 64 fotogramas, 256x256 (según nombre fpc64) | referencia de PyTorch frente a la que se valida esta conversión | Apache 2.0 | pesos originales en Hugging Face |
| Otras variantes ViT de la familia V-JEPA 2 | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: el resto de variantes de la familia (por ejemplo, ViT-L o ViT-H) se mencionan de forma indirecta en la model card al hablar de calibración de cotas de paridad en ViT-L, pero no se aportan especificaciones.

## Limitaciones y advertencias

- No es un modelo generativo de texto: no admite prompts, tool calling ni conversación; solo produce características.
- En f16, q8_0 y cuantizaciones inferiores el peor token puede degradarse de forma severa (coseno 0,3081 en f16, 0,0870 en q8_0, 0,0361 en q4_0) aunque la característica agregada se mantenga por encima de 0,9969. Si se consumen tokens individuales, hay que usar f32 o agregar con pooling.
- El `rel_max` de f32 en CPU (2,3e-03) supera la cota calibrada con ViT-L (1e-03) en uno de seis clips de calibración, por acumulación de redondeo en float32 a lo largo de 40 bloques.
- Los archivos q4_0 y q4_k están en nivel `advisory`, no de paridad: solo se validan tensores derivados y top-1.
- `-q4_k.gguf` se autoinforma como `general.file_type = q4_0` porque el ancho 1408 no es múltiplo de 256, de modo que la mayoría de matrices caen a q4_0 (158 q4_0 frente a 52 q4_K); el campo refleja el tipo más común.
- Sesgos y riesgos de alucinación en tareas downstream: no disponibles en la información proporcionada; dependen de los datos de entrenamiento de Meta, no documentados aquí.
- Idiomas: no aplica; el modelo no procesa texto.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso; el original es de Meta.
- Verificar la integridad de la descarga con `sha256sum -c` usando las sumas completas publicadas en la model card.

## Enlaces

- Repositorio GGUF: https://huggingface.co/jepacpp/vjepa2-vitg-fpc64-256-GGUF
- Modelo base: https://huggingface.co/facebook/vjepa2-vitg-fpc64-256
- Motor jepa.cpp: https://github.com/aselimc/jepa.cpp
- API en C: https://aselimc.github.io/jepa.cpp/api/
- Documentación de paridad: https://aselimc.github.io/jepa.cpp/parity/
- Documentación de cuantización: https://aselimc.github.io/jepa.cpp/quantization/
- Documentación de precisión: https://aselimc.github.io/jepa.cpp/accuracy/
- Documentación de rendimiento: https://aselimc.github.io/jepa.cpp/performance/
- Artículo arXiv: arxiv:2506.09985
