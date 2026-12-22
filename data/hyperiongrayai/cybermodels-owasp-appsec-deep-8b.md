# HyperionGrayAI/cybermodels-owasp-appsec-deep-8b

## Resumen

HyperionGrayAI/cybermodels-owasp-appsec-deep-8b (v0.4) es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen/Qwen3-8B, especializado en conocimiento de seguridad defensiva y, en concreto, en la guía OWASP WSTG (Web Security Testing Guide) y en defensa de aplicaciones web. Lo desarrolla HyperionGrayAI dentro de la familia "Cybermodels" y su alcance declarado es estrictamente defensivo: autenticación, sesiones, control de acceso, remediación de inyección, SSRF y XXE, y endurecimiento de CSP/CORS.

El adaptador se ha entrenado con una metodología denominada por el autor "GPUless native averaged MeZO + pTPU VNNI", con una adaptación rank-8 dispersa sobre `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y de evaluación. Se distribuye con artefactos PEFT (`adapter_model.safetensors`, `adapter_config.json`), un índice SQLite FTS5 de referencias para recuperación offline (`references.sqlite`), los resultados de evaluación (`eval/scores.json`) y un LoRA en formato GGUF v3 para `llama.cpp`.

Su relevancia radica en que demuestra un flujo de especialización de bajo coste (sin GPU dedicada, con MeZO y adaptación dispersa de la cabeza de salida) sobre un modelo de 8B, con evaluación reproducida y trazabilidad de procedencia (`release.json`). El modelo está orientado a inglés y su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3-8B; adaptación rank-8 dispersa en `lm_head` |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; el modelo base es Qwen3-8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | No disponible (se distribuye adaptador en safetensors y LoRA en GGUF v3; no se detallan cuantizaciones del modelo fusionado) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT safetensors (`adapter_model.safetensors`), `adapter_config.json`, LoRA GGUF v3 (`adapter.gguf`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) acoplado a Qwen/Qwen3-8B. La adaptación se aplica con rango 8 y de forma dispersa sobre la capa `lm_head`, lo que reduce el número de parámetros entrenables frente a un LoRA denso convencional. El entrenamiento se realizó con la técnica declarada por el autor "GPUless native averaged MeZO + pTPU VNNI": optimización sin memoria de gradiente (MeZO) promediada, ejecutada sobre CPU con instrucciones VNNI (pTPU), sin necesidad de GPU dedicada.

El corpus de entrenamiento está vinculado al tema OWASP WSTG y a defensa de aplicaciones web, con un diseño explícito para evitar fuga de pasajes entre los splits de entrenamiento y de evaluación ("zero passage leakage"). Se incluye un índice SQLite FTS5 (`references.sqlite`) para recuperación offline, lo que permite evaluar el adaptador en modo cerrado (sin recuperación) y en modo RAG (con recuperación FTS5). No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generación de texto en inglés sobre seguridad defensiva y sistemas.
- Conocimiento profundo de OWASP WSTG: autenticación, gestión de sesiones, control de acceso, inyección, SSRF, XXE.
- Remediación y endurecimiento de aplicaciones web: cabeceras CSP, configuración CORS.
- Uso combinado con recuperación (RAG) mediante el índice FTS5 incluido (`references.sqlite`).
- Evaluación reproducible con métricas Top-1 y NLL en dos condiciones (pregunta sola y con recuperación).
- Compatibilidad con `llama.cpp` mediante el LoRA en GGUF v3.
- No se declaran capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- Revisión de código y configuración de aplicaciones web: el adaptador puede responder consultas sobre controles OWASP WSTG (por ejemplo, cómo endurecer CSP o CORS) apoyándose en el índice FTS5 para citar referencias concretas.
- Asistente interno de seguridad defensiva: integrado en un chatbot de equipo con RAG sobre la base `references.sqlite`, para resolver dudas de autenticación, sesiones y control de acceso sin salir de un entorno offline.
- Guía de remediación de vulnerabilidades: dado un hallazgo de inyección, SSRF o XXE, el modelo propone pasos de mitigación alineados con WSTG; adecuado porque su entrenamiento está acotado a defensa y no a explotación.
- Formación y concienciación: generación de explicaciones y checklists de pruebas de seguridad web para desarrolladores, con la ventaja de que el conocimiento está restringido al dominio defensivo.
- Pipeline de revisión en CI/CD: consultas automatizadas sobre configuraciones de seguridad en pull requests, usando el adaptador sobre Qwen3-8B en un servicio de inferencia local.
- Auditoría de cabeceras y políticas: análisis de respuestas HTTP y políticas CSP/CORS con recomendaciones de endurecimiento, apoyado en la recuperación FTS5 para trazabilidad de las referencias.
- Evaluación comparativa de adaptadores: el paquete incluye `eval/scores.json` y `release.json`, lo que permite reproducir y comparar el rendimiento del LoRA frente al modelo base en tareas de seguridad.

## Benchmarks y rendimiento

Evaluación held-out declarada por el autor (sin fuga de pasajes entre train y test):

| Condición | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 2014 | 40,67 % | 41,16 % | 3,616 | 3,570 |
| Con recuperación FTS5 (`test-rag`) | 2807 | 86,39 % | 87,35 % | 1,011 | 0,911 |

La mejora del adaptador sobre el modelo base es modesta en modo cerrado (0,49 puntos de Top-1) y algo mayor en NLL con recuperación (de 1,011 a 0,911). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador es un LoRA sobre Qwen3-8B; el requisito real depende del modelo base y de su cuantización, no del adaptador.
- GPU recomendadas: no disponible. El entrenamiento se describe como "GPUless" (MeZO sobre CPU con VNNI), pero no se detallan requisitos de inferencia.
- Cabe en GPU de consumo: no disponible; depende de la cuantización elegida para Qwen3-8B.
- Opciones de despliegue: `llama.cpp` (LoRA GGUF v3 incluido), PEFT con la librería `peft` de Hugging Face; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-owasp-appsec-deep-8b | Qwen/Qwen3-8B | LoRA rank-8 disperso (base 8B) | No disponible | Seguridad defensiva / OWASP WSTG | Apache 2.0 | Hugging Face (56 descargas) |
| Qwen/Qwen3-8B | — | 8B | No disponible en esta ficha | Modelo generalista | Apache 2.0 | Hugging Face |
| Otros adaptadores cybermodels de HyperionGrayAI | Qwen/Qwen3-8B | LoRA | No disponible | Otros subtemas de seguridad | Apache 2.0 | Catálogo `cybermodels-team` |

No se dispone de datos de benchmarks comparativos frente a otros adaptadores de seguridad en la información proporcionada.

## Limitaciones y advertencias

- El alcance declarado es estrictamente defensivo; no debe esperarse capacidad de explotación ni de generación de payloads ofensivos.
- Idioma limitado a inglés (`en`); el rendimiento en castellano no está evaluado.
- La mejora sobre el modelo base en modo cerrado es pequeña (40,67 % → 41,16 % Top-1); el valor real del adaptador aparece con recuperación FTS5.
- Riesgo de alucinación en detalles técnicos concretos (versiones, CVE, parámetros de configuración) no cubiertos por el corpus; conviene verificar contra las referencias del índice.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- La longitud de contexto efectiva no está documentada en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-8B tiene sus propios términos que deben revisarse.
- El adaptador requiere cargarse junto con el modelo base Qwen3-8B; no es un modelo autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-owasp-appsec-deep-8b
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
