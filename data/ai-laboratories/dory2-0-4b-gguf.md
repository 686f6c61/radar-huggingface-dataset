# ai-laboratories/Dory2.0-4B-GGUF

## Resumen

Dory2.0 4B GGUF es la version cuantizada en formato GGUF del modelo Dory2.0 4B de NVIDIA, un modelo de lenguaje denso de arquitectura hibrida con capas recurrentes que se ejecutan en bucle ("looped"). Lo publica AI Laboratories a partir de los pesos BF16 oficiales de NVIDIA, y esta orientado a inferencia en llama.cpp y en la herramienta AIGearbox.

Su rasgo diferencial es que las 24 capas recurrentes se pueden ejecutar entre 1 y 4 veces por token, eligiendo el numero de bucles en tiempo de inferencia: con 1 bucle el coste es el de un modelo de 4B y con 4 bucles aumenta la calidad de razonamiento a cambio de mas computo. El modelo tiene 52 capas en total, contexto de 262.144 tokens, razonamiento activado por defecto y soporte de llamadas a herramientas en el formato de Qwen3-Coder.

Es relevante ahora porque ofrece una ventana de contexto muy grande con solo 4.116 millones de parametros, cuantizaciones ligeras (Q4_K_M de 2,69 GB) que caben en GPU de consumo, y una licencia OpenMDW 1.1 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida densa de 52 capas: 23 capas Gated DeltaProduct (3 pasos Householder por token), 6 capas de atencion y 23 capas MLP (ReLU al cuadrado); ejecucion en bucle variable |
| Parametros totales | 4.116.202.816 (~4,1 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (sin importance matrix) |
| Idiomas soportados | Ingles y codigo |
| Licencia | OpenMDW 1.1 (permite uso comercial y no comercial) |
| Formato de pesos | GGUF (base BF16 en `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`) |

Detalle de ficheros:

| Fichero | Tipo | Tamano | SHA-256 |
|---|---|---|---|
| `Dory2.0-4B-Q4_K_M.gguf` | Q4_K_M | 2,69 GB | `33983d7eaee7fb9617af05f98b6cad81e636153d6cb4bd12c90c115f014ddd99` |
| `Dory2.0-4B-Q8_0.gguf` | Q8_0 | 4,39 GB | `135dc9612a8ec0cc9ec32bf7e58b54133abe8c25775ba9402f7ad0b822e6b385` |

## Arquitectura y entrenamiento

Arquitectura hibrida con tamano oculto de 3.072 y vocabulario de 131.072 tokens. La pila combina 23 capas Gated DeltaProduct (cada una con 3 pasos Householder por token), 6 capas de atencion y 23 capas MLP con ReLU al cuadrado. Las capas de entrada y salida (14 y 14) se ejecutan una vez por token, mientras que las 24 capas recurrentes se ejecutan entre 1 y 4 veces; NVIDIA recomienda 2 bucles como valor por defecto. El numero de bucles es un ajuste de carga en inferencia (`"loops": 1` a `4`).

La model card no detalla la composicion del corpus de entrenamiento, el numero de tokens vistos ni si se aplicaron etapas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. Las cuantizaciones se generaron con `aigearbox quantize` a partir del GGUF BF16 de NVIDIA, sin importance matrix, y los ficheros coinciden byte a byte con lo que produce `llama-quantize` sobre el mismo BF16 con el commit `c7a20095` (pull request #32766 de llama.cpp).

## Capacidades

- Generacion de texto en ingles con razonamiento activado por defecto (controlado por `enable_thinking` de la plantilla de chat).
- Razonamiento matematica intensivo, escalable mediante el numero de bucles (de 74,8 en AIME25 con 1 bucle a 94,6 con 4).
- Generacion de codigo y trabajo en contextos de codigo junto a texto.
- Llamadas a herramientas y funciones en el formato de Qwen3-Coder.
- Flujos agenticos y de razonamiento multi-paso, apoyados en el modo de razonamiento y en el contexto largo de 262.144 tokens.
- Procesado de entradas muy largas en una sola pasada (soporta KV cache recurrente por bucle, `dory2.recurrent_kv_cache_mode=per_loop`).
- Sin capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Razonamiento matematico y resolucion de problemas de competicion: subiendo el numero de bucles a 3 o 4 se obtienen resultados en AIME25 de hasta 94,6, con coste reducido en 1 bucle para consultas triviales.
- Analisis de repositorios completos o documentos extensos: los 262.144 tokens de contexto permiten cargar bases de codigo grandes o expedientes largos sin troceado agresivo.
- Asistentes de programacion con llamadas a herramientas: el formato de tool calling de Qwen3-Coder permite integrarlo en agentes que ejecutan comandos, consultan APIs o editan ficheros.
- Despliegue local en estaciones de trabajo con GPU de consumo: Q4_K_M (2,69 GB) corre en una RTX 3060 de 12 GB con unos 3,5 GiB de VRAM a 2 bucles, por lo que es adecuado para asistentes privados sin servicios en la nube.
- Agentes multi-paso con modo de razonamiento: la combinacion de `enable_thinking` y tool calling permite cadenas de planificacion, accion y verificacion dentro de un mismo prompt.
- Enrutado con presupuesto de computo variable: usar 1 bucle para clasificacion o resumenes de bajo coste y 2 a 4 bucles solo para las peticiones que requieran razonamiento profundo, ajustando latencia por solicitud.
- Analisis long-context de registros o trazas de sistema: la ventana de 262.144 tokens permite correlacionar eventos separados por decenas de miles de tokens en una unica pasada.

## Benchmarks y rendimiento

Datos publicados por NVIDIA para AIME25 segun el numero de bucles (recogidos en la model card):

| Bucles | AIME25 |
|---|---|
| 1 | 74,8 |
| 2 | 91,4 |
| 3 | 93,2 |
| 4 | 94,6 |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas, ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada: unos 3,5 GiB con Q4_K_M y cache KV de 8 bits a 2 bucles; 4,0 GiB a 3 bucles; 4,4 GiB a 4 bucles (medido en una RTX 3060 de 12 GB con 65.536 tokens leidos y 128 escritos). Q8_0 ocupa 4,39 GB en disco, por lo que la VRAM necesaria sera mayor que en Q4_K_M.
- GPU de consumo: cabe holgadamente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; el Q4_K_M tambien puede ajustarse en GPU de 8 GB si se limita el contexto.
- GPU de datacenter: A100, H100 y similares no son necesarias dada la escala de 4B, pero permiten mayor longitud de contexto y lotes grandes.
- Opciones de despliegue: llama.cpp (pull request #32766) con `llama-server -m Dory2.0-4B-Q4_K_M.gguf --jinja -fa on --override-kv "dory2.num_loops=int:2,dory2.recurrent_kv_cache_mode=str:per_loop"`; AIGearbox (`aigearbox pull hf ai-laboratories/Dory2.0-4B-GGUF:Q4_K_M`, `aigearbox licence accept`, `aigearbox run`). No se mencionan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput (RTX 3060 12 GB, Q4_K_M, cache KV de 8 bits, 65.536 tokens leidos y 128 generados): 1.222 tokens/s de prompt y 37,7 tokens/s de generacion con 2 bucles; 932 y 28,5 con 3 bucles; 753 y 22,9 con 4 bucles.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la informacion disponible; no hay datos de otros modelos de 4B con ejecucion en bucle ni de alternativas de NVIDIA con los que contrastar parametros, contexto, rendimiento ni licencia.

## Limitaciones y advertencias

- Idiomas: solo ingles y codigo; no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en tareas abiertas; el modo de razonamiento eleva la calidad a cambio de mas computo y latencia.
- El coste de inferencia escala con el numero de bucles (de 37,7 a 22,9 tokens/s en el caso medido); en produccion conviene fijar el valor de bucles segun el presupuesto de latencia.
- Las cuantizaciones se han generado sin importance matrix, lo que puede implicar mayor degradacion en ciertos canales frente a cuantizaciones calibradas.
- Requiere una version de llama.cpp con el pull request #32766 (commit `c7a20095`); otras herramientas de inferencia pueden no reconocer las claves de configuracion `dory2.num_loops` y el modo de cache recurrente.
- Licencia OpenMDW 1.1: permite uso comercial y no comercial, pero es necesario conservar el aviso de licencia y las notas de NVIDIA (NOTICE); conviene revisar el acuerdo antes de redistribuir.
- La model card no documenta la composicion del entrenamiento ni sesgos conocidos, por lo que no se puede evaluar su comportamiento fuera de los casos medidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ai-laboratories/Dory2.0-4B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- GGUF oficial de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- AIGearbox (GitHub): https://github.com/ai-laboratories/aigearbox
- Web de AI Laboratories: https://ailaboratories.ai
- Licencia: https://huggingface.co/ai-laboratories/Dory2.0-4B-GGUF/blob/main/LICENSE
- Avisos de NVIDIA: https://huggingface.co/ai-laboratories/Dory2.0-4B-GGUF/blob/main/NOTICE
