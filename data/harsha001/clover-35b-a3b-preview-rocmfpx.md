# Harsha001/Clover-35B-A3B-Preview-ROCmFPX

## Resumen

Clover-35B-A3B-Preview es un modelo de lenguaje de difusión por bloques (block diffusion) desarrollado por DiffuSpace, con 34.661.381.759 parámetros totales y aproximadamente 3.000 millones activos por token. Su arquitectura es de mezcla de expertos (MoE) con 256 expertos, 8 activos por token y un experto compartido, y parte de Qwen3.6-35B-A3B como modelo base. Es un modelo exclusivamente de texto con una ventana de contexto de 128K tokens.

La ficha que nos ocupa no documenta el modelo original, sino una cuantización del mismo: el repositorio `Harsha001/Clover-35B-A3B-Preview-ROCmFPX`, publicado por el usuario Harsha001 bajo licencia Apache 2.0. Se trata de una conversión a formato GGUF con los tipos de peso de baja precisión propios de ROCmFPX, un fork de llama.cpp orientado a GPUs AMD (Vulkan y HIP/ROCm), con recetas específicas para hardware Strix Halo. El repositorio ocupa 101,8 GB y acumula 1358 descargas.

Su relevancia es doble: por un lado, ofrece una vía para ejecutar un MoE de 35B en GPUs AMD con tipos de cuantización no estándar; por otro, el autor publica mediciones de divergencia KL, perplejidad y precisión en GSM8K frente al modelo en BF16 y frente a cuantizaciones estándar de llama.cpp. Es importante señalar que los archivos no se han probado en hardware AMD y que requieren una compilación concreta del fork (commit `642acd395` o posterior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con difusión por bloques (block diffusion); 256 expertos, 8 activos por token, 1 experto compartido |
| Parametros totales | 34.661.381.759 |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits), Q6_K_ROCMFPX (6 bits), Q4_0_ROCMFP4_STRIX_O8 (4 bits, embeddings a 8 bits), Q4_0_ROCMFP4_FAST (4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tipos ROCmFPX y ROCmFP4 para el fork de llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un MoE de difusión por bloques derivado de Qwen3.6-35B-A3B: 256 expertos enrutados con 8 activos por token más un experto compartido, lo que da unos 3B de parámetros activos sobre 34,66B totales. La difusión por bloques implica que la generación puede plantearse como denoising de bloques de tokens en lugar de next-token puro; no obstante, las pruebas documentadas en esta ficha se ejecutaron en `llama-server` como modelo autorregresivo convencional (un token a la vez, sin difusión por bloques). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) en la información proporcionada.

La aportación técnica del repositorio es la cuantización. Los cuatro archivos incorporan escalas por tensor: cada matriz de pesos se multiplica por una potencia de dos antes de cuantizar y la inversa se guarda como `<nombre>.scale`, que el fork vuelve a aplicar tras el producto matricial; esto evita que pesos pequeños queden atrapados en la escala de bloque mínima de ROCmFPX. El embedding de tokens usa un tipo estándar de llama.cpp en tres de los archivos (Q8_0 en el de 8 bits y en STRIX_O8, Q6_K en el de 6 bits) y ROCmFP4 en el archivo FAST por velocidad. La medición de calidad se hizo con `llama-perplexity --kl-divergence` contra la conversión BF16 de los pesos originales, sobre 40 fragmentos de 512 tokens de wikitext-2 en CPU.

## Capacidades

- Generación de texto autorregresiva en el backend de llama.cpp; el modelo es exclusivamente de texto.
- Razonamiento matemático verificable: 97 de 100 preguntas de GSM8K correctas en BF16 y en Q4_K_M estándar, con decodificación greedy y modo thinking desactivado.
- Modo thinking conmutable mediante el parámetro `enable_thinking` (las pruebas documentadas lo desactivan).
- Generación por difusión por bloques según el diseño del modelo base, aunque las pruebas de esta ficha usan decodificación token a token.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Evaluación de cuantizaciones en GPUs AMD: el repositorio sirve para comparar los tipos ROCmFPX y ROCmFP4 frente a Q8_0, Q6_K y Q4_K_M estándar en términos de KL, perplejidad y acuerdo en el token más probable, usando el mismo protocolo sobre wikitext-2.
- Despliegue en Strix Halo con 128 GB de memoria unificada: el archivo Q4_0_ROCMFP4_STRIX_O8 (18,8 GB) está pensado para esta plataforma, donde la memoria compartida permite cargar el modelo completo sin GPU dedicada.
- Sustituto de cuantizaciones estándar cuando el espacio es crítico: el archivo FAST (18,5 GB) es 2,4 a 2,7 GB más pequeño que un Q4_K_M estándar (21,2 GB), a costa de mayor divergencia respecto a BF16 (KL 0,1865 frente a 0,1191).
- Razonamiento matemático en producción con recursos ajustados: con 97/100 en GSM8K y sin pérdida medible frente a BF16, el Q4_0_ROCMFP4_STRIX_O8 es apto para pipelines de resolución de problemas aritméticos donde el presupuesto de memoria manda.
- Servicio de texto con contexto largo: la ventana de 128K permite resumir documentos extensos o mantener conversaciones multi-turno largas, siempre que el backend soporte la arquitectura de difusión por bloques del modelo base.
- Validación de la cadena de herramientas ROCmFPX: útil para equipos que integran el fork de llama.cpp en sus pipelines y necesitan archivos de referencia con métricas de calidad publicadas.

## Benchmarks y rendimiento

Calidad de cuantización medida con `llama-perplexity --kl-divergence` contra BF16, 40 fragmentos de 512 tokens de wikitext-2, en CPU. La perplejidad del BF16 en el mismo texto es 9,45.

| Archivo | Tamano | KL a BF16 | Mismo token top | PPL |
|---|---:|---:|---:|---:|
| Q8_0_ROCMFPX | 35,8 GB | 0,0622 | 89,3% | 9,49 |
| Q6_K_ROCMFPX | 28,7 GB | 0,0652 | 88,9% | 9,36 |
| Q4_0_ROCMFP4_STRIX_O8 | 18,8 GB | 0,1848 | 80,9% | 9,92 |
| Q4_0_ROCMFP4_FAST | 18,5 GB | 0,1865 | 80,4% | 9,69 |
| Q8_0 estándar (referencia) | 36,9 GB | 0,0539 | 89,7% | 9,42 |
| Q6_K estándar (referencia) | 28,5 GB | 0,0727 | 88,0% | 9,67 |
| Q4_K_M estándar (referencia) | 21,2 GB | 0,1191 | 84,3% | 9,54 |

GSM8K, primeras 100 preguntas, thinking desactivado, greedy, máximo 1024 tokens por respuesta:

| Archivo | Correctas (de 100) |
|---|---:|
| BF16 | 97 |
| Q4_K_M estándar | 97 |
| Q8_0_ROCMFPX | 99 |
| Q4_0_ROCMFP4_STRIX_O8 | 97 |
| Q4_0_ROCMFP4_FAST | 98 |

En 200 preguntas, BF16 obtuvo 192, Q4_K_M estándar 190 y el archivo de 8 bits 195. El archivo de 6 bits acertó 38 de sus primeras 39 preguntas antes de detener la ejecución por lentitud en la CPU de prueba. Velocidad medida con `llama-bench` (prompt de 512 tokens, 128 generados, 20 hilos) en CPU ARM de un DGX Spark, no en GPU AMD:

| Archivo | Prompt (tok/s) | Generación (tok/s) |
|---|---:|---:|
| Q4_K_M estándar | 99,8 | 22,8 |
| Q8_0_ROCMFPX | 90,3 | 17,3 |
| Q6_K_ROCMFPX | 2,8 | 0,8 |
| Q4_0_ROCMFP4_STRIX_O8 | 21,9 | 2,2 |
| Q4_0_ROCMFP4_FAST | 21,4 | 2,2 |

## Requisitos de hardware

- VRAM o memoria unificada mínima: 18,5 GB para el archivo FAST, 18,8 GB para STRIX_O8, 28,7 GB para el de 6 bits y 35,8 GB para el de 8 bits, más overhead de contexto KV.
- GPU recomendadas: el autor orienta los archivos a GPUs AMD con Vulkan o HIP/ROCm; Strix Halo es el objetivo declarado de la receta STRIX_O8. No hay cifras de rendimiento en GPU AMD publicadas.
- GPU de consumo: los archivos de 4 bits caben en GPUs con 24 GB (por ejemplo, RTX 4090) en teoría, pero no se ha validado su funcionamiento en hardware NVIDIA ni AMD; el archivo de 6 y el de 8 bits requieren 32 GB o más.
- Despliegue: exclusivamente mediante el fork ROCmFPX de llama.cpp, compilado desde el commit `642acd395` (29 de octubre de 2026) o posterior. llama.cpp estándar, LM Studio, Ollama y otras compilaciones de ROCmFPX pueden no cargar estos archivos.
- Latencia y throughput: solo hay medidas en CPU ARM (DGX Spark, 20 núcleos), donde el archivo de 6 bits resulta impracticable (0,8 tok/s de generación) y el de 8 bits alcanza 17,3 tok/s. No hay datos de latencia ni throughput en GPU AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Clover-35B-A3B-Preview (BF16, DiffuSpace) | 34,66B totales, ~3B activos | 128K | Apache 2.0 | safetensors | Modelo original de difusión por bloques |
| Clover-35B-A3B-Preview ROCmFPX (esta ficha) | 34,66B totales, ~3B activos | 128K | Apache 2.0 | GGUF ROCmFPX/ROCmFP4 | Cuantización para fork de llama.cpp en AMD; sin probar en GPU AMD |
| Clover-35B-A3B-Preview GGUF estándar | 34,66B totales, ~3B activos | 128K | Apache 2.0 | GGUF Q8_0/Q6_K/Q4_K_M | Compatible con llama.cpp estándar; mejor KL a igual tamaño en 4 y 8 bits |
| Groot-19B-A3B (referencia citada por el autor) | 19B totales, ~3B activos | no disponible | no disponible | GGUF | Usado solo como punto de comparación de deriva de cuantización (KL 0,008 en Q8_0) |

## Limitaciones y advertencias

- Los archivos no se han probado en hardware AMD; todas las mediciones son en CPU ARM. El rendimiento real en GPU ROCm es desconocido.
- Requieren una compilación específica del fork ROCmFPX (commit `642acd395` o posterior); otras herramientas de inferencia pueden no cargarlos.
- A 4 bits, un Q4_K_M estándar conserva mejor la fidelidad al BF16 (KL 0,1191 frente a 0,1848 y 0,1865) por 2,4 a 2,7 GB más de tamaño; los archivos ROCmFP4 priorizan velocidad y tamaño sobre calidad.
- Todos los archivos de este modelo, estándar y ROCmFPX, se desvían más del BF16 que el mismo tipo de cuantización en otros modelos basados en Qwen3.6 (Q8_0 con KL 0,054 aquí frente a 0,008 en Groot-19B-A3B), según el autor por características del propio modelo.
- El archivo de 6 bits es extremadamente lento en CPU (0,8 tok/s de generación); no es apto para ejecución sin GPU AMD.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles; el modelo base es de texto y no se detalla cobertura lingüística.
- Licencia Apache 2.0 en el repositorio de cuantización, heredada del modelo base; conviene verificar las condiciones del modelo original de DiffuSpace antes de uso comercial.
- No es una release oficial de Clover; el crédito del modelo corresponde a DiffuSpace y el autor del repositorio solo aporta la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Clover-35B-A3B-Preview-ROCmFPX
- Modelo base: https://huggingface.co/Diffuspace/Clover-35B-A3B-Preview
- Código del modelo base (SGLang y llama.cpp): https://github.com/DiffuSpace/Clover-35B-A3B-Preview
- Fork ROCmFPX (HarshaVardhan3002): https://github.com/HarshaVardhan3002/ROCmFPX
- ROCmFPX (charlie12345): https://github.com/charlie12345/ROCmFPX
