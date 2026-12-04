# beamster/Qwen3.8-Flash-Next-Sushi-STQ-4bpw

## Resumen

Qwen3.8-Flash-Next-Sushi-STQ-4bpw es un empaquetado cuantizado del modelo Qwen/Qwen3.8-Flash-Next, desarrollado por el usuario beamster para el motor de inferencia sushi, un fork nativo para Apple Silicon de mlx-serve. El objetivo declarado es un Mac con 96 GB de memoria unificada; el autor indica explicitamente que no cabe en un Mac de 64 GB, para lo cual ofrece la variante Sushi-STQ-2.75bpw. Sustituye al pack Sushi-4bpw previo, con menor divergencia KL en todas las categorias evaluadas y un tamano practicamente identico.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.462.486.419 parametros totales segun los safetensors del repo, torre de vision Qwen3-VL ViT, cabeza MTP y un adaptador de razonamiento en bucle (looped reasoning) incluido pero desactivado por defecto. La ventana de contexto alcanza 1.048.576 tokens mediante YaRN x4 sobre los 262.144 nativos. El pipeline declarado es image-text-to-text, por lo que admite entrada de imagen y video ademas de texto.

La relevancia de este pack es de nicho pero concreta: permite ejecutar un MoE de gran tamano en hardware Apple Silicon de gama alta sin GPU dedicada, con un esquema de cuantizacion propietario (STQ, Sushi Trellis Quant) que combina bancos de 4-5 bits para los expertos enrutados, 6 bits para el tronco denso y 8 bits afines para embeddings y compuertas. No es un modelo nuevo ni un fine-tune, sino un artefacto de despliegue que solo carga en el motor sushi v1.7.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de vision Qwen3-VL ViT, cabeza MTP y proyecciones GatedDeltaNet (GDN) |
| Parametros totales | 35.462.486.419 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (YaRN x4 sobre 262.144 nativos) |
| Tipos de cuantizacion | STQ (Sushi Trellis Quant) con codebook SPEC1: 4-5 bits por banco de expertos (4,15 bits por peso de media), 6 bits en el tronco denso, 8-bit affine en embeddings, hyper-connections, compuertas GDN y parte densa de MTP; tabla n-gram en bf16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors (pack propietario para sushi; no compatible con transformers, vLLM, mlx-lm ni exllamav3) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE con 48 capas de expertos enrutados, cada una con 512 expertos, mas una capa MTP adicional. El tronco denso incluye atencion, proyecciones GatedDeltaNet (GDN), un indexer, expertos compartidos y la cabeza lm_head. La torre de vision corresponde a Qwen3-VL ViT, lo que habilita entrada de imagen y video. El modelo incorpora ademas una tabla de embeddings n-gram almacenada en bf16 en un fichero independiente (`ngram_table.bin`) que se lee desde el SSD y nunca se carga en memoria de GPU.

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si documenta el autor es el adaptador de razonamiento en bucle incluido en el pack: `default_t3`, con 3 pasadas entrenadas sobre las capas centrales 16-31 y las capas coda 32-39, aproximadamente 150 MiB, desactivado por defecto. Este adaptador procede de un entrenamiento GSPO RLVR realizado por alesha-pro y exportado a MLX por Jason Titus, ambos bajo licencia MIT. La innovacion tecnica del pack es el esquema STQ con codebook SPEC1, que reduce la divergencia KL frente al empaquetado EXL3 previo manteniendo un tamano similar.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno con contexto de hasta 1.048.576 tokens.
- Procesamiento de imagen y video como entrada (pipeline image-text-to-text, torre Qwen3-VL ViT).
- Razonamiento en bucle opcional mediante el adaptador `default_t3` (3 pasadas recurrentes sobre capas 16-39), activable con `--loop` o desde la interfaz web de sushi.
- Capacidades multilingues: el autor evalua una categoria "multilingual" en su tabla de KLD, pero no se detalla la lista de idiomas soportados.
- Generacion de codigo, matematicas y ciencia, segun las categorias evaluadas en la tabla de calidad del autor.
- Cabeza MTP (multi-token prediction) incluida, orientada a decodificacion especulativa en el motor sushi.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque el adaptador de razonamiento en bucle apunta a este tipo de uso.

## Casos de uso

- Inferencia local en Mac de 96 GB: el pack esta disenado para ejecutarse integramente en un Mac Studio o MacBook Pro de gama alta con memoria unificada, sin GPU dedicada, usando el motor sushi sobre Metal.
- Asistente conversacional de contexto largo: con 1.048.576 tokens de ventana, permite cargar bases de codigo, documentacion tecnica o transcripciones extensas en una sola sesion sin trocear.
- Analisis de imagen y video: al incluir la torre Qwen3-VL ViT, puede describir, resumir o extraer informacion de fotogramas y capturas en flujos de trabajo locales.
- Razonamiento reforzado en tareas de codigo y matematicas: activando el adaptador de bucle (`--loop`) se anaden pasadas recurrentes sobre las capas centrales, orientadas a problemas que requieren mas profundidad de computo.
- Prototipado e investigacion en Apple Silicon: util para equipos que quieran evaluar un MoE de 35B en hardware de consumo profesional sin depender de servicios en la nube.
- Evaluacion de tecnicas de cuantizacion: el pack publica metricas de KLD por categoria frente al checkpoint BF16, lo que lo hace util como referencia para comparar esquemas STQ, EXL3 y otras cuantizaciones.
- Despliegue de demostraciones privadas: al ejecutarse localmente y sin llamadas a API externas, encaja en entornos con requisitos de confidencialidad de datos.

## Benchmarks y rendimiento

El autor publica unicamente metricas de divergencia KL frente al checkpoint BF16, evaluadas por sushi con KV en bf16, estado GatedDeltaNet en f32 y MTP desactivado, sobre 8 categorias (code, math, reasoning, design, wikitext, multilingual, story, science), con 2 prompts de 512 tokens por categoria. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Pack | KLD | Concordancia top-1 | Memoria GPU pico |
|---|---|---|---|
| Sushi-STQ-4bpw | 0,0111 | 96,35 % | 69,4 GB |
| Sushi-4bpw | 0,0138 | 96,27 % | no disponible |
| Sushi-STQ-2.75bpw rev. 2.0 | 0,0250 | 94,73 % | 48,5 GB |

| Pack | code | math | reasoning | design | wikitext | multilingual | story | science |
|---|---|---|---|---|---|---|---|---|
| Sushi-STQ-4bpw | 0,0032 | 0,0025 | 0,0099 | 0,0081 | 0,0468 | 0,0116 | 0,0151 | 0,0051 |
| Sushi-4bpw | 0,0041 | 0,0028 | 0,0126 | 0,0114 | 0,0526 | 0,0145 | 0,0189 | 0,0073 |
| Sushi-STQ-2.75bpw 2.0 | 0,0050 | 0,0063 | 0,0198 | 0,0156 | 0,0948 | 0,0226 | 0,0438 | 0,0164 |

El autor advierte que la media por categoria se apoya en solo dos prompts y que la clasificacion entre packs debe hacerse sobre la KLD global.

## Requisitos de hardware

- Memoria: el pack ocupa aproximadamente 160 GiB en disco (64,8 GiB de pesos mas 95,4 GiB de tabla n-gram). La memoria GPU pico medida durante la evaluacion es de 69,4 GB, por lo que se recomienda un Mac con 96 GB de memoria unificada.
- No cabe en un Mac de 64 GB; para ese hardware el autor remite al pack Sushi-STQ-2.75bpw, con 48,5 GB de pico.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas. El pack solo carga en el motor sushi sobre Apple Silicon.
- Sistema operativo: macOS 26.2 o superior; sushi v1.7.0 o superior. El adaptador de razonamiento en bucle requiere sushi 1.9.0-dev3 o superior.
- Opciones de despliegue: exclusivamente sushi (fork de mlx-serve). No es compatible con transformers, vLLM, llama.cpp, Ollama, TGI, mlx-lm ni exllamav3.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- La tabla de n-gram se lee desde el SSD y no consume memoria de GPU, lo que reduce la presion sobre la memoria unificada a costa de requerir almacenamiento rapido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Sushi-STQ-4bpw | 35,46 B (MoE) | 1.048.576 | STQ 4-6 bits | qwen-community-1.0 | solo motor sushi, Apple Silicon |
| Qwen3.8-Flash-Next-Sushi-4bpw | 35,46 B (MoE) | no disponible | EXL3 4 bits | qwen-community-1.0 | solo motor sushi, Apple Silicon |
| Qwen3.8-Flash-Next-Sushi-STQ-2.75bpw | 35,46 B (MoE) | no disponible | STQ ~2,75 bits | qwen-community-1.0 | solo motor sushi, Apple Silicon (64 GB) |
| Qwen/Qwen3.8-Flash-Next (BF16) | 35,46 B (MoE) | 262.144 nativo (ampliable) | bf16 | qwen-community-1.0 | transformers, vLLM y otros motores estandar |

La comparacion con modelos de otros fabricantes no esta disponible en la informacion proporcionada. Las tres alternativas listadas son variantes del mismo modelo base o del mismo empaquetador, no modelos independientes.

## Limitaciones y advertencias

- Compatibilidad restringida: el pack solo funciona en el motor sushi sobre Apple Silicon con macOS 26.2 o superior. No carga en transformers, vLLM, llama.cpp, Ollama, TGI, mlx-lm ni exllamav3.
- Requisito de memoria elevado: 69,4 GB de pico en GPU y unos 160 GiB en disco, lo que excluye la mayoria de equipos de consumo.
- Licencia Qwen Community License 1.0: incluye condiciones especificas para servicios comerciales a gran escala; es necesario revisar el fichero LICENSE antes de un uso comercial.
- La cuantizacion STQ es propietaria y poco documentada fuera del repositorio del autor; la reproducibilidad de las metricas depende de la version del motor sushi (las dos variantes de 4 bits se evaluaron con sushi 1.7.0).
- Las metricas de calidad se basan en solo 2 prompts de 512 tokens por categoria, por lo que la varianza es alta y no deben interpretarse como evaluaciones exhaustivas.
- El adaptador de razonamiento en bucle esta desactivado por defecto y requiere una version de desarrollo del motor (1.9.0-dev3), lo que implica menor estabilidad.
- Sesgos conocidos y riesgo de alucinacion del modelo base: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; el autor evalua una categoria multilingue pero no detalla la cobertura.
- El modelo base es un artefacto de fecha futura (creado en noviembre de 2026 segun los metadatos); verificar la vigencia de los enlaces y del motor antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beamster/Qwen3.8-Flash-Next-Sushi-STQ-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante de 2,75 bits: https://huggingface.co/beamster/Qwen3.8-Flash-Next-Sushi-STQ-2.75bpw
- Variante Sushi-4bpw (EXL3): https://huggingface.co/beamster/Qwen3.8-Flash-Next-Sushi-4bpw
- Motor sushi: https://github.com/beamivalice/sushi
- Documentacion de uso de sushi: https://github.com/beamivalice/sushi/blob/main/docs/usage.md
- mlx-serve (proyecto del que deriva sushi): https://github.com/ddalcu/mlx-serve
- Adaptador de razonamiento en bucle (export MLX): https://huggingface.co/sliderforthewin/Looped-Qwen3.8-Flash-Next
- Adaptador de razonamiento en bucle (entrenamiento original): https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next
