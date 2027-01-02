# BobClawblaw/Qwen3.8-Flash-Next-EXL3-4bpw

## Resumen

Qwen3.8-Flash-Next-EXL3-4bpw es una cuantización EXL3 de 4,0 bits por peso (`mul1`, codebook de halves=8) del checkpoint oficial Qwen/Qwen3.8-Flash-Next, publicada por el usuario BobClawblaw dentro de la librería TensorFold. El objetivo declarado es ejecutar el modelo nativamente con una ventana de contexto de 1M (1.048.576) tokens en una única Apple M5 Ultra de 256 GB o 512 GB mediante Metal 4 NAX, combinando backbone en Q8, tabla PLE FP8 mapeada a disco, torre de visión preservada en BF16 y decodificación especulativa DFlash2.

El modelo base es un MoE de 48 capas (36 capas GDN lineales y 12 de atención dispersa QSA) con 512 expertos enrutados y top-10, `hidden_size=2560` y `moe_intermediate_size=640`, además de torre de visión nativa y una tabla PLE FP8 de 20 millones de entradas. La cuantización ocupa aproximadamente 119 GiB en disco (unos 73 GB de pesos de GPU más 51,2 GB de PLE), lo que la sitúa fuera del alcance de GPUs de consumo convencionales y la orienta a estaciones Apple Silicon de gran memoria unificada.

Su relevancia radica en que demuestra una ruta viable para servir un MoE multimodal de gran tamaño con contexto de un millón de tokens en hardware de escritorio de Apple, con resultados verificados por el autor (NIAH 12/12, GSM8K-50 49/50, MMLU 51/57) y una ganancia de 1,91x en throughput gracias a la decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido del base Qwen3.8-Flash-Next: 48 capas (36 GDN lineales + 12 QSA de atención dispersa), 512 expertos enrutados, top-10; torre de visión nativa; cabeza MTP |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado y el autor advierte de no inferir tamaño a partir de él) |
| Parametros activos | no disponible (top-10 de 512 expertos enrutados; cifra exacta no publicada) |
| Longitud de contexto | 1.048.576 tokens configurados (`max_position_embeddings`, ampliado desde 262.144); RoPE nativo con `rope_theta=10.000.000` y `partial_rotary_factor=0,25` |
| Tipos de cuantizacion | EXL3 4,0 bpw (`mul1`, `halves=8`) en expertos enrutados; backbone Q8/BF16; PLE en FP8; torre de visión y cabeza MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (`license: other`) |
| Formato de pesos | safetensors (librería `tensorfold`; ficheros `experts-L00..L47`, `backbone-bf16-01/02`, `mtp-bf16`, `vision-bf16`, `ple-fp8-01..08`) |

## Arquitectura y entrenamiento

La cuantización actúa sobre los expertos enrutados del MoE (`experts-L00..L47.safetensors`), aplicando EXL3 a 4,0 bpw con calibración Full-Hessian mediante el cuantizador TensorFold EXL3 v3 y las opciones `--exact`, `--per-group-g`, `--intra-tile-weights`, `--block-actorder`, `--swiglu-balance`, `--adaptive-eb`, `--lam-gu-eye 0,02` y `--dn-suh-alpha 0,10`, con calibración mixta 48x1024. El backbone, la cabeza MTP y la torre de visión se conservan verbatim en BF16, mientras que la tabla PLE (20 millones de entradas) se mantiene en FP8 (51,2 GB) y se mapea a disco, calentándose en la caché de páginas de macOS al arranque.

El modelo base combina capas GDN (atención lineal) con 12 capas de atención dispersa QSA, lo que reduce el coste de atención a contextos muy largos. El autor indica que la geometría RoPE nativa generaliza a 1M sin YaRN, verificado con 12/12 de recuperación multi-profundidad en NIAH de 3 agujas a 358k, 418k, 611k y 997k tokens. El motor es TensorFold (`cantkow/TensorFold`, rama `feat/qwen38-exl3-metal4-main`), con kernels EXL3 `m8` fusionados para Metal 4 NAX y el modo opcional `TF_QWEN4_METAL4_KERNELS=1`. No se detallan los datos de entrenamiento del modelo base ni si hubo RLHF o DPO en esta información.

## Capacidades

- Generación de texto y razonamiento en modo thinking activado y desactivado (la model card reporta 10/10 en ambos modos en su prueba de lógica de 10 preguntas).
- Razonamiento matemático: GSM8K-50 con 49/50 aciertos en modo sin thinking.
- Conocimiento general multidisciplinar: MMLU (57 asignaturas) con 51/57.
- Capacidades de visión nativa mediante torre de visión preservada en BF16 (6/6 en la comprobación de visión del autor).
- Salida estructurada y validación por regex (18/18 en las pruebas reportadas, con rechazo 400 ante regex inválida).
- Tool calling / function calling (5/5 en las pruebas del autor).
- Flujos agénticos multi-paso tipo Hermes (4/4, con caché caliente del 90,2%).
- Decodificación especulativa mediante el drafter DFlash2 (`incoai/Qwen3.8-Flash-Next-DFlash2`), con paridad greedy exacta en 4/4 casos.
- Generación de código y artefactos interactivos (WebGL2, escenas 3D, partículas GPU) verificada en la model card; también trazas de código a hasta 177,4 tok/s.
- Procesamiento de documentos largos (NIAH, RULER y PDF citados en el dossier de 256 GB).

## Casos de uso

- Análisis de corpus documentales extensos: con 1.048.576 tokens de contexto y 12/12 en NIAH multi-aguja hasta 997k tokens, el modelo permite cargar libros completos, expedientes o bases de código enteras en una sola pasada sin recuperación externa.
- Asistente de código en estación local: la torre de visión y el modo thinking permiten revisar capturas de interfaces, diagramas y ficheros de código en una máquina Apple Silicon de 256 GB sin enviar datos a la nube.
- Agentes con herramientas en local: el soporte de tool calling (5/5) y de flujos Hermes (4/4) lo hace adecuado para orquestar llamadas a APIs internas, ejecutar consultas y encadenar pasos con estado intermedio.
- Generación de salida estructurada fiable: los 18/18 en validación por regex con rechazo 400 ante patrones inválidos permiten integrarlo en pipelines que exigen JSON conforme a esquema.
- Generación de escenas y demostraciones WebGL2/3D: la model card documenta suites completas de demos interactivas (agujero negro relativista, catedral fractal, partículas curl) generadas y reparadas por el propio modelo a 247-272 tok/s.
- Resolución de problemas matemáticos y de lógica: GSM8K-50 en 49/50 y la prueba de lógica de 10 preguntas en 10/10 lo hacen utilizable como tutor o verificador en entornos educativos o de análisis financiero local.
- Evaluación de modelos y benchmarking interno: el dossier de telemetría y las recetas publicadas permiten reproducir las pruebas en una M5 Ultra propia como referencia comparativa.

## Benchmarks y rendimiento

Resultados verificados por el autor en 1x Apple M5 Ultra de 512 GB, contexto 1.048.576, DFlash2 activado, TensorFold `7089c04f` + `f6564d4f` / `1dae9bc7`:

| Prueba | Resultado |
|---|---|
| Prueba de lógica de 10 preguntas (thinking off / on) | 10/10 (100,0%) a 145,6 tok/s (hasta 177,4 tok/s en trazas de código) / 10/10 (100,0%) a 123,7 tok/s, 0 cortes, 0 fugas |
| GSM8K-50 (thinking off) | 49/50 (98,0%) a 143,8 tok/s, 0 cortes |
| MMLU (57 asignaturas, thinking off) | 51/57 (89,5%) a 117,7 tok/s |
| Decodificación especulativa DFlash2 vs plana | 142,1 vs 74,4 tok/s (1,91x); hasta 164,7 tok/s estructurado (2,21x); 4/4 paridad greedy EXACTA, 3,41 tok/ronda, 57% de aceptación, 24,0 ms/ronda |
| Visión (6 casos) | 6/6 (100,0%) a 60,7 tok/s, 0 errores |
| Salida estructurada / herramientas / Hermes agéntico | 18/18 estructuradas (12/12 con drafting == plano), 5/5 herramientas, 4/4 Hermes (caché caliente 90,2%, 12,9 s) |
| Prefill en frío (4,4K / 17,5K / 35,0K) | 2.714,6 / 2.895,4 / 2.865,2 tok/s (1,62 s / 6,06 s / 12,20 s) |

Demos WebGL2 en la misma máquina: agujero negro relativista 2/2 renderizados a 252,3 tok/s; catedral fractal infinita 2/2 a 272,6 tok/s; 100K partículas curl GPU 2/2 a 247,3 tok/s; Chrome & Glass Kinetics 1/2 limpio (thinking pasa a la primera).

## Requisitos de hardware

- Memoria: aproximadamente 119 GiB en disco (~73 GB de pesos de GPU más 51,2 GB de PLE mapeado a disco). La model card indica explícitamente una única Apple M5 Ultra de 256 GB o 512 GB.
- GPU recomendadas: Apple M5 Ultra de 256 GB o 512 GB con Metal 4 NAX. No hay soporte documentado para A100, H100 ni RTX 4090 en esta información.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en GPUs con menos de unos 125 GB de memoria unificada o VRAM; la vía prevista es memoria unificada de Apple Silicon.
- Despliegue: motor TensorFold (`cantkow/TensorFold`, rama `feat/qwen38-exl3-metal4-main`) con `TF_QWEN4_METAL4_KERNELS=1` opcional; drafter recomendado `incoai/Qwen3.8-Flash-Next-DFlash2`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Rendimiento: prefill entre 2.714 y 2.895 tok/s en contextos de 4,4K a 35K; decodificación de 117,7 a 272,6 tok/s según modo y tarea; con DFlash2, 142,1 tok/s frente a 74,4 tok/s en modo plano.
- Arranque: la PLE FP8 se calienta a la caché de páginas de macOS al inicio, lo que implica cierta latencia inicial no cuantificada en esta ficha.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A continuación se contrastan los aspectos documentados frente a las alternativas evidentes:

| Modelo | Cuantización | Contexto | Hardware objetivo | Licencia | Datos |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-EXL3-4bpw | EXL3 4,0 bpw, backbone Q8, PLE FP8 | 1.048.576 | Apple M5 Ultra 256/512 GB | qwen-community-1.0 | 10/10 lógica, 49/50 GSM8K-50, 51/57 MMLU |
| Qwen/Qwen3.8-Flash-Next (original) | BF16/FP8 sin cuantizar | 262.144 nativo | Estaciones de gran memoria | qwen-community-1.0 | no disponible en esta ficha |
| Qwen3.8-Flash-Next (otras cuantizaciones) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización EXL3 a 4,0 bpw de los expertos introduce pérdida de precisión; los benchmarks reportados son de una configuración concreta (M5 Ultra 512 GB, contexto 1M, DFlash2 activado) y no garantizan el mismo rendimiento en otros entornos.
- El recuento de parámetros del repositorio no está verificado y la propia información advierte de no inferir tamaño de pesos ni VRAM a partir de él.
- Los resultados de benchmarks los publica el autor de la cuantización, no el equipo de Qwen; los datos NIAH, RULER y PDF corresponden a dossiers de telemetría externos (recipes.c21r.com) y no a una evaluación independiente.
- Licencia `qwen-community-1.0` con `license: other`: es necesario revisar el enlace LICENSE antes de cualquier uso comercial o redistribución.
- No se especifican idiomas soportados; la evaluación se centra en inglés.
- No hay información sobre sesgos, tasas de alucinación ni comportamiento en contextos por debajo de 1M.
- La dependencia de PLE mapeado a disco y de kernels Metal 4 NAX limita el despliegue a macOS con Apple Silicon; no hay ruta documentada para GPUs NVIDIA o AMD.
- No aparecen pruebas de herramientas de seguridad ni de estabilidad bajo carga sostenida, ni datos de latencia de arranque tras cargar 51,2 GB de PLE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Qwen3.8-Flash-Next-EXL3-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Drafter DFlash2: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Motor TensorFold: https://github.com/cantkow/TensorFold/tree/feat/qwen38-exl3-metal4-main
- Mirror de TensorFold: https://recipes.c21r.com/BobClawblaw/TensorFold/
- Dossier 512 GB M5 Ultra: https://recipes.c21r.com/target/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/
- Logic Run 512 GB: https://recipes.c21r.com/target/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/20270101-050249-logic/
- Logic Gate 512 GB: https://recipes.c21r.com/logic/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/
- Dossier 256 GB M5 Ultra: https://recipes.c21r.com/target/qwen38-flashnext-exl3-4bpw-v3-m5/20261217-083919-logic/
- Logic Gate 256 GB: https://recipes.c21r.com/logic/qwen38-flashnext-exl3-4bpw-v3-m5/
- Receta y scripts: https://recipes.c21r.com/recipe/qwen38-flashnext-exl3-4bpw-m5-ultra/
- Demo agujero negro relativista: https://recipes.c21r.com/demos/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/black-hole-lensing.scene.html
- Demo catedral fractal: https://recipes.c21r.com/demos/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/fractal-golden-cathedral.scene.html
- Demo partículas curl: https://recipes.c21r.com/demos/qwen38-flashnext-exl3-4bpw-v3-m5-ultra-512/gpu-curl-particles.scene.html
