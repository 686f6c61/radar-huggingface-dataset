# CerebralCoding/Qwen4-35B-A3B-Refract-HINT8

## Resumen
Qwen4-35B-A3B-Refract-HINT8 es un checkpoint cuantizado en 8 bits puros del modelo Qwen4-35B-A3B, empaquetado en el formato binario propietario RFRT v1 (variante HINT8-PC) por el usuario CerebralCoding. No es un modelo nuevo: es un reempaquetado experimental del modelo multimodal de Qwen (35.000 millones de parametros totales, unos 3.000 millones activos en arquitectura MoE, con 1M de tokens de contexto y entrada de texto e imagen) orientado a ejecutarse en Apple Silicon mediante el motor de inferencia Refract, escrito en Zig y Metal 4.

El checkpoint integra en un unico fichero de 54,28 GiB tres componentes: los pesos del backbone en int8 con transformada de Hadamard de 256 puntos, una torre de vision ViT de 27 capas y un borrador especulativo DFlash-2-Agent de 5 capas con difusion por bloques. Ademas, las tablas de n-gramas Engram (unos 20,3 GiB) se almacenan en una zona mapeada en CPU sin ocupar VRAM. Su relevancia radica en demostrar una via de cuantizacion W8A8 nativa para los aceleradores neuronales (NAX) de los Apple M5, con carga en frio inferior a un segundo y una huella total de GPU de unos 39,7 GiB a contexto maximo.

Se trata de un prelanzamiento experimental (Refract 0.1.0-experimental) sin afiliacion con Qwen/Alibaba Cloud, Fujitsu ni Apple, y no esta declarado listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 30 capas Gated DeltaNet (atencion lineal) + 10 capas Qwen Sparse Attention (atencion completa), MoE con 256 expertos enrutados (8 activos) + experto compartido, Hyper-Connections de 4 flujos, torre de vision ViT de 27 capas |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | HINT8-PC: int8 simetrico por canal con escalas FP32 y transformada de Hadamard rapida de 256 puntos; borrador especulativo pre-cuantizado en INT8; KV cache con `kv_quant=i8` |
| Idiomas soportados | No disponible (la model card no detalla la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | RFRT v1 (fichero unico `.rfrt` de 58.282.293.920 bytes, 2.050 tensores) |

## Arquitectura y entrenamiento
El backbone es un transformer hibrido de 40 capas: 30 capas de Gated DeltaNet con atencion lineal (16 cabezas de clave, 32 de valor, `head_dim=128`, estado recurrente en FP32) y 10 capas de Qwen Sparse Attention con atencion completa cada cuatro capas (16 cabezas Q, 2 KV, `head_dim=256`, M-RoPE parcial con `partial_rotary_factor=0.25` y `rope_theta=10.000.000`, indexador disperso con `budget=2.048`). El `hidden_size` es 2.048, el vocabulario de 248.320 tokens y el `lm_head` no esta atado a los embeddings. El bloque MoE tiene 256 expertos enrutados con 8 activos por token (`moe_intermediate_size=512`) mas un experto compartido.

Una innovacion destacable es el modulo Engram/PLE de n-gramas, inyectado en la capa 1 (`ple_embed_dim=2.048`, `ngram_size=3`, `ngram_vocab_size_base=10.000.000`), que se almacena en una zona `host_mmap` de unos 20,3 GiB fuera de la VRAM. La cuantizacion aplica una transformada de Hadamard rapida de 256 puntos antes de la cuantizacion int8 por canal, lo que permite multiplicaciones `int8 x int8 -> int32` nativas en los aceleradores neuronales de Apple M5 durante el prefill y la ejecucion agrupada de MoE, y un GEMV fusionado con FWHT-256 en decodificacion de un solo token. Se incluye ademas un borrador especulativo DFlash-2-Agent de 5 capas con difusion por bloques, combinado con SuffixDecoding adaptativo en modo cascada.

No se dispone de informacion sobre el entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO); los datos de la model card solo describen el proceso de conversion y empaquetado.

## Capacidades
- Generacion de texto conversacional y razonamiento en contexto largo (hasta 1M de tokens).
- Entrada multimodal de texto e imagen mediante la torre de vision ViT de 27 capas integrada.
- Decodificacion especulativa con el borrador DFlash-2-Agent y SuffixDecoding adaptativo para acelerar la generacion.
- Ejecucion de MoE agrupada con kernels W8A8 nativos en Apple Silicon M5.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y de agentes: no disponible de forma explicita en la model card, aunque el borrador incluido se denomina DFlash-2-Agent.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso
- Inferencia local en Mac de alta gama: ejecutar un modelo de 35B con contexto de 1M tokens en un Apple M5 Max con 64 GiB de memoria unificada, con carga en frio de 972,5 ms y unos 39,7 GiB de asignacion total de GPU.
- Analisis de documentos extensos: procesar contratos, informes o bases de codigo de cientos de miles de tokens gracias a la ventana de 1M y a las capas de atencion lineal, que reducen el coste del contexto largo.
- Asistentes multimodales de escritorio: combinar entrada de imagen (capturas, diagramas, documentos escaneados) con generacion de texto en una aplicacion local sin dependencias de Python, MLX ni llama.cpp.
- Prototipado de investigacion en cuantizacion: evaluar el esquema HINT8-PC con transformada de Hadamard y kernels W8A8 sobre hardware Apple para estudiar el impacto de la cuantizacion int8 en calidad y latencia.
- Experimentacion con decodificacion especulativa: medir el rendimiento del borrador DFlash-2-Agent en modo cascada frente a decodificacion autoregresiva estandar.
- Chat conversacional con memoria de n-gramas: aprovechar las tablas Engram de 10 millones de entradas para mejorar la coherencia en dominios con vocabulario repetitivo, sin penalizar la VRAM.
- Evaluacion de motores de inferencia alternativos: comparar el runtime Refract (Zig + Metal 4) con soluciones como llama.cpp o MLX en tareas de texto e imagen.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de carga y memoria: carga en frio de 972,5 ms en Apple M5 Max, 34.746,0 MiB de pesos en GPU, 40.645,3 MiB de asignacion total de GPU a contexto de 1.048.576 tokens y unos 20,3 GiB de tablas Engram en CPU-mmap.

## Requisitos de hardware
- Memoria unificada: se recomienda un Mac con al menos 64 GiB; el checkpoint ocupa 54,28 GiB en disco y unos 39,69 GiB de asignacion total de GPU a contexto maximo.
- GPU recomendada: Apple M5 Max o superior, por los kernels W8A8 de los aceleradores neuronales NAX; la model card no garantiza rendimiento en generaciones anteriores.
- Sistema operativo: macOS 26.0 o superior en arm64.
- Cabe en GPU de consumo: no en GPUs NVIDIA/AMD convencionales; el formato RFRT v1 esta disenado para Apple Silicon Metal 4.
- Opciones de despliegue: exclusivamente el motor Refract (Zig + Metal 4, sin dependencias de Python, MLX, PyTorch ni llama.cpp). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se conoce el tiempo de carga en frio (972,5 ms).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Refract-HINT8 | 35B totales / ~3B activos | 1M | int8 (HINT8-PC) | Apache 2.0 | Hugging Face, formato RFRT v1 |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / ~3B activos | 1M | BF16 | Apache 2.0 | Hugging Face, safetensors |
| dari-ai/Qwen4-35B-A3B-DFlash2-Agent | 35B totales / ~3B activos (base) | 1M | no disponible | no disponible | Hugging Face |

El checkpoint Refract se diferencia del original en el formato (RFRT v1 frente a safetensors), la cuantizacion int8 con Hadamard y la inclusion del borrador especulativo y la torre de vision en un unico fichero. Frente al original en BF16, reduce el tamano a 54,28 GiB, pero queda restringido al runtime Refract y a hardware Apple Silicon.

## Limitaciones y advertencias
- Software experimental: Refract 0.1.0-experimental y el esquema RFRT v1 no son aptos para produccion; los formatos binarios, las flags de CLI y las APIs pueden cambiar antes de la version 1.0.
- Dependencia de hardware: solo funciona en Apple Silicon con macOS 26.0+ y, para los kernels W8A8, en la serie M5; no hay soporte para GPUs NVIDIA ni para runtimes estandar.
- Sin afiliacion oficial: es un empaquetado comunitario independiente, sin respaldo de Qwen/Alibaba Cloud, Fujitsu ni Apple.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de calidad ni analisis de sesgos tras la cuantizacion int8; la perdida de precision frente al BF16 original no esta cuantificada.
- Idiomas: la lista de idiomas soportados no esta disponible, por lo que no se puede garantizar cobertura multilingue.
- Licencia: Apache 2.0 permite uso comercial, pero el estado experimental del runtime y la ausencia de garantias de calidad desaconsejan su uso en entornos criticos.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces
- Checkpoint en Hugging Face: https://huggingface.co/CerebralCoding/Qwen4-35B-A3B-Refract-HINT8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador especulativo: https://huggingface.co/dari-ai/Qwen4-35B-A3B-DFlash2-Agent
- Repositorio del motor Refract: https://github.com/CerebralCoding/refract
