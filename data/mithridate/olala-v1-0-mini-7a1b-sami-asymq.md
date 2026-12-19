# MIThridate/Olala-v1.0-mini-7A1B-SAMI-AsymQ

## Resumen

Olala-v1.0-mini-7A1B-SAMI-AsymQ es una cuantizacion GGUF del modelo Olala-v1.0-mini-7A1B-SFT, publicada por MIThridate y desarrollada por Valentin Spiridon (TSV Consulting SRL, Timisoara, Rumania). Se trata de un modelo hibrido que combina 29 capas Mamba-3 MIMO con 7 capas de atencion Differential-TPA, sobre una arquitectura MoE con 256 expertos enrutados y normalizacion de residuos hiperesferica (OlalaGeodesicNorm). El checkpoint completo tiene 6.775.272.608 parametros (~6,77B), con aproximadamente 1B de parametros activos por token.

La relevancia de esta ficha radica en su enfoque de despliegue: la cuantizacion propietaria UpwardAsymQ (8,349 bits por peso, 6,58 GiB, 989 tensores) esta disenada para ejecucion 100% en CPU con 0 MiB de VRAM de GPU, liberando la GPU para modelos especializados mayores. Segun la model card, el proceso de ajuste combina DoRA con DPO (v2.1) y estabilizacion geodesica, y reporta mejoras en un benchmark interno de 24 prompts (de 12/24 a 21/24) y una reduccion del 73,1% en la longitud media de generacion.

El modelo esta orientado a investigacion, evaluacion tecnica local y benchmarking en CPU o entornos hibridos; el autor lo declara explicitamente como no certificado para produccion empresarial. Soporta tool calling mediante etiquetas XML `<toolcalls>` y razonamiento estructurado en canales (`analysis`, `final`, `tools`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 29 capas Mamba-3 MIMO + 7 capas de atencion Differential-TPA, con MoE de 256 expertos enrutados y OlalaGeodesicNorm |
| Parametros totales | 6.775.272.608 (~6,77B) |
| Parametros activos | ~1B por token (MoE) |
| Longitud de contexto | 16.384 tokens en la configuracion de ejemplo (4 slots x 4.096); maximo nativo no disponible |
| Tipos de cuantizacion | UpwardAsymQ (SAMI), 8,349 BPW; KV cache Q8_0 en el ejemplo de despliegue |
| Idiomas soportados | ro, en, fr, de, es, it, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (6,58 GiB, 989 tensores); repo de 7,1 GB |
| Modelo base | OVHaiLLM/Olala-v1.0-mini-7A1B-SFT |
| Libreria | llama.cpp (requiere build con soporte de arquitectura `olala`, p. ej. OVHai-LLM/llama.cpp) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es un hibrido entre capas recurrentes Mamba-3 MIMO (29) y capas de atencion Differential-TPA (7), integradas en un bloque MoE con 256 expertos enrutados. Esta combinacion busca reducir el coste de atencion cuadratica en contextos largos y favorecer la ejecucion en CPU, donde las operaciones recurrentes y de estado (SSM) presentan un perfil de memoria mas favorable que la atencion completa. La normalizacion de residuos hiperesferica OlalaGeodesicNorm es una innovacion propia del autor orientada a estabilizar el flujo residual en redes hibridas profundas.

El ajuste parte de Olala-v1.0-mini-7A1B-SFT y aplica, segun la model card, DoRA con guarda KL y DPO (version v2.1), seguido de una cuantizacion asimetrica ascendente (UpwardAsymQ / SAMI) de precision mixta. La model card menciona validacion por puertas (Gate 0-4) con 0 tensores NaN/Inf y 0 violaciones de nivel de cuantizacion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni los hiperparametros de DPO. Los scripts de modificacion de pesos, los datasets de sondas contrastivas y los pipelines de entrenamiento son propietarios de TSV Consulting SRL.

## Capacidades

- Generacion de texto conversacional en siete idiomas (rumano, ingles, frances, aleman, espanol, italiano y chino).
- Razonamiento estructurado en canales separados (`analysis`, `final`, `tools`) mediante delimitadores nativos expuestos con `--special`.
- Tool calling y function calling mediante etiquetas XML `<toolcalls>`, con enrutamiento de intenciones en JSON.
- Orquestacion de infraestructura: gestion del ciclo de vida de LLM especialistas bajo demanda, ejecucion aislada en contenedores, llamadas paralelas y recuperacion de errores.
- Razonamiento multi-paso y soporte de agentes, segun los tags y la model card.
- Capacidad multilingue con enfasis en rumano.
- No se documentan capacidades de vision, audio ni modo thinking explicito mas alla del canal `analysis`.

## Casos de uso

- Orquestacion de agentes en CPU: el modelo puede actuar como controlador que decide que LLM especialista invocar y lanza llamadas `<toolcalls>` en JSON, ejecutandose con 0 MiB de VRAM y dejando la GPU libre para el modelo especialista.
- Enrutamiento de intenciones en pipelines de automatizacion: con tool calling estructurado y salida en canales separados, se puede integrar como capa de decision previa a servicios externos (APIs, bases de datos, contenedores).
- Asistente conversacional multilingue en entornos con recursos limitados: soporta ro, en, fr, de, es, it y zh, y puede desplegarse en servidores sin GPU mediante llama.cpp con `-ngl 0`.
- Evaluacion e investigacion de arquitecturas hibridas Mamba-3 + atencion: el checkpoint sirve como referencia reproducible para estudiar deriva recurrente, conmutacion de idioma y comportamiento MoE en contextos de hasta 16K tokens.
- Servicio local con multiples slots: la configuracion de ejemplo con `-np 4` y 16.384 tokens totales permite atender cuatro conversaciones concurrentes de 4.096 tokens cada una en un servidor Xeon o desktop.
- Generacion de codigo asistida con llamadas a herramientas: el canal `tools` y el soporte de function calling permiten integrar el modelo en flujos de CI/CD o scripts de automatizacion que invocan comandos o APIs.
- Benchmarking de cuantizacion asimetrica: util para comparar UpwardAsymQ (8,349 BPW) frente a cuantizaciones GGUF convencionales en terminos de precision y velocidad en CPU.

## Benchmarks y rendimiento

La model card reporta resultados de un benchmark interno de 24 prompts multidominio, no de benchmarks publicos estandar:

| Metrica | Antes (base) | Despues (SAMI v2.1 AsymQ) | Cambio |
|---|---|---|---|
| Aciertos en benchmark de 24 prompts | 12/24 | 21/24 | +75% |
| Desbordamientos de razonamiento a 1024 tokens | 10/24 | 0/24 | Eliminados |
| Longitud media de generacion | 795,9 tokens | 214,3 tokens | -73,1% |
| Velocidad de generacion (CPU, por slot) | no disponible | 15,0-19,8 tok/s | no disponible |
| Velocidad de evaluacion de prompt | no disponible | 129-135 tok/s | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card documenta 3/24 fallos en el benchmark interno, incluyendo confirmaciones en lenguaje natural en lugar de XML `<toolcalls>` en prompts de finalizacion en pasado.

## Requisitos de hardware

- VRAM estimada: 0 MiB con `-ngl 0` (ejecucion 100% en CPU); el peso GGUF ocupa 6,58 GiB y la model card indica ~7,4 GB de RAM de host incluyendo cache KV/SSM de 16K.
- GPU recomendadas: no aplica en el modo CPU documentado; el modelo esta pensado para liberar la GPU para otros modelos. No se documenta despliegue en GPU.
- Cabe en consumer GPU: no se documenta; el checkpoint esta disenado para CPU. En teoria, 6,58 GiB cabria en GPUs consumer de 8 GB o mas, pero requiere un build de llama.cpp con soporte de arquitectura `olala` y no hay datos de rendimiento en GPU.
- Opciones de despliegue: llama.cpp (build con soporte `olala`, p. ej. OVHai-LLM/llama.cpp), llama-server con API compatible con OpenAI; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 15,0-19,8 tok/s por slot en generacion y 129-135 tok/s en evaluacion de prompt, con `-t 10` hilos por slot y 4 slots paralelos, segun la model card.
- Configuracion recomendada: `-fa 1 -ctk q8_0 -ctv q8_0 -c 16384 -np 4 --special`, con `-t` ajustado al numero de nucleos fisicos o topologia NUMA.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo no tiene equivalentes directos documentados con la misma combinacion de Mamba-3 MIMO, atencion Differential-TPA, MoE de 256 expertos y cuantizacion UpwardAsymQ.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Olala-v1.0-mini-7A1B-SAMI-AsymQ | 6,77B (~1B activos) | 16K en config. de ejemplo | Apache 2.0 | Hugging Face, llama.cpp | Cuantizacion CPU-first, experimental |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint experimental de investigacion: el autor lo declara no certificado para produccion empresarial.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; el benchmark interno de 24 prompts es de alcance reducido.
- Fallos documentados: 3/24 fallos en el benchmark interno, incluyendo respuestas en lenguaje natural en lugar de XML `<toolcalls>` en prompts de finalizacion en pasado.
- Deriva recurrente de Mamba-3 y conmutacion de idioma en contextos largos: el autor solicita reportes reproducibles en Discussions.
- Compatibilidad restringida: requiere un build de llama.cpp con soporte de la arquitectura `olala`; los builds estandar pueden no cargar el modelo.
- Sesgos: no se documentan sesgos especificos, pero el entrenamiento esta sesgado hacia el rumano como idioma principal.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los scripts de entrenamiento, datasets de sondas y pipelines son propietarios de TSV Consulting SRL y no se distribuyen.
- El widget de compatibilidad de hardware de Hugging Face asume residencia en GPU por defecto y puede mostrar informacion enganosa para este checkpoint, que esta disenado para CPU.
- No se documentan datos de entrenamiento (tokens, composicion del dataset), lo que dificulta evaluar cobertura y sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MIThridate/Olala-v1.0-mini-7A1B-SAMI-AsymQ
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B-SFT
- Repositorio GitHub del proyecto: https://github.com/MIThriade/sami-olala
- Build de llama.cpp con soporte `olala`: https://github.com/OVHai-LLM/llama.cpp
- Sitio del autor (TSV Consulting SRL): https://tsvconsulting.online/
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
