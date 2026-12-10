# liqdmetal/Qwen4-35B-A3B-1M-Strata-Pack

## Resumen

Qwen4-35B-A3B-1M-Strata-Pack no es un modelo nuevo, sino un paquete de inferencia preconstruido para el motor Strata (licencia MIT). Reempaqueta los pesos publicados de Qwen4-35B-A3B, en su cuantizacion de unsloth, en el formato que espera la ruta `--pack` de Strata, e incluye el drafter MTP convertido al formato en tiempo de ejecucion del motor. El objetivo es servir el modelo con ventanas de 1.048.576 tokens en una unica GPU RTX 5090 de 32 GB, consumiendo 31.291 MiB de VRAM y con un decode de aproximadamente 300-380 tok/s.

El modelo subyacente, Qwen4-35B-A3B, es un transformer con mezcla de expertos (MoE): un tronco de 35B parametros mas una tabla de embeddings n-gram de 20B parametros (`per_layer_token_embd.weight`), lo que da un total de aproximadamente 55B. El pack separa el fichero en tres partes colocables de forma independiente: el tronco de 40 capas, el pool de 256 expertos enrutados por capa y la tabla n-gram, de modo que el cache de expertos y el cache KV quepan simultaneamente en la tarjeta.

Es relevante ahora porque demuestra que es posible servir contexto de un millon de tokens en hardware de consumo con un MoE de este tamano, a costa de gestionar cuidadosamente la residencia de KV y la cache de expertos. El autor documenta mediciones de decode, TTFT, recuperacion tipo needle-in-a-haystack y tool calling sobre una RTX 5090 y una RTX 3090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tronco denso de 40 capas, 256 expertos enrutados por capa y tabla de embeddings n-gram por capa |
| Parametros totales | ~55B (tronco de 35B + tabla n-gram de 20B); el campo safetensors del repo indica 79.872 |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | 1.048.576 tokens (slots de 1M) |
| Tipos de cuantizacion | 4kxl (formato del pack); KV cache en q4_0; drafter MTP en rt-q4_0-4kxl |
| Idiomas soportados | Ingles (segun model card y tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tronco `trunk40-4kxl.gguf`, expertos en `pack/experts.bin` + `index.txt`, tabla n-gram via `--ple-gguf`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: 40 capas de tronco con proyecciones densas y 256 expertos enrutados por capa, con aproximadamente 3B parametros activos por token sobre un total de unos 55B. Una particularidad estructural es la tabla de embeddings n-gram de 20B parametros (`per_layer_token_embd.weight`), que la mayoria de cuantizaciones almacena dentro del mismo fichero y que aqui se separa para poder leerse bajo demanda con `--ple-io direct`.

El pack anade un drafter MTP (multi-token prediction) convertido al formato de runtime de Strata para decodificacion especulativa (`--spec 4 --spec-min-p 0.35`). El autor advierte de que este drafter se convirtio a partir de los tensores `blk.40.*` originales y precede a la actualizacion de pesos MTP de Qwen del 2026-12-07 (commit `e45bb95`), por lo que su tasa de aceptacion podria ser inferior a la de un cabezal reconstruido con los pesos nuevos. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion disponible.

El pack tambien incluye un vector de control (`qwen4-35b-a3b-cvec-nht.gguf`, 321 KB) aplicado con `--cvec-mode project` sobre las capas 1-39. Es un vector de steering, no un fine-tune: no modifica pesos y eliminar los tres argumentos `--control-vector*` devuelve el modelo stock exacto.

## Capacidades

- Generacion de texto en ingles con ventanas de hasta 1.048.576 tokens.
- Recuperacion de informacion en contexto largo: needle-in-a-haystack verificado a 42.692 tokens (60 % de profundidad) y multi-needle 6/6 a 65.087 tokens; el autor reporta needles exactos tambien a 170.7k, 293k y 943.6k tokens.
- Tool calling / function calling en formato JSON, con 22/30 casos estrictos y 28/30 semanticos en la suite del autor; se documenta un ajuste de cuatro lineas en la plantilla de chat que corrige la mayoria de fallos nativos.
- Reemision estructurada (prueba "Rosetta"): 3/3 casos y 3/3 reparaciones.
- Decodificacion especulativa mediante drafter MTP para acelerar la generacion.
- Modo "uncensored" opcional mediante vector de control por capas, reversible.
- Capacidades multilingues: solo ingles declarado; no hay soporte documentado de vision, audio ni otros idiomas.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto se puede cargar un arbol de codigo extenso y hacer preguntas sobre dependencias cruzadas entre ficheros, aprovechando la recuperacion multi-needle verificada.
- Asistentes sobre documentacion legal o tecnica extensa: indexacion en contexto de manuales de cientos de miles de tokens y respuesta con citas, sin necesidad de un pipeline RAG externo.
- Agentes con tool calling: integracion en flujos multi-paso donde el modelo emite JSON de llamadas a funciones; la plantilla de chat corregida reduce los fallos de formato.
- Procesamiento por lotes de conversaciones largas: atencion al cliente con historiales multi-turno de decenas de miles de tokens, con decode de 327-377 tok/s a 10k-42k tokens de prompt en una RTX 5090.
- Investigacion sobre contexto largo: banco de pruebas para estudiar degradacion de atencion, residencia de KV y cache de expertos en un MoE de ~55B sobre GPU de consumo.
- Despliegue en estacion de trabajo unica: servir el modelo en una RTX 5090 de 32 GB (31.291 MiB en reposo) o en una RTX 3090 de 24 GB con ventana de 128k, sin clúster multi-GPU.
- Generacion aumentada por recuperacion sobre corpus masivos: la tabla n-gram leida bajo demanda permite mantener el tronco y el cache de expertos en VRAM mientras se accede a la tabla desde memoria anfitriona.

## Benchmarks y rendimiento

Mediciones del autor en una RTX 5090 (32 GB), configuracion `--kv q4_0 --max-context 1048576 --kv-resident 786432 --expert-cache auto --spec 4 --spec-min-p 0.35 --prefill 512 --cvec-mode project`, VRAM en reposo 31.291 MiB:

| Tokens de prompt | Decode (tok/s) |
|---|---|
| 1.487 | 783 |
| 10.680 | 377 |
| 42.696 | 327 |
| 85.384 | 308 |

Efecto de la residencia de KV (misma tarjeta, misma suite):

| KV residente | 1.487 | 10.680 | 42.696 | 85.384 | VRAM |
|---|---|---|---|---|---|
| 524.288 | 966 | 328 | 300 | 284 | 29.895 MiB |
| 786.432 (usado) | 783 | 377 | 327 | 308 | 31.291 MiB |
| 1.048.576 | 609 | 315 | 267 | 254 | 32.148 MiB |

TTFT con `--prefill 512` frente a `--prefill auto` (pesos Dark-Frost en el layout del pack):

| Tokens de prompt | TTFT @512 | TTFT @auto | Prefill tok/s |
|---|---|---|---|
| 10.680 | 1,46 s | 0,86 s | 7,4k → 12,4k |
| 42.696 | 5,66 s | 3,04 s | 7,6k → 14,0k |
| 85.384 | 11,38 s | 6,02 s | 7,5k → 14,2k |
| 943.579 (needle, 55 % prof.) | 251 s | 143 s | 3,8k → 6,6k |

En una RTX 3090 (24 GB, ventana de 128k), `--prefill auto` llevo el prefill de 3,5k a 5,4k tok/s y redujo el TTFT a 85k de 25,1 s a 15,9 s, con +84 MiB de VRAM. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 31.291 MiB en reposo con la configuracion de release en una RTX 5090; 32.148 MiB con KV completamente residente; 28.621 MiB de pico con `--prefill auto`.
- GPU probadas por el autor: RTX 5090 (32 GB, contexto completo de 1M) y RTX 3090 (24 GB, ventana de 128k).
- Cabe en GPU de consumo de 32 GB; en 24 GB funciona con ventana reducida. No hay datos para A100, H100 u otras GPU de datacenter.
- Despliegue: exclusivamente mediante el motor Strata (ruta `--pack`), con `--ple-gguf` para la tabla n-gram y `--ple-io direct`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: decode de 308-783 tok/s segun longitud de prompt; prefill de 6,6k-14,2k tok/s con `--prefill auto`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-1M-Strata-Pack | ~55B totales, ~3B activos | 1.048.576 | GGUF + pack, solo Strata | Apache 2.0 | Hugging Face, 3.514 descargas |
| unsloth/Qwen4-35B-A3B-GGUF (base) | ~55B totales, ~3B activos | no disponible | GGUF, motores GGUF habituales | Apache 2.0 | Hugging Face |
| Dark-Frost-35B (Blackfrost-AI) | misma arquitectura | no disponible | pesos en layout Strata (probado por el autor) | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles declarado; no hay soporte multilingue documentado.
- Dependencia total del motor Strata: el pack no es utilizable con llama.cpp, Ollama, vLLM ni TGI.
- El drafter MTP precede a la actualizacion de pesos de Qwen del 2026-12-07 (`e45bb95`); su aceptacion puede ser inferior a la de un cabezal reconstruido, y esa reconstruccion no se ha medido.
- El vector de control "uncensored" esta activo por defecto en la configuracion publicada; debe eliminarse explicitamente para servir el modelo stock. Su efecto sobre calidad y sesgos no se cuantifica en la model card.
- La configuracion original publicada no arrancaba (ruta absoluta a un vector de control fuera del repo); corregido el 2026-12-08. Verificar la version de los ficheros de configuracion antes de desplegar.
- La residencia completa de KV (1.048.576) es mas lenta por encima de 10k tokens que 786.432, porque desaloja expertos que la ruta de decode necesita.
- Riesgo de alucinacion no evaluado en la informacion disponible; los benchmarks del autor son pruebas internas (needle, tool-call, Rosetta), no suites estandar.
- El autor advierte de problemas de higiene en la medicion de esta clase de modelos; tres de sus primeros numeros fueron erroneos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el motor tienen sus propias condiciones que deben revisarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/liqdmetal/Qwen4-35B-A3B-1M-Strata-Pack
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor Strata (MIT): https://github.com/alesha-pro/Strata
