# metalteca-tech/Ternary-Bonsai-2.5-27B-GGUF

## Resumen

Ternary Bonsai 2.5 27B es un modelo de lenguaje de 27.360 millones de parametros publicado por metalteca-tech (con material tecnico de Prism ML) en formato GGUF ternario de 2 bits, obtenido mediante cuantizacion post-entrenamiento del modelo base Qwen/Qwen3.8-27B. Su peso esta codificado en ternario g128: cada peso toma valores de {-1, 0, +1} con un factor de escala FP16 compartido por cada grupo de 128 pesos, lo que da 1,76 bits por peso y un tamano de 5,93 GB frente a 53,8 GB en FP16.

La arquitectura conserva el esquema de atencion hibrida de Qwen3.8-27B (aproximadamente 75% de atencion lineal y 25% de atencion completa, MLP SwiGLU, RoPE y RMSNorm), con una ventana de contexto de 262.000 tokens. La version 2.5 esta orientada a tareas agenticas y de llamada a herramientas, con variantes que incorporan una cabeza de prediccion multi-token (MTP) para decodificacion especulativa.

La relevancia actual reside en que el modelo compite en llamada a herramientas con la version FP16 (77,2 frente a 77,7 de media en cinco benchmarks) ocupando una novena parte del espacio, y ejecuta sobre llama.cpp estandar mediante los ficheros `Q2_0`. El repositorio ocupa 44,1 GB y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de atencion hibrida (aprox. 75% lineal / 25% completa), MLP SwiGLU, RoPE, RMSNorm |
| Parametros totales | 27,36B (24,35B de lenguaje en 64 bloques + 0,47B torre de vision en 27 bloques + 2,54B de embedding y lm-head); metadatos del Hub: 26.895.998.464 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 262.000 tokens (262K) |
| Tipos de cuantizacion | Ternario g128 (escala FP16 por grupo de 128 pesos), 1,76 bits por peso; formatos PTQ1_0 y PQ2_0 en GGUF, mas Q2_0 para llama.cpp estandar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tamano del repo 44,1 GB; pesos ternarios de 5,93 GB en PTQ1_0 |

## Arquitectura y entrenamiento

El modelo deriva de Qwen3.8-27B, un transformer causal de 27B con atencion hibrida: alrededor del 75% de las capas usan atencion lineal y el 25% restante atencion completa, lo que reduce el coste de la ventana de 262.000 tokens. Las matrices se almacenan en base rotada: cada matriz se transforma por bloques con una rotacion ortogonal de Hadamard antes de la asignacion ternaria, y en tiempo de ejecucion se aplica la transformacion correspondiente a las activaciones. Esta rotacion se integra en los pesos almacenados offline, por lo que no anade bits ni trafico adicional de pesos.

El formato de pesos es identico al de Bonsai 2: valores en {-1, 0, +1} con un unico factor de escala FP16 por cada grupo de 128 pesos, lo que aporta log2(3) ~ 1,585 bits de informacion por valor ternario. El modelo dispone de dos niveles de esfuerzo de razonamiento: `xhigh` (por defecto, el mas preciso) y `medium`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Algunas variantes incluyen una cabeza de borrador MTP para decodificacion especulativa; segun el autor, acelera la decodificacion entre 1,5 y 1,8 veces en GPU NVIDIA.

## Capacidades

- Generacion de texto conversacional en tareas multi-turno.
- Llamada a herramientas y funciones (tool calling / function calling) de nivel FP16 segun la evaluacion del autor.
- Flujos agenticos de largo horizonte y razonamiento multi-paso, con enfasis en codigo agentico.
- Razonamiento con niveles de esfuerzo configurables: `xhigh` (por defecto) y `medium`.
- Torre de vision de 0,47B parametros en la arquitectura base.
- Decodificacion especulativa mediante cabeza MTP en las variantes correspondientes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de atencion al cliente con contexto largo: la ventana de 262K tokens permite mantener conversaciones multi-turno con historial extenso y documentacion de producto sin truncar, manteniendo la llamada a herramientas a nivel FP16 segun las metricas del autor.
- Automatizacion de desarrollo con agentes de codigo: SWE-bench Verified de 75,6 y Terminal-Bench 2.1 de 60,1 lo hacen apto para agentes que ejecutan comandos de terminal y resuelven incidencias en repositorios dentro de pipelines de CI/CD.
- Orquestacion de herramientas en entorno de servidor: la media de 77,2 en tau2-Bench, tau3-Bench, BFCL v3, BFCL v4 y AppWorld indica que el modelo puede encadenar llamadas a APIs con varios pasos y argumentos estructurados.
- Despliegue en dispositivo o equipo de escritorio: los 5,93 GB de pesos en PTQ1_0, unidos a backend CUDA, Metal, CPU y SYCL en llama.cpp y a MLX en Apple Silicon, permiten inferencia local en portatiles y estaciones de trabajo sin GPU de centro de datos.
- Inferencia de alto rendimiento en GPU NVIDIA con decodificacion especulativa: con las variantes MTP el autor mide 1,5-1,8 veces mas velocidad de decodificacion y alrededor de 300 tokens por segundo en H200 y B200, adecuado para servicios interactivos con baja latencia.
- Procesamiento de tareas sobre documentos extensos: los 262K tokens de contexto permiten analisis de codigo base de gran tamano, registros de auditoria o expedientes completos con llamadas a herramientas para consultar fuentes externas.
- Evaluacion e investigacion de cuantizacion extrema: el formato ternario g128 en base Hadamard constituye un caso de estudio reproducible para investigadores de compresion de modelos, con whitepaper y kernel de codigo abierto.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Las cifras de FP16 corresponden al modelo completo y las de GSQ-RCO IQ3_XXS a un build de terceros de mayor tamano.

| Benchmark | Bonsai 2.5 (ternario) | Referencia FP16 | Otra referencia |
|---|---|---|---|
| Media de tool calling (tau2-Bench, tau3-Bench, BFCL v3, BFCL v4, AppWorld) | 77,2 | 77,7 | 75,3 (GSQ-RCO IQ3_XXS) |
| DeepSWE | 27,0 | no disponible | no disponible |
| SWE-bench Verified | 75,6 | no disponible | no disponible |
| Terminal-Bench 2.1 | 60,1 | no disponible | no disponible |
| Codigo agentico (comparativa agregada) | 54,2 | ~60 (90% del FP16) | 55,5 (GSQ-RCO IQ3_XXS) |
| Media general (5 categorias, 16 benchmarks) | 82,1 | 84,3 | no disponible |

Adicionalmente, el autor indica que la version 2.5 alcanza el 90% del rendimiento FP16 en codificacion agentica, frente al 63% de Bonsai 2, y que la decodificacion ronda los 300 tokens por segundo en H200 y B200 con MTP.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,93 GB de pesos en PTQ1_0, mas la memoria de contexto KV; con 262.000 tokens de contexto el estado KV puede dominar el consumo, por lo que conviene reducir la ventana o usar cuantizacion de KV si no se dispone de mucha memoria.
- GPU recomendadas: H200 y B200 segun las mediciones del autor (en torno a 300 tokens por segundo con MTP); el soporte CUDA cubre GPUs NVIDIA con suficiente VRAM para los pesos y el contexto.
- Consumer GPU: los 5,93 GB de pesos caben en GPUs de consumo de 8 GB o mas, aunque con contexto reducido; el autor lo posiciona como el modelo agentico mas fuerte por debajo de 10 GB.
- Otros backends: Metal y CPU en llama.cpp, SYCL, y MLX (Python y Swift, con fork de mlx-swift para iOS y macOS) en Apple Silicon.
- Opciones de despliegue: llama.cpp estandar con los ficheros `Q2_0`, builds `PTQ1_0`/`PQ2_0` con el fork de llama.cpp del autor (CUDA y Metal), fork de MLX, y la guia de servido del repositorio de demostracion; vLLM, Ollama y TGI no figuran en la informacion disponible.
- Latencia y throughput: 1,5-1,8 veces de aceleracion de decodificacion con las variantes MTP en GPU NVIDIA; 2,3-3,0 veces mas rapido que el dia de publicacion de Bonsai 2 en seis de las siete GPUs NVIDIA medidas; alrededor de 300 tokens por segundo en H200 y B200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B | 27,36B (ternario, 1,76 bits/peso) | 262K | 77,2 en tool calling; 82,1 en media general | Apache 2.0 | GGUF (llama.cpp), MLX |
| Qwen3.8-27B FP16 (base) | 27,36B (FP16, 53,8 GB) | 262K | 77,7 en tool calling; 84,3 en media general | no disponible | pesos FP16 |
| GSQ-RCO IQ3_XXS | no disponible (1,7 veces mayor en disco que Bonsai 2.5) | no disponible | 75,3 en tool calling; 55,5 en codificacion agentica | no disponible | GGUF |
| Bonsai 2 27B (version anterior) | 27B | no disponible | 63% del FP16 en codificacion agentica | Apache 2.0 | GGUF |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al derivar de Qwen3.8-27B hereda los del modelo base, que no se detallan.
- Riesgo de alucinacion: no se publican metricas de fidelidad; la cuantizacion ternaria degrada la media general en 2,2 puntos frente a FP16 (82,1 frente a 84,3), lo que puede acentuarse en tareas factuales.
- Limitaciones de contexto e idioma: el contexto anunciado es de 262K tokens, pero el consumo de memoria KV y la calidad en ventanas muy largas con cuantizacion ternaria no estan documentados; los idiomas soportados figuran como no disponibles.
- Compatibilidad de runtime: solo los ficheros `Q2_0` se ejecutan en llama.cpp estandar; `PTQ1_0` estaba en revision por parte de upstream en el momento de la publicacion y requiere el fork de llama.cpp o MLX del autor con kernel CUDA y Metal especificos.
- Rendimiento en derivaciones del modelo base: la brecha de rendimiento frente a FP16 depende directamente de la cuantizacion, por lo que conviene validar los benchmarks del autor en el caso de uso propio.
- Licencia: Apache 2.0, sin restricciones de uso comercial conocidas en la informacion disponible, pero debe verificarse la licencia del modelo base Qwen3.8-27B, que no se indica.
- Repositorio recien publicado: 0 descargas y 0 likes en los metadatos del Hub, sin soporte de terceros documentado.

## Enlaces

- Hugging Face: https://huggingface.co/metalteca-tech/Ternary-Bonsai-2.5-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Sitio de Prism ML: https://prismml.com
- Whitepaper Bonsai 2.5 27B: https://github.com/PrismML-Eng/Bonsai-demo/blob/main/bonsai-2-5-27b-whitepaper.pdf
- Whitepaper Bonsai 2 27B: https://github.com/PrismML-Eng/Bonsai-demo/blob/main/bonsai-2-27b-whitepaper.pdf
- Demo y ejemplos: https://github.com/PrismML-Eng/Bonsai-demo
- Fork de llama.cpp (CUDA y Metal): https://github.com/PrismML-Eng/llama.cpp
- Fork de MLX: https://github.com/PrismML-Eng/mlx
- Fork de mlx-swift: https://github.com/PrismML-Eng/mlx-swift
- Discord: https://discord.gg/prismml
