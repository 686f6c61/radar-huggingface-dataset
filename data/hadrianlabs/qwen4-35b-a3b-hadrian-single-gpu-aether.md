# HadrianLabs/Qwen4-35B-A3B-Hadrian-Single-GPU-Aether

## Resumen
Qwen4-35B-A3B-Hadrian-Single-GPU-Aether es una cuantizacion especifica para una unica GPU de 16 GB del modelo Qwen/Qwen4-35B-A3B, desarrollada por Hadrian Labs (Nueva Zelanda). El modelo base es un transformer de tipo MoE (mixture of experts) con 35.000 millones de parametros totales y 3.000 millones activos, orientado a generacion de texto e imagen-texto-a-texto con capacidades de vision.

La relevancia principal de esta variante reside en su cuantizacion propia, denominada STQ-PAIR1 v8 (Trellis, 3,102 bpw de media), que asigna a cada experto enrutado un regimen de bits entre 2,50 y 4,00 bpw. El artefacto completo ocupa 27,38 GiB e incluye la torre de vision en BF16 embebida, con los 11,78 GiB de expertos enrutados residentes en VRAM sin derrame a RAM, lo que permite ejecutar el modelo completo en tarjetas Blackwell consumer de 16 GB (RTX 5060 Ti, 5070 Ti, 5080) con contexto verificado de 134.220 tokens.

El modelo se distribuye bajo licencia Apache-2.0, admite cinco idiomas (ingles, chino, frances, aleman y japones) y emplea el formato propietario `.aether`, gestionado por la libreria `aether`. Su orientacion a un unico consumidor de 16 GB, junto con la decodificacion especulativa `--spec 12` DFlash2, lo convierte en una alternativa practica para despliegues locales de inferencia multimodal y agentes sobre hardware asequible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con torre de vision embebida en BF16; cuantizacion Trellis STQ-PAIR1 v8 |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B |
| Longitud de contexto | 134.220 tokens verificados (NIAH multi-needle, 100 % recall, 45/45) |
| Tipos de cuantizacion | STQ-PAIR1 v8 (Trellis) a 3,102 bpw de media; regimen por experto entre 2,50 y 4,00 bpw; torre de vision en BF16 embebida |
| Idiomas soportados | en, zh, fr, de, ja |
| Licencia | apache-2.0 |
| Formato de pesos | `.aether` (libreria `aether`), 27,38 GiB totales (11,78 GiB de expertos enrutados) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token. La variante de Hadrian Labs conserva la arquitectura del modelo base y aplica una cuantizacion desarrollada especificamente para GPU Blackwell de 8.ª generacion (`sm_120`), denominada STQ-PAIR1 v8: un cuantizador Trellis de tasa mixta con algoritmo exacto de Viterbi que asigna un regimen de bits individual a cada experto enrutado, entre 2,50 y 4,00 bpw, con una media resultante de 3,102 bpw.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card unicamente documenta el artefacto de cuantizacion y sus resultados de evaluacion, no el proceso de entrenamiento del modelo base. La innovacion tecnica destacable de esta edicion es la ingenieria de memoria: los expertos enrutados residen al 100 % en una unica GPU de 16 GB sin derrame a RAM (0,0 GiB de spill), lo que habilita graficos CUDA sin esperas (zero-doorbell CUDA graphs), decodificacion especulativa DFlash2 con `--spec 12` y la torre de vision cargada de forma dinamica con 0 GiB de pesos fijos en VRAM. La cuantizacion incluye la torre de vision en BF16 embebida dentro del artefacto de 27,38 GiB.

## Capacidades
- Generacion de texto en cinco idiomas (en, zh, fr, de, ja).
- Razonamiento cientifico (GPQA Diamond) y matematico (MATH-500), con modo de pensamiento (`thinking=on`) y sin pensamiento (`thinking=off`).
- Generacion de codigo en Python y ejecucion estricta, medido en HumanEval, HumanEval+ y MBPP+.
- Seguimiento de instrucciones (IFEval) en modo estricto y laxo.
- Razonamiento de conocimiento amplio (MMLU-Pro) con modo de pensamiento activado.
- Multimodalidad imagen-texto-a-texto con torre de vision BF16 embebida y carga dinamica (`--vision dynamic`).
- Soporte de JSON estructurado y llamadas a herramientas (tool calling), con 92,50 % de accuracy reportada.
- Recuperacion de contexto largo con multiples agujas (NIAH): 100 % (45/45) hasta 134.220 tokens.
- Decodificacion especulativa DFlash2 (`--spec 12`) para acelerar la generacion.
- Modo de razonamiento activable (`thinking=on`): mejora el rendimiento en IFEval (83,36 % estricto) y MMLU-Pro (83,14 %).
- Capacidad de agentes y razonamiento multi-paso no documentada de forma explicita en la informacion disponible.

## Casos de uso
- Atencion al cliente automatizada en local: el modelo gestiona conversaciones multi-turno con un contexto de hasta 134.220 tokens, soporta cinco idiomas y su velocidad conversacional de 187,3 tok/s en una unica GPU de 16 GB permite respuestas interactivas sin infraestructura en la nube.
- Generacion de codigo en produccion: con 92,07 % en HumanEval, 87,20 % en HumanEval+ y 77,78 % en MBPP+, ademas de tool calling y salida JSON estructurada, puede integrarse en pipelines de CI/CD o asistentes de editor como generador de funciones, tests y parches, ejecutandose localmente en una RTX 5060 Ti 16 GB.
- Agente de automatizacion con llamadas a herramientas: el soporte de tool calling y JSON con 92,50 % de accuracy permite construir agentes que invocan APIs externas y devuelven respuestas estructuradas, con latencias de 291,2 tok/s en generacion de JSON estructurado.
- Analisis de documentos e imagenes (RAG multimodal y QA documental): la torre de vision embebida en BF16 permite responder preguntas sobre capturas, diagramas o paginas escaneadas, combinada con la ventana larga para procesar documentos extensos.
- Tutor o asistente cientifico y matematico: GPQA Diamond al 69,19 % y MATH-500 al 82,20 % lo hacen util para resolver problemas de fisica, quimica y matematicas en entornos educativos o de apoyo a la investigacion, especialmente con el modo de pensamiento activado.
- Analisis de codigo y revisiones refactorizadas en reposiciones on-premise: con 134K de contexto verificada y 128,6 tok/s en prosa, puede analizar ficheros y documentacion tecnica extensos sin salir de la maquina local, cumpliendo requisitos de soberania de datos.
- Despliegue de asistentes multilingues en mercados europeos y asiaticos: el soporte de en, zh, fr, de, ja con salida estructurada permite unificarlo en un mismo endpoint local para atender clientes en esos idiomas.

## Benchmarks y rendimiento
Los siguientes resultados son los declarados por el autor del modelo en la model card (campo `verified: false`); no se han verificado de forma independiente.

| Tarea / benchmark | Metrica | Valor |
|---|---|---|
| WikiText-2 Raw (test, ctx=512) | Perplexity | 7,6128 |
| GPQA Diamond | Accuracy (pass@1, thinking=off) | 69,19 % |
| HumanEval | pass@1 (ejecucion estricta, thinking=off) | 92,07 % |
| HumanEval+ (EvalPlus) | pass@1 (EvalPlus strict, thinking=off) | 87,20 % |
| MBPP+ (EvalPlus) | pass@1 (EvalPlus strict, thinking=off) | 77,78 % |
| MATH-500 | Accuracy (equivalencia SymPy, thinking=off) | 82,20 % |
| IFEval | Prompt-Level Strict Accuracy (thinking=off) | 79,67 % |
| IFEval | Prompt-Level Loose Accuracy (thinking=off) | 84,66 % |
| IFEval | Prompt-Level Strict Accuracy (thinking=on) | 83,36 % |
| IFEval | Prompt-Level Loose Accuracy (thinking=on) | 87,43 % |
| MMLU-Pro (estratificado n=700, 50/asignatura x 14, seed=42) | Accuracy (thinking=on) | 83,14 % |
| JSON y tool calling | Accuracy | 92,50 % |
| NIAH (multi-needle) | Recall | 100 % (45/45) hasta 134.220 tokens |

Rendimiento de decodificacion declarado en una unica RTX 5060 Ti 16 GB:
- 187,3 tok/s en conversacion.
- 250,1 tok/s en generacion de codigo.
- 291,2 tok/s en JSON estructurado.
- 128,6 tok/s en prosa.
- 210,6 tok/s de mediana con `thinking=on`.
- 434,1 tok/s de mediana en HumanEval y HumanEval+.

Comparativas declaradas por el autor frente a otras variantes de Hadrian Labs:
- Frente al build completo de 4 bits `Qwen4-35B-A3B-Aether`, iguala o supera en 7 de 8 benchmarks `thinking=off` (GPQA Diamond +0,50 pp; HumanEval empate; HumanEval+ +1,22 pp; MBPP+ +1,59 pp; IFEval estricto +1,48 pp y laxo +2,04 pp; JSON y tool calling empate).
- MATH-500: 82,20 % frente a 81,20 % de NVFP4 de 4 bits y 80,80 % de Compact-IQ4 GGUF; diferencia no estadisticamente significativa frente al build completo (`p = 0,184`).
- MMLU-Pro: 83,14 % (582/700, IC 95 % [80,2 %, 85,7 %]).

## Requisitos de hardware
- VRAM: el artefacto completo ocupa 27,38 GiB, con 11,78 GiB de expertos enrutados; la edicion esta disenada para residir al 100 % en una unica GPU de 16 GB sin derrame a RAM (0,0 GiB de spill), incluyendo la torre de vision en BF16 embebida.
- GPU recomendadas: una sola GPU Blackwell de 16 GB (`sm_120`), en concreto RTX 5060 Ti 16 GB, RTX 5070 Ti o RTX 5080. La cuantizacion STQ-PAIR1 v8 se desarrollo especificamente para Blackwell (`sm_120`), por lo que no hay datos de compatibilidad con Ampere, Ada o Hopper en la informacion disponible.
- Encaje en consumer GPU: si, en tarjetas consumer Blackwell de 16 GB como las anteriores.
- Opciones de despliegue: libreria `aether` (propia de Hadrian Labs), con soporte de decodificacion especulativa DFlash2 (`--spec 12`), modo de vision dinamico (`--vision dynamic`) y graficos CUDA zero-doorbell. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: 187,3 tok/s en conversacion, 250,1 tok/s en codigo, 291,2 tok/s en JSON estructurado, 128,6 tok/s en prosa, 210,6 tok/s de mediana con `thinking=on` y 434,1 tok/s de mediana en HumanEval/HumanEval+, medidos en una RTX 5060 Ti 16 GB. Se reportan 0 errores de servidor en 3.241 peticiones de evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **Qwen4-35B-A3B-Hadrian-Single-GPU-Aether** | 35B totales / 3B activos | 134.220 tokens verificados | `.aether` (STQ-PAIR1 v8, 3,102 bpw; 27,38 GiB) | 1 GPU Blackwell 16 GB | Apache-2.0 | Hugging Face (HadrianLabs) |
| Qwen4-35B-A3B-Aether (build completo Hadrian) | 35B totales / 3B activos | no disponible en la informacion | `.aether` 4 bits completo (32,81 GiB) | No indicado; requeriria mas VRAM que 16 GB | Apache-2.0 | Hugging Face (HadrianLabs) |
| Qwen4-35B-A3B Standard 4-bit NVFP4 | 35B totales / 3B activos | no disponible | NVFP4 4 bits | No indicado | Apache-2.0 (modelo base) | no disponible en la informacion |
| Qwen4-35B-A3B Compact-IQ4 GGUF | 35B totales / 3B activos | no disponible | GGUF IQ4 | CPU o GPU con llama.cpp | Apache-2.0 (modelo base) | no disponible en la informacion |

Rendimiento comparado declarado por el autor en MATH-500: 82,20 % esta edicion frente a 81,20 % de NVFP4 4 bits y 80,80 % de Compact-IQ4 GGUF. En GPQA Diamond, HumanEval, HumanEval+, MBPP+, IFEval y JSON/tool calling, esta edicion iguala o supera al build completo de 4 bits de Hadrian Labs.

## Limitaciones y advertencias
- Todos los resultados de benchmarks figuran con `verified: false`: son cifras declaradas por el autor y no verificadas de forma independiente.
- La cuantizacion STQ-PAIR1 v8 esta disenada para Blackwell (`sm_120`); no se documenta compatibilidad con GPU de generaciones anteriores ni con plataformas CPU.
- El formato `.aether` depende de la libreria `aether` de Hadrian Labs; no hay soporte documentado en ecosistemas estandar como vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad y el soporte de la comunidad.
- Idiomas soportados limitados a ingles, chino, frances, aleman y japones; no se garantiza castellano ni otros idiomas.
- Riesgo de alucinacion inherente a los modelos generativos: no se documentan tasas de alucinacion en la informacion disponible.
- La edicion reserva memoria para expertos enrutados en una unica GPU de 16 GB; con cargas muy concurrentes o contextos cercanos a los 134.220 tokens, la memoria disponible para KV cache puede ser insuficiente y el rendimiento se degradara.
- Sesgos conocidos no documentados en la informacion disponible; proceden del modelo base y de sus datos de entrenamiento, no detallados aqui.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones heredadas del modelo base Qwen/Qwen4-35B-A3B.
- Repositorio con 0 descargas y 0 likes en la fecha de consulta (creado el 18 de diciembre de 2026): trazabilidad limitada y ausencia de validacion externa por la comunidad.
- No se documentan datos de entrenamiento, composicion del dataset ni procedimientos de RLHF/DPO, lo que dificulta evaluar la calidad y los sesgos del modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Hadrian-Single-GPU-Aether
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build completo de 4 bits: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Aether
- GitHub de Hadrian Labs: https://github.com/hadrian-labs
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
- Dataset HumanEval+: https://huggingface.co/datasets/evalplus/humanevalplus
- Dataset MBPP+: https://huggingface.co/datasets/evalplus/mbppplus
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Dataset IFEval: https://huggingface.co/datasets/google/IFEval
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Dataset GPQA Diamond: https://huggingface.co/datasets/fingertap/GPQA-Diamond
