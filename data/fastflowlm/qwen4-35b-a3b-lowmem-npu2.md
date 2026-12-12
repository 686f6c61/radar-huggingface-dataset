# FastFlowLM/Qwen4-35B-A3B-lowmem-NPU2

## Resumen

Qwen4-35B-A3B-lowmem-NPU2 es un empaquetado del modelo Qwen4-35B-A3B del equipo Qwen (Alibaba Cloud), distribuido por FastFlowLM para ejecutarse en PCs con memoria limitada sobre la NPU AMD XDNA 2. Se trata de un transformer MoE de 35.000 millones de parametros totales con unos 3.000 millones activos por token, que combina 256 expertos enrutados (8 activos por token) mas un experto compartido. El paquete resuelve el problema de que el empaquetado estandar (`Qwen4-35B-A3B-NPU2`) fija 22,2 GB de memoria en la NPU; esta variante reduce esa cifra a 4,0 GB moviendo los expertos enrutados a CPU con paginacion desde disco.

La relevancia actual radica en que permite ejecutar un MoE de 35B en portatiles con Ryzen AI 300 o Ryzen AI MAX, con una ventana de contexto de 128K tokens y capacidad multimodal (texto e imagen de entrada, texto de salida). Los pesos estan en formato `q4nx` propio de FLM y no son cargables por otros runtimes; requiere FLM >= v1.0.16 y una CPU con AVX-512 VNNI.

La licencia es Apache 2.0, heredada del modelo base, y el paquete incluye un tower de vision, embeddings de n-gramas leidos desde disco y expertos cuantizados en 3,25 bits de media. El coste es un mayor alejamiento del modelo BF16 (divergencia KL de 1,31 frente a 0,37 del paquete completo) y un prefill mas lento en prompts largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion, proyecciones Gated DeltaNet, mezcladores de hiper-conexion y tower de vision |
| Parametros totales | 35B |
| Parametros activos | ~3B por token |
| Longitud de contexto | 128K tokens (por defecto) |
| Tipos de cuantizacion | Expertos enrutados en IQ3_S, IQ2_S, IQ2_XXS, IQ3_XXS, IQ2_XS, IQ1_M (3,25 bits de media); atencion, Gated DeltaNet, mezcladores, experto compartido y lm_head en Q8_0; embeddings de token en Q5_K; n-gram embedding en Q8_0; vision tower en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `q4nx` (propio de FLM), no cargable por otros runtimes |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 256 expertos enrutados de los que se activan 8 por token, mas un experto compartido, lo que da unos 3B de parametros activos sobre 35B totales. Incorpora proyecciones Gated DeltaNet, mezcladores de hiper-conexion y un tower de vision para entrada de imagenes. El paquete lowmem mantiene intactos los tensores de atencion, Gated DeltaNet, mezcladores, experto compartido y lm_head respecto a `Qwen4-35B-A3B-NPU2` (Q8_0), y solo reemplaza los expertos enrutados por una mezcla GSQ-RCO IQ3_XXS tomada byte a byte del GGUF de ISTA-DASLab (revision `44ffdcf`, Apache 2.0), que elige el formato de cada tensor para minimizar la perdida a su tamano.

Los expertos enrutados (gate, up, down) de las 40 capas se cuantizan en una mezcla por tensor: IQ3_S (66 tensores), IQ2_S (22), IQ2_XXS (11), IQ3_XXS (10), IQ2_XS (9) e IQ1_M (2), con 3,25 bits por peso de media. El token embedding va en Q5_K, y el n-gram embedding (21,8 GB, `Qwen4-35B-A3B-engram-Q8_0.gguf_file`) se lee desde disco por token en lugar de cargarse en memoria. El tower de vision (1,0 GB, `vision_weight.q4nx`) esta en BF16. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion clave del empaquetado es la ejecucion hibrida: los expertos enrutados corren en CPU desde archivos mapeados en memoria (paginados desde disco como cache de ficheros, descartables por el SO bajo presion) y el resto corre en la NPU AMD XDNA 2. Esto reduce la memoria fijada por la NPU de 22,2 GB a 4,0 GB. El motor de CPU calcula los expertos de forma independiente del troceado del prompt (necesario para la cache de prefijo), lo que cambia el redondeo y eleva la KLD medida a 1,31 frente a 0,88 en la medicion con el motor anterior.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con esfuerzo configurable: `off`, `low`, `high` (por defecto) o `xhigh`.
- Entrada de imagen y texto, salida de texto (pipeline `image-text-to-text`).
- Tool calling / function calling.
- Capacidades de codigo y matematicas (se mencionan en la evaluacion de 47 prompts de chat, matematicas, codigo e imagen, aunque sin desglose por tarea).
- Ejecucion en NPU AMD XDNA 2 con soporte de cache de prefijo.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en portatiles Ryzen AI: el modelo gestiona dialogos multi-turno con hasta 128K tokens de contexto, adecuado para uso offline en equipos con 16-24 GB de memoria utilizable gracias a los 4,0 GB fijados en NPU.
- Procesamiento de documentos largos con imagen: al aceptar entrada de imagen y texto y disponer de 128K de contexto, permite extraer informacion de capturas, PDFs renderizados o diagramas junto con texto extenso.
- Agente con tool calling en escritorio: el soporte de function calling y razonamiento multi-paso permite integrarlo en automatizaciones locales que invocan APIs o scripts sin enviar datos a la nube.
- Generacion de codigo asistida en IDE local: el modelo puede integrarse en flujos de autocompletado o revision de codigo en maquina del desarrollador, con latencia de decodificacion de ~14-15 tokens/s.
- Analisis de imagenes tecnicas: el tower de vision en BF16 permite describir o interpretar diagramas, esquemas y capturas en entornos sin conectividad.
- Prototipado de razonamiento con niveles de esfuerzo: util para comparar respuestas con `low`, `high` y `xhigh` en tareas de matematicas o logica antes de desplegar en produccion.
- Despliegue en servidor ligero de oficina: con `flm serve` puede exponerse como servicio local para varios usuarios en una maquina con 24-32 GB, aceptando la caida de rendimiento en prefill bajo limites de memoria (311 tokens/s a 2K con 24 GB frente a 373 sin limite).

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI MAX+ PRO 395 (Strix Halo, 16 nucleos, 128 GB), FLM v1.0.16, modo Performance, `flm bench`:

| Contexto | 1K | 2K | 4K | 8K | 16K | 32K |
|---|---|---|---|---|---|---|
| Prefill (tokens/s) | 359 | 373 | 358 | 352 | 349 | 344 |
| Decode (tokens/s) | 15,4 | 15,3 | 15,0 | 14,8 | 14,4 | 14,3 |

Comparativa de paquetes (47 prompts de chat, matematicas, codigo e imagen, greedy, top-20 log-probabilities, KLD del primer token de respuesta):

| Paquete | Expertos | `model.q4nx` | KLD |
|---|---|---|---|
| `Qwen4-35B-A3B-NPU2` | Q4_K | 22,2 GB | 0,37 |
| Este paquete | GSQ-RCO IQ3_XXS mix | 15,7 GB | 0,88 (1,31 con el motor publicado) |
| (no publicado) | Q3 en todo | 18,1 GB | 0,89 |
| (no publicado) | GSQ-RCO IQ2_S mix | 13,6 GB | 1,12 |

Comparativa directa entre paquetes:

| Metrica | `qwen4:35b-a3b` | `qwen4-lowmem:35b-a3b` |
|---|---|---|
| Memoria fijada por la NPU | 22,2 GB | 4,0 GB |
| Expertos enrutados | Q4_K en NPU | 2-3 bits (IQ) en CPU, paginados desde disco |
| Descarga | 45,0 GB | 38,4 GB |
| Prefill, prompt 2K (tokens/s) | 884 | 373 |
| Decode (tokens/s) | 14,7 | 15,3 |
| KLD a BF16, primer token | 0,37 | 1,31 |

Otros equipos (sin limite de memoria, `flm bench` 1K / 2K):

| Sistema | Prefill 1K / 2K (tokens/s) | Decode 1K / 2K (tokens/s) | Memoria del servidor |
|---|---|---|---|
| Ryzen AI 9 HX 370, Linux | 239 / 201 | 12,1 / 12,0 | 28 GB |
| Ryzen AI 5 340, Linux | 169 / 166 | 13,7 / 13,2 | 30 GB |
| Ryzen AI MAX+ 395, Windows | 264 / 254 | 13,1 / 12,7 | 24 GB |

Efecto del limite de memoria (arranque en frio, `flm bench` 1K / 2K):

| Limite de memoria | Prefill 1K / 2K (tokens/s) | Decode 1K / 2K (tokens/s) |
|---|---|---|
| 24 GB | 345 / 311 | 14,3 / 14,2 |
| 16 GB | 301 / 293 | 14,3 / 13,4 |
| 12 GB | 188 / 236 | 9,1 / 8,7 |
| 10 GB | 174 / 230 | 7,7 / 7,1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU: AMD XDNA 2 obligatoria (Ryzen AI 300 series y Ryzen AI MAX). No funciona en otras NPU ni en GPU.
- CPU: requiere AVX-512 VNNI (todos los Ryzen AI 300 y Ryzen AI MAX lo incluyen).
- Memoria: 4,0 GB fijados por la NPU mas 4,3 GB de memoria de trabajo (unos 8,3 GB no descartables tras un prompt de 2K), mas unos 13,5 GB de cache de ficheros para expertos y filas de n-gramas tocadas. Funciona con menos memoria, pero mas lento (ver tabla de limites: a 10-12 GB el decode cae a 7-9 tokens/s).
- Software: FLM >= v1.0.16. Comandos: `flm run qwen4-lowmem:35b-a3b` o `flm serve qwen4-lowmem:35b-a3b`.
- Despliegue: exclusivamente mediante FastFlowLM (`flm`); no es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato `q4nx`.
- Latencia: un prompt de 32K empieza a responder en unos 95 s; uno de 126K en unos 7,5 minutos (~290 tokens/s de prefill); el decode se mantiene en ~14 tokens/s.
- Arranque en frio: carga en ~5 s; primera respuesta corta tras 1,2 s a ~11 tokens/s mientras se leen paginas de disco; con cache caliente, 0,3 s y 14 tokens/s.
- El decode usa todos los nucleos de CPU para los expertos, por lo que carga intensa en otros programas lo ralentiza.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-lowmem-NPU2 (este) | 35B | ~3B | 128K | Apache 2.0 | `q4nx` / FLM | Expertos en CPU, 4,0 GB fijados en NPU, KLD 1,31 |
| Qwen4-35B-A3B-NPU2 | 35B | ~3B | 128K | Apache 2.0 | `q4nx` / FLM | Expertos Q4_K en NPU, 22,2 GB fijados, KLD 0,37, prefill 884 tokens/s a 2K |
| Qwen4-35B-A3B (base) | 35B | ~3B | 128K | Apache 2.0 | safetensors / BF16 | Modelo de referencia; requiere hardware mucho mayor |
| Qwen4-35B-A3B-GSQ-RCO-GGUF (ISTA-DASLab) | 35B | ~3B | 128K | Apache 2.0 | GGUF | Origen de los expertos cuantizados; ejecutable en llama.cpp |

## Limitaciones y advertencias

- Solo funciona en NPU AMD XDNA 2 con CPU AVX-512 VNNI; no es portable a GPU NVIDIA, AMD u otras NPU.
- Formato `q4nx` propietario de FLM: no cargable por vLLM, llama.cpp, Ollama ni TGI, lo que limita la integracion en pipelines existentes.
- Mayor divergencia respecto a BF16 que el paquete completo: KLD de 1,31 frente a 0,37 en el conjunto de 47 prompts; los expertos de 3 bits son mas sensibles al redondeo.
- El rendimiento depende de la cache de ficheros del sistema operativo: con poca memoria o disco lento, el decode cae hasta 7-9 tokens/s.
- El decode consume todos los nucleos de CPU; la carga concurrente de otras aplicaciones degrada la latencia.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los tensores de ISTA-DASLab (ambos Apache 2.0).
- El n-gram embedding se lee desde disco por token, lo que anade dependencia de I/O en cada generacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FastFlowLM/Qwen4-35B-A3B-lowmem-NPU2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete completo: https://huggingface.co/FastFlowLM/Qwen4-35B-A3B-NPU2
- Repositorio FastFlowLM: https://github.com/FastFlowLM/FastFlowLM
- GGUF de expertos (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
