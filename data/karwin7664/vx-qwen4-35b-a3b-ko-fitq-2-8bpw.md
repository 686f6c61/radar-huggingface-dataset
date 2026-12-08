# karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw

## Resumen

VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw es una cuantizacion GGUF nativa de tipo FITQ-128, sin calibracion (zero-imatrix), del modelo base Qwen/Qwen4-35B-A3B. La desarrolla el usuario karwin7664 y esta disenada especificamente para el motor de inferencia VoltaXceed, con un enfoque claro en hardware Volta (Tesla V100) y en la adaptacion al idioma coreano.

El modelo parte de una arquitectura MoE (mixture of experts) con 40 capas, dimension oculta de 2048, 256 expertos enrutados de los cuales 8 estan activos mas 1 experto compartido, y una dimension de feed-forward de 512. El repositorio declara 56.376.690.560 parametros totales en safetensors, aunque el nombre comercial hace referencia a "35B-A3B". Incorpora un drafter MTP oficial (actualizacion del 7 de diciembre) embebido para decodificacion especulativa y una adaptacion LoRA coreana (m=0.15) en las proyecciones densas.

Su relevancia radica en que ofrece un punto de equilibrio de calidad/tamano dentro de una escala de siete niveles FITQ-128 publicada por el mismo autor: el nucleo ocupa 15,15 GB en GPU mas 11,52 GB de shard PLE residente en RAM, lo que permite ejecutarlo en una unica V100 de 32 GB o en dos V100 de 16 GB con margen completo de KV. Frente al nivel de 2,2 bpw reduce el KL medio en un factor de 1,83x.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, H=2048, 256 expertos enrutados / 8 activos + 1 compartido, d.ff=512) |
| Parametros totales | 56.376.690.560 (safetensors); denominacion comercial 35B-A3B |
| Parametros activos | 8 expertos enrutados + 1 compartido (A3B segun nomenclatura) |
| Longitud de contexto | 64K vocabulario de borrador con preservacion de Hangul; contexto completo no disponible |
| Tipos de cuantizacion | FITQ-128 (FITQ_T2P5 en gate/up, FITQ_T3 en down), Q8_0 en proyecciones densas, BF16 en routers, IQ4_NL en shard PLE |
| Idiomas soportados | Coreano (ko), ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (FITQ_T2..FITQ_T5, tipos 58..63), dividido en dos shards |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: 40 capas, dimension oculta 2048, 256 expertos enrutados con 8 activos por token mas un experto compartido, y feed-forward de 512. Sobre esa base, esta version aplica una receta de cuantizacion FITQ-128 sin imatrix: FITQ_T2P5 para gate y up, FITQ_T3 para down, Q8_0 en las proyecciones densas con una LoRA coreana de magnitud 0.15, y routers en BF16 (SQNR de 13,05 / 15,88 dB). Los tipos de tensor FITQ_T2..FITQ_T5 (58..63) son nativos de GGUF y requieren VoltaXceed (PR #7 / PR #8+).

La adaptacion al coreano se materializa en la LoRA integrada en las proyecciones densas Q8_0, que segun la model card reduce la probabilidad de fuga de tokens extranos no protegidos en un factor de 87,7x (de 1,9206% a 0,0219%). Combinada con la opcion `--lang-guard auto` de VoltaXceed, las fugas CJK llegan a 0/15 en el conjunto komix15, mientras que las peticiones en chino, japones y las solicitudes estructuradas JSON/GBNF pasan sin alteracion. El modelo incluye ademas el drafter MTP oficial de la capa blk.40 de la actualizacion del 7 de diciembre de 2026 (Q8_0 denso + IQ4_NL en expertos) y un vocabulario de borrador de 64K que preserva Hangul. Opcionalmente puede combinarse con un drafter auxiliar DMTP-v3 de 770 MiB sobre una V100 secundaria.

## Capacidades

- Generacion de texto conversacional en coreano, ingles y chino.
- Razonamiento multi-turno con soporte de contexto largo (ventana de borrador de 64K).
- Decodificacion especulativa mediante drafter MTP embebido y, opcionalmente, drafter auxiliar DMTP-v3.
- Soporte de peticiones estructuradas JSON y GBNF sin alteracion por el guard de idioma.
- Servidor HTTP compatible con la API de OpenAI y con Ollama.
- Control de idioma mediante `--lang-guard auto` para evitar fugas de tokens entre idiomas.
- Modo de chat interactivo con decodificacion greedy sin perdida (`--temperature 0 --no-relax`).
- Capacidades de codigo y matematicas: no documentadas explicitamente en la informacion disponible.

## Casos de uso

- Atencion al cliente en coreano: el modelo puede gestionar conversaciones multi-turno con el guard de idioma activo, reduciendo la fuga de tokens extranjeros a un 0,0219% y manteniendo respuestas consistentes en coreano.
- Despliegue en infraestructura V100 existente: al caber en una unica V100-32GB o dos V100-16GB con 32 GB de VRAM y cero fallos de cache, permite reutilizar hardware Volta en produccion sin migrar a GPUs mas recientes.
- Servicio de inferencia compatible con OpenAI: el comando `vx serve` expone un endpoint HTTP compatible con OpenAI y Ollama, lo que facilita integrarlo como backend en aplicaciones existentes sin reescribir clientes.
- Asistentes con salida estructurada: las peticiones JSON y GBNF pasan intactas a traves del guard de idioma, lo que lo hace adecuado para pipelines que requieren respuestas en formato fijo (extraccion de datos, formularios, tool calling via JSON).
- Traduccion y procesamiento trilingue coreano/ingles/chino: el modelo cubre los tres idiomas declarados y el guard permite fijar el idioma de salida segun el caso.
- Aceleracion con drafter auxiliar: en escenarios de baja latencia, la combinacion con DMTP-v3 sobre una V100 adicional (4+1) reduce el coste por token mediante decodificacion especulativa en paralelo.
- Prototipado e investigacion de cuantizacion: al formar parte de una escala publica de siete niveles con metricas KL documentadas, sirve para estudiar el compromiso entre bits por peso y calidad en modelos MoE.

## Benchmarks y rendimiento

Resultados declarados por el autor frente a la referencia KO-Q8_0, sobre N=27 prompts (bench12 + komix15), n_pos=4.946, con intervalo de confianza bootstrap del 95% por cluster de prompt (10.000 remuestreos):

| Metrica | Valor |
|---|---|
| KL_mean | 0,28141 [0,2438, 0,3269] |
| KL_med | 0,08513 |
| p95 KL | 1,16722 |
| argmax | 81,58% (4.035/4.946) |
| Tamano del nucleo | 15,15 GB (+ 11,52 GB PLE en RAM) |

Comparativa dentro de la escala FITQ-128 del mismo autor (KL_mean frente a KO-Q8_0):

| Nivel | Nucleo | KL_mean | KL_med | argmax | VRAM recomendada |
|---|---:|---:|---:|---:|---|
| 2.2bpw | 12,46 GB | 0,51530 | 0,20507 | 74,20% | 1x16G |
| 2.8bpw (este) | 15,15 GB | 0,28141 | 0,08513 | 81,58% | 1x32G / 2x16G |
| 3.4bpw | 17,16 GB | 0,17944 | 0,04414 | 85,83% | 1x32G / 2x16G / 4x16G |
| 4.5bpw | 21,86 GB | 0,07574 | 0,01422 | 90,17% | 4x16G / 1x32G |
| 5.1bpw | 24,54 GB | 0,04593 | 0,00822 | 92,82% | 1x32G / 2x16G / 4x16G |
| Q8_0 (ref) | 38,13 GB | 0,00000 | 0,00000 | 100% | 4x16G / 2x32G |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 15,15 GB de nucleo en GPU mas 11,52 GB de shard PLE IQ4_NL en RAM del host. Total recomendado: 32 GB de VRAM y al menos 16 GB de RAM de sistema.
- GPU recomendadas: 1x Tesla V100-32GB o 2x V100-16GB (configuracion verificada con 0 fallos de cache). Tambien cabe en 4x V100-16GB para el nivel insignia con KV f16 de 128K.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras GPU consumer; el motor VoltaXceed esta orientado a Volta.
- Opciones de despliegue: VoltaXceed (obligatorio para los tipos FITQ_T2..FITQ_T5). Existe una variante Q8_0 compatible con llama.cpp estandar (VX-Qwen4-35B-A3B-KO-Q8_0). Servidor HTTP compatible con OpenAI y Ollama incluido.
- Latencia y throughput: no disponibles. La model card menciona aceleracion mediante drafter MTP embebido y drafter auxiliar DMTP-v3, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KL / calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw | 56,4B totales (MoE, 8+1 activos) | borrador 64K | KL_mean 0,28141 vs KO-Q8_0 | Apache-2.0 | GGUF, VoltaXceed |
| VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw | mismo base | borrador 64K | KL_mean 0,17944 | Apache-2.0 | GGUF, VoltaXceed |
| VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw | mismo base | borrador 64K | KL_mean 0,04593 | Apache-2.0 | GGUF, VoltaXceed |
| VX-Qwen4-35B-A3B-KO-Q8_0 | mismo base | borrador 64K | referencia (0,00000) | Apache-2.0 | GGUF, llama.cpp compatible |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada; la unica referencia documentada es la propia escala FITQ-128 del autor.

## Limitaciones y advertencias

- Requiere el motor VoltaXceed: los tipos de tensor FITQ_T2..FITQ_T5 no son compatibles con llama.cpp estandar. Para ese caso debe usarse la variante Q8_0.
- Orientado a hardware Volta (V100); no se documenta soporte para arquitecturas Ampere, Ada o Hopper.
- Riesgo de fuga entre idiomas mitigado pero no eliminado: la tasa residual es del 0,0219% con el guard activo; sin el guard el riesgo aumenta.
- El shard PLE (11,52 GB) reside en RAM del host, por lo que el sistema necesita al menos 16 GB de RAM ademas de la VRAM.
- El autor declara cero descargas y cero likes en el momento de la ficha; el modelo es muy reciente (creado el 8 de diciembre de 2026) y carece de validacion independiente.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones del modelo base Qwen/Qwen4-35B-A3B deben verificarse por separado.
- No hay benchmarks estandar publicados (MMLU, HumanEval, GSM8K); la unica metrica de calidad es el KL frente a la referencia Q8_0.
- Riesgo de alucinacion: no documentado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Variante Q8_0 compatible con llama.cpp: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Drafter auxiliar DMTP-v3: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Nivel 2.2bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.2bpw
- Nivel 3.4bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw
- Nivel 3.7bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.7bpw
- Nivel 4.2bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.2bpw
- Nivel 4.5bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw
- Nivel 5.1bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw
