# Avifenesh/Qwen4-35B-A3B-NVFP4-MXFP8-SGLang

## Resumen

Qwen4-35B-A3B-NVFP4-MXFP8-SGLang es una cuantización del modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal de tipo image-text-to-text desarrollado por el equipo Qwen. La versión que nos ocupa la publica el usuario Avifenesh y está optimizada específicamente para servir el modelo con SGLang sobre una única GPU Blackwell de 24 GB de VRAM, un escenario tradicionalmente inviable para un modelo de esta envergadura en precisión BF16 (114 GB).

La estrategia de cuantización combina dos formatos: los pesos de los expertos se almacenan en NVFP4 (4 bits en coma flotante, multiplicación nativa en GPUs Blackwell como la RTX 50-series), mientras que las capas densas que procesan cada token (atención, capas de estado Gated DeltaNet, expertos compartidos, router y cabeza de salida) se guardan en MXFP8 (8 bits). La tabla de embeddings de 20.500 millones de valores se comprime a FP8 y se mantiene fuera de la GPU, en memoria del sistema o disco.

El resultado es un checkpoint de 42 GB en disco que cabe en una tarjeta consumer de gama alta y que, según las mediciones del autor, alcanza 83 tok/s en una sola sesión y 182 tok/s con cuatro sesiones concurrentes en una RTX 5090 Laptop, con una divergencia KL de 0,044 a 0,052 en prosa y de 0,041 a 0,064 en código respecto al modelo BF16. Es relevante ahora porque demuestra que un MoE de 56.800 millones de parámetros totales puede servirse en hardware de consumo con pérdida de calidad acotada, aunque el propio autor recomienda la variante con capas densas en BF16 para cargas de trabajo centradas en código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer con capas de estado Gated DeltaNet; modelo multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (según safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B aproximados (según nomenclatura A3B); 8 de 256 expertos por token, 40 capas |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos en NVFP4 (W4); capas densas en MXFP8 (8 bits); tabla de embeddings en FP8; activaciones en 16 bits (W4A16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (layout para SGLang); existen variantes GGUF y Flare en repos hermanos |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas, cada una con 256 redes de expertos de las que se activan 8 por token, más expertos compartidos que procesan todos los tokens. Incorpora además capas de estado Gated DeltaNet, un mecanismo de atención lineal que reduce el coste computacional en secuencias largas, y una cabeza de decodificación especulativa MTP (multi-token prediction) que acelera la generación. Dispone de proyector de visión, lo que habilita la entrada de imágenes junto a texto. En BF16 el modelo ocupa 114 GB, de los cuales unos 60 GiB corresponden a los expertos.

El proceso de cuantización de esta versión, documentado por el autor, aplica tres técnicas sobre los expertos NVFP4: búsqueda de escala por bloque de 16 pesos (eligiendo la escala de menor error en lugar del peso máximo), una matriz de importancia calculada sobre 400 fragmentos de texto y código que pondera el error según el uso real de cada entrada, y una escala potencia de dos por experto para alinear los bloques con el rango preciso del formato de escala de 8 bits. Los pesos de los expertos se cuantizaron una sola vez con el cuantizador NVFP4 de llama.cpp y se copiaron bit a bit a todas las variantes. Las capas densas se mantienen en MXFP8 en este repo (frente a BF16 en el repo hermano) para liberar 1,3 GiB adicionales y alojar más expertos en la GPU, a costa de duplicar aproximadamente la deriva en código. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO).

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), con proyector de visión incluido en la variante GGUF.
- Razonamiento y generación de código, con degradación medida y acotada frente al BF16.
- Decodificación especulativa mediante cabeza MTP, que acelera la inferencia.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no confirmado en la información disponible.

## Casos de uso

- Servicio de chat en una sola GPU de 24 GB: el checkpoint de 42 GB en disco permite cargar el modelo en una RTX 5090 u otra Blackwell consumer y atender conversaciones a 83 tok/s en una sesión, lo que lo hace apto para prototipos y despliegues de borde sin clúster.
- Atención al cliente automatizada: la arquitectura MoE con 3B de parámetros activos mantiene un coste por token bajo y permite gestionar conversaciones multi-turno; conviene verificar la longitud de contexto real antes de fijar el diseño.
- Procesamiento de documentos con imágenes: al ser un modelo image-text-to-text, puede extraer información de capturas, formularios o diagramas combinándolos con instrucciones textuales.
- Generación de código en entornos con GPU limitada: el autor advierte que la variante MXFP8 pierde más calidad en código que la BF16, por lo que este repo es adecuado para tareas de código no críticas o para las que se priorice el throughput; para código en producción recomienda el repo hermano con capas densas en BF16.
- Inferencia concurrente de bajo coste: con 182 tok/s agregados en cuatro sesiones simultáneas, es viable montar un pequeño servicio multiusuario en una única tarjeta.
- Evaluación e investigación de cuantización: los scripts del repositorio qwen4-flare-recipe permiten reproducir las mediciones de KL y top-1, útil para estudiar el impacto de NVFP4 y MXFP8 en modelos MoE.
- Despliegue en pipelines SGLang o vLLM: el layout de safetensors está pensado para estos motores, que mantienen la tabla de embeddings FP8 en memoria del sistema o disco en lugar de la GPU.

## Benchmarks y rendimiento

Mediciones del autor sobre una RTX 5090 Laptop (24 GB). KL es la divergencia respecto al modelo BF16 en 1.116 posiciones fijas (744 de prosa de Wikipedia, 372 de código C++); top-1 es la coincidencia del siguiente token.

| Configuración | KL prosa | KL código | top-1 prosa | top-1 código | tok/s, 1 sesión | tok/s, 4 sesiones |
|---|---|---|---|---|---|---|
| Flare, densas BF16 | 0,049 | 0,042 | 92,1% | 96,6% | 94 | 175 |
| Flare, densas MXFP8 | 0,059 | 0,082 | 91,2% | 95,8% | 120 | 203 |
| SGLang, densas BF16 | 0,043 | 0,030 | 90,1% | 96,9% | en medición | en medición |
| SGLang, densas MXFP8 (este repo) | 0,044 a 0,052 | 0,041 a 0,064 | 89,1% | 97,9% | 83 | 182 |
| llama.cpp, GGUF | 0,044 a 0,047 | 0,029 a 0,036 | 87% | 97,9% | 99 a 102 | 196 a 204 |
| Referencia: mismos expertos con activaciones de 4 bits en Flare | 0,083 | 0,092 | 89,2% | 95,5% | 117 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el diseño apunta a 24 GB, el mínimo para alojar los expertos NVFP4 y las capas densas MXFP8 en una GPU Blackwell. La tabla de embeddings FP8 (19,1 GiB) queda en memoria del sistema o disco.
- GPU recomendadas: RTX 5090 (medida por el autor), otras RTX 50-series y GPUs Blackwell con soporte nativo de NVFP4; el formato NVFP4 requiere multiplicación nativa en hardware Blackwell.
- Cabe en GPU consumer: sí, en RTX 5090 y presumiblemente en el resto de la gama RTX 50-series con 24 GB o más; no es compatible con generaciones anteriores sin conversión.
- Despliegue: SGLang (objetivo principal), vLLM; existen variantes para Flare (NVIDIA hyperflare) y llama.cpp (GGUF con cabeza MTP y proyector de visión).
- Rendimiento medido: 83 tok/s en una sesión y 182 tok/s en cuatro sesiones concurrentes en RTX 5090 Laptop; el repo hermano Flare MXFP8 alcanza 120 y 203 tok/s respectivamente.
- Almacenamiento: 44,4 GB de repositorio, 42 GB de checkpoint en disco.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Qwen4-35B-A3B NVFP4/MXFP8 SGLang) | 56,8B totales, ~3B activos | no disponible | NVFP4 expertos + MXFP8 densas, W4A16 | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-NVFP4 (repo hermano, SGLang/vLLM) | 56,8B totales, ~3B activos | no disponible | NVFP4 expertos + BF16 densas | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-NVFP4-MXFP8-Flare | 56,8B totales, ~3B activos | no disponible | NVFP4 expertos + MXFP8 densas, motor Flare | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-NVFP4-MTP-GGUF | 56,8B totales, ~3B activos | no disponible | NVFP4 en GGUF, con MTP y visión | apache-2.0 | Hugging Face |

Las cuatro variantes comparten exactamente los mismos pesos de expertos NVFP4; difieren en el formato de las capas densas y en el motor de inferencia objetivo. No se dispone de datos de benchmarks estándar para comparar con modelos de otros autores.

## Limitaciones y advertencias

- Pérdida de calidad medible: la divergencia KL frente al BF16 es de hasta 0,052 en prosa y 0,064 en código, con top-1 del 89,1% en prosa; el autor señala que las capas densas en 8 bits duplican aproximadamente la deriva en código respecto a mantenerlas en BF16.
- Recomendación del autor: para cargas centradas en código o con más VRAM disponible, usar el repo hermano con capas densas en BF16.
- Dependencia de hardware: NVFP4 requiere GPUs Blackwell (RTX 50-series o superior) para multiplicación nativa; en otras arquitecturas el rendimiento o la compatibilidad pueden degradarse.
- La cuantización W4A4 (activaciones de 4 bits) se midió como la mayor pérdida en prosa, tres veces la de las capas densas en 8 bits; este checkpoint declara W4A16 y no debe servirse con activaciones cuantizadas a 4 bits si se busca fidelidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; aplica el riesgo habitual de los modelos generativos.
- Idiomas soportados y longitud de contexto: no disponibles; conviene verificarlos antes de usarlo en producción multilingüe o con prompts largos.
- Licencia apache-2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de las mediciones del autor.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-MXFP8-SGLang
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo hermano BF16 (SGLang/vLLM): https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4
- Repo Flare BF16: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-Flare
- Repo Flare MXFP8: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-MXFP8-Flare
- Repo GGUF para llama.cpp: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-MTP-GGUF
- Scripts y receta de cuantización: https://github.com/avifenesh/qwen4-flare-recipe
