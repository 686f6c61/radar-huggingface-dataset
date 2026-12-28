# Beer-Gut-Boomer/Gemma-4-E2B-it-Pascal-sm61-GGUF

## Resumen

Gemma-4-E2B-it-Pascal-sm61-GGUF es una distribucion cuantizada en formato GGUF del modelo google/gemma-4-E2B-it, publicada por Beer-Gut-Boomer dentro de la coleccion "Pascal Factory". Su proposito no es entrenar un modelo nuevo, sino ofrecer variantes Q4_K y Q8_0 calibradas y auditadas para hardware NVIDIA Pascal (arquitectura sm_61, GP108 a GP102) y hosts antiguos con CPU AVX1, donde las cuantizaciones comunitarias habituales rinden peor.

El modelo base es un modelo de lenguaje conversacional de la familia Gemma 4 en su variante E2B instruct. El repo contiene pesos cuantizados con calibracion imatrix orientada a codigo y tool calling, sin reentrenamiento (do_lora = False), con normas y routers en F32 y sin tensores BF16, F16, IQ*, Q3_K, Q5_K ni MXFP4, segun la auditoria incluida por el autor.

Es relevante ahora porque permite ejecutar un modelo Gemma 4 instruct de aproximadamente 4.647 millones de parametros en tarjetas Pascal con poca VRAM (GT 1030 de 2 GB, GTX 1050 Ti de 4 GB) mediante llama.cpp y __dp4a, un nicho que Ampere u Hopper no cubren en coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base google/gemma-4-E2B-it, familia Gemma 4) |
| Parametros totales | 4.647.450.147 segun metadatos del Hub |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K (archivo etiquetado Q4_K_M), Q6_K en embd/out del Q4_K_M, Q8_0; normas/routers en F32; sin Q5_K, Q3_K, IQ*, BF16, F16 ni MXFP4 |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no incluido en este repo); repo de 8,4 GB |

Archivos auditados declarados en la model card:

| Archivo | Disposicion de tensores | Tamano | Ajuste recomendado |
|---|---|---|---|
| gemma4_e2b-pascal-Q4_K_M.gguf | Q4_K + Q6_K en embd/out + F32 en normas/routers | 3,16 GiB | Menor consumo de VRAM: GT 1030 2 GB, P400 |
| gemma4_e2b-pascal_q8_0.gguf | Q8_0 en pesos/embd/out + F32 en normas/routers | 4,64 GiB | Maxima velocidad nativa con __dp4a y precision sin redondeo sub-byte |

## Arquitectura y entrenamiento

La ficha describe la distribucion cuantizada, no un entrenamiento nuevo. El autor aplica conversion sin gradientes (do_lora = False): no se aplican LoRA ni actualizaciones de RL sobre google/gemma-4-E2B-it, de modo que los pesos upstream permanecen sin cambios para evitar olvido catastrofico y deriva de comportamiento.

La calibracion se realiza con llama-imatrix sobre un corpus de aproximadamente 630K tokens (_imatrix_pascal_coding.txt), compuesto por un 40 % de Python/C++17/CUDA orientado a sm_61, un 25 % de tool_call/JSON, un 20 % de matematicas y razonamiento y un 15 % de prosa. Esto guia el redondeo de Q4_K y Q6_K hacia pesos sensibles a sintaxis, esquemas de herramientas y salidas estructuradas. El perfil de cuantizacion impone K-quants lineales de ancho par (Q4_K, Q6_K, Q8_0) y F32 en normas/routers; la justificacion tecnica es que sm_61 no tiene Tensor Cores y su tasa FP16 nativa es 1:64, mientras que __dp4a INT8 es rapido. El bloque block_q4_K (144 B, qs[128]) se alinea con lineas de cache GPU de 128 B y desempaca mordiscos lineales de 4 bits en dos operaciones ALU, evitando tablas de busqueda tipo IQ4_XS y el trafico de mascaras de Q5_K.

La model card menciona ademas, para otras variantes de la coleccion no necesariamente aplicadas a este E2B, LoRA de codigo/tool_call, QAT-LoRA con STE simulando Q4_K, GRPO con recompensas verificadas por compilador y destilacion de borradores DFlash2 para decodificacion especulativa en Pascal sFNX. La arquitectura interna del modelo base (transformer, MoE, hibrida, atencion lineal, numero de capas, dimensiones) no se detalla en la informacion disponible.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, categoria conversational).
- Tool calling y salidas JSON estructuradas: la calibracion imatrix dedica un 25 % del corpus a etiquetas tool_call y JSON, y la model card cita etiquetas think del modelo base.
- Razonamiento y matematicas: el corpus de calibracion incluye un 20 % de contenido de matematicas y razonamiento.
- Generacion de codigo en Python, C++17 y CUDA orientado a sm_61, segun el corpus de calibracion.
- Capacidad de razonamiento multi-paso y flujos agenticos: mencionada indirectamente por el ajuste a tool calling y por el uso de DFlash2/decodificacion especulativa en variantes de la coleccion.
- Multilingue: no disponible; no se declara lista de idiomas.
- Vision y audio: no disponible; no se mencionan en la informacion proporcionada.

## Casos de uso

- Inferencia en equipos legados con GPU Pascal: ejecucion local del modelo en GT 1030, GTX 1050 Ti, P400, GTX 1080 Ti o Tesla P40 con llama.cpp y __dp4a, aprovechando bloques Q4_K alineados a lineas de cache de 128 B para reducir penalizacion frente a cuantizaciones disenadas para Tensor Cores.
- Asistente conversacional de bajo consumo de VRAM: despliegue del Q4_K_M de 3,16 GiB en estaciones con 2 a 4 GB de VRAM para tareas de texto y dialogo, manteniendo pesos del modelo base sin modificaciones.
- Generacion de codigo y relleno de plantillas JSON en pipelines internos: la calibracion imatrix prioriza pesos de sintaxis y esquemas de herramientas, lo que favorece la salida estructuralmente correcta en scripting y herramientas de desarrollo.
- Automatizacion con tool calling en entornos sin GPU moderna: integracion en agentes ligeros que invocan funciones mediante JSON, usando el Q8_0 de 4,64 GiB cuando se busca mayor precision y velocidad con __dp4a.
- Laboratorio de investigacion sobre cuantizacion para arquitecturas antiguas: uso de los archivos auditados y del script de auditoria para estudiar el efecto de Q4_K frente a Q8_0 en sm_61, con SHA256SUMS para verificacion de integridad.
- Reproduccion y validacion en hostillas AVX1 (Ivy Bridge, AVX1+F16C sin AVX2/FMA/BMI2): el perfil evita tensiones y formatos que degradan el rendimiento en CPUs sin AVX2 ni AVX-512.
- Prototipado de decodificacion especulativa en hardware Pascal: la coleccion menciona sFNX y DFlash2 para acelerar borradores; aplicable si se despliegan variantes del ecosistema con ese soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe auditorias de formato (0 tensores BF16/F16/IQ*/Q3_K/Q5_K/MXFP4) y calibracion imatrix, pero no reporta MMLU, HumanEval, GSM8K ni perplejidad.

## Requisitos de hardware

- Q4_K_M (3,16 GiB): recomendado para GT 1030 de 2 GB y P400, con ajuste minimo de VRAM.
- Q8_0 (4,64 GiB): recomendado para GTX 1050 Ti de 4 GB y GPUs Pascal con 4 GB o mas; maxima velocidad con __dp4a y sin perdida por redondeo sub-byte.
- GPUs Pascal objetivo segun la model card: GT 1030, GTX 1050 Ti, GTX 1070/1080, GTX 1080 Ti, Quadro P2000/P2200, Quadro P5000/P6000 y Tesla P40.
- No se proporcionan estimaciones de VRAM para GPUs Ampere, Ada u Hopper, ni requisitos de RAM del host.
- Motor de despliegue: llama.cpp; etiquetas compatibles con endpoints y con deteccion automatica por parte de Hugging Face Hub y Ollama.
- CPUs objetivo: Ivy Bridge (AVX1+F16C, sin AVX2, FMA ni BMI2).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E2B-it-Pascal-sm61-GGUF | 4.647.450.147 (pesos completos en metadatos) | No disponible | Sin benchmarks publicados; validado por auditoria de formato (0 tensores prohibidos) | Apache-2.0 | Hugging Face, GGUF; 3563 descargas, 0 likes |
| google/gemma-4-E2B-it (base) | No disponible en la informacion aportada | No disponible | No disponible | No indicada en el material manejado | Hugging Face; referencia de este repo |
| Cuantizaciones comunitarias GGUF convencionales | No disponible | No disponible | No disponible | No disponible | No disponible; la model card las califica como optimizadas para Ampere/Hopper y AVX2/AVX-512, sin datos concretos |

No se dispone de cifras de benchmark para fijar una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo reentrenado: do_lora = False, sin LoRA ni RL, segun el autor, en busca de cero deriva de comportamiento respecto al base.
- No hay metricas de calidad publicadas: no se cuantifica ni la perplejidad ni la perdida por cuantizacion en Q4_K o Q8_0.
- Sesgos conocidos: no disponibles en la informacion proporcionada; heredados, en su caso, del modelo base.
- Riesgo de alucinacion: no se aportan evaluaciones de fidelidad ni de tasa de invencion de contenido.
- Contexto e idiomas: no se declara longitud de contexto ni idiomas soportados; la aplicabilidad multilingue no esta verificada.
- Licencia Apache-2.0 sin restricciones adicionales declaradas en este repo, pero conviene verificar los terminos del modelo base google/gemma-4-E2B-it antes de uso comercial.
- Ambito de la auditoria: el propio autor acota el alcance ("Honest Verification Scope"); el archivo Q4_K_M lleva el sufijo estandar Q4_K_M aunque los tensores en disco son Q4_K con embd/out en Q6_K, de modo que etiquetas y perfil real deben interpretarse con atencion.
- La mayor parte de la model card describe tecnicas (QAT-LoRA, GRPO, DFlash2) aplicadas a otras variantes de la coleccion y no garantiza que esten presentes en este E2B.
- Tamano del repo (8,4 GB): descargar solo el archivo GGUF deseado si no se precisa todo el repo.

## Enlaces

- Repositorio: https://huggingface.co/Beer-Gut-Boomer/Gemma-4-E2B-it-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Guia de arquitectura sm_61 (Hub Space): https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Coleccion completa Pascal Factory: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Coleccion Starter HomeLab (2-6 GB): https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-starter-homelab-tier-26-gb-6b28a1ba8bb41edf8ce0929f
- Estudio economico: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/economics.html
- Articulo de filosofia del proyecto: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/philosophy.html
- Monitor en vivo: https://hypo30285.github.io/pascal-factory-monitor/
