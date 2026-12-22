# HyperionGrayAI/cybermodels-linux-kernel-sec

## Resumen

HyperionGrayAI/cybermodels-linux-kernel-sec (v0.4) es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen/Qwen3-Coder-Next, desarrollado por Hyperion Gray dentro de su familia de "cybermodels" orientada a seguridad defensiva. El adaptador especializa al modelo base en internals del kernel de Linux (gestión de memoria, llamadas al sistema, interrupciones, cgroups, primitivas de sincronización) y en endurecimiento de seguridad del sistema operativo (SELinux, AppArmor, seccomp-bpf, capabilities, namespaces y auditd).

La relevancia técnica del proyecto reside en su metodo de entrenamiento: el autor declara haber usado "GPUless native averaged MeZO + pTPU VNNI", es decir, optimizacion sin GPU mediante el optimizador sin gradientes MeZO (zeroth-order) con adaptacion dispersa de rango 8 en `lm_head`, junto con un indice de referencia offline SQLite FTS5 (`references.sqlite`) para recuperacion aumentada. El adaptador se publica con licencia Apache 2.0, en ingles, y con el modelo base Qwen/Qwen3-Coder-Next.

El repo ocupa 0.0 GB segun Hugging Face, es coherente con un adaptador LoRA pequeno mas un indice de referencias, y tiene un volumen de descargas muy bajo (8 descargas, 0 likes), lo que sugiere un proyecto experimental o de investigacion mas que un modelo de uso extendido en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3-Coder-Next; adaptacion dispersa de rango 8 en `lm_head` |
| Parametros totales | no disponible (adaptador LoRA; los parametros del modelo base no se detallan en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors` + `adapter_config.json`), mas `references.sqlite` y `release.json` |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA sobre Qwen/Qwen3-Coder-Next, con rango 8 y adaptacion dispersa aplicada a la capa `lm_head`. El autor describe el entrenamiento como "GPUless native averaged MeZO + pTPU VNNI": MeZO es un optimizador de orden cero que estima gradientes mediante perturbaciones direccionales y no requiere almacenar estados de gradiente, lo que permite entrenar sin GPU dedicada; "pTPU VNNI" hace referencia al uso de instrucciones VNNI (Vector Neural Network Instructions) en CPU para acelerar las operaciones matriciales del adaptador. El autor afirma que la evaluacion se realizo con "zero passage leakage between train and held-out splits", es decir, sin solapamiento de pasajes entre los conjuntos de entrenamiento y evaluacion.

El alcance tematico declarado es exclusivamente defensivo: internals del kernel de Linux y endurecimiento de seguridad del sistema operativo. El adaptador se acompana de un indice SQLite FTS5 (`references.sqlite`) que actua como base de conocimiento offline para recuperacion de pasajes relevantes en tiempo de inferencia, lo que conforma un esquema RAG (retrieval-augmented generation) local sin dependencia de servicios externos.

## Capacidades

- Generacion de texto tecnico en ingles sobre internals del kernel de Linux: gestion de memoria, llamadas al sistema, interrupciones, cgroups y primitivas de sincronizacion.
- Conocimiento de endurecimiento de seguridad del sistema operativo: SELinux, AppArmor, seccomp-bpf, capabilities, namespaces y auditd.
- Soporte de recuperacion aumentada mediante el indice SQLite FTS5 incluido (`references.sqlite`), que el autor documenta como parte del flujo de evaluacion (`test-rag`).
- Capacidades heredadas del modelo base Qwen/Qwen3-Coder-Next: generacion de codigo y razonamiento tecnico (no detalladas de forma especifica en la informacion proporcionada).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia en auditoria de configuracion de seguridad del kernel: el adaptador puede responder preguntas sobre politicas de SELinux, perfiles de AppArmor y reglas de seccomp-bpf, apoyandose en el indice FTS5 para recuperar pasajes de referencia y reducir alucinaciones en un dominio donde la precision es critica.
- Revision de codigo de modulos del kernel: el modelo base Qwen3-Coder-Next aporta generacion de codigo en C y el adaptador anade conocimiento de primitivas de sincronizacion, cgroups y llamadas al sistema, util para revisar parches o detectar malas practicas de gestion de memoria.
- Generacion de documentacion tecnica de endurecimiento: producir guias internas sobre capabilities, namespaces y auditd a partir de la base de conocimiento incluida, con trazabilidad hacia los pasajes recuperados del indice SQLite.
- Formacion y concienciacion en seguridad defensiva: servir como asistente de consulta para equipos de sistemas que necesitan respuestas rapidas sobre mecanismos de aislamiento y control de acceso en Linux sin depender de servicios en la nube.
- Triaje de alertas de auditd: interpretar eventos de auditoria y sugerir reglas de auditd o ajustes de politica relevantes, usando el contexto recuperado del indice de referencias.
- Despliegue en entornos sin GPU: al haberse entrenado con MeZO y pTPU VNNI, el proyecto esta orientado a escenarios con recursos de computo limitados; el adaptador puede cargarse sobre el modelo base en infraestructura CPU o en GPUs de gama baja, aunque el rendimiento de inferencia dependera del modelo base.
- Investigacion sobre entrenamiento sin GPU: el adaptador y su `release.json` de procedencia sirven como caso de estudio reproducible para evaluar MeZO y adaptacion dispersa de `lm_head` en tareas de dominio especializado.

## Benchmarks y rendimiento

El autor publica una evaluacion held-out con dos condiciones (sin recuperacion y con recuperacion FTS5). Los datos son los siguientes:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Question only (`test-closed`) | 2296 | 38.94% | 39.02% | 3.258 | 3.278 |
| With FTS5 retrieval (`test-rag`) | 3014 | 89.05% | 90.84% | 0.565 | 0.494 |

Observaciones: sin recuperacion, el adaptador LoRA mejora marginalmente el Top-1 (39.02% frente a 38.94%) pero empeora ligeramente la NLL (3.278 frente a 3.258). Con recuperacion FTS5, el Top-1 sube a 90.84% (frente a 89.05% del base) y la NLL baja a 0.494 (frente a 0.565). La mayor parte de la mejora en la condicion `test-rag` proviene de la recuperacion, no del adaptador en si. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen/Qwen3-Coder-Next y de la cuantizacion elegida, datos no detallados en la model card.
- GPU recomendadas: no disponible. El entrenamiento se declara "GPUless" (MeZO + pTPU VNNI), pero no se especifican requisitos de inferencia.
- Cabe en GPU de consumo: no disponible; depende del modelo base.
- Opciones de despliegue: el adaptador es PEFT (`adapter_model.safetensors` + `adapter_config.json`), por lo que puede cargarse con la libreria `peft` sobre el modelo base. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar este adaptador con alternativas de la misma categoria. Se indica "no disponible".

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-linux-kernel-sec | no disponible (LoRA sobre Qwen/Qwen3-Coder-Next) | no disponible | Top-1 90.84% con RAG FTS5 (evaluacion propia) | apache-2.0 | Hugging Face |
| Alternativas de seguridad defensiva / kernel Linux | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Volumen de uso muy bajo (8 descargas, 0 likes) y fecha de creacion reciente (2026-12-22), lo que indica un proyecto experimental sin validacion externa.
- La evaluacion publicada es propia y de alcance reducido (2296 y 3014 tokens en los conjuntos de test), por lo que no permite extrapolar rendimiento a otros dominios ni a preguntas fuera del alcance tematico.
- En la condicion sin recuperacion (`test-closed`), el adaptador no mejora de forma sustancial al modelo base y empeora la NLL; el beneficio real depende de usar el indice FTS5 incluido.
- El adaptador esta restringido al ingles; no se documenta soporte multilingue.
- El alcance declarado es estrictamente defensivo y de ingenieria de sistemas; no se documenta comportamiento fuera de ese dominio y no debe asumirse generalizacion.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de tasas de alucinacion; el uso de RAG con `references.sqlite` mitiga pero no elimina el riesgo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse tambien los terminos del modelo base Qwen/Qwen3-Coder-Next, que no se detallan en la informacion proporcionada.
- No se documentan requisitos de hardware, latencia ni compatibilidad con motores de inferencia habituales, lo que dificulta planificar un despliegue en produccion.
- El repo ocupa 0.0 GB segun Hugging Face; conviene verificar el contenido real antes de asumir que todos los artefactos citados (`references.sqlite`, `eval/scores.json`, `release.json`) estan efectivamente presentes.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/HyperionGrayAI/cybermodels-linux-kernel-sec
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset de la version v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
