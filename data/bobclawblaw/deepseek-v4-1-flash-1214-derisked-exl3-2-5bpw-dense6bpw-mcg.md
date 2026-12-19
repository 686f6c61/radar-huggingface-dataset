# BobClawblaw/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-2.5bpw-dense6bpw-mcg

## Resumen

DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-2.5bpw-dense6bpw-mcg es una cuantización EXL3 de precisión mixta del checkpoint Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8, que a su vez deriva de deepseek-ai/DeepSeek-V4.1-Flash-1214 (con una modificación de pesos de dominio puro con α = 4,0). El autor de la cuantización es BobClawblaw y el objetivo declarado es servir como modelo de uso diario en equipos Apple Silicon de 256 GB y 512 GB (M3 Ultra y M5 Ultra), manteniendo una ventana de contexto de 1.048.576 tokens.

La cuantización aplica 2,5 bpw EXL3 (códec mcg, halves=5) a los expertos MoE enrutados (384 expertos, top-6), 6,0 bpw EXL3 a las proyecciones densas y 8,0 bpw al LM head, dejando sin modificar embeddings, normas, routers, torre de visión y los módulos mtp.0..2 DSpark. El resultado reduce el checkpoint de 475,3 GiB a 175,4 GiB (167,3 GiB de pesos cableados) con un incremento de perplejidad del +2,064 % global y +0,983 % en código respecto al FP8 nativo.

Es relevante porque demuestra que un modelo MoE de gran escala con contexto de 1M puede ejecutarse en memoria unificada de un Mac de gama alta con pérdida de calidad medida y verificable, incluyendo decodificación especulativa DSpark bit-exacta con una aceleración de 2,12×.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos enrutados (384 expertos, top-6), proyecciones densas, torre de visión y módulos DSpark (mtp.0..2); familia deepseek_v41 |
| Parametros totales | no disponible (el recuento de parámetros no está verificado) |
| Parametros activos | no disponible (MoE con 384 expertos y top-6; el número exacto de parámetros activos no se indica) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | EXL3 de precisión mixta: 2,5 bpw (mcg_5, halves=5) en expertos MoE; 6,0 bpw (mcg_12, halves=12) en proyecciones densas; 8,0 bpw (mul1_16, halves=16) en LM head; capas nativas sin modificar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3); tablas Engram externas en SSD empaquetadas del modelo 1214 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia deepseek_v41 con 384 expertos enrutados y top-6, proyecciones densas (atención, shared_experts, engram.wkv), un LM head y una torre de visión con 263 tensores consolidados en el shard 1. Incorpora además módulos DSpark (mtp.0..2) que habilitan decodificación especulativa, y tablas Engram externas (L1, L14) almacenadas en los ficheros model-00047/00048 (~188 GiB) que no ocupan RAM cableada. El checkpoint de origen es una release DERISKED con modificación de pesos de dominio puro (α = 4,0) sobre deepseek-ai/DeepSeek-V4.1-Flash-1214.

La cuantización EXL3 se calibró con Hessianos completos en cascada sobre el checkpoint DERISKED-FP8, usando 256 muestras mixtas de prosa, código, matemáticas y razonamiento. Los expertos MoE pasan de FP4 nativo a 2,5 bpw EXL3; las proyecciones densas de FP8 (UE8M0 32×32) a 6,0 bpw; el LM head a 8,0 bpw con 42,97 dB de SNR. Embeddings, normas, routers, torre de visión y módulos DSpark permanecen en su precisión nativa. El runtime es TensorFold dsv41_metal sobre Metal 4 NAX Wave 5+ (commit ec9cca41e), con decodificación especulativa DSpark verificada como bit-exacta (4/4) y una aceleración de 2,12× (114,6 frente a 54,0 tok/s).

## Capacidades

- Generación de texto con modo de razonamiento (thinking on/off): la puerta lógica de 10 preguntas pasa 10/10 en ambos modos.
- Razonamiento matemático: GSM8K-50 con thinking off obtiene 50/50 (100,0 %).
- Conocimiento general: MMLU estratificado de 57 preguntas con thinking off obtiene 48/57 (84,2 %).
- Generación de código: 95,19 % de Top-1 en el split de código de la evaluación de logits en FP64.
- Visión integrada: soporte de PNG, JPEG y WebP, con 6/6 en la prueba de visión a 34,0 tok/s.
- Tool calling / function calling: la prueba de herramientas pasa 1/1.
- Agentes y razonamiento multi-paso: prueba agéntica Hermes de 12K a 22K con 4/4 módulos y 0 lecturas repetidas.
- Contexto largo: ventana de 1.048.576 tokens con prefill en frío de 4.372 tok/s a 128K.
- Decodificación especulativa DSpark bit-exacta (4/4) con aceleración de 2,12×.
- Capacidades multilingües: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente de código en local sobre Mac de gama alta: el modelo mantiene 95,19 % de Top-1 en código con 2,5 bpw en expertos, por lo que puede usarse como copiloto de programación en un M3/M5 Ultra sin depender de la nube, con contexto de 1M para repositorios completos.
- Análisis de documentos extensos: la ventana de 1.048.576 tokens permite ingerir libros técnicos, expedientes o bases de código enteras en una sola pasada, con prefill en frío de 4.372 tok/s a 128K en M5 Ultra.
- Atención al cliente multi-turno: la prueba de turnos y la prueba agéntica Hermes (12K→22K, 88,8 % de caché caliente, 9,4 s) demuestran que sostiene conversaciones largas con herramientas sin repetir lecturas.
- Automatización agéntica con herramientas: tool calling 1/1 y DSpark bit-exacto permiten integrarlo en bucles de agente con llamadas a funciones y decodificación especulativa para reducir latencia.
- Resolución de problemas matemáticos paso a paso: GSM8K-50 al 100 % con thinking off y modo thinking on con narrativa a 119,6 tok/s lo hacen apto para tutores o validadores de ejercicios.
- Procesamiento de documentos con imágenes: la torre de visión nativa (6/6 en PNG/JPEG/WebP a 34,0 tok/s) permite extraer información de capturas, formularios o diagramas dentro del mismo pipeline de texto.
- Evaluación y experimentación en investigación: al ser una cuantización con métricas de KL y ΔPPL publicadas frente al FP8 nativo, sirve como referencia reproducible para estudiar el impacto de EXL3 en modelos MoE de gran escala.

## Benchmarks y rendimiento

Evaluación de logits en FP64 sobre 65.472 tokens y vocabulario completo de 129.280 tokens, comparando la cuantización 2,5 bpw mcg con el checkpoint nativo DERISKED-FP8:

| Split | PPL nativo | PPL 2,5 bpw | ΔPPL | KL FP64 | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| Global | 7,186 | 7,335 | +2,064 % | 0,0667 | 90,02 % | 99,45 % |
| Código | 2,230 | 2,252 | +0,983 % | 0,0453 | 95,19 % | 99,66 % |
| Técnico | 12,527 | 12,727 | +1,601 % | 0,0660 | 88,67 % | 99,50 % |
| Wiki | 7,101 | 7,294 | +2,712 % | 0,0798 | 88,65 % | 99,33 % |
| C4 | 13,447 | 13,847 | +2,972 % | 0,0756 | 87,57 % | 99,31 % |

Cualificación funcional en Apple M5 Ultra de 512 GB (Wave 5+, commit ec9cca41e, contexto 1M):

| Prueba | Resultado | Notas |
|---|---|---|
| Puerta lógica de 10 preguntas | 10/10 en thinking off y 10/10 en thinking on | 66,6 y 52,3 tok/s, 0 cortes, 0 fugas |
| GSM8K-50 (thinking off) | 50/50 (100,0 %) | 58,1 tok/s, 41 s |
| MMLU-57 estratificado (thinking off) | 48/57 (84,2 %) | 37,4 tok/s, 36 s |
| Visión integrada (PNG/JPEG/WebP) | 6/6 (100,0 %) | 34,0 tok/s, 5,2 s |
| Agéntico Hermes (12K→22K) | PASS | 4/4 módulos, 0 lecturas repetidas, turno 1 a 3.467 tok/s, 88,8 % de caché caliente, 9,4 s |
| Prefill en frío | 4.387 tok/s a 32K; 4.372 tok/s a 128K | Apple M5 Ultra |
| Paridad especulativa DSpark | 4/4 bit-exacta | 114,6 frente a 54,0 tok/s (2,12×) |
| Otros (chain, story, sampling, tools, turns, ttft-hello) | chain 4/4, story PASS, sampling 9/9, tools 1/1, turns PASS, ttft-hello 4 ms en caliente | — |

## Requisitos de hardware

- Objetivo declarado: Apple Silicon de 256 GB y 512 GB (M3 Ultra y M5 Ultra), con residencia Metal cableada de 167,3 GiB de pesos más 5,4 GiB de NAX, 31,2 GiB de KV por bloques de 8K y 8,1 GiB de DSpark en un Mac de 512 GB.
- El checkpoint ocupa 175,4 GiB (167,3 GiB de pesos cableados) frente a 475,3 GiB del FP8 nativo; las tablas Engram externas (~188 GiB) residen en SSD y no consumen RAM cableada.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en GPUs de centro de datos individuales de 80 GB; requiere memoria unificada o agregada de al menos ~256 GB.
- Opciones de despliegue: TensorFold dsv41_metal sobre Metal 4 NAX Wave 5+ (commit ec9cca41e); no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato EXL3.
- Rendimiento medido en M5 Ultra de 512 GB: 4.387 tok/s de prefill a 32K, 4.372 tok/s a 128K, 114,6 tok/s con DSpark (frente a 54,0 sin él), 66,6 tok/s en thinking off y 52,3 tok/s en thinking on.
- Latencia de primer token: 4 ms en caliente (ttft-hello).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ΔPPL vs FP8 nativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-2.5bpw (este) | no disponible (MoE 384 expertos, top-6) | 1.048.576 | +2,064 % global; +0,983 % código | MIT | Hugging Face, 227 descargas, 3 likes |
| DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-dense6bpw-mcg | no disponible | 1.048.576 | no disponible | MIT | Hugging Face (hermano del autor) |
| DeepSeek-V4.1-Flash-1214-EXL3-3.5bpw-dense6bpw-mcg | no disponible | 1.048.576 | no disponible | MIT | Hugging Face (hermano del autor) |
| DeepSeek-V4.1-Flash-1214-EXL3-4.0bpw-dense6bpw-mcg | no disponible | 1.048.576 | no disponible | MIT | Hugging Face (hermano del autor) |
| Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8 | no disponible | 1.048.576 | referencia (0 %) | no disponible | Hugging Face (modelo base) |

Los hermanos de 3,0, 3,5 y 4,0 bpw ofrecen mayor fidelidad a costa de más memoria; el de 2,5 bpw es el de menor huella (175,4 GiB) y el único con métricas de cualificación publicadas en esta ficha. No se dispone de comparativas con modelos de otras familias.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado; no debe inferirse el tamaño del modelo ni la VRAM a partir de él.
- La cuantización introduce una degradación medible: +2,064 % de ΔPPL global y +2,972 % en C4, con KL FP64 de 0,0667; en tareas sensibles a la fidelidad lingüística puede notarse frente al FP8 nativo.
- El objetivo de hardware es exclusivamente Apple Silicon de 256/512 GB con TensorFold dsv41_metal; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, lo que limita su despliegue en servidores Linux con GPUs.
- Las tablas Engram externas (~188 GiB) deben residir en SSD; sin ellas el modelo no funciona correctamente.
- No se dispone de información sobre idiomas soportados ni sobre sesgos conocidos.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad; el MMLU de 84,2 % y el GSM8K de 100 % son pruebas reducidas (57 y 50 preguntas) y no garantizan robustez en producción.
- La licencia MIT del repositorio de cuantización no necesariamente cubre los derechos del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214; conviene verificar la licencia del modelo original antes de uso comercial.
- El modelo tiene solo 227 descargas y 3 likes, con una comunidad pequeña; el soporte y la validación independiente son limitados.
- El repositorio ocupa 188,3 GB, lo que exige almacenamiento considerable además de la memoria de ejecución.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-2.5bpw-dense6bpw-mcg
- Modelo base: https://huggingface.co/Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Hermano 4.0 bpw: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-4.0bpw-dense6bpw-mcg
- Hermano 3.5 bpw: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-3.5bpw-dense6bpw-mcg
- Hermano 3.0 bpw: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-dense6bpw-mcg
- Hermano 2.5 bpw: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-dense6bpw-mcg
- Receta: https://recipes.c21r.com/recipe/deepseek-v41-flash-1214-exl3-m5-ultra/
- Dossier de telemetría: https://recipes.c21r.com/target/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/20261215-155544-quick/
- Puerta lógica de 10 preguntas: https://recipes.c21r.com/logic/dsv41-1214-derisked-exl3-2p5bpw-mcg-m5-ultra/
- Repositorio GitHub de la receta: https://github.com/BobClawblaw/deepseek-v41-flash-1214-exl3-m5-ultra
- Mirror de recetas: https://recipes.c21r.com/
- Commit TensorFold: https://github.com/BobClawblaw/TensorFold/commit/ec9cca41e
- Mirror del commit: https://recipes.c21r.com/BobClawblaw/TensorFold/
- TensorFold PR #7717: https://github.com/ashhart/TensorFold/pull/7717
