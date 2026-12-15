# kennuardo/Qwen4-35B-A3B-NVFP4-Strata-GGUF

## Resumen

Qwen4-35B-A3B-NVFP4-Strata-GGUF es una conversión no oficial a GGUF del modelo Qwen4-35B-A3B (arquitectura MoE, 35.037.668.480 parámetros totales) en formato NVFP4, publicada por el usuario kennuardo para el motor de inferencia Strata. Parte del checkpoint NVFP4 de RadixArk, que a su vez deriva del Qwen4-35B-A3B de Qwen, y reempaqueta los expertos enrutados en NVFP4 sin pérdida junto con el resto de capas en Q8_0 y BF16, además de incluir el proyector de visión, la tabla PLE y una capa de borrador MTP para decodificación especulativa.

El autor lo describe explícitamente como un "placeholder" de aficionados, no afiliado a Strata, Qwen, RadixArk ni NVIDIA, y señala que la conversión, las pruebas y la model card fueron realizadas por un agente de IA (Claude Opus 5.5). Es relevante porque permite ejecutar Qwen4-35B-A3B con cuantización NVFP4 en Strata desde terminal, algo que las builds oficiales de Strata (`.strata`) y los GGUF de Unsloth no cubrían en el momento de la publicación. El repositorio ocupa 35,9 GB y la descarga completa ronda los 35 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), 40 bloques, arquitectura `qwen4exp` en GGUF; incluye atención, GDN, expertos compartidos y proyector de visión |
| Parametros totales | 35.037.668.480 |
| Parametros activos | no disponible (el nombre indica A3B, pero no se detalla en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, grupos de 16), Q8_0 (atención, GDN, expertos compartidos, embedding, salida), BF16 (routers, hyper-connection, indexer, proyector de visión), IQ4_NL (tabla PLE), Q8_0 para la capa MTP |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con archivos auxiliares: tabla PLE en GGUF, proyector de visión en GGUF, perfil de expertos `.bin`, tokenizer y configuraciones) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos con 40 bloques. Esta conversión no entrena nada: reempaqueta el checkpoint NVFP4 de RadixArk (generado con NVIDIA ModelOpt, con expertos enrutados en NVFP4 en grupos de 16, el resto en BF16 y la tabla PLE en FP8) a un GGUF compatible con la ruta NVFP4 existente de Strata. Los expertos enrutados son un reempaquetado sin pérdida de los pesos FP4 originales, reorganizados en el bloque `block_nvfp4` de ggml con cada `weight_scale_2` como tensor `.scale` F32 independiente. Atención, GDN, expertos compartidos, embedding y salida se recuantizan a Q8_0 desde BF16; routers, hyper-connection e indexer se mantienen en BF16.

Incluye una capa de predicción multi-token (MTP) en `mtp/Qwen4-35B-A3B-MTP-Q8_0.gguf` (0,96 GB) con los 31 tensores `mtp.*` empaquetados con `tools/mtp_pack.py` de Strata, actualizada el 2026-12-08 con los pesos MTP que Qwen relanzó el 2026-12-07. La tabla PLE n-gram (IQ4_NL, 11,5 GB) se toma sin cambios de la release oficial `strata-engine/Qwen4-35B-A3B-Strata`. El proyector de visión (`mmproj`, 0,9 GB) se convierte desde la torre BF16 del checkpoint de RadixArk. No se dispone de datos sobre el dataset de entrenamiento, número de tokens, RLHF/DPO ni innovaciones de entrenamiento del modelo base.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Razonamiento y matemáticas: capacidades propias del modelo base Qwen4-35B-A3B, no detalladas en la información disponible.
- Generación de código: no detallada en la información disponible.
- Visión: incluye proyector de imágenes (`mmproj-Qwen4-35B-A3B-BF16.gguf`) para entrada de imágenes.
- Decodificación especulativa mediante capa MTP: en una RTX 5070 Ti, el decode pasó de 212-216 a unos 221 tok/s (+2,5 a 4,5 %) tras actualizar los pesos MTP; la tasa de borradores aceptados bajó del 76 % al 71 %.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPU NVIDIA de consumo: el build está pensado para ejecutarse en Strata desde terminal con CUDA (probado en Linux con arquitectura 120, RTX 50 series), lo que permite usar un MoE de 35B en un equipo doméstico con cuantización NVFP4.
- Decodificación especulativa de alto rendimiento: la capa MTP incluida acelera el decode un 2,5-4,5 % en RTX 5070 Ti (unos 221 tok/s), útil en aplicaciones interactivas donde la latencia por token es crítica.
- Procesamiento de imágenes con modelo de lenguaje: el proyector de visión BF16 permite tareas de descripción de imágenes, VQA o extracción de información de capturas y documentos escaneados.
- Experimentación e investigación con cuantización NVFP4: sirve como referencia reproducible para estudiar el impacto de NVFP4 en expertos enrutados frente a BF16, aunque el autor advierte que no midió la divergencia respecto al modelo BF16.
- Integración en pipelines de evaluación de motores de inferencia: el repositorio incluye `conversion-manifest.json`, `SHA256SUMS` y configuraciones de ejecución, lo que facilita reproducir la conversión y comparar el rendimiento de Strata frente a otras rutas (llama.cpp, vLLM).
- Prototipado de asistentes conversacionales en local: el modelo está etiquetado como conversacional y es compatible con endpoints, por lo que puede exponerse mediante el servidor de Strata (`terminal/serve/server.py`) para pruebas de chatbot en red local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento medido por el autor es el throughput de decode en una RTX 5070 Ti: 212-216 tok/s con la capa MTP anterior y unos 221 tok/s con la actualización del 2026-12-08, con una tasa de borradores aceptados que pasó del 76 % al 71 %. No se reportan MMLU, HumanEval, GSM8K ni comparaciones con el modelo BF16.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo GGUF ocupa 21,5 GB, la tabla PLE 11,5 GB, la capa MTP 0,96 GB y el proyector de visión 0,9 GB, lo que sugiere del orden de 35 GB de pesos en total más overhead de ejecución.
- GPU recomendadas: el autor probó en una RTX 5070 Ti (arquitectura CUDA 120, RTX 50 series) y compila con `-DCMAKE_CUDA_ARCHITECTURES=120`; no se indican otras GPU validadas.
- GPU de consumo: sí cabe en GPU de consumo de gama alta con 16 GB o más solo si se separan los archivos auxiliares; el conjunto completo (modelo + PLE + MTP + visión) supera los 32 GB, por lo que en tarjetas de 16 GB no cabría todo a la vez. No se detalla el reparto exacto de memoria.
- Opciones de despliegue: motor Strata 0.2.27/0.2.28 desde terminal (no funciona en la app de Strata, que solo acepta archivos `.strata`). No se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles con este build.
- Latencia y throughput: unos 221 tok/s de decode en RTX 5070 Ti con la capa MTP actualizada; no se reporta latencia de prefill ni throughput con lotes.
- Almacenamiento: descarga de unos 35 GB y unos 19 GB adicionales en disco para el pack del motor que se construye en el paso 2.
- Sistema operativo: probado solo en Linux; no verificado en Windows ni macOS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kennuardo/Qwen4-35B-A3B-NVFP4-Strata-GGUF | 35.037.668.480 | no disponible | GGUF (NVFP4/Q8_0/BF16) | apache-2.0 | Build no oficial para Strata, solo terminal, Linux |
| RadixArk/Qwen4-35B-A3B-NVFP4 | no disponible | no disponible | Checkpoint ModelOpt NVFP4 | no disponible | Checkpoint de origen; expertos NVFP4, PLE FP8 |
| strata-engine/Qwen4-35B-A3B-Strata | no disponible | no disponible | `.strata` (Compact/Balanced/Ultra) | no disponible | Build oficial de Strata; no usa NVFP4 para este modelo |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | Modelo base original de Qwen |
| GGUFs de Unsloth para Qwen4-35B-A3B | no disponible | no disponible | GGUF | no disponible | Mencionados como alternativa en Strata; sin datos de cuantización NVFP4 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Build no oficial y sin soporte: el autor lo califica de "placeholder" de aficionados, no afiliado a Strata, Qwen, RadixArk ni NVIDIA, y recomienda usar la build oficial cuando exista.
- No funciona en la app de Strata: solo se ejecuta desde terminal y únicamente en Linux (no probado en Windows ni macOS).
- Divergencia no medida: el autor no midió la divergencia de calidad respecto al modelo BF16, por lo que no hay garantía cuantitativa de fidelidad.
- Proceso de configuración manual: requiere compilar Strata con geometría `q4_lite`, empaquetar el modelo con `iq_pack.py`, construir el runtime MTP y editar configuraciones con rutas propias.
- Licencia apache-2.0: permisiva para uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo conversacional de gran tamaño, se aplican los riesgos habituales de generación de texto.
- Idiomas y contexto: no se especifican idiomas soportados ni longitud de contexto, lo que dificulta planificar despliegues multilingües o de contexto largo.
- Capa MTP: solo borrador de tokens; el modelo verifica cada token propuesto, pero la tasa de aceptación bajó al 71 % con la actualización, lo que reduce la ganancia efectiva de la decodificación especulativa.
- Generado por IA: la conversión, las pruebas y la model card fueron producidas por un agente de IA, lo que añade un riesgo de errores no detectados por revisión humana.
- Consumo de disco: 35 GB de descarga más 19 GB del pack del motor, lo que puede ser problemático en equipos con almacenamiento limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kennuardo/Qwen4-35B-A3B-NVFP4-Strata-GGUF
- Modelo base RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build oficial de Strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Motor Strata (GitHub): https://github.com/Niko1221/Strata
