# lxe/Muse-Glimmer-1.5-30B-mgx

## Resumen

Muse-Glimmer-1.5-30B-mgx es un repositorio de checkpoints cuantizados y empaquetados en formato `.mgx` del modelo multimodal Meta Muse-Glimmer-1.5-30B, publicado por el usuario lxe. No es un modelo entrenado desde cero, sino una reempaquetación sin pérdida (zero-loss) de los checkpoints oficiales QAD INT4 de Meta (`Muse-Glimmer-1.5-30B-INT4` y su drafter especulativo `Muse-Glimmer-1.5-30B-INT4-assistant`) junto con la torre de visión BF16 ViT-G/14 del modelo base, destinada al motor de inferencia nativo `mgx`, escrito en Rust.

La propuesta técnica es relevante porque los mismos ficheros `.mgx` se ejecutan en Apple Silicon mediante Metal 4.1 NAX (W4A16) y en GPUs NVIDIA mediante CUDA sm_86 (W4A8), sin necesidad de generar cuantizaciones separadas por plataforma. El pack incluye un LLM objetivo de 52 capas con cuantización `FRAC_Q4_G256`, un drafter especulativo DFlash-2 de 5 capas con bloque 16 y una torre de visión de 50 capas en BF16 (`cos_sim=0.999766` frente a la referencia PyTorch). Con ello se busca habilitar decodificación especulativa "exacta" y edición masiva en GPUs de consumidor (dos RTX 3090) y en equipos Apple Silicon con memoria unificada.

El contexto anunciado alcanza 1.048.576 tokens (1M), con un consumo de memoria residente de 33,48 GB en M5 Ultra incluyendo LLM, drafter, torre de visión y contexto completo. El repositorio ocupa 22,0 GB y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas (LLM) con drafter especulativo DFlash-2 de 5 capas (bloque 16) y torre de vision ViT-G/14 de 50 capas |
| Parametros totales | 30B (segun denominacion del modelo; recuento exacto no disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | FRAC_Q4_G256 (pesos Q4 con grupo de 256); W4A16 en Metal, W4A8 en CUDA; tambien existe variante oficial NVFP4 en el ecosistema Meta |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mgx` (contenedor empaquetado alineado a 64 bytes, con mmap zero-copy); checkpoints originales en safetensors, base con torre de vision BF16 |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer multimodal desarrollado por Meta, con 52 capas en el decodificador de lenguaje y una torre de visión ViT-G/14 de 50 capas en BF16. La versión publicada aquí se apoya en los checkpoints OFICIALES QAD INT4 (`FRAC_Q4_G256`), lo que implica que la cuantización fue realizada por Meta con Quantization-Aware Distillation, no por el autor del empaquetado. El pack añade dos componentes: el drafter especulativo DFlash-2 (5 capas, bloque 16, con `DFlashGroupedConv` y un `CandidateSelector` en BF16 sin pérdida) y el adaptador de visión con embedding de parche temporal `temporal_patch_size=2` preplegado, QKV fusionado y normas y sesgos en FP32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacada del paquete es doble: por un lado, el repack a `.mgx` con paridad de logits frente a la referencia PyTorch (diferencia de 0,0003 en CUDA W4A8 y 0,0898 en Metal W4A16) y paridad de tokens top-1 superior al 91 %; por otro, el soporte nativo de decodificación especulativa en dos modos, `ze` (zero-entropy) y `mze`, con verificación de hasta 32 tokens en paralelo (`M=32`) y edición por lotes (BurstEdit) que multiplica el rendimiento en tareas de código.

## Capacidades

- Generación de texto en el LLM de 52 capas con contexto de hasta 1M tokens.
- Razonamiento y programación: los benchmarks incluyen tareas de código como la implementación del algoritmo de Dijkstra en Python.
- Capacidad multimodal de visión: la torre ViT-G/14 procesa imágenes de hasta 1280×800 en 223,40 ms (66,23 ms para 504×560) con 121,5 TFLOPS en M5 Ultra.
- Decodificación especulativa exacta (`ze`) y variante `mze`, con verificación de hasta 32 candidatos por paso.
- Modo de edición masiva (BurstEdit) con hasta 31 tokens por paso en tareas puramente de código.
- Etiquetas think para modo de razonamiento desactivado/activado (`no-think` mencionado en los benchmarks).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible explícitamente, aunque los benchmarks de "coding gauntlet" (6/6 PASS) sugieren escenarios de varios turnos.
- Idiomas: no disponible.

## Casos de uso

- Generación de código en producción con baja latencia: en dos RTX 3090 con CUDA sm_86 y decodificación especulativa `ze` el modelo sostiene 220–284 tok/s en código exacto, suficiente para autocompletado interactivo o agentes de refactorización integrados en pipelines de CI/CD.
- Edición masiva de código (BurstEdit): con verificación de 32 tokens por paso alcanza 981 tok/s en M5 Ultra y 791 tok/s en dos RTX 3090, lo que encaja en tareas de reescritura de ficheros completos, migraciones de API o saneamiento de tests.
- Asistentes de larga conversación: el contexto de 1.048.576 tokens permite mantener hilos extensos, ingerir repositorios completos o documentación técnica sin truncar, con solo 33,48 GB de memoria total en M5 Ultra.
- Procesamiento de documentos con imágenes: la torre ViT-G/14 en BF16 con paridad `cos_sim=0.999766` habilita OCR, análisis de capturas de pantalla, inspección de diagramas y extracción de información de PDFs escaneados en flujos locales.
- Inferencia local en Apple Silicon: los mismos ficheros `.mgx` corren en M5 Pro, M5 Max y M5 Ultra con repack automático en tiempo de carga (~4 s), útil para desarrolladores que quieran un asistente de código sin depender de la nube.
- Despliegue en estaciones de trabajo con GPUs de consumidor: dos RTX 3090 (24 GB cada una, con cap de 230 W) soportan el modelo con paralelismo asimétrico TP=2 y PP=2, lo que reduce el coste de servir el modelo frente a A100/H100.
- Investigación en decodificación especulativa: el pack incluye el drafter DFlash-2 y los modos `ze`/`mze`, lo que lo convierte en una plataforma reproducible para medir velocidades de decodificación con drafters de 5 capas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de evaluación estándar (MMLU, HumanEval, GSM8K) en la información disponible. Se aportan, en cambio, métricas de calidad de cuantización y de rendimiento medido por el autor:

| Metrica de cuantizacion | Precision | KL(BF16 \|\| q) | Top-1 Match | Perplejidad (ΔPPL) |
|---|---|---:|---:|---:|
| BF16 oficial (referencia) | BF16 | 0,00000 | 100,00% | 3,3597 |
| Meta QAD INT4 en `mgx-metal` | W4A16 (`FRAC_Q4_G256`) | 0,07247 | 92,37% | 3,3229 (−0,0367) |
| Meta QAD INT4 en `mgx-cuda` | W4A8 (`FRAC_Q4_G256`) | 0,08861 | 91,55% | 3,2675 (−0,0922) |
| Meta QAD NVFP4 | E2M1 + E4M3 (bs=16) | 0,04046 | 94,55% | 3,4706 (+0,1109) |

Mediciones en contexto de 131.072 tokens con T=1,0, top_p=0,95 y top_k=64:

| Benchmark | Apple M5 Ultra | 2× RTX 3090 |
|---|---:|---:|
| Memoria residente (ctx 131k + DFlash-2) | 17,42 GB | 24,06 GB (PP=2) |
| Prefill 512 tokens | 273,3 ms (1.873 tok/s) | 262,3 ms (1.952 tok/s) |
| Prefill 2048 tokens | 1.083 ms (1.891 tok/s) | 1.019 ms (2.010 tok/s) |
| Decode denso M=1 | 19,38 ms (51,6 tok/s) | 14,31 ms (69,9 tok/s) |
| Verificacion especulativa M=16 | 19,11 ms | 22,48 ms |
| Draft DFlash-2 5 capas | 3,34 ms + 0,13–0,31 ms | 3,10 ms + 0,0–0,25 ms |
| Dijkstra Python `ze` | 260,6 tok/s (5,91 tok/paso) | 220,2 tok/s (6,00 tok/paso) |
| Dijkstra Python `mze` | 319,3 tok/s (7,25 tok/paso) | 243,3 tok/s |
| BurstEdit de codigo puro M=32 | 981,3 tok/s (31,00 tok/paso) | 791,4 tok/s (29,96 tok/paso) |
| Buckyball y coding gauntlet (6/6 PASS) | 272,0–335,8 tok/s | 218,1–283,7 tok/s |

## Requisitos de hardware

- VRAM estimada: 15,28 GiB solo para el LLM objetivo en `.mgx` INT4; el pack completo ocupa 22,0 GB en disco (15,28 GiB LLM + 1,63 GiB drafter + 3,59 GiB torre de visión).
- Memoria residente en inferencia con contexto de 131k y drafter: 17,42 GB en Apple M5 Ultra y 24,06 GB en dos RTX 3090 con PP=2.
- Contexto de 1M completo: necesita 33,48 GB de memoria unificada en M5 Ultra incluyendo LLM, DFlash-2, visión y KV cache.
- GPU NVIDIA: probado en dos RTX 3090 (`sm_86`), con cap de 230 W, modo W4A8 con Tensor Cores INT8 y `__dp4a`. No se menciona compatibilidad con A100, H100 ni RTX 4090, aunque el backend CUDA debería extenderse a otras `sm_86`-compatibles (no confirmado en la información disponible).
- Apple Silicon: M5, M5 Pro, M5 Max y M5 Ultra, sujeto a memoria unificada suficiente. No se confirma soporte para M1, M2, M3 ni M4.
- Opciones de despliegue: motor `mgx` (Rust) con flags `--features metal` o `--features cuda`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: consultar la tabla de benchmarks (64–70 tok/s en decodificación densa y hasta 981 tok/s con BurstEdit en Apple Silicon).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / formato | Rendimiento clave | Licencia |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-mgx (este) | 30B | 1.048.576 | W4A16/W4A8 `.mgx` | Hasta 981 tok/s (BurstEdit, M5 Ultra); 791 tok/s en 2× RTX 3090 | Apache 2.0 |
| Muse-Glimmer-1.5-30B BF16 oficial | 30B | No especificado | BF16 safetensors | Referencia de calidad; heavy en memoria (56 GB) | Apache 2.0 |
| Muse-Glimmer-1.5-30B-INT4 oficial (Meta) | 30B | No especificado | `FRAC_Q4_G256` INT4 | Base de este pack; requiere el motor de Meta | Apache 2.0 |
| Muse-Glimmer-1.5-30B NVFP4 (Meta) | 30B | No especificado | E2M1 + E4M3 (bs=16) | KL 0,04046, top-1 94,55%; solo dequant software en SM86 | Apache 2.0 |

No se dispone de información sobre otros modelos comparables de terceros (Llama, Qwen, Mistral, etc.) en la documentación proporcionada; las comparativas anteriores se refieren únicamente a las variantes oficiales del mismo modelo.

## Limitaciones y advertencias

- El pack solo se ejecuta con el motor `mgx` en Rust; no es directamente compatible con llama.cpp, vLLM, Ollama ni TGI.
- La cuantización pierde cierta calidad frente al BF16: KL 0,07247 con W4A16 y 0,08861 con W4A8, con coincidencia top-1 del 92,37 % y 91,55 % respectivamente.
- La torre de visión solo se valida en Apple Silicon con Metal 4.1 NAX; en CUDA sm_86 no aparece medición de visión.
- El contexto de 1M exige 33,48 GB de memoria y reduce drásticamente el espacio para otros procesos.
- No hay datos sobre idiomas soportados, tool calling, agentes multi-paso ni seguridad; los evaluadores deben verificar estos puntos antes de ponerlo en producción.
- Los benchmarks publicados son autoconsistentes del autor del repositorio (0 descargas, 0 likes en el momento de la consulta); no hay validación externa ni comparativas contra modelos de otros fabricantes.
- Riesgo de alucinación y sesgos: inherentes a un modelo base de 30B, no cuantificados en la documentación.
- El modelo base declara licencia Apache 2.0, pero conviene revisar las condiciones de Meta para los checkpoints originales antes de redistribuir derivados.
- El repo tiene un historial mínimo (creado el 19 de diciembre de 2026), por lo que la estabilidad del soporte a largo plazo y del formato `.mgx` no está garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lxe/Muse-Glimmer-1.5-30B-mgx
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint INT4 oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Drafter especulativo oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Motor de inferencia `mgx`: https://github.com/lxe/mgx
- Script de empaquetado `pack_mgx.py`: https://github.com/lxe/mgx/blob/main/quant/pack_mgx.py
- Paper, blog o demo oficiales: no disponibles en la información proporcionada.
