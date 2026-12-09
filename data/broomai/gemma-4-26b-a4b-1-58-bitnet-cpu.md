# BroomAI/Gemma-4-26B-A4B-1.58-Bitnet-CPU

## Resumen

Gemma-4-26B-A4B-1.58-Bitnet-CPU es una conversión del modelo multimodal Gemma 4 de Google (arquitectura MoE con 25.800 millones de parámetros totales y 3.800 millones activos) a un formato binario propietario denominado `.broom` v1, orientado a inferencia en CPU sin dependencias de Python, PyTorch ni GPU. El autor de la conversión y del motor de ejecución es Kushagra Singh, bajo el paraguas del proyecto BroomAI / Broom-Core. El modelo original resuelve tareas de razonamiento, generación de código, matemáticas, comprensión de imágenes y conversación multilingüe; esta versión traslada esas capacidades a hardware de consumo mediante cuantización agresiva.

La innovación central es la cuantización ternaria de 1,58 bits (`{-1, 0, +1}`) aplicada a los 3.840 expertos MoE (30 capas × 128 expertos), combinada con INT4 para atención y MLPs compartidos, INT8 para embeddings y FP16/FP32 para el codificador visual. El resultado se empaqueta en un único fichero de 8,63 GiB (frente a los 48,07 GiB en BF16) que se carga mediante `mmap` en menos de 5 ms y se ejecuta con un binario C++17 de 159 KB usando kernels AVX2 con tablas de búsqueda `pshufb`.

Es relevante porque demuestra que un modelo multimodal de casi 26.000 millones de parámetros puede ejecutarse en un portátil convencional con velocidades de decodificación de 2-3 tok/s en 4 núcleos (6-10 tok/s estimados en 8-12 núcleos), sin reentrenamiento ni QAT, preservando el modo de razonamiento con etiquetas think, la sintaxis de tool calling y la fluidez en hindi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Gemma 4) con atención deslizante y global; encoder visual de 27 capas |
| Parametros totales | 25.800 millones (26B) |
| Parametros activos | 3.800 millones (A4B, top-8 de 128 expertos por capa) |
| Longitud de contexto | No disponible (ventana de atención deslizante de 1024 tokens; contexto global no especificado) |
| Tipos de cuantizacion | Ternaria 1,58 bits (`BROOM_T2B_G64`) en expertos MoE; INT4 simétrico G64 en atención y MLPs compartidos; INT8 simétrico G64 en embeddings y LM head; FP16/FP32 en encoder visual y normas |
| Idiomas soportados | Inglés, hindi (según model card) |
| Licencia | Gemma (license: other, license_name: gemma) |
| Formato de pesos | `.broom` v1 (contenedor binario propietario, 8,63 GiB, 953 tensores) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 en configuración MoE: 30 capas transformer con 128 expertos por capa y enrutamiento top-8, más un MLP compartido por capa con GeGLU paralelo (`intermediate=2112`) y expertos con `moe_intermediate=704`. La atención combina 25 capas deslizantes (16 cabezas Q, 8 KV, `head_dim=256`, ventana 1024, theta 10k) con 5 capas globales en las posiciones 5, 11, 17, 23 y 29 (16 Q, 2 KV, `head_dim=512`, K=V, rotary parcial 0,25). El encoder visual tiene 27 capas, `hidden=1152`, 16 cabezas, `head_dim=72`, RoPE axial 2D y pooling espacial 3×3. Embeddings y LM head están atados con vocabulario de 262.144 tokens y tokenizador BPE de 514.906 merges.

No se especifican en la información disponible los datos de entrenamiento originales (número de tokens, composición del dataset, fases de RLHF/DPO) del modelo Gemma 4 base. La conversión a `.broom` no emplea QAT ni fine-tuning: se basa en cuantización guiada por calibración (denominada "Profile C") que, según el autor, preserva el modo de razonamiento con etiquetas think (KL = 0,0000), la generación de código Python, la fluidez en hindi y la comprensión de imágenes. La innovación técnica destacable es el motor de inferencia C++17 puro con kernels AVX2 `pshufb` para la multiplicación ternaria, streaming de expertos mediante `madvise(MADV_WILLNEED)` y GEMM bloqueado en L1 (`6x16` AVX2+FMA) para el encoder visual.

## Capacidades

- Generación de texto conversacional multi-turno en inglés e hindi.
- Razonamiento matemático con modo de pensamiento (etiquetas think); el autor reporta resolución exacta de problemas de cinemática.
- Generación de código, con ejemplos verificados de funciones Python (`is_prime`).
- Comprensión de imágenes: clasificación de formas y colores, descripción de escenas (pipeline image-text-to-text).
- Tool calling / function calling: la cuantización preserva la sintaxis según la model card.
- Capacidades multilingües limitadas a inglés e hindi según los tags del repositorio.
- Inferencia 100 % en CPU sin Python, PyTorch, OpenBLAS, SentencePiece ni GPU.
- Tokenizador BPE nativo en C++ con coincidencia exacta del 100 % respecto al tokenizador de referencia.

## Casos de uso

- Asistente de código en portátiles sin GPU: el modelo genera funciones Python completas a 2,5-3 tok/s en CPU de 4 núcleos, adecuado para autocompletado offline o revisión de snippets en entornos air-gapped.
- Procesamiento de documentos con imágenes en servidores sin acelerador: gracias al encoder visual nativo y al pipeline image-text-to-text, permite extraer descripciones o clasificar capturas en infraestructura CPU-only.
- Despliegue en dispositivos de borde con restricciones de memoria: el fichero único de 8,63 GiB y el binario de 159 KB permiten distribuir el modelo junto a la aplicación sin gestor de paquetes Python.
- Atención al cliente en inglés e hindi: el soporte bilingüe verificado y el modo conversacional permiten construir bots para mercados del sur de Asia en hardware económico.
- Educación y tutoría matemática offline: el modo de razonamiento con etiquetas think produce cadenas de resolución paso a paso verificables, útil en entornos sin conectividad.
- Investigación en cuantización extrema: el formato `.broom` y los kernels ternarios sirven como banco de pruebas reproducible para estudiar el impacto de 1,58 bits en modelos MoE multimodales.
- Prototipado rápido en Kaggle o portátiles: el arranque en ~0,5 s y la demo interactiva publicada facilitan experimentación sin aprovisionar GPU.

## Benchmarks y rendimiento

Resultados verificados por el autor en CPU Intel Xeon de 4 núcleos a 2,20 GHz, sin GPU:

| Prueba | Arranque / carga | Vision / prefill | Decodificacion | Resultado |
|---|---|---|---|---|
| Codigo Python (`is_prime`) | 0,52 s | 13-33 s | 2,45-3,19 tok/s | Funcion `def is_prime(n)` correcta |
| Razonamiento matematico (etiquetas think) | 0,52 s | 13,1 s | 2,52 tok/s (pico 2,66) | 180 km / 2,5 h = 72 km/h exacto |
| Hindi / multilingue | 0,52 s | 9,2 s | 2,50 tok/s (pico 2,71) | Respuesta correcta en devanagari |
| Vision multimodal | 0,51 s | 9,8 s en caliente / 24,6 s en frio | 2,14 tok/s | Identifica rectangulo rojo, circulo amarillo y fondo azul |

Similitud coseno por componente: embeddings y LM head 0,999981; atención y MLPs compartidos 0,99264-0,99362; expertos MoE ternarios 0,89690-0,90128; encoder visual 0,9999999. El autor estima 6-10 tok/s en CPUs de 8-12 núcleos (Ryzen 7, Intel Core Ultra, Apple Silicon) con NVMe local. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Almacenamiento: 8,63 GiB para el fichero `.broom` más el binario `broom_cli` de 159 KB.
- Memoria RAM: no especificada explícitamente; el diseño usa `mmap` con streaming de expertos desde disco, por lo que se recomienda SSD NVMe y al menos ~10-12 GiB de RAM para evitar swapping.
- GPU: no requiere ninguna; el motor es CPU-only con instrucciones AVX2 (obligatorias) y FMA.
- CPU: verificado en Xeon de 4 núcleos a 2,20 GHz; se espera mejor rendimiento en 8-12 núcleos modernos.
- Cabe en cualquier portátil consumer con AVX2 y SSD; no se mencionan requisitos para GPU de consumo porque no las usa.
- Opciones de despliegue: únicamente el binario propietario `broom_cli` del proyecto Broom-Core; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: arranque < 5 ms (`mmap`) más ~0,51 s de carga del tokenizador; prefill de 9-33 s según tarea; decodificación de 2,1-3,2 tok/s en 4 núcleos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Ejecucion en CPU |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-1.58-Bitnet-CPU (esta ficha) | 26B totales / 3,8B activos | No disponible | `.broom` + C++17 AVX2 | Gemma | Si, nativa |
| Gemma 4 26B-A4B original (BF16) | 26B totales / 3,8B activos | No disponible | safetensors + PyTorch/vLLM | Gemma | Posible pero impractical (48 GiB) |
| Mistral Small 3 / 24B (referencia de tamano similar) | 24B densos | 32k-128k segun version | safetensors, GGUF | Apache 2.0 | Si via llama.cpp con cuantizacion Q4 |
| Qwen2.5-VL 7B (referencia multimodal) | 7B densos | 32k+ | safetensors, GGUF | Apache 2.0 | Si via llama.cpp |

La comparativa con modelos densos de tamano similar muestra que esta ficha es la unica con cuantizacion ternaria nativa y motor C++ sin dependencias, pero carece del ecosistema de herramientas (llama.cpp, Ollama, vLLM) y de la licencia permisiva de las alternativas. Los datos de rendimiento comparativo en benchmarks estándar no están disponibles.

## Limitaciones y advertencias

- Velocidad de decodificación muy baja en CPU de gama baja (2-3 tok/s), lo que limita su uso interactivo en tiempo real.
- Prefill lento (hasta 33 s en tareas de código) y vision en frío de 24,6 s.
- Formato `.broom` propietario y binario único: no es compatible con el ecosistema Hugging Face Transformers, llama.cpp, vLLM ni Ollama; requiere el motor `broom_cli` del autor.
- Licencia Gemma con términos de uso de Google; revisar restricciones comerciales y de redistribución en el fichero NOTICE antes de producción.
- Idiomas limitados a inglés e hindi según la model card; el rendimiento en castellano no está verificado.
- Pérdida de fidelidad en expertos MoE ternarios (coseno ~0,90), con riesgo de degradación en tareas que dependan de matices finos.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- Modelo con 0 descargas y 1 like en el momento de la ficha: ecosistema y validación comunitaria prácticamente inexistentes.
- Dependencia de instrucciones AVX2; no funciona en CPUs antiguas sin ese conjunto de instrucciones.
- No se documentan sesgos específicos del modelo base ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/BroomAI/Gemma-4-26B-A4B-1.58-Bitnet-CPU
- Aviso de licencia (NOTICE): https://huggingface.co/BroomAI/Gemma-4-26B-A4B-1.58-Bitnet-CPU/blob/main/NOTICE
- Demo interactiva en Kaggle: https://www.kaggle.com/code/kushagrasingh95/broom-26b-bitnet-interactive-cpu-demo
