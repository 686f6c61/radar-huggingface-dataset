# felix86lee/Muse-Glimmer-1.5-30B-FITQ2-3.8bpw

## Resumen

Muse-Glimmer-1.5-30B-FITQ2-3.8bpw es una cuantizacion FITQ2 a 3,8 bits por peso del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario felix86lee. Resuelve el problema de ejecutar un modelo de 30.000 millones de parametros (6.046.930.064 parametros segun los metadatos del Hub) en una unica GPU de 24 GB —una RTX 3090 en concreto, arquitectura `sm_86`— manteniendo una fidelidad muy alta frente al modelo en BF16: 0,011664 de KL media, 96,83 % de coincidencia Top-1 y 99,96 % en Top-5 sobre 86.025 tokens y 84 documentos. El checkpoint ocupa 15,03 GiB en 6 shards de safetensors.

El modelo base es de tipo image-text-to-text, admite decodificacion especulativa con un drafter DFlash2 aparte y se distribuye bajo licencia Apache 2.0. Su relevancia para desarrolladores esta en que combina contexto de hasta 1M tokens en 21,57 GiB de VRAM medidos en una RTX 3090, o 128K tokens en 14,96 GiB con configuracion extendida para 16 GB, algo poco habitual en un modelo de 30B con vision.

No obstante, debe tenerse en cuenta que el checkpoint requiere el motor propietario Dolsoe Engine (DS_SM86 v3.3.0 o superior), por lo que no es compatible con vLLM, llama.cpp, Ollama ni TGI sin desarrollo adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 30B (base `Muse-Glimmer-1.5-30B`); 6.046.930.064 parametros de pesos completos segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1M tokens en tier 24 GB (RTX 3090); 128K en tier extendido de 16 GB |
| Tipos de cuantizacion | FITQ 2.0 a 3,8 bpw (`format=FITQ`, `version=2`, `tile_order=input_major`, `a8_block_size=128`, `a8_block_size=128`, `ds-sm86`); existe un hermano a 2,45 bpw para 12 GB |
| Idiomas soportados | no disponible (la model card incluye contenido en ingles y coreano, pero no se declara lista de idiomas) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (6 shards, 15,03 GiB) + `lmhead_svd512.bin` (93,2 MiB, SVD de la cabeza de salida) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo base `meta-models/Muse-Glimmer-1.5-30B`, no un modelo entrenado desde cero. La arquitectura del base no esta descrita en la informacion disponible; los unicos indicios son la modalidad (image-text-to-text, con soporte de vision activado en la configuracion de 16 GB) y el uso de decodificacion especulativa mediante un drafter DFlash2 que comparte vocabulario.

El metodo FITQ 2.0 (`Morrowmake/fitq`) aplica cuantizacion a 3,8 bpp con bloques de 128 filas en el eje de entrada y un codebook exacto en BF16 en la variante `t4`. En la ruta de ejecucion se usa una cabeza SVD de 512 componentes (`lmhead_svd512.bin`) para reducir huella de memoria. La fidelidad frente al BF16 se midio con 86.025 tokens de evaluacion en 84 documentos; la KL por dominio en el hermano de 2,45 bpp sugiere que los dominios mas sensibles a la cuantizacion son chat (0,1426) y multilenguaje (0,1868), frente a estructura (0,023) y codigo (0,0275). El autor no publica datos sobre los datos de entrenamiento, RLHF/DPO ni el coste computacional del modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo "think" activado por defecto (`Think ON` en los benchmarks de velocidad).
- Procesamiento de imagenes y texto conjunto (pipeline `image-text-to-text`), con `vision=true` en la configuracion de 16 GB.
- Generacion de codigo y contenido estructurado (JSON) con buena fidelidad en los benchmarks de calidad por dominio.
- Redaccion de prosa y literatura, evaluada en dominios especificos de SpeedBench.
- Contexto largo: hasta 1M tokens en 24 GB, 128K en el tier de 16 GB.
- Decodificacion especulativa con drafter DFlash2 para acelerar la generacion.
- Capacidad multilingue presente (dominio `multilingual` evaluado), aunque el regimen de idiomas no esta declarado formalmente.
- Servidor con interfaz compatible con OpenAI (`/v1`) y Web UI integrada en el motor Dolsoe.
- Soporte de concurrencia: hasta 4 slots simultaneos con `DS_MAX_RUNNING=4` en 24 GB.

## Casos de uso

- **Asistente multimodal en estacion de trabajo local**: con 21,57 GiB de VRAM en una RTX 3090 y 1M de contexto, se puede alimentar documentacion extensa con imagenes y mantener conversaciones muy largas sin recortar contexto.
- **Analisis de documentos largos con tablas y figuras**: la ventana de 1M tokens permite procesar expedientes, informes tecnicos o articulos con figuras en una sola pasada, reduciendo la necesidad de chunking y pipelines de recuperacion.
- **Generacion de codigo en pipelines internos**: los dominios de codigo y estructura tienen los mejores valores de KL (0,0275 y 0,023 en el hermano de 2,45 bpp), por lo que el modelo es adecuado para tareas de generacion de codigo y salida JSON en entornos donde no hay GPU de 80 GB.
- **Servicio de API local compatible con OpenAI**: `ds-server` expone `/v1` y admite hasta 4 peticiones concurrentes (483,3 tok/s con C=2 y 269,6 tok/s con C=4 a T=0,7), lo que permite sustituir llamadas a servicios remotos en aplicaciones internas.
- **Prototipado de agentes multi-paso**: combinado con salida estructurada y contexto largo, el modelo sirve para orquestar agentes que consultan herramientas y mantienen estado extenso.
- **Despliegue en dos GPUs modestas**: la pipeline parallelism de DS_SM86 v3.3.0 permite repartir el modelo en una RTX 3090 + RTX 3060 (12,5 + 6,8 GiB, split 36/16 capas), util para entornos con hardware heterogeneo.
- **Investigacion sobre cuantizacion**: el checkpoint incluye benchmarks de fidelidad frente a BF16 (KL, Top-k, delta de PPL), lo que resulta util para validar tecnicas de cuantizacion de bajo bit-width en modelos multimodales.

## Benchmarks y rendimiento

Calidad (86.025 tokens, 84 documentos, frente a BF16):

| Metrica | 24 GB — 3,8 bpw (RTX 3090) | 12 GB — 2,45 bpw (RTX 3060) |
|---|---|---|
| KL media | 0,011664 | 0,07873 (macro 0,07350) |
| Coincidencia Top-1 | 96,83 % | 92,00 % |
| Coincidencia Top-5 | 99,96 % | 99,47 % |
| Delta de PPL | +0,517 % | +5,155 % (2,3768 -> 2,4993) |
| Volteos de alta confianza | 0,074 % | 0,86 % |

KL por dominio del hermano de 2,45 bpp, como referencia: estructura 0,023; codigo 0,0275; STEM 0,0280; agentico 0,0466; contexto largo 0,0536; chat 0,1426; multilingue 0,1868.

Velocidad (SpeedBench, 8 dominios, Think ON, tok/s):

| Dominio | 3,8 bpw (RTX 3090, 24 GB) | 2,45 bpw (RTX 3060, 12 GB) |
|---|---|---|
| Razonamiento | 498,5 | 272,4 |
| Prosa | 487,6 | 277,6 |
| Aleatorio | 467,9 | 261,5 |
| Literatura | 466,6 | 243,6 |
| JSON | 460 (dato truncado en la informacion disponible) | no disponible |

Concurrencia en 24 GB: C=2 a 483,3 tok/s; C=4 (T=0,7) a 269,6 tok/s.

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: 21,57 GiB para la configuracion completa de 24 GB con contexto de 1M y drafter; 14,96 GiB para el tier de 16 GB con contexto de 128K; 12,5 + 6,8 GiB en pipeline parallelism de 2 GPUs (36/16 capas).
- **GPUs objetivo**: RTX 3090 24 GB (`sm_86`) como referencia principal; RTX 3060 validada en modo PP y como referencia del hermano de 2,45 bpp.
- **Cabe en GPU de consumo**: si, en RTX 3090/4090 de 24 GB; para 12 GB existe el checkpoint hermano `Muse-Glimmer-1.5-30B-FITQ2-2.45bpw` con 10,35 GiB medidos (10.603 / 12.288 MiB).
- **Opciones de despliegue**: exclusivamente Dolsoe Engine (DS_SM86 v3.3.0+), compilable con Rust y CUDA 12.x en Linux y Windows (MSVC x64); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 460-498,5 tok/s en los dominios medidos en RTX 3090 con decodificacion especulativa; 243-278 tok/s en RTX 3060 con el hermano de 2,45 bpp; 269,6 tok/s con concurrencia 4.
- **Memoria adicional**: `DS_RAM_KV_CACHE_MIB=4096` para cache KV en RAM; `DS_EMBED_ON_HOST=1` en el tier de 16 GB; `lmhead_svd512.bin` de 93,2 MiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ2-3.8bpw | 30B (3,8 bpw, 15,03 GiB) | 1M (24 GB) / 128K (16 GB) | KL 0,011664; Top-1 96,83 % | Apache 2.0 | HF, requiere DS_SM86 |
| Muse-Glimmer-1.5-30B-FITQ2-2.45bpw | 30B (2,45 bpw) | 256K (12 GB) | KL 0,07873; Top-1 92,00 % | Apache 2.0 | HF, requiere DS_SM86 |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | 30B | no disponible | referencia | Apache 2.0 | HF |
| Otras cuantizaciones de 30B (GGUF, AWQ, GPTQ) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos para comparar con alternativas de cuantizacion de terceros, ya que la informacion proporcionada no incluye resultados de esos formatos.

## Limitaciones y advertencias

- **Compatibilidad restringida**: el checkpoint solo funciona con Dolsoe Engine (DS_SM86 v3.3.0+); no es cargable por vLLM, llama.cpp, Ollama ni TGI, lo que limita su integracion en infraestructuras estandar.
- **Rendimiento en dominios sensibles**: en el hermano de 2,45 bpp, chat (KL 0,1426) y multilingue (KL 0,1868) muestran mucha mas degradacion que codigo o estructura; el autor no publica el desglose por dominio del 3,8 bpp.
- **Idiomas no declarados**: la informacion no especifica una lista de idiomas soportados, por lo que no se puede garantizar calidad en idiomas distintos del ingles y coreano que aparecen en la model card.
- **Datos de entrenamiento desconocidos**: no se describe el dataset, ni si hubo RLHF/DPO, heredados del modelo base sin documentacion en esta ficha.
- **Riesgo de alucinacion**: no cuantificado en la informacion; los volteos de alta confianza del 0,074 % son una metrica de cuantizacion, no de veracidad.
- **Licencia Apache 2.0**: permite uso comercial, pero el modelo base y la legislacion aplicable a los datos subyacentes no se detallan mas alla de heredar la licencia.
- **Drafter externo**: la decodificacion especulativa requiere descargar un repositorio adicional (DFlash2 t2 o t4) de otro autor, con lo que el despliegue depende de artefactos de terceros.
- **Repositorio con actividad muy baja**: 153 descargas y 1 "like" a 30 de diciembre de 2026, sin ecosistema de usuarios ni mantenimiento documentado mas alla del autor.

## Enlaces

- Hugging Face: https://huggingface.co/felix86lee/Muse-Glimmer-1.5-30B-FITQ2-3.8bpw
- Modelo hermano 2,45 bpw: https://huggingface.co/felix86lee/Muse-Glimmer-1.5-30B-FITQ2-2.45bpw
- Drafter DFlash2 t2: https://huggingface.co/felix86lee/Muse-Glimmer-1.5-30B-DFlash2-FITQ-t2
- Drafter DFlash2 t4: https://huggingface.co/bobmaster/Muse-Glimmer-1.5-30B-DFlash2-FITQ
- Motor Dolsoe (DS_SM86): https://github.com/Felix-lee86/DS_SM86
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guia en coreano (README_KO.md): https://huggingface.co/felix86lee/Muse-Glimmer-1.5-30B-FITQ2-3.8bpw/blob/main/README_KO.md
- Grafico de benchmarks (imagen): https://huggingface.co/felix86lee/Muse-Glimmer-1.5-30B-FITQ2-3.8bpw/blob/main/BENCHMARK_MUSE_12G_PP_v3.3.0_2026-12-30.png
