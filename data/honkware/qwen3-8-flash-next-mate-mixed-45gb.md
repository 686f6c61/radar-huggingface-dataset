# Honkware/Qwen3.8-Flash-Next-MATE-mixed-45GB

## Resumen

Qwen3.8-Flash-Next-MATE-mixed-45GB es una cuantizacion mixta de precision del modelo Qwen/Qwen3.8-Flash-Next-FP8, publicada por Honkware bajo el formato propietario MATE (CPTC-TQIR con trellis de 3 bits). El modelo base es un transformer MoE de 175,9B parametros totales con 6,3B activos, 512 expertos (top-10 mas uno compartido) y 51,2B parametros en el modulo Engram, desarrollado por el equipo Qwen. Esta version reduce el checkpoint a 67,69 GB con una media de 2,60 bits por peso, lo que permite ejecutarlo en GPUs de 64-96 GB de VRAM, o en GPUs consumer de 24-32 GB mediante offload en tres niveles (VRAM/RAM/NVMe).

La relevancia de esta ficha esta en que es una cuantizacion agresiva de un modelo grande con soporte de decodificacion especulativa nativa (MTP), atencion hibrida con estado recurrente GDN y KV comprimido R4KV. El paquete `mate-llm` incluye un runtime propio con backends CUDA nativos para Blackwell, Hopper, Ada y Ampere, ademas de CPU x86-64/ARM64 via operaciones Mojo/MAX. La model card no publica resultados de calidad (PPL, KLD, Top-1) para esta variante, lo que limita la evaluacion objetiva del impacto de la cuantizacion.

La licencia es Apache 2.0 y los idiomas declarados son ingles y chino. El modelo esta orientado a generacion de texto conversacional y soporta modo thinking, tool calling y despliegue como servidor compatible con OpenAI y Anthropic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Sparse-QSA, GDN recurrence y Engram (segun model card) |
| Parametros totales | 175,9B |
| Parametros activos | 6,3B (512 expertos, top-10 + 1 compartido + 51,2B Engram) |
| Longitud de contexto | 32K documentado en los ejemplos de despliegue (no se especifica maximo nativo) |
| Tipos de cuantizacion | CPTC-TQIR trellis mixto de 3 bits, 2,60 bpw efectivos; variante alternativa uniforme de 3 bits (3b) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Sharded CPTC-TQIR + NGQ2 Engram (`mate-sharded-v1`), requiere libreria `mate` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 512 expertos y enrutamiento top-10 mas un experto compartido, lo que resulta en 6,3B parametros activos sobre 175,9B totales. Incorpora Sparse-QSA (atencion dispersa con estado comprimido), 36 capas GDN con estado recurrente fijo (recurrencia hibrida con `corrx0` y rollback O(1) via ReplaySSM) y un modulo Engram de 51,2B parametros en la capa 1. Los tensores MTP (multi-token prediction) se preservan en la cuantizacion, lo que habilita decodificacion especulativa nativa.

La cuantizacion aplicada por Honkware usa CPTC-TQIR con trellis de 3 bits, alineacion analitica de escalas y minimizacion del error cuadratico medio en espacio de pesos (`mode="mse"`). El empaquetado es especifico por arquitectura para MoE y Engram, con kernels CTA-switched de precision mixta y cuantizacion GateRQ/NGQ2 para el modulo Engram. No se detalla en la informacion disponible el volumen de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Modo thinking con etiquetas think, con muestreo recomendado de temperatura 0.6, top-p 0.95 y top-k 20.
- Modo no-thinking (`/no_think`) para chat general, codigo y tool calls, con temperatura 0.7, top-p 0.80 y top-k 20.
- Tool calling / function calling: el servidor `mate serve` parsea etiquetas tool_call de forma nativa.
- Decodificacion especulativa mediante drafter MTP nativo (MLI / native MTP drafter wiring).
- Razonamiento multi-paso y uso como agente, segun la orientacion conversacional y de tool calls del modelo base.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos declarados.
- No se declaran capacidades de vision, audio ni otras modalidades en la informacion disponible.

## Casos de uso

- Asistencia de codigo en produccion: el modelo soporta tool calling y modo no-thinking con muestras de temperatura 0.7, lo que permite integrarlo en pipelines de CI/CD o asistentes de IDE que necesitan respuestas rapidas sin cadena de razonamiento extendida.
- Atencion al cliente automatizada: con 32K de contexto y KV comprimido R4KV (0,21 GB para 32K frente a 0,75 GB en FP16), puede mantener conversaciones multi-turno largas en ingles o chino con coste de memoria reducido.
- Despliegue en GPUs consumer mediante offload: en RTX 4090 o RTX 5090 (24-32 GB) se puede ejecutar con el comando `mate fit qwen3.8-flash-next --ctx 32768 --vram-gb 24 --ram-gb 64`, que planifica offload en tres niveles VRAM/RAM/NVMe.
- Servidor compatible con OpenAI y Anthropic: `mate run ... --serve --port 8000` expone endpoints `/v1/chat/completions` y `/v1/messages`, lo que facilita sustituir APIs comerciales en herramientas existentes sin cambiar el cliente.
- Razonamiento con modo thinking para tareas complejas: analisis de documentos tecnicos, depuracion de codigo o planificacion de tareas donde conviene activar la cadena de razonamiento con temperatura 0.6 y top-p 0.95.
- Experimentacion en investigacion de cuantizacion: la variante mixed-45GB y la 3b permiten comparar el impacto de precision mixta frente a uniforme en un MoE grande, aunque la model card no publique aun las metricas de calidad.
- Procesamiento batch en CPU: el backend Mojo/MAX con AVX-512 VNNI, AVX2 y NEON permite ejecutar inferencia en x86-64 o ARM64 sin GPU, util para entornos sin acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de calidad (WT-2 PPL, KLD, Top-1) sobre `wikitext-2-raw-v1:test` con `seq_len=2048`, pero las celdas de las dos variantes (mixed-45GB y 3b) aparecen vacias.

| Variante | bpw | Tamano | WT-2 PPL | KLD | Top-1 |
|---|---|---|---|---|---|
| mixed-45GB | 2,60 | 67,69 GB | no disponible | no disponible | no disponible |
| 3b | 3,00 | 71,91 GB | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM minima para contexto de 32K: 64-96 GB en configuracion residente (sin offload).
- Desglose de memoria a 32K: 43,17 GB de pesos cuantizados + 0,75 GB de KV FP16 (o 0,21 GB con R4KV), total 43,92 GB / 43,38 GB. La cifra de 64-96 GB incluye margen de trabajo y overhead del runtime.
- GPUs recomendadas: NVIDIA Blackwell (`sm_120a`), Hopper (`sm_90`), Ada (`sm_89`) y Ampere (`sm_80`/`sm_86`) con kernels CUDA nativos (`trellis_gemv_v3`, `r4kv`, `gdn`, `ngq2`).
- GPUs consumer: cabe en RTX 4090 y RTX 5090 (24-32 GB) mediante offload en tres niveles VRAM/RAM/NVMe.
- Despliegue: libreria `mate-llm` (`pip install mate-llm[hf]`), comando `mate run` con servidor OpenAI/Anthropic. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- CPU: x86-64 y ARM64 con AVX-512 VNNI, AVX2 o NEON via operaciones Mojo 1.2 / MAX 26.7 (`mate/libmate.so`), sin dependencia de `libmax.so`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-MATE-mixed-45GB | 175,9B totales / 6,3B activos | 32K documentado | MATE CPTC-TQIR, Apache 2.0 | Hugging Face, 281 descargas |
| Qwen3.8-Flash-Next-MATE-3b | 175,9B totales / 6,3B activos | 32K documentado | MATE 3 bits uniforme, 71,91 GB, Apache 2.0 | Hugging Face (misma coleccion) |
| Qwen/Qwen3.8-Flash-Next-FP8 | 175,9B totales / 6,3B activos | no disponible | FP8, licencia del modelo base | Hugging Face (modelo base) |

No se dispone de datos de rendimiento comparado (PPL, KLD, benchmarks de tarea) en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 2,60 bpw puede degradar la calidad frente al checkpoint FP8 base; la model card no publica PPL, KLD ni Top-1, por lo que el impacto real no esta documentado.
- El formato `mate-sharded-v1` requiere la libreria `mate` y no es compatible con runtimes estandar como vLLM, llama.cpp u Ollama segun la informacion disponible.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- En modo thinking se desaconseja el muestreo greedy (temperatura 0.0) por riesgo de bucles de repeticion.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones de veracidad.
- No se documentan sesgos conocidos en la informacion proporcionada.
- El checkpoint de 67,69 GB requiere planificacion de offload en GPUs de menos de 64 GB; el rendimiento con offload en NVMe puede degradarse notablemente.
- La licencia Apache 2.0 del derivado no exime de verificar las condiciones del modelo base Qwen3.8-Flash-Next-FP8 para uso comercial.
- Modelo con 0 likes y 281 descargas en el momento de la consulta; ecosistema y validacion comunitaria limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Honkware/Qwen3.8-Flash-Next-MATE-mixed-45GB
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Repositorio MATE: https://github.com/Honkware/mate-llm
- Coleccion MATE Quants: https://huggingface.co/collections/Honkware/mate-6b0e3271d4aca4338ff84c57
- Variante 3b: https://huggingface.co/Honkware/Qwen3.8-Flash-Next-MATE-3b
