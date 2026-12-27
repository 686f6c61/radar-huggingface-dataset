# mlis88/Qwen4-35B-A3B-Cyber-Strata

## Resumen

Qwen4-35B-A3B-Cyber-Strata es un paquete de pesos preparado para el motor de inferencia Strata, derivado del fine-tune Qwen4-35B-A3B-Cyber (orientado a ciberseguridad y red-teaming) publicado por sergiogmn en formato GGUF Q4_K_M. El modelo base es Qwen4-35B-A3B, una arquitectura Mixture-of-Experts de Qwen con 256 expertos (8 activos por token), 40 bloques (10 de atención completa y 30 recurrentes), contexto nativo de 1.048.576 tokens y una tabla PLE (per-layer n-gram embedding) de 11,52 GB.

La contribución de mlis88 es la conversión manual del GGUF comunitario de un solo archivo a un conjunto de archivos que Strata puede consumir: un tronco de 40 bloques con tensores fusionados separados, un GGUF independiente para la tabla PLE y un directorio `pack/` con índice de tensores, expertos nativos, conversiones y tokenizador. Es relevante ahora porque demuestra que fine-tunes comunitarios con arquitecturas Qwen4 pueden ejecutarse fuera de llama.cpp, con decodificación especulativa y contexto declarado de hasta 1.000.000 de tokens sobre una GPU de 24 GB de VRAM y 62 GB de RAM de host.

El pack no está afiliado a Qwen/Alibaba ni a sergiogmn, y hereda la licencia Apache-2.0 del modelo de origen. No es un modelo de Transformers: requiere el motor Strata (Terminal 0.2.42 / componentes 0.1.94).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 (`qwen4exp`), Mixture-of-Experts, hibrida: 10 capas de atencion completa (3, 7, 11, ..., 39) y 30 capas recurrentes; tabla PLE por capa |
| Parametros totales | 20.480.458.752 segun metadatos del Hub (el nombre comercial indica 35B; el conteo de pesos reportado es 20,48B) |
| Parametros activos | 8 de 256 expertos por token; numero exacto de parametros activos no disponible |
| Longitud de contexto | 1.048.576 tokens nativos; configuracion probada con `--max-context` de hasta 1.000.000 |
| Tipos de cuantizacion | Q4_K_M (origen GGUF), IQ4_NL (tabla PLE), KV cache `q4_0` en la configuracion probada; pack con conversion `compat-bf16` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo de origen) |
| Formato de pesos | GGUF dividido (`trunk40-Cyber.gguf`, `ple-cyber-Q4.gguf`) mas `pack/` propio de Strata (`dense.bin`, `index.txt`, `conversions.json`, `expert-profile-40x256.bin`, tokenizador) |

## Arquitectura y entrenamiento

El tronco es un modelo Qwen4 `qwen4exp` con 40 bloques y 256 expertos, de los cuales 8 se activan por token. Diez capas usan atencion completa y treinta son recurrentes, lo que reduce el coste de contexto largo. Incluye una tabla PLE de embeddings n-gram por capa con forma `[128, 160003584]` y 11,52 GB en IQ4_NL, que se carga como `--ple-gguf` independiente. El GGUF de origen tiene 882 tensores, no incluye bloque MTP y usa tensores fusionados al estilo llama.cpp (`blk.*.attn_qkv_gate.weight`, `blk.*.ssm_beta_alpha.weight`, `blk.*.hc_attn_down_inject.weight`, `blk.*.hc_ffn_down_inject.weight`), que en este pack se separan por la dimension de salida (320 splits, 1.021 tensores resultantes).

El fine-tune de ciberseguridad y red-teaming proviene de sergiogmn (`Qwen4-35B-A3B-Cyber`), cuantizado a Q4_K_M (32.891.809.632 bytes, SHA-256 `ec9f7bb8f191c4e89771199f17a8f32d0472d8fcd2707f4c9daffeab073e6d4a`) antes de la conversion a Strata. No se han publicado en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO. La conversion tampoco modifica el entrenamiento: los bytes de expertos y de la tabla PLE se conservan sin cambios; el `pack/` convierte 204 tensores al formato del motor (80 exactos, 124 redondeados, error maximo absoluto 0,00778) y sirve 253 tensores de forma nativa (arena de 0,72 GiB).

## Capacidades

- Generacion de texto con ventana de contexto nativa de 1.048.576 tokens.
- Razonamiento de pasos multiples y conversaciones de contexto largo, respaldados por las 30 capas recurrentes.
- Especializacion en ciberseguridad y red-teaming por el fine-tune de origen (tareas ofensivas autorizadas, analisis de vulnerabilidades, generacion de contenido de seguridad).
- Capacidades generales de un LLM de proposito general del linaje Qwen4 (codigo, matematicas, idiomas): no disponible el detalle de evaluaciones.
- API compatible con OpenAI (`POST /v1/chat/completions`, campo `model` = `qwen4-cyber`) expuesta por `strata serve`.
- Plantilla de chat exportada del GGUF (`tokenizer.chat_template` en `chat_template.jinja`).
- Decodificacion especulativa configurable (`--spec 2` en la configuracion probada).
- Soporte de tool calling y function calling: no disponible en la informacion de la model card.

## Casos de uso

- Analisis de seguridad asistido: revisar configuraciones, trazas y politicas de firewall en repositorios grandes gracias a la ventana de hasta 1.000.000 tokens, sin trocear manualmente el material.
- Red-teaming de aplicaciones propias: generar prompts de adversario y escenarios de prueba para evaluar defendes antes de produccion, aprovechando el fine-tune Cyber.
- Revision de codigo en pipelines de CI/CD: ejecutar el modelo tras el servidor Strata con la API compatible OpenAI y usar la decodificacion especulativa (`--spec 2`) para mantener el throughput en lotes de revision.
- Asistente local de operaciones SOC: desplegar en una estacion con una GPU de 24 GB (A10 o equivalente) y contexto residente de 4.096 tokens, manteniendo una cache caliente de expertos en GPU (~16,9 GiB) y el resto en RAM de host.
- Documentacion y extraccion de datos sobre corpus extensos: indexar logs, informes o RFC completos de hasta centenares de miles de tokens y hacer preguntas cruzadas sobre ellos.
- Sumarizacion de ingenieria inversa de materiales autorizados: analizar conjuntos de strings, salidas de desensamblador o informes de fuzzing con una pasada de contexto largo.
- Prototipado de agentes multi-paso: usar la API local para conectar el modelo a herramientas internas sin depender de servicios en la nube, con control total de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (ni MMLU, ni HumanEval, ni GSM8K). Lo unico que hay son mediciones de inferencia del pack en Ubuntu 26.04, NVIDIA A10 (24 GB, driver 610.57.04, CUDA 13.3), 62 GiB de RAM, Strata 0.2.42 (motor 0.1.94-linux-x86_64-cuda-cuda13), `--parallel 1`, `--prefill 4096`, `--vram-reserve-mib 512`, `--kv q4_0`, `--spec 2`, `--kv-resident 4096`:

| `--max-context` | Tokens generados | Velocidad de decodificacion | Tiempo de carga | VRAM usada | RAM de host usada |
|---:|---:|---:|---:|---:|---:|
| 1.000.000 | 2.035 | 91,9 tok/s | 52 s | 21.985 MiB | 40,2 GB |
| 500.000 | 1.864 | 102,6 tok/s | 39 s | 21.851 MiB | 37,3 GB |
| 250.000 | 2.255 | 102,4 tok/s | 39 s | 21.477 MiB | 35,9 GB |

## Requisitos de hardware

- VRAM medida en la configuracion probada: 21.477 a 21.985 MiB en una NVIDIA A10 de 24 GB, con `--vram-reserve-mib 512` y cache KV `q4_0`. La cache caliente de expertos ocupa ~16,9 GiB de esa VRAM.
- RAM de host: entre 35,9 y 40,2 GB en las pruebas; la configuracion de referencia uso 62 GiB. Es alta por diseno: los expertos enrutados que no caben en VRAM residen en RAM.
- GPU recomendadas: NVIDIA A10 (24 GB) es la referenciada y verificada. Para mas margen de contexto o de expertos en VRAM, tarjetas con mas de 24 GB (L40S, A100, H100) no estan verificadas en la informacion disponible.
- Cabe en GPU de consumo: no hay datos verificados. El pack completo ocupa 33,7 GB en disco y exige ~22 GB de VRAM mas ~36-40 GB de RAM, por lo que una RTX 4090 (24 GB VRAM) solo seria viable si el host dispone de 64 GB o mas de RAM, sin verificacion publicada.
- Despliegue: solo motor Strata (`strata serve --profile ... --host 127.0.0.1 --port 8080`), con API compatible OpenAI. Se pasa `--pack <dir>/pack --native <dir>/trunk40-Cyber.gguf --native-dense-gguf <dir>/trunk40-Cyber.gguf --ple-gguf <dir>/ple-cyber-Q4.gguf --expert-profile <dir>/expert-profile-40x256.bin --expert-cache auto`. No es un modelo de Transformers, por lo que vLLM, TGI y Ollama no lo consumen tal cual.
- Latencia y throughput: 102,6 tok/s de decodificacion con contexto maximo de 500.000 y 91,9 tok/s con 1.000.000; carga de 52 s y 39 s respectivamente.
- Disco: 33,7 GB para el bloque completo; `trunk40-Cyber.gguf` 21.371.559.776 bytes, `ple-cyber-Q4.gguf` 11.520.258.272 bytes, `pack/dense.bin` 776.098.304 bytes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Formato | Licencia | Estado en el repositorio |
|---|---|---|---|---|---|---|
| mlis88/Qwen4-35B-A3B-Cyber-Strata | 20,48B en metadatos del Hub; 256 expertos, 8 activos | 1.048.576 nativos | Q4_K_M + PLE IQ4_NL | Strata + GGUF dividido | Apache-2.0 | 0 descargas, 1 like; verificado en A10 |
| sergiogmn/Qwen4-35B-A3B-Cyber-GGUF | misma arquitectura de origen | 1.048.576 nativos (heredado) | Q4_K_M (un solo archivo) | GGUF | Apache-2.0 | modelo base del pack; no disponible el resto de metadatos |
| Qwen/Qwen4-35B-A3B | no disponible el conteo exacto | 1.048.576 | no disponible | Transformers | no disponible en la informacion | arquitectura upstream |

No hay en la informacion disponible resultados de benchmarks que permitan comparar rendimiento numerico entre estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay evaluacion publicada del fine-tune Cyber.
- Riesgo de alucinacion: propio de cualquier LLM de este tamano en tareas de seguridad; las salidas de red-teaming deben revisarse antes de usarlas en sistemas reales.
- Idioma: no se declara la lista de idiomas soportados; no se garantiza calidad fuera de los idiomas del modelo base Qwen4.
- Uso de ciberseguridad: el fine-tune esta orientado a red-teaming; su uso debe limitarse a sistemas propios o con autorizacion explicita.
- Restricciones de licencia: Apache-2.0 heredada, con atribuciones y aviso de modificacion; el pack es una conversion no oficial y no esta afiliado a Qwen/Alibaba ni a sergiogmn.
- Dependencia de un motor concreto: solo Strata 0.2.42 (componentes 0.1.94); la model card advierte de que no es un modelo de Transformers.
- Desajuste de parametros: el nombre indica 35B-A3B pero los metadatos del Hub reportan 20.480.458.752 parametros; conviene verificar en despliegue.
- Conversion con perdida minima: 124 de 204 tensores convertidos se redondearon, con error maximo absoluto 0.00778; los expertos y la tabla PLE no se modificaron.
- Coste de memoria de host: requiere ~36-40 GB de RAM ademas de ~22 GB de VRAM; una configuracion con menos RAM degradara o fallara la carga.
- El SHA-256 del GGUF de origen se documenta; verificar los archivos con `checksums.txt` antes de servir.
- Modelo con 0 descargas en el Hub y publicado el mismo dia de la ficha (2026-12-27): madurez de soporte no verificada.

## Enlaces

- Hugging Face: https://huggingface.co/mlis88/Qwen4-35B-A3B-Cyber-Strata
- Motor Strata: https://github.com/Niko1221/Strata
- Modelo base del GGUF: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Fine-tune de origen (referenciado en la model card): https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Arquitectura upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
