# Grawnch/Hy4.1-Flash-1.74bpw-Weave

## Resumen

Hy4.1-Flash-1.74bpw-Weave es una cuantizacion extrema del modelo multimodal tencent/Hy4.1-flash, publicada por el usuario Grawnch el 25 de diciembre de 2026. El checkpoint reduce el modelo base a 1,74 bits por peso mediante el esquema QTIP-V3 (trellis con rotacion de Hadamard) y lo empaqueta en el runtime propio weave-runtime (WV-v8.1), que ademas incluye un borrador especulativo paralelo (DFly2.1) y una memoria N-gram (Engram) fuera de la GPU.

Se trata de un modelo de imagen-texto-a-texto con backbone MoE de 220,26B parametros totales (156,90B en el backbone y 63,36B en las tablas Engram), 256 expertos con top-8 y una columna vertebral hibrida Gated-MLA/DSA/SWA-512. El resultado ocupa 69,93 GiB en disco repartidos en 49 shards safetensors, y el backbone vivo consume 34,58 GiB de VRAM. Su relevancia radica en que permite servir un modelo multimodal de gran escala en hardware de consumo (16-28 GB) mediante streaming de expertos y peer-offload, aunque con perdidas medibles frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal hibrido: 42 capas 4-stream iHC con Gated-MLA/DSA/SWA-512, Latent-MoE de 256 expertos (top-8), memoria N-gram Engram, encoder visual SigLIP2-SO400M y MRoPE 3D |
| Parametros totales | 220,26B (156,90B backbone + 63,36B Engram); cifra del autor, no verificada |
| Parametros activos | No disponible (top-8 sobre 256 expertos; el total activo no se desglosa) |
| Longitud de contexto | Hasta 32.768 tokens por defecto; 67.584 tokens con `--kv-offload ram` y hasta 131K segun la model card |
| Tipos de cuantizacion | 1,7454 bpw QTIP-V3 (expertos enrutados), SWZ8_G32, NVFP4, BF16, Q4_G32 (Engram) |
| Idiomas soportados | No disponible en la ficha de HF; los benchmarks del autor cubren ingles, chino, japones, aleman, espanol y frances |
| Licencia | other (hereda la del modelo base tencent/Hy4.1-flash; condiciones no detalladas) |
| Formato de pesos | safetensors (49 shards, 69,93 GiB); runtime weave-runtime (`wv-serve`) |

## Arquitectura y entrenamiento

El modelo base, tencent/Hy4.1-flash, es un transformer multimodal de 42 capas con backbone de cuatro flujos ("4-stream iHC"), mezcla de atencion Gated-MLA, DSA y ventana deslizante SWA-512, y una capa MoE latente de 256 expertos con enrutado top-8 y latente de dimension 1536. Adicionalmente incluye tablas de memoria N-gram ("Engram") en las capas L01, L11, L21 y L31 que suman 63,36B parametros, y un encoder visual SigLIP2-SO400M de 27 capas con MRoPE 3D.

Este checkpoint no es un entrenamiento nuevo, sino una cuantizacion post-entrenamiento (PTQ) en dos fases: una fase inicial WV-v8.1 y un refinamiento "Stage 2A Basin-Scaled R1 STE" seguido de una seleccion final ("polish_best"). El autor reporta que el proceso reduce la divergencia KL respecto al modelo BF16 un 42,22% en el conjunto ALL-10 y un 47,80% en la tarea de tool calling JSON. Se incluye un borrador especulativo DFly2.1 de 5 capas (7 tokens por ronda) y fusion `fuse012`, descubierto automaticamente por `wv-serve`. No hay informacion publica sobre el dataset de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto, razonamiento y matematicas (dominios `math_reasoning` evaluados).
- Generacion de codigo en Python, Rust, C++/CUDA, TypeScript, Go y SQL.
- Capacidad multimodal de imagen-texto-a-texto con SigLIP2-SO400M y `vit.perceive` (carga perezosa en peticiones multimodales).
- Soporte de tool calling y function calling en formato JSON (evaluado en `json_toolcall`).
- Razonamiento multi-paso y agentes mediante decodificacion especulativa DFly2.1.
- Multilingue en ingles, chino, japones, aleman, espanol y frances (segun benchmarks del autor).
- Modo de contexto largo hasta 67.584-131K tokens con KV en RAM.

## Casos de uso

- **Asistente de codigo en produccion**: el checkpoint mantiene alta fidelidad en lenguajes de sistemas (Top-1 92,79% en TypeScript/Go/SQL, 86,90% en Rust), por lo que puede integrarse en pipelines de revision y generacion de codigo con tool calling JSON.
- **Atencion al cliente automatizada multimodal**: el pipeline image-text-to-text permite procesar capturas de usuario junto con texto en conversaciones multi-turno con hasta 32.768 tokens de contexto.
- **Agentes con herramientas (function calling)**: aunque es el dominio mas degradado por la cuantizacion (KLD 1,13), el refinamiento reduce la perdida un 47,80% respecto al PTQ inicial; sirve para flujos agenticos con verificacion.
- **Analisis de documentos e imagenes en edge**: el encoder visual se carga solo bajo peticion, permitiendo servir texto sin coste de VRAM para ViT y activar VQA cuando sea necesario.
- **Servicio de contexto largo**: con `--kv-offload ram` se pueden mantener 67.584 tokens sin crecimiento de KV en GPU, adecuado para resumen de documentos extensos.
- **Despliegue en hardware de consumo (16-28 GB)**: el modo `--peer-devices auto` con streaming dual-pipe CPU/RAM permite ejecutar el modelo en una o dos GPU consumer mediante SLRU dinamico.
- **Investigacion sobre cuantizacion extrema**: el checkpoint es un caso de estudio reproducible de QTIP-V3 a 1,74 bpw con metricas KLD publicadas por dominio.

## Benchmarks y rendimiento

El autor publica evaluacion de divergencia KL frente a tencent/Hy4.1-flash BF16 sobre 40.920 posiciones held-out en 10 dominios:

| Etapa | ALL-10 KLD | CORE-4 KLD | OOD-6 KLD | json_toolcall KLD | ALL-10 PPL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Raw WV-v8.1 PTQ | 0,737482 | 0,741730 | 0,734650 | 2,174016 | 9,7293 | 77,27% | 93,32% |
| Stage 2A Basin-Scaled R1 STE | 0,438550 | 0,459751 | 0,424415 | 1,172315 | 6,2984 | 79,39% | 94,69% |
| Final (polish_best) | 0,426114 | 0,446515 | 0,412513 | 1,134799 | 6,5789 | 79,55% | 94,80% |

Desglose por dominio del checkpoint final: `ts_sql_code` KLD 0,104854 (Top-1 92,79%), `cpp_code` 0,289054 (86,39%), `rust_code` 0,202911 (86,90%), `code_python` 0,275364 (83,11%), `multilang_prose` 0,296626 (81,13%), `math_reasoning` 0,568980 (78,23%), `zh_prose` 0,446835 (73,78%), `c4_val` 0,405821 (73,80%), `wt2_test` 0,535896 (74,44%) y `json_toolcall` 1,134799 (64,88%). La evaluacion multimodal VQA figura como PASS sin metrica numerica publicada.

## Requisitos de hardware

- **VRAM estimada**: backbone vivo 34,58 GiB (expertos enrutados 30,19 GiB + columna de alta precision 4,39 GiB); embeddings BF16 (0,69 GiB) fijados en RAM; Engram en host mmap sin VRAM; ViT 0,63 GiB bajo peticion.
- **GPU recomendadas**: configuracion completa en multi-GPU (por ejemplo A100 80GB o H100) para mantener el backbone en VRAM.
- **Consumer GPU**: viable en 16-28 GB con una o dos GPU mediante peer-SLRU dinamico y streaming de expertos CPU/RAM (modo `--peer-devices auto`).
- **Despliegue**: runtime propietario `wv-serve` con binarios en `Grawnch/wv-runtime-binaries`; soporta `--max-seq 32768` por defecto y `--kv-offload ram --max-seq 67584` para contexto largo. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles de forma cuantitativa; el borrador DFly2.1 (7 tokens por ronda) sugiere aceleracion por decodificacion especulativa sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Grawnch/Hy4.1-Flash-1.74bpw-Weave | 220,26B (total) | 32K-131K | other | Hugging Face, runtime weave-runtime |
| tencent/Hy4.1-flash (base BF16) | 220,26B (total) | no disponible | other | Hugging Face (referencia BF16) |
| Alternativas consumer MoE de ~200B | no disponible | no disponible | no disponible | no disponible |

No se dispone de cifras comparativas frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- **Perdida de fidelidad**: el checkpoint presenta KLD 0,4261 frente al BF16; el dominio mas afectado es el tool calling JSON (KLD 1,1348, Top-1 64,88%), con riesgo practico de llamadas mal formadas.
- **Cuantizacion agresiva**: 1,74 bpw es una compresion extrema; no verificar el origen del cuantizador podria degradar aun mas las salidas.
- **Runtime propietario**: depende de `weave-runtime` (binarios externos); no funciona con stacking estandar como llama.cpp o vLLM.
- **Licencia "other"**: las condiciones de uso comercial del modelo base tencent/Hy4.1-flash no estan detalladas en la ficha; hay que revisar la licencia original antes de produccion.
- **Idiomas no verificados**: la ficha de HF no lista idiomas; los dominios multilingues proceden solo de los benchmarks del autor.
- **Parametros no verificados**: el recuento de 220,26B es cifra del autor; no se debe inferir tamano de pesos o VRAM a partir de ella sin comprobar.
- **Riesgo de alucinacion**: inherente a modelos de este tamano cuantizados; no hay evaluacion de seguridad o sesgos publicada.
- **Hardware**: el despliegue completo exige multi-GPU; el modo consumer requiere streaming de expertos y puede tener latencia alta.

## Enlaces

- [Hugging Face - Grawnch/Hy4.1-Flash-1.74bpw-Weave](https://huggingface.co/Grawnch/Hy4.1-Flash-1.74bpw-Weave)
- [Runtime binario](https://huggingface.co/Grawnch/wv-runtime-binaries)
- [Modelo base tencent/Hy4.1-flash](https://huggingface.co/tencent/Hy4.1-flash)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
