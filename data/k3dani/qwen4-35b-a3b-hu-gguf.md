# k3dani/Qwen4-35B-A3B-hu-GGUF

## Resumen

Qwen4-35B-A3B-hu-GGUF es una cuantizacion GGUF Q4_K_M del ajuste fino en hungaro de Qwen4-35B-A3B, un modelo de arquitectura MoE (Mixture of Experts) con 35B parametros activos sobre un total de 55.518.065.792 parametros segun los metadatos del Hub. Lo publica el usuario independiente k3dani, que lo deriva de su propio checkpoint FP8 (k3dani/Qwen4-35B-A3B-hu-FP8, v2), a su vez basado en el modelo base Qwen/Qwen4-35B-A3B. No es un lanzamiento oficial de Qwen ni esta respaldado por el equipo Qwen ni por el proyecto llama.cpp.

El modelo resuelve la necesidad de ejecutar un MoE grande en hardware de consumo y en Apple Silicon, manteniendo calidad aceptable en hungaro mediante una importance matrix (imatrix) calibrada especificamente con texto hungaro. El repositorio incluye el archivo principal Q4_K_M (35,5 GB), una cabeza MTP opcional en Q8_0 (2,0 GB) para decodificacion especulativa, la propia imatrix (0,4 GB) y una version partida en dos ficheros. Es relevante ahora porque permite inferencia local de un modelo de 55.500 millones de parametros en una GPU de consumo con 64 GB o en un DGX Spark (GB10), con licencia Apache 2.0 y soporte de llama.cpp.

La informacion disponible no incluye la longitud de contexto oficial del modelo base, ni datos de entrenamiento del modelo original, ni resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Todo lo que se detalla a continuacion proviene de la model card del repositorio y de los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) de tipo transformer, con tabla de embeddings n-grama por capa (per_layer_token_embd, 128 columnas) y modulo MTP para decodificacion especulativa |
| Parametros totales | 55.518.065.792 (segun metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | 3B (segun la nomenclatura A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | No disponible de forma oficial; la model card muestra ejemplos con -c 32768 en llama-server |
| Tipos de cuantizacion | Q4_K_M (modelo principal), Q8_0 (cabeza MTP), Q5_0 (tabla n-grama, forzada por llama.cpp), imatrix en formato GGUF; se mencionan Q5_K_M y Q6_K con imatrix no publicadas |
| Idiomas soportados | Hungaro (hu) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con version partida en dos ficheros; el checkpoint fuente es FP8 |
| Tamano del repo | 73,4 GB |
| Tamano del modelo Q4_K_M | 35,5 GB |
| Vision | No incluida (solo texto; el vision tower no esta presente) |
| Build minima de llama.cpp | b13385 o superior (commit 451ada1) |

## Arquitectura y entrenamiento

El modelo es un MoE de tipo transformer con 55.518.065.792 parametros totales y, segun la nomenclatura del nombre (Qwen4-35B-A3B), 3B parametros activos por token. Incorpora una tabla de embeddings n-grama por capa (per_layer_token_embd, 128 columnas) que ocupa 14,1 GB del archivo Q4_K_M y que, por no encajar en los bloques K-quant de 256, llama.cpp cuantiza en Q5_0. Esta tabla n-grama proviene intacta del modelo base: el LoRA hungaro no la modifico y antes de la cuantizacion era byte a byte identica a la del checkpoint FP8 oficial. El modelo base incluye tambien un modulo MTP (Multi-Token Prediction) que se convierte por separado con la opcion --mtp y se usa como modelo borrador para decodificacion especulativa.

El proceso de cuantizacion parte del checkpoint FP8 v2, cuyos pesos se descomprimen a BF16 (incluyendo el LoRA hungaro fusionado y el arreglo de lm_head) y se convierten con convert_hf_to_gguf.py de llama.cpp b13385. La importance matrix se calculo con llama-imatrix sobre el modelo Q8_0 usando 193 secuencias y 266.781 tokens de calibracion: Wikipedia en hungaro, Wikipedia en ingles, texto hungaro de la UE y de contratacion publica, legislacion hungara y conversaciones hungaras de tool calling, en formato de chat (--parse-special), con contexto de 2.048 y 130 chunks; los articulos de los conjuntos de test se excluyeron. La cuantizacion final se hizo con llama-quantize --imatrix en Q4_K_M. No se dispone de informacion sobre el entrenamiento del modelo base Qwen4-35B-A3B ni sobre el proceso de ajuste fino hungaro (datos, tokens, RLHF/DPO) mas alla de que existe un LoRA fusionado.

## Capacidades

- Generacion de texto conversacional en hungaro e ingles, con modo de razonamiento (thinking) activado por defecto y desactivable por peticion mediante chat_template_kwargs con enable_thinking.
- Soporte de tool calling y function calling, segun se deduce del conjunto de calibracion (conversaciones hungaras de tool calling) y de la plantilla de chat incluida en el GGUF con soporte --jinja.
- Razonamiento multi-paso mediante el modo thinking.
- Decodificacion especulativa opcional con la cabeza MTP en Q8_0 (aceptacion del borrador del 33-39% en las pruebas del autor).
- Capacidades multilingues limitadas a hungaro e ingles.
- Sin capacidades de vision: el vision tower no esta incluido en esta publicacion.
- No se documentan capacidades de audio, generacion de imagenes ni otras modalidades.

## Casos de uso

- Atencion al cliente en hungaro: el modelo puede gestionar conversaciones multi-turno en hungaro e ingles con contexto de hasta 32.768 tokens en llama-server, cubriendo historiales largos de cliente y bases de conocimiento inyectadas en el prompt.
- Generacion de codigo y asistencia tecnica bilingue: con tool calling y modo thinking, puede integrarse en asistentes de desarrollo que alternan hungaro e ingles, aunque el ajuste fino se centro en texto hungaro general y no en codigo.
- Automatizacion de documentos legales y administrativos hungaros: la imatrix se calibro con legislacion hungara y texto de contratacion publica, por lo que el modelo es adecuado para resumir, redactar y clasificar documentacion administrativa en hungaro.
- Despliegue local en estaciones de trabajo con Apple Silicon: con 35,5 GB de pesos Q4_K_M cabe en un Mac con 64 GB de memoria unificada; un tester externo reporto 64-66 tokens/s en un M3 Max con 64 GB.
- Servidor de inferencia en un DGX Spark (GB10): el autor reporta 67-70 tokens/s con una peticion a la vez y thinking activado o desactivado, lo que permite servir un asistente interno para un equipo pequeno.
- Traduccion y redaccion hungaro-ingles: el modelo maneja ambos idiomas y la calibracion incluyo un 20% de texto en ingles, por lo que es util para tareas de traduccion y redaccion bilingue en entornos con requisitos de soberania de datos.
- Prototipado de agentes con tool calling: la plantilla de chat con --jinja y el soporte de modo thinking permiten construir agentes que encadenan llamadas a herramientas en hungaro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas de cuantizacion y pruebas mecanicas.

Divergencia KL respecto al modelo Q8_0 (menor es mejor), con llama-perplexity --kl-divergence, 20 chunks de 2.048 tokens por conjunto de test, en una NVIDIA GB10 con llama.cpp b13385 (CUDA):

| Variante | Wikipedia hungara | Negocios y legal hungaro | Respuestas comerciales cotidianas | Wikipedia inglesa |
|---|---:|---:|---:|---:|
| Q4_K_M sin imatrix | 0.0398 | 0.0323 | 0.0370 | 0.0348 |
| Q4_K_M con imatrix hungara (este repo) | 0.0306 | 0.0236 | 0.0280 | 0.0259 |
| Q5_K_M con imatrix hungara (no publicada) | 0.0138 | 0.0108 | 0.0138 | 0.0117 |
| Q6_K con imatrix hungara (no publicada) | 0.0089 | 0.0071 | 0.0087 | 0.0074 |

En Wikipedia hungara, el Q4_K_M elige el mismo token top que el Q8_0 en el 91,86% de las posiciones (91,20% sin imatrix), y su perplejidad es un 1,74% superior a la del Q8_0 (2,31% sin imatrix). Las barras de error de los valores KLD son de 0,0003 a 0,0007. La imatrix reduce la KLD entre un 23% y un 27% en todos los conjuntos de calibracion respecto a la misma cuantizacion sin imatrix.

Pruebas mecanicas en 300 tareas de escritura hungara (thinking activado, temperatura 0,6, top_p 0,95, top_k 20, llama-server con 8 peticiones en paralelo): 300 respuestas, 0 errores, 0 vacias, 0 cortadas, 0 caracteres chinos en la respuesta, 0 caracteres CJK en el razonamiento y 0 bucles de repeticion. El autor indica que no se ejecuto la evaluacion ciega de calidad sobre esta cuantizacion, por lo que no afirma que escriba igual que el FP8 o el NVFP4.

Velocidad: 67-70 tokens/s en GB10 con una peticion a la vez; con la cabeza MTP como borrador, aceptacion del 33-39% y velocidad de 60-83 tokens/s, sin mejora en la configuracion por defecto. En un M3 Max con 64 GB, un tester externo reporto 64-66 tokens/s.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 35,5 GB de pesos en Q4_K_M, mas overhead de contexto; con -c 32768 el consumo total queda por encima de los 36 GB, por lo que se recomienda un equipo con al menos 48-64 GB de memoria unificada o VRAM.
- GPU recomendadas: NVIDIA GB10 (DGX Spark) es el hardware de referencia del autor; funciona en Apple Silicon con 64 GB (M3 Max verificado por un tester externo). No se documentan pruebas en A100, H100 ni RTX 4090; una RTX 4090 con 24 GB no puede cargar el modelo completo en Q4_K_M.
- Cabe en GPU de consumo: si, en configuraciones con 64 GB de memoria (Apple Silicon de gama alta) o en GB10; no cabe en GPUs de 24 GB o menos sin descarga parcial a RAM/CPU.
- Opciones de despliegue: llama.cpp (build b13385 o superior), llama-server con --jinja -ngl 99 -c 32768; los binarios oficiales de macOS de b13385 o superior (la prueba en Mac uso llama-b13410-bin-macos-arm64). La version de Homebrew 1.2.0 (build 13368) es demasiado antigua. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: 67-70 tokens/s en GB10 con una peticion; 64-66 tokens/s en M3 Max 64 GB; con decodificacion especulativa MTP, 60-83 tokens/s en GB10 segun configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-hu-GGUF (este repo) | 55,5B totales, 3B activos (segun nomenclatura) | No disponible oficialmente; 32.768 en ejemplos | KLD 0,0306 en Wikipedia hungara frente a Q8_0; 67-70 tok/s en GB10 | Apache 2.0 | GGUF en Hugging Face, 2.304 descargas |
| k3dani/Qwen4-35B-A3B-hu-FP8 (checkpoint fuente) | 55,5B totales | No disponible | Referencia de calidad; sin comparacion directa con Q8_0 en llama.cpp | Apache 2.0 | FP8 en Hugging Face |
| k3dani/Qwen4-35B-A3B-hu-NVFP4 | 55,5B totales | No disponible | Variante NVFP4 no publicada (s4): 300 respuestas, 1 vacia y 1 cortada en las pruebas mecanicas | Apache 2.0 | No publicada segun la model card |
| Qwen/Qwen4-35B-A3B (modelo base oficial) | 55,5B totales | No disponible en la informacion proporcionada | No disponible | No disponible en la informacion proporcionada | Hugging Face |

## Limitaciones y advertencias

- Es una cuantizacion no oficial: no esta respaldada por el equipo Qwen ni por el proyecto llama.cpp.
- Solo texto: el vision tower no esta incluido, por lo que no admite entradas de imagen.
- Idiomas limitados a hungaro e ingles; el rendimiento en otros idiomas no esta documentado.
- La evaluacion de calidad de escritura en hungaro de esta cuantizacion se limita a comprobaciones mecanicas; no se ejecuto la evaluacion ciega de calidad, por lo que no hay garantia de que iguale al FP8 o al NVFP4.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo de lenguaje, puede generar contenido incorrecto, especialmente fuera de los dominios de calibracion.
- Requiere llama.cpp b13385 o superior; versiones antiguas (como la de Homebrew 1.2.0, build 13368) no soportan el modelo.
- La tabla n-grama de 14,1 GB se cuantiza en Q5_0 por limitaciones de llama.cpp y no contiene informacion especifica del hungaro; en la version partida, la segunda parte contiene solo esa tabla y puede omitirse si se usa una tabla compartida.
- La decodificacion especulativa con la cabeza MTP no aporto mejora en la configuracion por defecto del autor (aceptacion del 33-39%).
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.
- El modelo base Qwen4-35B-A3B y el ajuste fino hungaro no documentan sesgos conocidos en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/k3dani/Qwen4-35B-A3B-hu-GGUF
- Checkpoint FP8 fuente: https://huggingface.co/k3dani/Qwen4-35B-A3B-hu-FP8
- Variante NVFP4 mencionada: https://huggingface.co/k3dani/Qwen4-35B-A3B-hu-NVFP4
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Resultados de prueba en Mac M3 Max (gist externo): https://gist.github.com/karolyp/b96ae37aae8afba21e8e72fe733300a3
