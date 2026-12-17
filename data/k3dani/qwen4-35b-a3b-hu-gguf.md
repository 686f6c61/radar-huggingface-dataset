# k3dani/Qwen4-35B-A3B-hu-GGUF

## Resumen

Qwen4-35B-A3B-hu-GGUF es una cuantización GGUF Q4_K_M del ajuste fino en húngaro k3dani/Qwen4-35B-A3B-hu-FP8 (v2), a su vez derivado de Qwen/Qwen4-35B-A3B. La publica el usuario independiente k3dani y no es un lanzamiento oficial de Qwen ni está respaldada por el equipo de Qwen ni por el proyecto llama.cpp. Su objetivo es ofrecer una versión de 35,5 GB ejecutable con llama.cpp (y, potencialmente, en Apple silicon) con calidad cercana al checkpoint FP8/BF16 original.

El modelo mantiene la arquitectura MoE del Qwen4 base (35B parámetros activos sobre un total de aproximadamente 55,5 mil millones según los metadatos del Hub) y está orientado a generación de texto conversacional en húngaro e inglés. La cuantización se ha construido con una importance matrix calculada sobre texto húngaro e inglés, lo que reduce la divergencia KL frente a la cuantización sin imatrix entre un 23 % y un 27 % según el corpus de evaluación.

Es relevante porque demuestra una metodología reproducible de cuantización de bajo coste con evaluación de KLD y verificaciones mecánicas de escritura en húngaro, un idioma con menos recursos que el inglés. No incluye la torre de visión: es un modelo solo de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos, según el nombre del modelo base) |
| Parámetros totales | 55.518.065.792 (metadatos del Hub) |
| Parámetros activos | 35B (según el nombre del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada (el comando de ejemplo usa `-c 32768`) |
| Tipos de cuantización | Q4_K_M (publicada), Q8_0 (cabeza MTP), imatrix en Q8_0; Q5_K_M y Q6_K mencionadas pero no publicadas |
| Idiomas soportados | Húngaro (hu) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura de mezcla de expertos con 35B parámetros activos y 55,5 mil millones totales. Sobre él se aplicó un ajuste fino en húngaro (LoRA fusionada, v2) que dio lugar al checkpoint FP8 k3dani/Qwen4-35B-A3B-hu-FP8. Esta versión GGUF se obtuvo des-cuantizando los pesos FP8 a BF16 (incluyendo la LoRA fusionada y la corrección de `lm_head`) y convirtiendo con `convert_hf_to_gguf.py` de llama.cpp build b13385 (commit `451ada1`). El módulo MTP se convirtió por separado con la opción `--mtp`.

La importance matrix se calculó con `llama-imatrix` sobre el modelo Q8_0 usando 193 secuencias y 266.781 tokens de calibración en formato chat (`--parse-special`, contexto 2.048, 130 chunks): Wikipedia húngara, Wikipedia inglesa, texto de la UE y de contratación pública húngara, legislación húngara y conversaciones húngaras de tool calling. Los artículos de los conjuntos de test se excluyeron de la calibración. La cuantización final se hizo con `llama-quantize --imatrix … Q4_K_M`. La tabla de embeddings n-gram (`per_layer_token_embd`, 128 columnas) no encaja en los bloques K-quant de 256, por lo que llama.cpp la mantiene en Q8_0 en todas las K-quant; supone 14,1 GB de los 35,5 GB totales.

## Capacidades

- Generación de texto conversacional en húngaro e inglés, con modo de razonamiento (thinking) activado por defecto y desactivable por petición mediante `"chat_template_kwargs": {"enable_thinking": false}`.
- Conversaciones multi-turno con plantilla de chat incluida en el GGUF (requiere `--jinja` en llama.cpp).
- Soporte de tool calling: la imatrix se calibró con conversaciones de tool calling en húngaro, lo que sugiere capacidad para function calling en ese idioma.
- Decodificación especulativa opcional mediante cabeza MTP publicada aparte (`mtp-Qwen4-35B-A3B-hu-Q8_0.gguf`, 2,0 GB).
- Escritura en húngaro verificada mecánicamente en 300 tareas: cero errores, cero respuestas vacías, cero cortes, cero caracteres chinos en la respuesta y cero bucles de repetición.
- Solo texto: no incluye torre de visión, por lo que no hay capacidades multimodales.

## Casos de uso

- Atención al cliente en húngaro: el modelo está ajustado específicamente en húngaro y calibrado con texto de negocios y conversaciones de tool calling, lo que lo hace adecuado para chats multi-turno con integración de funciones en empresas húngaras.
- Redacción de documentos legales y administrativos en húngaro: la imatrix incluye legislación y contratación pública húngara; el modelo puede redactar borradores de textos administrativos, aunque el autor advierte que los hechos legales deben aportarse con la sección correspondiente.
- Despliegue local en estaciones de trabajo con GPU de 48–64 GB: con 35,5 GB de pesos en Q4_K_M y KV cache adicional, cabe en una GPU profesional o en un Mac de 64 GB, lo que permite procesar datos sensibles sin salir del entorno local.
- Sustitución de modelos FP8/BF16 en entornos con VRAM limitada: la evaluación de KLD muestra una divergencia de 0,0236–0,0306 frente al Q8_0 según el corpus, suficiente para tareas de generación general con una reducción de memoria de aproximadamente un 40 % frente al BF16.
- Generación de texto en inglés con calidad aceptable: aunque el foco es el húngaro, la calibración incluye un 20 % de inglés y la KLD en Wikipedia inglesa (0,0259) es comparable a la húngara, por lo que sirve para tareas bilingües.
- Investigación reproducible en cuantización: el repositorio publica la imatrix (`imatrix-hu-s3.gguf`, 0,4 GB), lo que permite a otros investigadores reproducir o generar cuantizaciones alternativas (Q5_K_M, Q6_K) con la misma calibración.
- Evaluación de decodificación especulativa: la cabeza MTP publicada permite experimentar con `--spec-type draft-mtp` en llama.cpp; en el GB10 del autor la aceptación fue del 33–39 % y la velocidad de 60–83 tokens/s, sin mejora clara a los ajustes por defecto.

## Benchmarks y rendimiento

Divergencia KL frente al modelo Q8_0 (`llama-perplexity --kl-divergence`, 20 chunks de 2.048 tokens por conjunto, en un NVIDIA GB10 con llama.cpp b13385 CUDA):

| Configuración | Wikipedia húngara | Negocios y legal húngaro | Respuestas de negocios húngaras | Wikipedia inglesa |
|---|---:|---:|---:|---:|
| Q4_K_M sin imatrix | 0,0398 | 0,0323 | 0,0370 | 0,0348 |
| Q4_K_M con imatrix húngara (este repo) | 0,0306 | 0,0236 | 0,0280 | 0,0259 |
| Q5_K_M con imatrix (no publicada) | 0,0138 | 0,0108 | 0,0138 | 0,0117 |
| Q6_K con imatrix (no publicada) | 0,0089 | 0,0071 | 0,0087 | 0,0074 |

En Wikipedia húngara, el Q4_K_M elige el mismo token top que el Q8_0 en el 91,86 % de las posiciones (91,20 % sin imatrix) y su perplejidad es un 1,74 % superior a la del Q8_0 (2,31 % sin imatrix). Las barras de error de los valores de KLD son de 0,0003–0,0007, muy inferiores a la diferencia entre las dos builds Q4_K_M.

Verificaciones mecánicas de escritura en húngaro (300 tareas, thinking activado, temperature 0,6, top_p 0,95, top_k 20, `llama-server` con 8 peticiones en paralelo):

| Modelo | Respuestas | Errores | Vacías | Cortadas | Caracteres chinos en respuesta | Caracteres CJK en razonamiento | Bucle de repetición |
|---|---:|---:|---:|---:|---:|---:|---:|
| Este modelo (Q4_K_M) | 300 | 0 | 0 | 0 | 0 | 0 | 0 |
| Build NVFP4 del autor (comparación) | 300 | 0 | 1 | 1 | 0 | 0 | 0 |

Velocidad en el GB10: 67–70 tokens/s con una petición a la vez (16 respuestas a prompts cortos de negocios en húngaro, con thinking activado y desactivado). Con la cabeza MTP como modelo borrador, la aceptación fue del 33–39 % y la velocidad de 60–83 tokens/s, sin mejora clara a los ajustes por defecto en ese equipo.

## Requisitos de hardware

- VRAM estimada para inferencia: 35,5 GB de pesos en Q4_K_M más la KV cache; con contexto de 32.768 tokens la memoria total supera los 40 GB.
- GPU recomendadas: NVIDIA GB10 (DGX Spark) es la plataforma donde se midieron todos los números; cualquier GPU con 48 GB o más de VRAM (A6000, L40S, A100 80 GB, H100) puede ejecutarlo.
- GPU de consumo: una RTX 4090 de 24 GB no puede cargar los 35,5 GB de pesos en una sola tarjeta; sería necesario repartir entre varias GPU o usar cuantizaciones más agresivas no publicadas.
- Apple silicon: el autor indica que un Mac de 64 GB debería ser suficiente, pero no lo ha probado; en un Mac de 48 GB macOS limita por defecto la memoria disponible para la GPU y podría no caber sin ajustar ese límite.
- Opciones de despliegue: llama.cpp build b13385 o superior (soporte Qwen4), con `llama-server -m Qwen4-35B-A3B-hu-Q4_K_M.gguf --jinja -ngl 99 -c 32768`. No se ha probado con Ollama, LM Studio ni otros frontends.
- Latencia y throughput: 67–70 tokens/s en GB10 con una petición; 60–83 tokens/s con decodificación especulativa MTP (aceptación 33–39 %). No hay mediciones en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-hu-GGUF (este) | 55,5B totales / 35B activos | No disponible (ejemplo con 32.768) | KLD 0,0236–0,0306 frente a Q8_0 | Apache 2.0 | GGUF en HF, 35,5 GB |
| Qwen4-35B-A3B-hu-FP8 (v2) | 55,5B totales / 35B activos | No disponible | Checkpoint de referencia en FP8 | Apache 2.0 | HF |
| Qwen4-35B-A3B-hu-NVFP4 | 55,5B totales / 35B activos | No disponible | 300 tareas: 1 vacía, 1 cortada | Apache 2.0 | HF |
| Qwen4-35B-A3B (base) | 55,5B totales / 35B activos | No disponible | No disponible | Apache 2.0 | HF |

La comparativa se limita a las variantes del mismo modelo base publicadas por el mismo autor; no se dispone de datos de benchmarks frente a modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- No probado en Mac ni con Ollama, LM Studio u otros frontends: todos los números proceden de llama.cpp en un GB10.
- Sin juicio ciego de calidad de escritura para esta cuantización: las verificaciones son mecánicas (errores, vacíos, cortes, caracteres CJK, bucles), no una evaluación humana de calidad. El autor no afirma que escriba igual de bien que el FP8 o el NVFP4.
- Hechos legales sin fuente: igual que en v2, el modelo puede producir afirmaciones legales incorrectas si no se le aporta la sección relevante.
- Solo texto: no incluye torre de visión, por lo que no admite entradas de imagen.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada; el aviso sobre hechos legales sugiere precaución en dominios factuales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es no oficial y no está respaldado por Qwen ni por llama.cpp.
- Requiere llama.cpp build b13385 o superior y `--jinja` para la plantilla de chat; el thinking está activado por defecto y consume tokens de razonamiento.
- La tabla de embeddings n-gram se mantiene en Q8_0 (14,1 GB de 35,5 GB), lo que limita el ahorro de memoria de las cuantizaciones K-quant.
- En un Mac de 48 GB puede no caber sin elevar el límite de memoria de la GPU en macOS.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/k3dani/Qwen4-35B-A3B-hu-GGUF
- Checkpoint base FP8 (v2): https://huggingface.co/k3dani/Qwen4-35B-A3B-hu-FP8
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build NVFP4 del autor: https://huggingface.co/k3dani/Qwen4-35B-A3B-hu-NVFP4
- Proyecto llama.cpp: no se proporciona enlace en la información disponible
