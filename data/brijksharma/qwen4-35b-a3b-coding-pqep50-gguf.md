# brijksharma/Qwen4-35B-A3B-Coding-PQEP50-GGUF

## Resumen

Qwen4-35B-A3B-Coding-PQEP50-GGUF es una especializacion para programacion del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario brijksharma. Se obtiene mediante una poda progresiva de expertos en dos pasos denominada PQEP50 (Progressive Quantized Expert Pruning): se recortan los expertos enrutados de 256 a 192 y despues a 128 por capa (una reduccion del 50 %), sin fine-tuning ni imatrix, conservando un backbone de 18,92B parametros en GPU.

El artefacto se distribuye en formato GGUF para llama.cpp e ira dirigido a equipos con 16 GB de VRAM, donde ocupa 13,09 GiB con contexto de 16K y aproximadamente 14,7 GiB con 128K. La tabla de embeddings por capa (PLE, unos 20,48B parametros) se descarga a CPU o SSD, por lo que el recuento total del repositorio asciende a 39,40B parametros y 27,6 GB en disco. Segun el autor, el metodo reduce las bajas de expertos criticos un factor de 10,5 frente a una cuantizacion baja directa y supera en los cuatro metricas de EvalPlus a una poda REAP50 en un solo paso con FP8.

Su relevancia actual es doble: por un lado, permite ejecutar un MoE de la familia Qwen4 especializado en codigo en tarjetas consumer o de gama de servidor de 16 GB; por otro, publica la metodologia de poda y el conjunto de datos de saliencia asociado, lo que hace reproducible el proceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con tabla de embeddings por capa (PLE) descargable a CPU |
| Parametros totales | 39.401.452.672 (18,92B backbone en GPU + 20,48B tabla PLE en CPU/SSD) |
| Parametros activos | No disponible de forma explicita; el nombre del modelo base indica A3B (aproximadamente 3B activos) |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo oficial de llama.cpp; VRAM estimada de 13,09 GiB a 16K y unos 14,7 GiB a 128K) |
| Tipos de cuantizacion | GGUF; el benchmark usa Q5_K_M. El modelo base se compara con UD-IQ2_XS. No se detalla la lista completa de niveles publicados |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos que enruta cada token hacia un subconjunto de expertos por capa. La especializacion aplica una poda de expertos enrutados en dos etapas: la etapa 1 recorta un 25 % conservador (de 256 a 192 expertos por capa) perfilando con una simulacion ternaria de 1,5 bits sobre 4.096 trayectorias de codigo y agenticas, con un 1,56 % de bajas criticas; la etapa 2 vuelve a cargar los 192 expertos supervivientes en simulacion de 4 bits y repite el perfilado con 4.096 muestras, obteniendo una convergencia del 99,25 % en el Top-50 % y una correlacion de Spearman de 0,99899. El resultado son 128 expertos por capa.

No hay fine-tuning ni imatrix en el proceso, de modo que el ajuste del artefacto proviene exclusivamente de la seleccion de expertos y de la redistribucion del enrutado tras el recorte. El autor destaca que este enfoque adaptado a la redistribucion posterior al corte logra un 94,4 % de acuerdo en el Top-50 % con la verdad de referencia en FP8 y supera a una poda en un solo paso con FP8 (REAP50) en HumanEval, HumanEval+, MBPP y MBPP+. Los detalles del dataset de entrenamiento del modelo base (numero de tokens, composicion, RLHF o DPO) no se describen en la informacion disponible.

## Capacidades

- Generacion de codigo en lenguajes de programacion habituales, con evaluación publicada en HumanEval, HumanEval+, MBPP y MBPP+.
- Razonamiento y resolucion de problemas de programacion mediante generacion de cadenas de codigo.
- Modo de razonamiento compatible con `--reasoning-format deepseek` en llama.cpp; la model card indica "Non-Thinking" para los resultados de benchmark.
- Soporte de modo conversacional y de plantilla Jinja (`--jinja`), lo que habilita chat multi-turno.
- Uso en flujos agenticos: las trayectorias empleadas para el perfilado de poda son de codigo y agenticas, aunque no se detalla soporte formal de tool calling.
- Capacidades multilingues: no disponibles.
- Despliegue en llama.cpp con descarga de la tabla PLE a CPU (`-ot per_layer_token_embd=CPU`), `--load-mode mmap` y `--lazy-mode on`.

## Casos de uso

- Asistencia de autocompletado en IDE: el modelo cabe en una GPU de 16 GB y puede servir peticiones de corta longitud con baja presion de memoria, usando la tabla PLE en CPU.
- Generacion de tests unitarios: a partir de una funcion dada, generar casos de prueba y comprobar su ejecucion automatica; el modelo esta especializado en codigo y evalua bien en HumanEval+ y MBPP+.
- Refactorizacion asistida: con contexto de hasta 128K tokens se puede cargar un modulo o un conjunto de ficheros enteros y proponer reescrituras consistentes.
- Revision de codigo en pipelines de CI: desplegado con `llama-server`, actuar como paso de revision entre commits, generando comentarios estructurados con `--jinja`.
- Traduccion entre lenguajes: convertir fragmentos pequenos de Python a tipos o JavaScript con verificacion en el propio pipeline de tests.
- Prototipado y documentacion de codigo en entornos con recursos limitados: donde no cabe un modelo de 70B, esta variante podada mantiene un rendimiento de codigo cercano al modelo sin podar a menos de un tercio de la VRAM.
- Generacion de ejemplos de entrenamiento o sinteticos: obtener un volumen alto de soluciones de codigo con coste de memoria bajo, aprovechando el multiplicador de nuevos tokens del modelo (lineaje codigo de la familia) y el bajo numero de expertos activos.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan tres variantes en un entorno con NVIDIA L4, 16 GB de VRAM, decoding codicioso (temp=0,0) y modo sin razonamiento.

| Modelo (tier 16 GB) | Metodo de poda | Expertos | VRAM (16K) | HumanEval | HumanEval+ | MBPP | MBPP+ | Tokens MBPP (media) |
|---|---|---|---|---|---|---|---|---|
| Qwen4-PQEP50 (Q5_K_M) | 2 pasos sim1.5bit → sim4bit | 128 (-50%) | 13,09 GiB | 90,2% | 85,4% | 84,9% | 72,0% | 120.218 (318,0) |
| Qwen4-REAP50 (Q5_K_M) | 1 paso FP8 (24.576 muestras) | 128 (-50%) | 13,09 GiB | 87,8% | 84,8% | 83,9% | 70,6% | 130.851 (346,2) |
| Qwen4-Unpruned (UD-IQ2_XS) | Sin poda (cuantizacion dinamica 2 bits) | 256 (0%) | 12,13 GiB | 92,7% | 88,4% | 85,2% | 67,7% | 170.577 (451,3) |

El autor reporta ademas que la poda progresiva reduce las bajas de expertos criticos de un 18,40 % a un 1,76 % respecto a la cuantizacion baja directa, y que alcanza un 94,4 % de acuerdo de Top-50 % con la referencia FP8. No se han publicado resultados de benchmarks en la informacion disponible para el modelo base ni para otros modelos de la familia Qwen fuera de los tres citados.

## Requisitos de hardware

- VRAM estimada: 13,09 GiB con contexto de 16K y aproximadamente 14,7 GiB con contexto de 128K, tanto con KV cache en q8_0 (`-ctk q8_0 -ctv q8_0`) como con la configuración indicada en la model card.
- Memoria host: la tabla de embeddings por capa (20,48B parametros) se descarga a CPU o SSD; es necesario consultar la coleccion del repositorio (27,6 GB) o un sistema con RAM suficiente para mapping.
- GPU probada en benchmark: NVIDIA L4 (16 GB VRAM).
- GPUs compatibles por VRAM: tarjetas con 16 GB o mas (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090, RTX A4000/A4500, L4) y gamas superiores sin limite conocido.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o mas; con 12 GB no se cubre el requisito de 13,09 GiB.
- Opciones de despliegue: llama.cpp (llama-server) con los parametros de la model card. No se mencionan vLLM, Ollama, TGI ni otros backends.
- Latencia y throughput: no disponibles; solo se documenta el numero de tokens generados en MBPP (120.218 tokens, media 318,0 por muestra) para la variante PQEP50 frente a 130.851 y 346,2 en REAP50 y 170.577 y 451,3 en el modelo sin podar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento de codigo | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-PQEP50 (este modelo) | 18,92B backbone / 39,40B totales, 128 expertos por capa | 131.072 | Apache 2.0 | HumanEval 90,2 %, HumanEval+ 85,4 %, MBPP 84,9 %, MBPP+ 72,0 % | GGUF en HF |
| Qwen4-REAP50 | 18,92B backbone / 39,40B totales, 128 expertos por capa | No disponible | Apache 2.0 | HumanEval 87,8 %, HumanEval+ 84,8 %, MBPP 83,9 %, MBPP+ 70,6 % | GGUF en HF |
| Qwen4-Unpruned (UD-IQ2_XS) | 256 expertos por capa (modelo base) | No disponible | Apache 2.0 | HumanEval 92,7 %, HumanEval+ 88,4 %, MBPP 85,2 %, MBPP+ 67,7 % | GGUF en HF |
| Qwen/Qwen4-35B-A3B (base) | 35B (A3B) | No disponible | Apache 2.0 | No disponible | HF |

La comparativa queda limitada a las variantes de poda publicadas por el mismo autor; no hay datos proporcionados sobre modelos de otros fabricantes del mismo tamano.

## Limitaciones y advertencias

- La poda elimina el 50 % de los expertos enrutados por capa; se pierde rendimiento en tareas ajenas al dominio de programacion y agentico usado en el perfilado.
- El recorte se hace sin fine-tuning ni imatrix, por lo que las decisiones de enrutado fuera del dominio pueden ser suboptimas.
- Los resultados del benchmark son del propio autor, en un entorno específico (NVIDIA L4, greedy decoding, modo non-thinking, formato GGUF Q5_K_M); no se ofrecen cifras de evaluacion independiente.
- Alucinacion de codigo: como cualquier modelo generativo, puede producir APIs inexistentes o soluciones que no compilan; se recomienda verificar con tests automaticos.
- Dependencia de configuracion: la ejecucion requiere descargar la tabla PLE a CPU (`-ot per_layer_token_embd=CPU`) ademas de `--load-mode mmap --lazy-mode on`; una configuracion incorrecta puede exceder la VRAM de 16 GB.
- Licencia Apache 2.0: permite uso comercial y redistribucion con atribucion y conservacion del NOTICE. No hay restricciones adicionales documentadas.
- Idiomas soportados no documentados; no se garantiza comportamiento multilingue mas alla del modelo base.
- El modelo no dispone de documentacion sobre sesgos, seguridad o auditorias; las trayectorias de perfilado (codigo y agenticas) pueden perpetuar patrones presentes en los datos del modelo base.
- El tamano del repo (27,6 GB) y la descarga a CPU implican requisitos de almacenamiento y RAM superiores a los habituales para un modelo de este tipo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-PQEP50-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Datasheet de saliencia y conjunto PQEP: https://huggingface.co/datasets/brijksharma/Qwen4-35B-A3B-Coding-REAP-Saliency
- Variante REAP50: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP50-GGUF
- Variante REAP40: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP40-GGUF
- Variante REAP25: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP25-GGUF
