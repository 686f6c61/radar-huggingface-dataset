# HyperionGrayAI/cybermodels-windows-defense-internals-2.4t

## Resumen

HyperionGrayAI/cybermodels-windows-defense-internals-2.4t (v0.4) es un adaptador LoRA de tipo PEFT especializado en seguridad defensiva y arquitectura interna de Windows, desarrollado por Hyperion Gray sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`. El adaptador cubre temas concretos como el Security Reference Monitor, tokens, ACL y MIC, Credential Guard, VBS/HVCI, WDAC, PPL, ETW-Ti y arquitectura defensiva de drivers y kernel de Windows.

El entrenamiento se realizó con una técnica denominada GPUless native averaged MeZO + pTPU VNNI, con adaptación rank-8 sparse en `lm_head` y sin fuga de pasajes entre los splits de entrenamiento y evaluación. El repositorio incluye el adaptador, un índice offline SQLite FTS5 de referencias y los resultados exactos de evaluación held-out, lo que permite reproducir el pipeline de recuperación y verificar las métricas.

Su relevancia radica en que ofrece un especialista de dominio acotado, con licencia Apache 2.0 y métricas verificables de evaluación con y sin recuperación, orientado a sistemas de conocimiento técnico defensivo en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`; adaptación rank-8 sparse en `lm_head` |
| Parametros totales | No disponible (el repositorio contiene solo el adaptador; el tamaño del repo es 0.0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 con adaptación sparse en la capa `lm_head`, cargado mediante la librería PEFT sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`. La arquitectura subyacente del modelo base no se detalla en la información disponible.

El entrenamiento emplea una técnica descrita por el autor como GPUless native averaged MeZO (optimización zero-order sin memoria de gradientes) combinada con pTPU VNNI. El autor indica que no existe fuga de pasajes entre el conjunto de entrenamiento y los splits held-out, lo que respalda la validez de las métricas de evaluación publicadas. El repositorio incluye además un índice de referencias offline en SQLite FTS5 (`references.sqlite`) y ficheros de procedencia (`release.json`) y de puntuaciones (`eval/scores.json`).

## Capacidades

- Generación de texto en inglés sobre conocimiento técnico de seguridad defensiva de Windows.
- Cobertura temática específica: Security Reference Monitor, tokens, ACL y MIC, Credential Guard, VBS/HVCI, WDAC, PPL, ETW-Ti y arquitectura defensiva de drivers y kernel.
- Integración con recuperación aumentada mediante el índice FTS5 incluido (modo RAG), con mejora sustancial de precisión top-1 frente al modo sin recuperación.
- Especialización de dominio acotada: el autor la describe como estrictamente defensiva y de ingeniería de sistemas.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente de consulta técnica interna para equipos de seguridad: el adaptador responde preguntas sobre configuración de Credential Guard, VBS/HVCI o WDAC apoyándose en el índice FTS5 incluido para fundamentar las respuestas en referencias.
- Revisión de políticas de control de aplicaciones: se usaría para explicar y contrastar reglas WDAC, PPL y ACL/MIC en procesos de auditoría o diseño de políticas.
- Documentación y formación de analistas SOC: generación de explicaciones sobre ETW-Ti y mecanismos de telemetría defensiva en inglés para materiales internos.
- Soporte a ingeniería de drivers defensivos: consulta sobre arquitectura de kernel y prácticas de endurecimiento, con recuperación de referencias para reducir alucinaciones.
- Pipeline de evaluación de especialistas de dominio: el repositorio incluye `eval/scores.json` y el índice de referencias, por lo que sirve como base reproducible para comparar adaptadores LoRA en tareas de conocimiento técnico.
- Base para adaptadores derivados: al ser un adaptador PEFT de rango 8 sobre un modelo base concreto, puede combinarse o servir de punto de partida para especializaciones adicionales en el mismo dominio.

## Benchmarks y rendimiento

Evaluación held-out publicada por el autor (sin fuga de pasajes entre entrenamiento y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 1496 | 47.19% | 48.60% | 2.721 | 2.584 |
| Con recuperacion FTS5 (`test-rag`) | 2388 | 94.22% | 95.18% | 0.511 | 0.311 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base `hyperiongray/qwennifer-flash-2.4t`, cuyas especificaciones no se detallan).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante PEFT sobre el modelo base; el autor menciona entrenamiento e inferencia en modo GPUless (pTPU), pero no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada; los datos de arquitectura y parámetros del modelo base tampoco están disponibles, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Idioma único: solo inglés; no se documenta soporte multilingüe.
- Dominio muy acotado: el adaptador está entrenado exclusivamente para seguridad defensiva y arquitectura de Windows; fuera de ese ámbito su utilidad puede degradarse.
- Riesgo de alucinación: aunque el modo RAG con FTS5 reduce el error (NLL 0.311 frente a 2.584 en modo cerrado), el modelo sigue siendo un generador de texto y puede producir afirmaciones incorrectas si no se acompaña de recuperación.
- Rendimiento sin recuperación limitado: la precisión top-1 en modo cerrado es de 48.60%, insuficiente para uso autónomo sin el índice de referencias.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base tiene su propia licencia que debe verificarse antes de desplegar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, y tamaño de repo 0.0 GB: conviene verificar que los artefactos (adaptador, `references.sqlite`, `eval/scores.json`) estén efectivamente presentes antes de integrarlo.
- El adaptador requiere el modelo base `hyperiongray/qwennifer-flash-2.4t`, cuya disponibilidad y condiciones no se detallan en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-windows-defense-internals-2.4t
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
