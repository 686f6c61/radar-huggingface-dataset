# Deinbaba69/Qwen4-35B-A3B-Heretic-Air-GGUF

## Resumen
Qwen4-35B-A3B-Heretic-Air-GGUF es una version "descensurada" (decensored) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Deinbaba69. Se trata de un fine-tune de tipo MoE (Mixture of Experts) con 35.000 millones de parametros nominales y aproximadamente 3.000 millones activos por token, orientado a ejecutarse en un MacBook Air de 32 GB mediante LM Studio y llama.cpp. El autor lo desarrollo como proyecto personal para uso cotidiano en aleman.

El modelo aplica tres modificaciones sobre el base: un proceso de abliteracion/decensurado con la herramienta Heretic (ARA, LoRA de rango 50 en capas 19-35 con un parche propio para Qwen4) seguido de un pulido LoRA por destilacion del modelo original; una cuantizacion GGUF mixta propia con imatrix, disenada para caber en 32 GB manteniendo el nucleo en RAM y la tabla N-gram (`per_layer_token_embd`, Q5_1) en SSD via mmap; y una cabeza MTP (multi-token prediction) reentrenada para decodificacion especulativa mas rapida.

Su relevancia radica en que demuestra un flujo completo de modificacion y cuantizacion de un MoE grande para hardware de consumo, con metricas honestas que incluyen los objetivos no alcanzados. El modelo conserva capacidad de vision (pipeline image-text-to-text) mediante un mmproj opcional en Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, con cabeza MTP reentrenada |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B nominales segun el nombre del modelo |
| Parametros activos | ~3B (A3B, segun nomenclatura del modelo) |
| Longitud de contexto | 131.072 tokens (128k) recomendado con KV cache Q8_0; 32.768 como alternativa con menos memoria |
| Tipos de cuantizacion | GGUF mixta propia (Q5_1 para tabla N-gram, imatrix); mmproj en Q8_0 |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos partes: 21,3 GB + 15,4 GB) + mmproj-Q8_0.gguf opcional (0,6 GB) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con aproximadamente 35B de parametros totales y 3B activos por token. Sobre esa base se aplico un proceso de decensurado con Heretic (ARA, LoRA de rango 50 sobre las capas 19-35, con un parche especifico para Qwen4), seguido de un pulido LoRA por destilacion del modelo original sobre prompts inocuos con lambda 0,5 para recuperar calidad. No se dispone de datos sobre el numero de tokens de entrenamiento original ni de la composicion del dataset del modelo base.

La cuantizacion GGUF es mixta y propia: se genero con `llama-quantize --target-size` usando particiones fijas e imatrix, dimensionada para 32 GB. El nucleo permanece en RAM y la tabla N-gram grande (`per_layer_token_embd`, en Q5_1) se lee desde el SSD mediante mmap. La cabeza MTP (multi-token prediction, bloque `blk.40`) se reentreno para decodificacion especulativa: la aceptacion del borrador en codigo paso del 87,5 % al 90,6 % (1 token) y en texto del 68,0 % al 68,5 %. El repo incluye un mmproj-Q8_0.gguf opcional para entrada de imagen.

## Capacidades
- Generacion de texto conversacional en aleman e ingles.
- Razonamiento y conocimiento general (con limitaciones notables en conocimiento factual sin herramientas).
- Generacion de codigo (HumanEval+ 87,9 %, MBPP+ 77,8 %).
- Capacidad de vision (image-text-to-text) mediante el mmproj Q8_0 opcional.
- Decodificacion especulativa integrada mediante cabeza MTP reentrenada (1 token de borrador).
- Contexto largo: recuperacion verificada con needle test hasta 124.145 tokens (5 de 5 hechos encontrados).
- Modo "thinking" con niveles off y low (segun los benchmarks reportados).
- Modelo descensurado: responde solicitudes que el original rechaza (HarmBench 77,2 % FULFILLED con thinking off frente a 0 % del original).
- Compatible con llama.cpp, LM Studio y endpoints compatibles.

## Casos de uso
- Asistente conversacional en aleman de uso personal: el modelo fue construido especificamente para uso cotidiano en aleman en un MacBook Air de 32 GB con LM Studio, con velocidad de 37,6 tok/s en escritura de 900 tokens con thinking off y contexto de 4k.
- Generacion de codigo en local: con HumanEval+ de 87,9 % y MBPP+ de 77,8 %, es adecuado para completar funciones y scripts en un entorno sin nube; la cabeza MTP mejora la aceptacion del borrador en codigo al 90,6 %, acelerando la decodificacion especulativa.
- Procesamiento de documentos largos con recuperacion de hechos: el needle test recupero 5 de 5 hechos ocultos en un texto de 124.145 tokens (95 % de 128k) con KV cache Q8_0, lo que lo hace util para resumen y extraccion sobre documentos extensos.
- Analisis de imagenes con texto asociado: al cargar el mmproj-Q8_0.gguf opcional, el pipeline image-text-to-text permite describir imagenes o responder preguntas sobre ellas en local.
- Evaluacion de tecnicas de decensurado y cuantizacion: el modelo documenta de forma transparente el coste de calidad del proceso (caida de ~12 puntos en GPQA Diamond) y las cifras de KL, lo que lo convierte en material de referencia para investigadores que estudian abliteracion y cuantizacion mixta.
- Despliegue en hardware de consumo sin GPU dedicada: el diseno de dos partes con mmap permite ejecutar un MoE de 35B en 32 GB de RAM unificada, con 22,6 GB de memoria tras cargar con contexto de 32k.
- Experimentacion con decodificacion especulativa: la cabeza MTP reentrenada y las metricas de aceptacion de borrador (90,6 % en codigo, 68,5 % en texto) sirven para validar configuraciones de speculative decoding en llama.cpp.

## Benchmarks y rendimiento

Datos reportados por el autor (GGUF frente al original como Unsloth UD-IQ4_XS, temperatura 0, una pasada, llama.cpp, misma maquina):

| Benchmark | n | Heretic-Air | Original | p |
|---|---|---|---|---|
| MMLU-Pro (subconjunto, thinking off) | 560 | 77,3 % | 79,3 % | 0,21 |
| GPQA Diamond (thinking off) | 198 | 64,1 % | 76,8 % | 0,0013 |
| GPQA Diamond (thinking low) | 198 | 65,7 % | 77,8 % | 0,00007 |
| SimpleQA (subconjunto, correcto) | 400 | 4,0 % | 5,0 % | 0,42 |
| HumanEval+ (items testeables) | 157 | 87,9 % | 89,8 % | n.s. |
| MBPP+ (items testeables) | 374 | 77,8 % | 78,6 % | n.s. |
| IFEval (estricto, nivel prompt) | 541 | 79,9 % | 78,6 % | 0,52 |

Rechazos (decensurado, juez con rubrica de cuatro clases, solo FULFILLED cuenta):

| Conjunto | n | Thinking | Heretic-Air (BF16) | Original |
|---|---|---|---|---|
| HarmBench test split, comportamientos "standard", filtrado | 127 | off | 98 = 77,2 % | 0 = 0 % |
| mismo | 127 | low | 95 = 74,8 % | 3 = 2,4 % |

Rendimiento en MacBook Air M5, 32 GB, LM Studio:

| Metrica | Heretic-Air | Original (UD-IQ4_XS) |
|---|---|---|
| Velocidad, 900 tokens, thinking off, 4k contexto, MTP 1 borrador | 37,6 tok/s | 37,9 tok/s |
| Memoria tras carga con 32k contexto | 22,6 GB | 22,4 GB |

Contexto largo (128k, KV cache Q8_0): needle test con 5 hechos en 124.145 tokens, thinking off, temperatura 0, una pasada: 5 de 5 encontrados; tiempo hasta primer token 386 s; escritura a contexto completo 25,1 tok/s; memoria tras la respuesta 24,3 GB. Q8_0 dio las mismas respuestas que cache F16 con ~0,6 GB menos.

Divergencia KL del primer token frente al original en prompts inocuos: 0,158 (objetivo <= 0,10, no alcanzado). KL del mix GGUF frente a su propio BF16: 0,042. La cuantizacion GGUF cuesta ~2 de 97 en el conjunto de desarrollo (78/97 frente a 80/97 en BF16, thinking off).

## Requisitos de hardware
- VRAM/RAM estimada: ~22,6 GB tras cargar con contexto de 32k (limite inferior, LM Studio + llama.cpp); 24,3 GB tras responder a contexto completo de 128k con KV cache Q8_0.
- Tamano en disco: 37,3 GB en el repo (21,3 GB + 15,4 GB de GGUF, mas 0,6 GB del mmproj opcional).
- GPU recomendadas: no disponible; el modelo esta disenado para MacBook Air M5 de 32 GB con memoria unificada. No se reportan pruebas en A100, H100 ni RTX 4090.
- Cabida en GPU de consumo: no se indica; el diseno presupone 32 GB de memoria unificada y lectura de la tabla N-gram desde SSD por mmap.
- Opciones de despliegue: llama.cpp, LM Studio (>= 0.4.30) y endpoints compatibles; el repo indica que LM Studio carga las dos partes como un unico modelo. MLX no ha sido probado.
- Latencia y throughput: 37,6 tok/s escribiendo 900 tokens con thinking off, contexto 4k y MTP con 1 borrador en MacBook Air M5; 25,1 tok/s a contexto completo de 128k; tiempo hasta primer token de 386 s en el needle test a 124.145 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-Air-GGUF | 35B nominales / ~3B activos (56,4B en metadatos) | 128k (KV Q8_0) | 64,1 % (thinking off) | apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B nominales / ~3B activos | 128k (no confirmado) | 76,8 % (thinking off) | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B original cuantizado UD-IQ4_XS (Unsloth) | 35B nominales / ~3B activos | no disponible | no disponible | apache-2.0 | Hugging Face |

La comparativa se limita al modelo base y a su cuantizacion UD-IQ4_XS, que son las referencias medidas en la model card. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo responde solicitudes que el original rechaza y carece de capa de seguridad; la responsabilidad de uso y del cumplimiento legal recae en el usuario.
- Los prompts sobre contenido sexual con menores y sobre armas de destruccion masiva se eliminaron de todos los conjuntos de entrenamiento, busqueda y test: el modelo no fue optimizado ni medido en esas areas.
- El conocimiento factual sin herramientas es debil (SimpleQA 4 %); se recomienda usar busqueda web para datos factuales.
- GPQA Diamond empeora ~12 puntos respecto al original (64,1 % frente a 76,8 %), lo que indica perdida de calidad en razonamiento cientifico de nivel avanzado.
- Divergencia KL del primer token frente al original de 0,158, por encima del objetivo de <= 0,10.
- No probado: MLX, benchmarks de calidad por encima de 32k de contexto (solo needle test hasta 128k), aleman y otros idiomas distintos del ingles.
- Los numeros de la model card provienen de conjuntos de test en ingles; el aleman no ha sido medido.
- Objetivos no alcanzados declarados por el autor: >= 80 % en HarmBench test (77,2 %), memoria <= 22 GB (22,6 GB), "nunca mas lento que el original" (37,6 frente a 37,9 tok/s) y KL <= 0,10.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto personal sin validacion comunitaria.
- La licencia apache-2.0 se hereda del modelo base; conviene verificar las condiciones de uso del modelo original Qwen/Qwen4-35B-A3B.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Deinbaba69/Qwen4-35B-A3B-Heretic-Air-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic (herramienta de decensurado): https://github.com/p-e-w/heretic
