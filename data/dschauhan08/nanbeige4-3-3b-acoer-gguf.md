# dschauhan08/Nanbeige4.3-3B-ACOER-GGUF

## Resumen

Nanbeige4.3-3B-ACOER-GGUF es un paquete de cuantizaciones GGUF del modelo Nanbeige4.3-3B-ACOER, un modelo de lenguaje de 4.169.800.704 parametros segun los metadatos del Hub, derivado de Nanbeige4.3-3B y destilado con un pipeline de post-entrenamiento en dos etapas: SFT en Stage-1 y RLVR con DAPO-ACOER en Stage-2 (step 70), segun la model card. Lo publica el usuario dschauhan08 del Hub, no el equipo original de Nanbeige.

El modelo base emplea una arquitectura denominada looped transformer en las etiquetas del repositorio, con un vocabulario alineado verificado de 166.144 tokens. Esta ficha describe la distribucion GGUF, que agrupa 25 variantes de cuantizacion (desde BF16/F16 hasta esquemas ternarios experimentales de 2 y 3 bits) orientadas a llama.cpp, con estimacion de pesos por imatrix, cuantizacion dinamica y ajuste por target BPW.

Su relevancia es tecnica y evaluativa: la model card publica una benchmark table completa de calidad de cuantizacion contra logits F16 sobre WikiText-2 (PPL, KLD medio, KLD percentil 99,9 y Top-1 Agree), ademas de un barrido de profundidad de loop que documenta el comportamiento del modelo con 1, 2 y 3 ciclos. Es util para desarrolladores que necesitan elegir una cuantizacion concreta con criterios medibles de fidelidad y tamano en disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (segun etiquetas del repositorio); profundidad efectiva 22 capas con 1 loop y 44 capas con 2 loops |
| Parametros totales | 4.169.800.704 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion del repositorio; los ejemplos de llama-server usan 16.384 tokens |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M; imatrix: Q6_K-imat, Q4_K_M-imat, IQ4_NL-imat, IQ4_XS-imat, Q3_K_M-imat, IQ3_M-imat, IQ3_XS-imat, IQ2_M-imat; Unsloth Dynamic: UD-Q6_K_XL, UD-Q4_K_XL, UD-Q3_K_XL, UD-Q2_K_XL; Auto-Adaptive BPW: 6.50, 4.50, 3.50 y 2.75 bpw; experimentales TQ2_0 y PTQ1_0 |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp); F16/BF16 tomados como referencia en la tabla de calidad |

Relacion tamano/BPW segun la model card: F16 y BF16 ocupan 7,77 GiB a 16,00 bpw; Q8_0 4,13 GiB a 8,50 bpw; Q4_K_M 2,40 GiB a 4,93 bpw; IQ4_XS-imat 2,35 GiB a 4,84 bpw; IQ2_M-imat 1,80 GiB a 3,70 bpw; AUTO-2.75bpw 1,34 GiB; TQ2_0 1,54 GiB a 3,17 bpw; PTQ1_0 1,43 GiB a 2,93 bpw. El repositorio completo ocupa 93,9 GB.

## Arquitectura y entrenamiento

La model card identifica el modelo base como Nanbeige4.3-3B con arquitectura de tipo looped transformer: un bloque de 22 capas que se ejecuta repetidamente, de modo que 1 loop equivale a 22 capas efectivas, 2 loops a 44 y 3 loops a 66. El parametro asociado en llama.cpp es `nanbeige.num_loops`. El vocabulario esta alineado y verificado con 166.144 tokens.

El post-entrenamiento consta de dos etapas segun la model card: Stage-1 SFT y Stage-2 RLVR con DAPO-ACOER, evaluado en el step 70. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo otras fases de alineacion como RLHF o DPO.

La capa que aporta esta distribucion es la cuantizacion: se publican cuantizaciones simples sin imatrix, cuantizaciones con imatrix sobre tres dominios diversos, esquemas Unsloth Dynamic orientados a bloques looped, cuantizaciones automaticas por BPW objetivo de llama.cpp y dos esquemas ternarios experimentales. Todas se evaluan frente a los logits F16 de referencia sobre WikiText-2.

## Capacidades

- Generacion de texto conversacional; el repositorio esta etiquetado como `conversational` y los ejemplos usan la plantilla de chat con `--jinja`.
- Razonamiento tipo RLVR, derivado del entrenamiento con DAPO-ACOER en Stage-2.
- Modo de razonamiento con etiquetas think segun la referencia a RLVR y entorno conversacional; no se detalla el formato exacto en la informacion disponible.
- Inferencia local via llama.cpp y llama-server, con soporte de Flash Attention (`-fa on`) y descarga directa por Hugging Face (`-hf`).
- Control de profundidad efectiva mediante `--override-kv nanbeige.num_loops=int:N`, con 2 loops como configuracion correcta segun el barrido publicado.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision o audio: no disponible.

## Casos de uso

- Despliegue local en portatil o estacion de trabajo sin GPU dedicada: con AUTO-3.50bpw (1,70 GiB) o UD-Q3_K_XL (2,73 GiB) el modelo cabe en RAM y se ejecuta en llama.cpp con prioridad de CPU, manteniendo un KLD medio de 0,23 y 0,07 respectivamente.
- Servicio de chat conversacional en una GPU consumer: Q4_K_M-imat (2,52 GiB) o IQ4_XS-imat (2,35 GiB) caben con holgura en una GPU de 8 GB junto con KV cache a 16.384 tokens, y la model card documenta KLD medio de 0,059 y 0,066 frente a F16.
- Evaluacion comparativa de tecnicas de cuantizacion: la tabla publicada (PPL, KLD medio, KLD p99,9 y Top-1 Agree frente a F16) permite reproducir el analisis de imatrix frente a cuantizacion simple y frente a esquemas dinamicos Unsloth en el mismo modelo.
- Estudio de arquitecturas looped: `--override-kv nanbeige.num_loops=int:N` permite medir el efecto del numero de ciclos; la model card publica PPL de 4.639,4 con 1 loop, 28,20 con 2 loops y 1.327.427,5 con 3 loops sobre Q6_K-imat, lo que evidencia que la configuracion entrenada es 2 loops.
- Prototipado de razonamiento en un solo equipo: RAG o agentes ligeros con contexto de hasta 16K tokens en llama-server usando `--jinja` para la plantilla de chat y `-fa on` para reducir el uso de memoria de la KV cache.
- Investigacion sobre RLVR y post-entrenamiento: el checkpoint ACOER en step 70 se puede evaluar cuantificado (UD-Q4_K_XL con KLD 0,025 y Top-1 Agree 91,44%) como aproximacion de bajo coste al modelo en precision completa.
- Archivado y reproduccion exacta: BF16 y F16 (7,77 GiB) sirven como referencia bit a bit para validar futuras cuantizaciones contra los mismos logits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card publica unicamente metricas de calidad de cuantizacion frente a logits F16 sobre WikiText-2:

| Tag | Tamano | BPW | PPL media | KLD medio | KLD 99,9% | Top-1 Agree % |
|---|---:|---:|---:|---:|---:|---:|
| F16 | 7,77 GiB | 16,00 | 27,4467 | 0,00000 | 0,0000 | 100,00 |
| Q8_0 | 4,13 GiB | 8,50 | 27,5837 | 0,00357 | 0,0532 | 96,67 |
| Q6_K | 3,19 GiB | 6,56 | 28,2388 | 0,02932 | 0,3656 | 90,72 |
| Q5_K_M | 2,78 GiB | 5,72 | 27,8640 | 0,04188 | 0,5434 | 88,95 |
| Q4_K_M | 2,40 GiB | 4,93 | 28,8132 | 0,11146 | 3,6381 | 82,35 |
| Q3_K_M | 2,02 GiB | 4,15 | 30,9399 | 0,22806 | 3,7750 | 74,84 |
| Q6_K-imat | 3,19 GiB | 6,56 | 28,2008 | 0,02753 | 1,1332 | 89,48 |
| Q4_K_M-imat | 2,52 GiB | 5,18 | 28,0027 | 0,05894 | 1,1876 | 86,28 |
| IQ4_NL-imat | 2,44 GiB | 5,02 | 28,5008 | 0,06258 | 0,7755 | 86,67 |
| IQ4_XS-imat | 2,35 GiB | 4,84 | 28,5070 | 0,06622 | 1,1114 | 88,63 |
| Q3_K_M-imat | 2,20 GiB | 4,53 | 29,0098 | 0,13718 | 2,5456 | 80,85 |
| IQ3_M-imat | 2,12 GiB | 4,37 | 29,0006 | 0,17394 | 2,4303 | 77,71 |
| IQ3_XS-imat | 1,98 GiB | 4,08 | 31,0472 | 0,21651 | 3,5829 | 77,19 |
| IQ2_M-imat | 1,80 GiB | 3,70 | 34,4474 | 0,43040 | 8,7232 | 66,41 |
| UD-Q6_K_XL | 3,77 GiB | 7,76 | 27,7990 | 0,00679 | 0,1577 | 95,75 |
| UD-Q4_K_XL | 3,18 GiB | 6,54 | 28,0365 | 0,02538 | 0,6310 | 91,44 |
| UD-Q3_K_XL | 2,73 GiB | 5,61 | 27,2215 | 0,07220 | 2,8790 | 86,28 |
| UD-Q2_K_XL | 2,22 GiB | 4,56 | 30,9333 | 0,22839 | 4,0388 | 75,82 |
| AUTO-6.50bpw | 3,16 GiB | 6,50 | 27,7832 | 0,02504 | 0,6883 | 90,52 |
| AUTO-4.50bpw | 2,19 GiB | 4,50 | 28,7943 | 0,08461 | 1,6630 | 85,56 |
| AUTO-3.50bpw | 1,70 GiB | 3,50 | 31,8593 | 0,23275 | 4,4805 | 75,10 |
| AUTO-2.75bpw | 1,34 GiB | 2,75 | 47,9663 | 0,78898 | 6,6805 | 55,75 |
| TQ2_0 | 1,54 GiB | 3,17 | 1.420.388.306,8789 | 18,59116 | 28,7681 | No disponible |
| PTQ1_0 | 1,43 GiB | 2,93 | 977.965.344,3520 | 18,46718 | 28,6736 | No disponible |

Barrido de profundidad de loop sobre Q6_K-imat (`--override-kv nanbeige.num_loops=int:N`):

| Loops (capas efectivas) | PPL WikiText-2 |
|---|---:|
| 1 (22 capas) | 4.639,4022 |
| 2 (44 capas) | 28,2008 |
| 3 (66 capas) | 1.327.427,4995 |

## Requisitos de hardware

- VRAM estimada para los pesos: de 1,34 GiB (AUTO-2.75bpw) a 7,77 GiB (F16/BF16), descontando el espacio adicional de KV cache y del contexto.
- Configuraciones equilibradas: UD-Q4_K_XL (3,18 GiB, KLD 0,025, Top-1 Agree 91,44%) y Q4_K_M-imat (2,52 GiB, KLD 0,059) son las opciones de mejor relacion calidad/tamano segun la tabla publicada.
- GPU recomendadas: no hay mediciones de throughput ni recomendaciones de GPU en la informacion disponible. Por tamano de pesos, cualquiera de las variantes por debajo de 4 GiB cabe en GPU consumer de 8 GB (RTX 3060 8 GB, RTX 4060 8 GB, RTX 3070) e incluso en GPU de 6 GB con cuantizaciones de 3-4 bpw y contexto reducido; las variantes F16/BF16 requieren al menos 8 GB solo para pesos, por lo que necesitan GPU de 12-16 GB o CPU.
- Cabe en GPU consumer: si, para todas las cuantizaciones de Q8_0 y por debajo con contexto moderado.
- Opciones de despliegue: llama.cpp y llama-server (compatibilidad afirmada en las etiquetas del repositorio); los comandos de ejemplo usan `llama-server -hf ... -ngl 99 -fa on -c 16384 --jinja --port 8080`. No se indica compatibilidad con vLLM, TGI, Ollama u otros motores, y el formato disponible es unicamente GGUF.
- Latencia y throughput: no disponibles; la model card no publica mediciones con `llama-bench` ni tiempos por token.

## Comparativa con modelos similares

No hay datos de rendimiento de tareas en la informacion disponible para comparar frente a otros modelos de 3-4B. La comparativa se limita a lo documentado internamente:

| Alternativa dentro del mismo repositorio | Parametros | Contexto | Calidad medida (KLD medio / Top-1 Agree) | Licencia | Formato |
|---|---|---|---|---|---|
| F16 (referencia) | 4,17B | No disponible | 0,00000 / 100,00% | apache-2.0 | GGUF |
| UD-Q4_K_XL | 4,17B | No disponible | 0,02538 / 91,44% | apache-2.0 | GGUF |
| IQ4_XS-imat | 4,17B | No disponible | 0,06622 / 88,63% | apache-2.0 | GGUF |
| AUTO-3.50bpw | 4,17B | No disponible | 0,23275 / 75,10% | apache-2.0 | GGUF |

Modelos externos comparables de la misma categoria (transformers de 3B a 4B en GGUF): no disponible, ya que no se han proporcionado resultados de benchmarks de tareas para establecer una comparacion objetiva.

## Limitaciones y advertencias

- No hay resultados de benchmarks de tareas (razonamiento, codigo, matematicas, multilingue) en la informacion disponible; la evaluacion publicada se limita a perplejidad y divergencia de logits sobre WikiText-2, que no predice el rendimiento en tareas.
- La calidad de la cuantizacion depende de que el checkpoint use exactamente 2 loops: con 1 o 3 loops la PPL pasa de 28,20 a 4.639,4 y 1.327.427,5 respectivamente sobre Q6_K-imat. Conviene fijar `nanbeige.num_loops=2` explicitamente al desplegar.
- Las variantes ternarias experimentales TQ2_0 y PTQ1_0 colapsan a nivel de logits (KLD medio 18,59 y 18,47; PPL del orden de 1e9), por lo que no son utilizables para generacion de texto en produccion.
- AUTO-2.75bpw degrada claramente (PPL 47,97 frente a 27,45 en F16; Top-1 Agree 55,75%); los esquemas por debajo de 3,5 bpw solo son razonables en UD-Q2_K_XL, que mantiene PPL 30,93 pero con Top-1 Agree 75,82%.
- Las cuantizaciones con imatrix presentan un KLD en el percentil 99,9 peor que la cuantizacion simple equivalente (por ejemplo, Q6_K-imat 1,1332 frente a Q6_K 0,3656), lo que implica mayor riesgo de colas de error en tokens atipicos aunque el KLD medio sea mejor.
- El repositorio ocupa 93,9 GB por acumular 25 ficheros GGUF; hay que descargar solo la variante elegida con el mecanismo `-hf` o un `hf download` filtrado.
- Riesgo de alucinacion: no cuantificado en la model card. Al ser un checkpoint de RLVR en un step intermedio (step 70) sobre un modelo base, debe validarse el comportamiento en el dominio objetivo antes de usar en produccion.
- No se documentan idiomas soportados; no se puede asumir un buen rendimiento en castellano sin evaluacion propia.
- No se documenta la longitud de contexto nativa del modelo base; los 16.384 tokens de los ejemplos de llama-server son una opcion de despliegue, no una validacion de que el modelo mantenga calidad a esa longitud.
- Licencia apache-2.0 declarada en el encabezado YAML del repositorio; conviene verificar la licencia del modelo base Nanbeige4.3-3B antes de un uso comercial.
- Los metadatos del Hub indican "Pipeline: no disponible", 0 descargas y 0 likes; el repositorio es reciente y no cuenta con validacion de terceros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/dschauhan08/Nanbeige4.3-3B-ACOER-GGUF
- Modelo base ACOER: https://huggingface.co/dschauhan08/Nanbeige4.3-3B-ACOER
- Página de modelos del autor: https://huggingface.co/dschauhan08
- llama.cpp (motor de inferencia): https://github.com/ggml-org/llama.cpp
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada.
