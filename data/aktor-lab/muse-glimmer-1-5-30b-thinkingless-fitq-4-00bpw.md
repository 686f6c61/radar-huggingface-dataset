# aktor-lab/Muse-Glimmer-1.5-30B-Thinkingless-FITQ-4.00bpw

## Resumen

Muse-Glimmer-1.5-30B-Thinkingless-FITQ-4.00bpw es una cuantizacion de 4 bits (4,00 bpw) en formato FITQ 2.0 publicada por aktor-lab sobre el modelo Muse-Glimmer-1.5-30B-Thinkingless, una variante "Thinkingless" (editada por Ash-Eriga a partir de meta-models/Muse-Glimmer-1.5-30B) que reduce el numero de tokens de razonamiento emitidos antes de la respuesta final. El modelo es multimodal (image-text-to-text) y esta pensado para despliegue conversacional con contexto muy largo.

La ficha del repositorio declara contexto nativo de 1.048.576 tokens (1M), con 39 capas locales SWA-2048 y 13 capas globales NoPE, y un tamano de repo de 19,6 GB para los pesos cuantizados. El autor afirma mantener las 11 capas editadas del ajuste Thinkingless en BF16 exacto dentro de la cuantizacion, con una perdida de fidelidad reportada de KL = 0,011 frente a BF16.

Su relevancia practica esta en el binomio contexto de 1M + reduccion de tokens de razonamiento: segun datos del autor, recorta un 42,36 % los tokens de pensamiento y acelera el tiempo hasta la respuesta entre 1,35x y 1,60x, lo que permite servir ventanas de 256K en GPU de 24 GB y de 1M en GPU de 96 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con 39 capas locales SWA-2048 y 13 capas globales NoPE; 2 KV heads; head_dim = 128; edicion Thinkingless de 11 capas |
| Parametros totales | No disponible en la model card (los metadatos del Hub declaran 8.024.534.256 parametros de pesos almacenados tras la cuantizacion) |
| Parametros activos | No aplica (no se indica arquitectura MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) nativos de max_position_embeddings |
| Tipos de cuantizacion | FITQ 2.0 a 4,00 bpw; KV cache en BF16 hibrido (13,0 KiB/token); se cita un asistente draft NVFP4 DFlash-2 de 1,87 GB |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria tensorfold); repo de 19,6 GB |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B, un transformer multimodal con atencion hibrida: 39 capas con ventana deslizante de 2048 tokens (SWA-2048) y 13 capas globales sin positional encoding (NoPE), con 2 cabezas KV y head_dim de 128. Esta combinacion es la que habilita el contexto nativo de 1M tokens con un coste de KV cache moderado: 13,0 KiB por token, equivalentes a 3,41 GiB por lane de 256K y 13,16 GiB por lane de 1M en BF16.

Sobre ese base, Ash-Eriga aplica un ajuste denominado Thinkingless que modifica 11 capas para reducir la verbalizacion del razonamiento. aktor-lab cuantiza el resultado a 4,00 bpw con FITQ 2.0 y conserva esas 11 capas en BF16 exacto. No se proporcionan datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. La decodificacion especulativa se apoya en un asistente draft NVFP4 DFlash-2 de Meta (1,87 GB) y las pruebas se reportan sobre el motor TensorFold en GPU Blackwell (sm_120 y sm_121).

## Capacidades

- Generacion de texto conversacional multi-turno con ventanas de hasta 1M tokens.
- Razonamiento configurable mediante `reasoning_effort` (el autor valida el nivel `xhigh`).
- Generacion de codigo y tareas de razonamiento matematico (el conjunto de evaluacion del autor incluye 12 tareas de razonamiento y 12 de codigo).
- Entrada de imagen: pipeline image-text-to-text con vision streaming desde el host (`--vision`).
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`), lo que habilita uso como backend de agentes.
- Decodificacion especulativa con asistente DFlash-2 NVFP4.
- Idiomas soportados: no disponible.
- Tool calling: no se documenta de forma explicita, aunque el autor menciona mediciones de velocidad en escenarios "tools" (hasta 476,94 tok/s).

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir un codebase mediano en una sola pasada y responder preguntas de arquitectura o localizar regresiones sin trocear el codigo.
- Revision de documentos extensos con imagenes: el soporte image-text-to-text permite procesar informes con graficos, capturas o diagramas junto al texto en la misma ventana.
- Asistentes de atencion al cliente con historial largo: los 256K disponibles en GPU de 24 GB permiten mantener conversaciones multi-turno con historial completo y documentos adjuntos sin resumir.
- Agentes con memoria de trabajo amplia: el servidor OpenAI-compatible y el contexto de 1M facilitan orquestaciones multi-paso donde el estado intermedio ocupa decenas de miles de tokens.
- Razonamiento matematico y de codigo con presupuesto de tokens reducido: la variante Thinkingless recorta un 42,36 % los tokens de pensamiento segun el autor, util en pipelines donde la latencia hasta la respuesta es critica.
- Despliegue en estaciones de trabajo con GPU de 24-32 GB: el modelo cabe con 256K de contexto en 21,32 GiB (con draft) o 19,28 GiB (sin draft), lo que permite uso local en RTX PRO 4000 Blackwell o RTX 5090.
- Servicio multiusuario de alto rendimiento en 96 GB: el autor reporta 1M de contexto con 5 lanes paralelas en RTX PRO 6000, adecuado para servir varias sesiones concurrentes de contexto largo.

## Benchmarks y rendimiento

Datos publicados por el autor en su model card, sobre 24 tareas congeladas (12 de razonamiento y 12 de codigo), en RTX PRO 6000, `reasoning_effort=xhigh`, temperatura 0,6, top_p 0,95, seed 42 y max_tokens 65536:

| Metrica | Thinkingless FITQ 2.0 (4,00 bpw) | Normal EXL3 4,0 bpw (Hyperflare) | Normal Base FITQ 2.0 (4,00 bpw) |
|---|---:|---:|---:|
| Precision de respuesta final (n=24) | 24/24 (100,0 %) | 24/24 (100,0 %) | 24/24 (100,0 %) |
| Truncamientos / think vacios | 0 / 0 | 0 / 0 | 0 / 0 |
| Tokens de pensamiento (media / mediana) | 519,4 / 447,0 | 901,2 / 790,5 | 874,5 / 716,0 |
| Tokens de respuesta visible (media) | 130,2 | 125,1 | 128,6 |
| Tokens BPE totales (media / mediana) | 649,7 / 537,0 | 1.026,3 / 875,5 | 1.003,1 / 844,0 |
| Tiempo de reloj (media / mediana) | 2,347 s / 1,741 s | 3,178 s / 2,460 s | 3,760 s / 3,068 s |

Rendimiento de decodificacion con draft DFlash-2 NVFP4 segun el autor:

| Configuracion | VRAM / UMA pico | Velocidad |
|---|---:|---|
| 24 GB Blackwell (`--ctx 262144 --parallel 1`) | 21,32 GiB | Verificado por tope de VRAM (sin tarjeta de 24 GB disponible) |
| 24 GB sin drafts | 19,28 GiB | Verificado por tope de VRAM |
| 32 GB Blackwell (`512K`, 1 lane) | 24,83 GiB | 169,27 tok/s media / 146,75 agrupados (75,25 a 8K en RTX PRO 4500) |
| 96 GB Blackwell (`1M x 5`) | 84,11 GiB | 332,68 tok/s media / 286,22 agrupados (hasta 476,94 en tools) |
| 121 GiB DGX Spark UMA (`1M x 4`) | 78,76 GiB | 34,97 tok/s media / 29,86 agrupados |

No hay resultados publicados de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 19,28 GiB sin decodificacion especulativa y 21,32 GiB con draft DFlash-2 para 256K de contexto y una secuencia; 24,83 GiB para 512K en 32 GB; 84,11 GiB para 1M con 5 lanes en 96 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB), RTX 5090 o RTX PRO 4500 (32 GB), DGX Spark GB10 con 121 GiB de memoria unificada, y RTX PRO 4000 Blackwell (24 GB).
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB) con 512K de contexto y 24,83 GiB de uso; en el caso de 24 GB el autor solo ha verificado por tope de VRAM en sm_120, sin tarjeta fisica.
- Opciones de despliegue: motor TensorFold (libreria declarada `tensorfold`) con servidor OpenAI-compatible, script `./install.sh` y `./tools/start.sh`, y descarga directa con la CLI `hf`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y el formato FITQ 2.0 no es GGUF.
- Latencia y throughput: 332,68 tok/s de media en RTX PRO 6000 con 5 lanes; 169,27 tok/s en 32 GB; 34,97 tok/s en DGX Spark UMA; tiempo medio hasta la respuesta de 2,347 s en la evaluacion de 24 tareas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Thinkingless FITQ 2.0 (4,00 bpw) | No disponible (repo de 19,6 GB) | 1.048.576 | apache-2.0 | Hugging Face, libreria tensorfold |
| Normal Base FITQ 2.0 (4,00 bpw), mismo modelo sin edicion Thinkingless | No disponible | 1.048.576 | apache-2.0 | Mencionado por el autor en las pruebas |
| Normal EXL3 4,0 bpw (Hyperflare), mismo modelo en otra cuantizacion | No disponible | No disponible | No disponible | Mencionado por el autor en las pruebas |
| Ash-Eriga/Muse-Glimmer-1.5-30B-Thinkingless (BF16) | 30B nominados en el nombre | 1.048.576 | apache-2.0 | Hugging Face |

Las tres variantes cuantizadas obtienen 24/24 en el conjunto de evaluacion del autor; la diferencia se concentra en tokens de pensamiento y tiempo hasta la respuesta, con 519,4 frente a 874,5 y 901,2 tokens de media.

## Limitaciones y advertencias

- Los datos de evaluacion los publica el propio autor de la cuantizacion, con 24 tareas y sin resultados de benchmarks estandar como MMLU o HumanEval; la evidencia externa es nula.
- La ficha no declara idiomas soportados; las capacidades multilingues reales no se pueden confirmar.
- El recorte de tokens de pensamiento de la edicion Thinkingless puede degradar tareas de razonamiento que requieran cadenas largas de derivacion, fuera de las 24 tareas medidas.
- Riesgo de alucinacion propio de un modelo de 30B cuantizado a 4 bits; no hay mediciones de calibracion ni de factibilidad verificada mas alla de KL = 0,011 frente a BF16.
- La compatibilidad depende del motor TensorFold; no hay formatos alternativos como GGUF, lo que limita el despliegue en herramientas habituales.
- Las mediciones en 24 GB se han verificado por tope de VRAM sobre sm_120 sin tarjeta fisica, no por ejecucion real en una GPU de 24 GB.
- La cuantizacion conserva 11 capas en BF16 como excepcion; esto puede complicar la portabilidad a otros motores o formatos.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y el ajuste Thinkingless deben verificarse por separado antes de uso en produccion.
- Repositorio recien creado, con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-Thinkingless-FITQ-4.00bpw
- Repositorio de instalacion y despliegue: https://github.com/aktor-lab/Muse-Glimmer-1.5-30B-Thinkingless-FITQ
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (no disponible el enlace directo en la informacion proporcionada)
- Modelo base Thinkingless: Ash-Eriga/Muse-Glimmer-1.5-30B-Thinkingless (no disponible el enlace directo en la informacion proporcionada)
- Asistente draft NVFP4: meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant (no disponible el enlace directo en la informacion proporcionada)
