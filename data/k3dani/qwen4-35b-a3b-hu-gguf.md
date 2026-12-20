# k3dani/Qwen4-35B-A3B-hu-GGUF

## Resumen

Qwen4-35B-A3B-hu-GGUF es una cuantizacion GGUF no oficial del fine-tune hungaro Qwen4-35B-A3B-hu-FP8 (v2), derivado a su vez del modelo base Qwen/Qwen4-35B-A3B. El artefacto lo publica el usuario independiente k3dani, no el equipo de Qwen ni el proyecto llama.cpp, y esta pensado para ejecutar el modelo en llama.cpp (incluido macOS con Apple Silicon) con un formato Q4_K_M de 35,5 GB.

El modelo conserva la arquitectura MoE del original con 35B de parametros totales y 3B activos, y anade un ajuste fino en hungaro mediante LoRA fusionado mas una correccion de `lm_head`. La cuantizacion se ha realizado con una importance matrix (imatrix) calculada sobre texto hungaro (Wikipedia, legislacion, textos de la UE, conversaciones de tool calling), lo que segun el autor reduce la divergencia KL entre un 23 % y un 27 % frente a la misma cuantizacion sin imatrix.

Es relevante porque cubre un nicho poco servido: modelos MoE de gran tamano con buen rendimiento en hungaro ejecutables en hardware de consumo (un MacBook Pro M3 Max de 64 GB lo mueve a 66 tokens/s), algo que los lanzamientos oficiales de Qwen rara vez ofrecen con calidad especifica para ese idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 (metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (segun el identificador A3B) |
| Longitud de contexto | 32.768 tokens en la configuracion de ejemplo (`-c 32768`); maxima del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M con imatrix hungara (publicada); Q5_K_M y Q6_K con imatrix mencionadas pero no publicadas; MTP draft head en Q8_0; imatrix en GGUF |
| Idiomas soportados | Hungaro (hu) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); MTP draft head tambien en GGUF Q8_0 |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura de mezcla de expertos (MoE) de 35B parametros totales y 3B activos, segun la nomenclatura A3B del identificador. Incluye una torre de vision en el modelo base, pero esta cuantizacion es solo texto: la torre de vision no se incluye. Tambien incorpora un modulo MTP (multi-token prediction) que se convierte por separado como draft head para decodificacion especulativa.

El proceso de construccion parte del checkpoint FP8 v2 (con los pesos FP8 de-cuantizados a BF16, el LoRA hungaro fusionado y la correccion de `lm_head`), convertido con `convert_hf_to_gguf.py` de llama.cpp build b13385. La importance matrix se calculo con `llama-imatrix` sobre el modelo Q8_0 usando 193 secuencias y 266.781 tokens: Wikipedia hungara, Wikipedia inglesa, texto legal y de contratacion publica de la UE, legislacion hungara y conversaciones de tool calling en hungaro, en formato chat, contexto 2.048 y 130 chunks. Los articulos de los conjuntos de test se excluyeron de la calibracion. La cuantizacion final se hizo con `llama-quantize --imatrix` en Q4_K_M; la tabla de embeddings n-grama (`per_layer_token_embd`, 128 columnas) se mantiene en Q8_0 porque no encaja en bloques K-quant de 256, y representa 14,1 GB de los 35,5 GB totales.

## Capacidades

- Generacion de texto conversacional en hungaro e ingles, con modo de razonamiento (thinking) activado por defecto y desactivable por peticion mediante `chat_template_kwargs`.
- Razonamiento multi-paso y respuestas de negocio cotidianas en hungaro (el autor evalua 300 tareas de escritura en hungaro).
- Tool calling / function calling en hungaro: el conjunto de calibracion incluye conversaciones de tool calling, aunque no se publican benchmarks especificos de esta capacidad.
- Decodificacion especulativa opcional mediante el modulo MTP convertido como draft head en Q8_0.
- Soporte de plantilla de chat embebida en el GGUF (requiere `--jinja` en llama.cpp).
- Capacidad de vision: no incluida en esta cuantizacion (solo texto).
- Capacidades de audio: no disponibles.

## Casos de uso

- Atencion al cliente en hungaro: el modelo gestiona conversaciones multi-turno con contexto de hasta 32.768 tokens y respuestas de negocio cotidianas; el autor valida 300 tareas de escritura hungara sin errores mecanicos (sin caracteres chinos, sin bucles de repeticion).
- Generacion de codigo y asistencia tecnica bilingue hu/en: al estar basado en Qwen4-35B-A3B y soportar tool calling, puede integrarse en asistentes de desarrollo para equipos hungaros que trabajan en ingles.
- Procesamiento de documentacion legal y administrativa hungara: el modelo se calibro con legislacion hungara y textos de la UE, lo que lo hace adecuado para resumenes y extraccion sobre corpus regulatorios.
- Despliegue local en estaciones de trabajo con GPU de consumo: con 35,5 GB en Q4_K_M cabe en GPUs de 48 GB o en un Mac con 64 GB unificados, a 66 tokens/s en M3 Max, lo que permite prototipado y uso personal sin nube.
- Servidor de inferencia con llama-server: el autor lo probo con 8 peticiones paralelas y `-ngl 99`, apto para equipos pequenos con un unico nodo GPU.
- Traduccion y redaccion hu/en: el ingles se beneficia tambien de la imatrix (20 % del corpus de calibracion es ingles), util para equipos que alternan ambos idiomas.
- Investigacion sobre cuantizacion con imatrix: el repo publica la imatrix (`imatrix-hu-s3.gguf`) para que otros generen sus propias cuantizaciones, lo que lo convierte en material de referencia para estudios de KLD.

## Benchmarks y rendimiento

Divergencia KL frente al modelo Q8_0 (menor es mejor), con `llama-perplexity --kl-divergence`, 20 chunks de 2.048 tokens por conjunto, en un NVIDIA GB10 (DGX Spark) con llama.cpp b13385:

| Version | Wikipedia hu | Negocio y legal hu | Respuestas de negocio hu | Wikipedia en |
|---|---:|---:|---:|---:|
| Q4_K_M sin imatrix | 0,0398 | 0,0323 | 0,0370 | 0,0348 |
| Q4_K_M con imatrix hungara (este repo) | 0,0306 | 0,0236 | 0,0280 | 0,0259 |
| Q5_K_M con imatrix (no publicada) | 0,0138 | 0,0108 | 0,0138 | 0,0117 |
| Q6_K con imatrix (no publicada) | 0,0089 | 0,0071 | 0,0087 | 0,0074 |

En Wikipedia hungara, el Q4_K_M elige el mismo token top que Q8_0 en el 91,86 % de las posiciones (91,20 % sin imatrix) y su perplejidad es un 1,74 % superior a Q8_0 (2,31 % sin imatrix). Las barras de error de KLD son 0,0003-0,0007.

Comprobaciones mecanicas en 300 tareas de escritura hungara (thinking on, temperatura 0,6, top_p 0,95, top_k 20, llama-server con 8 peticiones paralelas):

| Metrica | Este modelo (Q4_K_M) | Variante NVFP4 s4 (no publicada) |
|---|---:|---:|
| Respuestas | 300 | 300 |
| Errores | 0 | 0 |
| Vacias | 0 | 1 |
| Cortadas | 0 | 1 |
| Caracteres chinos en la respuesta | 0 | 0 |
| Caracteres CJK en el razonamiento | 0 | 0 |
| Bucle de repeticion | 0 | 0 |

Velocidad en GB10: 67-70 tokens/s con una peticion a la vez y thinking on/off. Con el draft head MTP la aceptacion fue del 33-39 % y la velocidad de 60-83 tokens/s, sin mejora con la configuracion por defecto. En un MacBook Pro M3 Max de 64 GB, con llama.cpp b13410, se midio 66,1 tokens/s en generacion (`llama-bench tg128`) y 65,8 tokens/s a profundidad de contexto 8k.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 35,5 GB para el Q4_K_M en formato GGUF; el repo completo ocupa 37,9 GB (incluye el draft head MTP de 2,0 GB y la imatrix de 0,4 GB).
- GPU recomendadas: NVIDIA GB10 (DGX Spark) fue el hardware de evaluacion del autor; cualquier GPU con 48 GB o mas (A6000, A100 40/80 GB, H100) permite cargar el modelo completo con `-ngl 99`.
- Cabe en GPU de consumo: si, en Mac con 64 GB de memoria unificada (M3 Max verificado a 66,1 tokens/s); en GPUs discretas de 24 GB no cabe completo y requeriria offload parcial a CPU.
- Opciones de despliegue: llama.cpp build b13385 o superior (obligatorio para soporte Qwen4; Homebrew 1.2.0 es build 13368 y no sirve), llama-server con `--jinja -ngl 99 -c 32768`, binarios oficiales de macOS para Apple Silicon; vLLM, Ollama y TGI no estan verificados en la informacion disponible.
- Latencia y throughput: 67-70 tokens/s en GB10 con una peticion; 60-83 tokens/s con draft head MTP; 66,1 tokens/s en M3 Max 64 GB; 8 peticiones paralelas probadas en llama-server.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-hu-GGUF (este) | 55.518.065.792 totales, 3B activos | 32.768 en la config de ejemplo | KLD 0,0306 vs Q8_0 en Wikipedia hu; 66,1 tok/s en M3 Max | Apache 2.0 | Hugging Face, GGUF |
| Qwen4-35B-A3B-hu-FP8 (v2) | mismos parametros, pesos FP8 | no disponible | referencia de calidad (Q8_0 usado como baseline) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B-A3B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-hu-NVFP4 | mismos parametros, NVFP4 | no disponible | 300 respuestas con 1 vacia y 1 cortada en pruebas mecanicas | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos comparables de otros fabricantes con fine-tune hungaro en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto no oficial: no esta respaldado por el equipo de Qwen ni por el proyecto llama.cpp, y el autor lo etiqueta como "research-artifact".
- Solo texto: la torre de vision del modelo base no esta incluida.
- No se ejecuto la evaluacion ciega de calidad de escritura sobre esta cuantizacion, por lo que no se afirma que escriba igual que el FP8 o el NVFP4.
- La decodificacion especulativa con el draft head MTP no aporto mejora en GB10 ni en Mac con la configuracion por defecto (aceptacion del 33-39 %).
- Requiere llama.cpp build b13385 o superior; versiones anteriores (como Homebrew 1.2.0, build 13368) no soportan el modelo.
- El modo thinking esta activado por defecto y consume tokens de razonamiento; debe desactivarse por peticion si no se desea.
- La tabla de embeddings n-grama permanece en Q8_0 (14,1 GB), por lo que el ahorro de memoria del Q4_K_M es menor de lo que sugiere el nombre.
- El contexto maximo real del modelo base no se documenta en la informacion disponible; el ejemplo usa 32.768 tokens.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones especificas; al ser un fine-tune hungaro sobre un base multilingue, el comportamiento fuera de hu/en no esta garantizado.
- Licencia Apache 2.0: permite uso comercial, pero al ser un derivado no oficial conviene revisar las condiciones del modelo base Qwen4-35B-A3B antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/k3dani/Qwen4-35B-A3B-hu-GGUF
- Modelo base del fine-tune: https://huggingface.co/k3dani/Qwen4-35B-A3B-hu-FP8
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4: https://huggingface.co/k3dani/Qwen4-35B-A3B-hu-NVFP4
- Resultados en Mac (gist de karolyp): https://gist.github.com/karolyp/b96ae37aae8afba21e8e72fe733300a3
- Perfil del tester: https://github.com/karolyp
