# monomarukunn/oboro-gemma4-e2b-ja100k-ane

## Resumen

Oboro Gemma 4 E2B JA-100K es un paquete de inferencia precompilado para CoreML y el Apple Neural Engine (ANE), derivado del modelo google/gemma-4-E2B-it. Lo publica el usuario monomarukunn y su objetivo no es ofrecer un modelo nuevo entrenado desde cero, sino un artefacto de despliegue optimizado para ejecutar Gemma 4 E2B en dispositivos Apple (iOS 18+ y macOS 15+) dentro del runtime Oboro, concretamente mediante los componentes OboroGemma4AneEngine y OboroAneDraftKit.

La particularidad principal es la sustitucion del vocabulario original por uno de 100.000 tokens centrado en japones e ingles, recortado del SentencePiece-BPE de Gemma 4. El paquete se divide en tres subgrafos CoreML con estado (MLState) que se ejecutan casi por completo en la ANE: el autor reporta un 99,74% de offload a la ANE. Los pesos van en INT4 para los chunks CoreML, INT8 para embeddings y embeddings por capa (PLE), y FP16 para las tablas RoPE.

Es relevante para desarrolladores que quieran ejecutar un modelo de la familia Gemma 4 en iPhone, iPad o Mac sin depender de la nube, con un consumo de memoria fisica reportado de 76,5 MB gracias a la paginacion bajo demanda de los embeddings. El repositorio ocupa 2,2 GB y no registra descargas ni likes en el momento de la consulta, por lo que se trata de un artefacto muy reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma 4 E2B), empaquetado como 3 subgrafos CoreML stateful para ANE |
| Parametros totales | no disponible (modelo base Gemma 4 E2B; el autor no publica el recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | 2048 tokens, con ventana deslizante de 512 |
| Tipos de cuantizacion | INT4 en chunks CoreML; INT8 en embeddings y per-layer embeddings (PLE); FP16 en tablas RoPE |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreML `.mlmodelc` precompilado, binarios `.bin` (INT8 + escalas FP16), `.npy` (RoPE), `draft_head.safetensors`, tokenizer en `hf_model/` |

## Arquitectura y entrenamiento

El artefacto no documenta un entrenamiento propio: es una conversion y reempaquetado del checkpoint google/gemma-4-E2B-it. La arquitectura subyacente es la de Gemma 4 E2B, un transformer decoder con atencion deslizante (ventana de 512) combinada con atencion completa proporcional, segun se deduce de la presencia de tablas RoPE separadas para sliding y full attention (`cos_sliding.npy`, `sin_sliding.npy`, `cos_full.npy`, `sin_full.npy`). El autor no detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

La innovacion tecnica esta en el empaquetado: tres chunks CoreML con estado (`MLState`) que permiten mantener la cache de atencion entre pasos de decodificacion, embeddings INT8 paginados bajo demanda con `.mappedIfSafe` (lo que explica el footprint de 76,5 MB), y un vocabulario reducido a 100.000 tokens del SentencePiece-BPE original, orientado a japones e ingles. Incluye ademas un draft head opcional en CPU (`draft_head.safetensors`) para decodificacion especulativa mediante OboroAneDraftKit. No se documenta RLHF, DPO ni datos de ajuste propios de este derivado.

## Capacidades

- Generacion de texto conversacional en japones e ingles, heredada del modelo base instruction-tuned.
- Razonamiento y respuesta a instrucciones gracias al ajuste `-it` de Gemma 4 E2B.
- Ejecucion local en dispositivo (on-device) en iOS 18+ y macOS 15+ mediante CoreML y ANE.
- Decodificacion especulativa opcional con draft head en CPU (OboroAneDraftKit).
- Contexto de 2048 tokens con ventana deslizante de 512 para conversaciones multi-turno de longitud moderada.
- Vocabulario recortado a 100.000 tokens centrado en japones e ingles, lo que reduce el coste de embeddings en dispositivo.
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales en japones dentro de apps iOS: el paquete esta disenado para OboroGemma4AneEngine y ejecuta la decodificacion en la ANE a 24,46 tok/s en un M1 Max, suficiente para interacciones de chat fluidas sin conexion.
- Traduccion y asistencia de escritura ja-en en el dispositivo: el vocabulario de 100.000 tokens cubre ambos idiomas y evita enviar texto del usuario a servidores externos.
- Privacidad en aplicaciones sensibles: al ejecutarse integramente en local con un footprint de 76,5 MB, encaja en apps que procesan datos personales o medicos que no pueden salir del dispositivo.
- Prototipado rapido de funciones de IA en macOS: un desarrollador puede integrar el bundle en una app de escritorio con CoreML sin gestionar infraestructura de GPU ni tokens de API.
- Generacion de texto offline en entornos sin conectividad: dispositivos en campo, aviones o redes restringidas pueden seguir ofreciendo respuestas de un modelo de la familia Gemma 4.
- Evaluacion de decodificacion especulativa en Apple Silicon: el draft head incluido permite medir la ganancia de latencia de OboroAneDraftKit frente a la decodificacion estandar.
- Benchmarking de despliegue ANE: util como referencia para comparar el offload del 99,74% y el throughput entre distintos chips Apple (M1, M2, M3, A17 Pro).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Ratio de offload a ANE | 99,74% (CPU_AND_NE, 3 chunks stateful MLState) |
| Throughput de decodificacion (Apple M1 Max) | 24,46 tok/s |
| Footprint de memoria fisica del host | 76,5 MB (`phys_footprint`) |
| Benchmark japones Oboro de 100 casos (raw) | 89,86% |
| Benchmark japones Oboro de 100 casos (constrained) | 93,67% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son las unicas reportadas por el autor y corresponden a su propio conjunto de evaluacion japones.

## Requisitos de hardware

- Plataforma: iOS 18+ o macOS 15+ con Apple Neural Engine; requiere CoreML y el runtime Oboro (OboroGemma4AneEngine / OboroAneDraftKit).
- Memoria: el autor reporta 76,5 MB de footprint fisico del host gracias a la paginacion bajo demanda de embeddings INT8; el repositorio completo ocupa 2,2 GB en disco.
- GPU/SoC: validado en Apple M1 Max; no se documentan mediciones en A-series, M2, M3 o M4.
- Cabe en hardware de consumo Apple (iPhone, iPad, Mac con chip M o A reciente); no esta pensado para GPU NVIDIA ni para servidores x86.
- Opciones de despliegue: exclusivamente CoreML/ANE a traves de Oboro; no se proporcionan pesos GGUF, safetensors completos ni integracion con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 24,46 tok/s en M1 Max segun el autor; no hay datos de latencia de prefill ni de otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oboro Gemma 4 E2B JA-100K ANE | no disponible (base E2B) | 2048 (ventana 512) | CoreML ANE, iOS/macOS | Apache 2.0 | Hugging Face, 0 descargas |
| google/gemma-4-E2B-it | no disponible (E2B) | no disponible | safetensors, multiplataforma | Gemma Terms | Hugging Face (modelo base) |
| Gemma 3n E2B (generacion anterior) | no disponible | no disponible | safetensors, GGUF, CoreML comunitario | Gemma Terms | Amplia disponibilidad |

La comparacion directa con alternativas de la misma categoria (modelos on-device para Apple Silicon) no esta disponible en la informacion proporcionada; el autor no incluye comparativas con otros paquetes CoreML.

## Limitaciones y advertencias

- Contexto limitado a 2048 tokens con ventana deslizante de 512: no apto para documentos largos ni conversaciones extensas sin troceado.
- Solo japones e ingles: el vocabulario recortado a 100.000 tokens degrada o impide el uso en castellano y otros idiomas.
- Dependencia total del runtime Oboro: los `.mlmodelc` y binarios auxiliares no son utilizables con CoreML generico ni con otras herramientas; sin OboroGemma4AneEngine el paquete es inutilizable.
- Sin validacion comunitaria: 0 descargas y 0 likes en el momento de la consulta; los benchmarks son autoinformados por el autor y no han sido replicados.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas en este derivado.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad para este empaquetado.
- Licencia Apache 2.0 declarada por el autor, pero el modelo base google/gemma-4-E2B-it se distribuye bajo los terminos de Gemma; conviene verificar la compatibilidad antes de un uso comercial.
- Solo plataformas Apple: no hay soporte para CUDA, ROCm ni CPU x86.
- El rendimiento medido en M1 Max no es extrapolable a otros chips sin verificacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/monomarukunn/oboro-gemma4-e2b-ja100k-ane
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
