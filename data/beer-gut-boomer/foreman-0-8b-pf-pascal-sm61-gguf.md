# Beer-Gut-Boomer/Foreman-0.8B-PF-Pascal-sm61-GGUF

## Resumen

Foreman-0.8B-PF-Pascal-sm61-GGUF es una cuantizacion GGUF del modelo base Qwen/Qwen3.5-0.8B, publicada por el usuario Beer-Gut-Boomer dentro de su coleccion "Pascal Factory", orientada a hardware NVIDIA Pascal (arquitectura sm_61: GT 1030, GTX 1050 Ti, GTX 1060, GTX 1070, GTX 1080, GTX 1080 Ti, Tesla P40, Quadro P6000) y a CPUs x86 antiguas con AVX1 y F16C. El modelo se presenta como un "safety interlock" de proposito general para supervision de routing, comprobaciones de seguridad deterministas y guardas de temperatura y VRAM, con ejecucion recomendada en CPU.

El pipeline de cuantizacion aplica un upcast sin perdida a BF16, una adaptacion QAT-LoRA con estimador de gradiente directo sobre Q4_K y fusion en FP64, una calibracion imatrix en BF16 y una cuantizacion lineal final en Q4_K y Q8_0. El resultado son dos ficheros GGUF v3 estandar compatibles con Ollama, llama.cpp y LM Studio, sin tensores BF16 o F16 en el tronco y sin cuantizaciones no lineales del tipo IQ o Q3_K/Q5_K.

Su relevancia actual radica en que permite desplegar un modelo conversacional de 0,8B en equipos sin Tensor Cores y con poca VRAM, o incluso solo con CPU, manteniendo compatibilidad total con el ecosistema GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen/Qwen3.5-0.8B; la model card menciona tensores SSM y PLE en la descripcion del proceso de cuantizacion) |
| Parametros totales | No disponible (el identificador del repo indica 0,8B, dato sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K y Q8_0 (fallback automatico a Q4_1/Q8_0 cuando ne[0] % 256 != 0 y ne[0] % 32 == 0); sin IQ*, Q3_K ni Q5_K |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (pesos base); el tooling de Pascal Factory usa GNU AGPL-3.0-or-later |
| Formato de pesos | GGUF v3 estandar (Q4_K: 0,52 GiB; Q8_0: 0,76 GiB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura del modelo base mas alla de referenciar Qwen/Qwen3.5-0.8B. En la descripcion del pipeline de cuantizacion se menciona la presencia de normas, routers, SSM y PLE en precision F32, lo que sugiere una arquitectura hibrida con componentes de estado recurrente, aunque no se proporciona la configuracion exacta.

El proceso de entrenamiento y optimizacion reportado consta de cuatro etapas: upcast sin perdida a BF16 con escalas en FP64; adaptacion LoRA con QAT simulado (estrategia "full_bf16_sft_grpo", con LoRA de PEFT/TRL y hooks de ruido Q4_K con estimador de gradiente directo, fusionada en FP64); calibracion llama-imatrix en BF16 sobre un corpus de codigo, Python y proposito general de tres dominios; y cuantizacion lineal de una sola pasada con auditoria de integridad. No se indican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El calculo de calibracion y cuantizacion se realizo en cloud con CPU Xeon a 2,20 GHz y GPU de arquitectura sm_80.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" aparece en los metadatos del repo.
- Supervision de seguridad y comprobaciones de routing: uso principal declarado como "safety interlock" determinista en CPU.
- Vigilancia de temperatura y VRAM: caso de uso explicitamente sugerido por el autor.
- Compatibilidad con endpoints: etiqueta "endpoints_compatible" en los metadatos.
- Ejecucion offline: inferencia local sin conexion con motores GGUF estandar.
- Soporte de tool calling, agentes, vision, audio, modo thinking, matematicas o codigo: no disponible en la informacion proporcionada.

## Casos de uso

- Interlock de seguridad en pipelines de inferencia: el modelo se ejecuta en CPU (0 MiB de VRAM) como comprobacion previa o posterior a otro modelo mayor, validando decisiones de routing y bloqueando peticiones no conformes sin competir por recursos de GPU.
- Supervision de VRAM y temperatura en servidores caseros con Pascal: un proceso ligero en CPU consulta el modelo para evaluar umbrales o generar decisiones de apagado o limitacion antes de que una GPU sm_61 alcance temperaturas criticas.
- Gate de seguridad en entornos air-gapped: al no requerir conexion a red ni GPU, encaja en maquinas x86 con AVX1/F16C con estricto requisito de privacidad, filtrando prompts o salidas antes de que pasen a otro sistema.
- Clasificacion y routing de peticiones en un homelab de varios modelos: con 0,52 GiB en Q4_K, se puede ejecutar de forma persistente y barata para decidir a que modelo mayor derivar cada consulta.
- Pruebas de integracion de endpoints compatibles: la etiqueta endpoints_compatible permite usarlo como modelo de smoke test en despliegues con API estilo OpenAI sin salir del formato GGUF.
- Chat ligero de utilidad en CPU: con 0,8B de parametros y cuantizacion Q4_K, es viable atender conversaciones cortas o tareas de resumen simple en equipos de escritorio antiguos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 MiB; el autor recomienda ejecucion en CPU para ambos ficheros (Q4_K: 0,52 GiB en disco; Q8_0: 0,76 GiB en disco). El tamano de KV cache no se especifica en la informacion disponible.
- CPU requerida: x86 con AVX1 y F16C; la provenance de calibracion uso un Intel Xeon a 2,20 GHz con AVX2, AVX512 y AVX512_VNNI.
- GPU objetivo de la familia: NVIDIA Pascal sm_61 (GT 1030, GTX 1050 Ti, GTX 1060, GTX 1070, GTX 1080, GTX 1080 Ti simple o dual, Tesla P40, Quadro P6000), con espacio de KV adicional.
- Opciones de despliegue: Ollama (`ollama run hf.co/Beer-Gut-Boomer/Foreman-0.8B-PF-Pascal-sm61-GGUF`), llama.cpp (`llama-cli`), LM Studio y el motor propietario pf-engine / strata-poly (`--cpu-only`).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Repositorio: 1,4 GB en total; incluye verificacion por SHA256SUMS.txt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Foreman-0.8B-PF-Pascal-sm61-GGUF | No disponible (id indica 0,8B) | No disponible | Apache-2.0 | GGUF v3 en Hugging Face | Optimizado para sm_61 y CPU AVX1 |
| Qwen/Qwen3.5-0.8B | No disponible (id indica 0,8B) | No disponible | Apache-2.0 | Modelo base upstream | Base sobre la que se cuantiza |
| Otros modelos 0,8B-1B de proposito general | No disponible | No disponible | No disponible | No disponible | No se dispone de datos fiables en la informacion proporcionada |

No se dispone de datos de benchmarks ni de otros modelos comparables verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una cuantizacion, el rendimiento puede diferir del modelo base; no se publican evaluaciones comparativas frente a Qwen/Qwen3.5-0.8B original.
- La model card describe el modelo como "deterministic safety interlock"; no se documentan tasas de alucinacion ni evaluaciones de robustez frente a prompt injection.
- Los idiomas soportados no estan declarados en la informacion disponible; no se garantiza rendimiento fuera de los idiomas cubiertos por el modelo base.
- La licencia de los pesos es Apache-2.0, pero el tooling de Pascal Factory se distribuye bajo GNU AGPL-3.0-or-later; conviene revisar que obligaciones aplican si se reutiliza el codigo del pipeline en produccion.
- No se especifica la longitud de contexto, lo que limita planificar casos de uso con ventanas largas.
- Los tamano de parametros del identificador (0,8B) no estan verificados; no deben usarse para estimar requisitos de memoria diferentes a los tamanos de fichero publicados.
- La provenance de calibracion se realizo en sm_80 y Xeon; no se documenta una auditoria independiente de los ficheros GGUF mas alla del SHA-256 publicado.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Foreman-0.8B-PF-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Guia de arquitectura sm_61: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Coleccion completa Pascal Factory: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Coleccion Starter HomeLab (2-6 GB): https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-starter-homelab-tier-26-gb-6b28a1ba8bb41edf8ce0929f
- Estudio economico: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/economics.html
- Articulo de filosofia: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/philosophy.html
- Monitor cloud en vivo: https://hypo30285.github.io/pascal-factory-monitor/
