# ggufvault/molmoweb2_2B-i1-GGUF

## Resumen
`ggufvault/molmoweb2_2B-i1-GGUF` es una version cuantizada en formato GGUF del modelo `allenai/molmoweb2_2B`, desarrollado por el Allen Institute for AI (Ai2) sobre la arquitectura `Qwen3_5ForConditionalGeneration` (linaje Qwen3.5-2B). El modelo esta especializado en agentes web y automatizacion de navegador: recibe capturas de pantalla y texto para producir acciones, grounding de coordenadas y razonamiento de varios pasos orientado a computer-use. La cuantizacion la realiza el usuario ggufvault con `llama.cpp` y metodos iMatrix (`IQ4_NL`, `IQ4_XS`), con un perfil protegido para el proyector multimodal (`mmproj`).

Con 2,21 B de parametros y un repo de 2,7 GB, esta pensado para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, lo que lo hace relevante para equipos que quieren ejecutar un agente web multimodal en hardware de consumo sin depender de APIs cerradas. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer multimodal, linaje Qwen3.5-2B) |
| Parametros totales | 2,21 B (1.881.825.088 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en repo separado |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con `mmproj` para la parte visual) |

## Arquitectura y entrenamiento
El modelo base `allenai/molmoweb2_2B` deriva de `Qwen/Qwen3.5-2B` y usa la clase `Qwen3_5ForConditionalGeneration`, es decir, un transformer multimodal con proyector de vision separado (`mmproj`) que procesa imagenes junto con texto. El entrenamiento se realizo sobre los datasets `allenai/MolmoWebMix2`, `MolmoWebMix2-VQA` y `MolmoWebMix2-Grounding`, orientados a tareas de navegador, VQA y grounding de coordenadas. La model card del modelo base documenta tres fases (Stage 1 SFT, Stage 2 SFT y RL), con mejoras marcadas en la tasa de rechazo segura (WebTailBench-Refusals) tras el Stage 2 SFT.

La cuantizacion de ggufvault emplea iMatrix con corpus de calibracion `vlm_multimodal` (mezcla de OCR/GUI/Chart probes, Bartowski v5 y `teknium/OpenHermes-2.5`) y un perfil tensor-protegido `vlm_mmproj_sota`, pensado para preservar la calidad del proyector visual en tareas de OCR, analisis de graficos y grounding de coordenadas. El chat template es ChatML estilo Qwen, compatible con `--jinja`.

## Capacidades
- Generacion de texto y razonamiento multimodal imagen-texto.
- Comprension de capturas de pantalla, OCR y analisis de graficos.
- Grounding de coordenadas sobre imagenes (localizacion de elementos UI).
- Automatizacion de navegador y computer-use (acciones sobre paginas web).
- Razonamiento de varios pasos orientado a agentes web.
- Soporte de conversacion multi-turno con plantilla ChatML.
- Capacidad de modo thinking segun la plantilla heredada de Qwen (etiquetas think).
- Soporte de tool calling / function calling: no disponible explicitamente en la informacion.
- Capacidades multilingues: limitadas a ingles (`en`).

## Casos de uso
- Automatizacion de navegador en local: el modelo puede recibir capturas de pantalla de una pagina y devolver acciones (click, scroll, rellenar formularios) con coordenadas, util para tareas repetitivas de back-office sin enviar datos a APIs externas.
- Agente web para investigacion: extraccion de datos de paginas con estructura variable mediante grounding visual, aprovechando la ventana multimodal para interpretar layouts no estandarizados.
- Rellenado de formularios y QA de sitios: el modelo identifica campos y botones por su representacion visual, lo que evita depender de selectores CSS fragiles.
- Analisis de graficos y dashboards: interpretacion de charts y tablas en imagenes para generar resumenes o extraer series numericas.
- OCR estructurado: lectura de documentos escaneados o capturas con layout complejo, devolviendo texto y estructura.
- Pruebas de regresion de UI: el agente puede recorrer flujos de una aplicacion web y verificar visualmente el estado esperado en cada paso.
- Prototipado de asistentes de escritorio: integracion en Ollama o LM Studio para un asistente local que opera sobre la pantalla del usuario.

## Benchmarks y rendimiento
Los datos de la model card corresponden al modelo base `allenai/molmoweb2_2B` antes de la cuantizacion; no se han publicado resultados especificos de la version GGUF.

| Modelo | Tamano | WebVoyager | Online-Mind2Web (GPT-6 Luna) | DeepShop | WebTailBench2 (process) | WebTailBench2 (outcome) | Odysseys (rubric avg) | Odysseys (perfect) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-2B | 2B | 29,7 | 10,3 | 17,3 | 4,6 | 0,8 | 5,5 | 0,0 |
| Fara-7B | 7B | 73,5 | -- | 26,6 | 48,8 | 24,1 | -- | -- |
| GUI-Owl-1.5 | 8B | 78,1 | -- | -- | -- | -- | -- | -- |
| Fara1.5-4B | 4B | 80,8 | 46,9 | 49,1 | 60,3 | 27,4 | 54,1 | 24,7 |
| GLM-5.3-Flash (SFT Teacher) | 320B | 95,4 | 70,7 | 69,1 | 70,5 | 47,3 | 74,4 | 39,2 |

| Modelo | WebTailBench-Refusals (refusal rate) | SafeArena (Normalized Safety Score) |
|---|---:|---:|
| MolmoWeb2-2B (Stage 1 SFT) | 6,3 | -- |
| MolmoWeb2-2B (Stage 2 SFT) | 96,7 | -- |
| MolmoWeb2-2B (RL) | 93,4 | -- |
| MolmoWeb2-4B (RL) | 94,6 | 28,8 |
| MolmoWeb2-9B (RL) | 88,9 | 32,4 |
| MolmoWeb2-27B (RL) | 95,5 | 58,2 |

## Requisitos de hardware
- VRAM estimada para inferencia: el repo ocupa 2,7 GB en disco; con cuantizacion IQ4_NL/IQ4_XS el peso ronda 1,3-1,5 GB, mas el `mmproj` y el contexto KV (no cuantificado en la informacion).
- GPU recomendadas: cualquier GPU consumer con 4-6 GB de VRAM es suficiente para el modelo de texto; el proyector visual anade algo de memoria, por lo que 6-8 GB es un margen comodo.
- Cabe en GPU consumer: si, en tarjetas tipo RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas en la model card).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WebVoyager | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| molmoweb2_2B (este, GGUF) | 2,21 B | no disponible | 29,7 (base Qwen3.5-2B) | Apache 2.0 | GGUF en HF |
| Fara1.5-4B | 4 B | no disponible | 80,8 | no disponible | pesos abiertos |
| Fara-7B | 7 B | no disponible | 73,5 | no disponible | pesos abiertos |
| GUI-Owl-1.5 | 8 B | no disponible | 78,1 | no disponible | pesos abiertos |
| Qwen3.5-2B (base) | 2 B | no disponible | 29,7 | Apache 2.0 | HF |

El modelo de 2 B es el mas ligero de la comparativa y el mas facil de ejecutar en local, pero queda muy por debajo de Fara1.5-4B o GUI-Owl-1.5 en tareas de agente web; la ventaja esta en el coste de despliegue y en la licencia permisiva.

## Limitaciones y advertencias
- Solo soporta ingles (`en`); no hay evidencia de capacidades multilingues.
- La longitud de contexto no se declara en la informacion disponible; conviene validarla antes de tareas con muchas capturas.
- La cuantizacion IQ4_NL/IQ4_XS introduce perdida de precision respecto al modelo base; el perfil `vlm_mmproj_sota` mitiga el impacto en el proyector visual, pero no lo elimina.
- El modelo base muestra tasas de exito bajas en tareas de agente web (WebVoyager 29,7 en la referencia Qwen3.5-2B), por lo que no es adecuado para automatizacion autonoma sin supervision.
- Riesgo de alucinacion en grounding de coordenadas sobre interfaces no vistas durante el entrenamiento.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.
- La model card no documenta sesgos especificos; se recomienda evaluar en el dominio concreto antes de produccion.
- El chat template depende de `--jinja` en llama.cpp para funcionar correctamente.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/molmoweb2_2B-i1-GGUF
- Modelo base: https://huggingface.co/allenai/molmoweb2_2B
- Linea upstream Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Repo de cuantizaciones estandar: https://huggingface.co/ggufvault/molmoweb2_2B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets: https://huggingface.co/datasets/allenai/MolmoWebMix2, https://huggingface.co/datasets/allenai/MolmoWebMix2-VQA, https://huggingface.co/datasets/allenai/MolmoWebMix2-Grounding
