# HadrianLabs/Qwen4-35B-A3B-Aether

## Resumen

HadrianLabs/Qwen4-35B-A3B-Aether es una edicion cuantizada en formato `.aether` del modelo MoE Qwen/Qwen4-35B-A3B, publicada por Hadrian Labs, un laboratorio de IA con sede en Nueva Zelanda. El objetivo declarado es que el modelo completo, incluidos todos los expertos enrutados, quepa en una unica GPU Blackwell de 16 GB (RTX 5060 Ti, 5070 Ti o 5080) sin derrame de memoria a RAM (`0.0 GiB` de spill), lo que permite grafos CUDA sin sincronizaciones y decodificacion especulativa `--spec 12` con DFlash2 sobre una sola tarjeta.

La cuantizacion se basa en STQ-PAIR1 v8, un cuantizador Trellis de tasa mixta con Viterbi exacto para `sm_120`, calibrado contra las matrices Hessian reales de cada capa, que asigna a cada experto un regimen de bits entre 2,50 y 4,00 bpw (media de 3,102 bpw). El pack completo ocupa 26,56 GiB en disco, de los cuales 11,78 GiB corresponden a los expertos enrutados. El modelo base es un MoE de 35B parametros totales con 3B activos, y esta edicion cuantizada mantiene el soporte de cinco idiomas y una ventana de contexto verificada de 134.220 tokens.

Su relevancia actual radica en que demuestra que un MoE de 35B puede servirse integramente en VRAM de consumo con velocidades de decodificacion de 187 a 291 tok/s, superando o igualando en 7 de 8 benchmarks `thinking=off` a la propia version 4-bit completa del mismo autor, lo que reduce la barrera de hardware para despliegues locales de modelos de razonamiento y codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) derivada de Qwen/Qwen4-35B-A3B; cuantizacion Trellis STQ-PAIR1 v8 de tasa mixta |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base) |
| Longitud de contexto | 134.220 tokens verificados (prueba NIAH multi-aguja, 45/45) |
| Tipos de cuantizacion | STQ-PAIR1 v8 Trellis de tasa mixta, 2,50–4,00 bpw por experto, media 3,102 bpw |
| Idiomas soportados | en, zh, fr, de, ja |
| Licencia | apache-2.0 |
| Formato de pesos | `.aether` (libreria `aether`); tamano del repo 34,3 GB |
| Tamano en disco (expertos enrutados) | 26,56 GiB totales; 11,78 GiB de expertos enrutados |
| Hardware objetivo | 1x GPU Blackwell 16 GB (`sm_120`): RTX 5060 Ti / 5070 Ti / 5080 |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Fecha de creacion | 2026-12-17 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del MoE Qwen/Qwen4-35B-A3B, con 35B parametros totales y 3B activos por token. Hadrian Labs no ha publicado detalles propios sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base empleo RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada.

La innovacion tecnica principal es el cuantizador STQ-PAIR1 v8: un esquema Trellis con decodificacion Viterbi exacta implementada especificamente para la arquitectura Blackwell (`sm_120`). A diferencia de una cuantizacion uniforme, asigna a cada experto enrutado su propia tasa de bits entre 2,50 y 4,00 bpw, calibrada contra las matrices Hessian reales de cada capa. El resultado es un pack de 11,78 GiB para los expertos enrutados que cabe integramente en 16 GB de VRAM, habilitando grafos CUDA sin sincronizaciones (`zero-doorbell`) y decodificacion especulativa DFlash2 con `--spec 12`. El autor reporta 0 errores de servidor en 3.241 peticiones de evaluacion sobre una RTX 5060 Ti 16 GB.

## Capacidades

- Generacion de texto en cinco idiomas (ingles, chino, frances, aleman y japones).
- Razonamiento cientifico de nivel avanzado: 69,19% en GPQA Diamond con `thinking=off`.
- Razonamiento matematico: 82,20% en MATH-500 con equivalencia SymPy.
- Generacion de codigo: 92,07% pass@1 en HumanEval, 87,20% en HumanEval+ y 77,78% en MBPP+.
- Seguimiento de instrucciones: 79,67% estricto / 84,66% laxo en IFEval con `thinking=off`, y 83,36% / 87,43% con `thinking=on`.
- Conocimiento general y razonamiento: 83,14% en MMLU-Pro estratificado (n=700).
- Modo de razonamiento extendido (`thinking=on`) que mejora el rendimiento en IFEval y MMLU-Pro.
- Soporte de JSON y tool calling: 92,50% en el benchmark interno del autor.
- Recuperacion de contexto largo: 100% (45/45) en NIAH multi-aguja hasta 134.220 tokens.
- Decodificacion especulativa DFlash2 con `--spec 12` para acelerar la inferencia.

## Casos de uso

- Asistente de programacion local: con 92,07% en HumanEval y 77,78% en MBPP+, el modelo puede integrarse en un IDE o en un pipeline de CI/CD para autocompletado, generacion de tests y revision de codigo, ejecutandose en una unica RTX 5060 Ti 16 GB sin depender de la nube.
- Agente de tool calling en produccion: el 92,50% en JSON y tool calling permite construir agentes que invocan APIs y funciones estructuradas; la decodificacion a 291,2 tok/s en JSON estructurado reduce la latencia por paso de agente.
- Razonamiento cientifico asistido: el 69,19% en GPQA Diamond con `thinking=off` lo hace adecuado para borradores de hipotesis, revision de literatura tecnica y respuesta a preguntas de dominio cientifico en estaciones de trabajo con una sola GPU.
- Analisis de documentos largos: la ventana verificada de 134.220 tokens con 100% de recuperacion multi-aguja permite resumir y consultar contratos, informes o bases de codigo extensas sin trocear el contexto.
- Atencion al cliente multilingue: el soporte de en, zh, fr, de y ja, junto con 187,3 tok/s en conversacion, permite desplegar un chatbot multi-turno en cinco idiomas sobre hardware de consumo.
- Generacion de codigo en produccion con thinking mode: la combinacion de `thinking=on` (83,36% estricto en IFEval) y 250,1 tok/s en codigo sirve para tareas de refactorizacion y resolucion de bugs donde se requiere seguir instrucciones complejas.
- Despliegue en el borde o en equipos de desarrollo: al caber en 16 GB de VRAM con 0% de spill, es viable en portatiles o workstations con RTX 5060 Ti/5070 Ti/5080, sin servidores dedicados.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| WikiText-2 Raw (test, ctx=512) | Perplexity | 7,6128 |
| GPQA Diamond | Accuracy pass@1, thinking=off | 69,19% |
| HumanEval | pass@1 estricto, thinking=off | 92,07% |
| HumanEval+ (EvalPlus) | pass@1 estricto, thinking=off | 87,20% |
| MBPP+ (EvalPlus) | pass@1 estricto, thinking=off | 77,78% |
| MATH-500 | Accuracy (equivalencia SymPy), thinking=off | 82,20% |
| IFEval | Prompt-Level Strict, thinking=off | 79,67% |
| IFEval | Prompt-Level Loose, thinking=off | 84,66% |
| IFEval | Prompt-Level Strict, thinking=on | 83,36% |
| IFEval | Prompt-Level Loose, thinking=on | 87,43% |
| MMLU-Pro (estratificado n=700, 50/asignatura x 14, seed=42) | Accuracy, thinking=on | 83,14% (IC 95%: 80,2%–85,7%) |
| JSON & Tool-Calling (interno) | Accuracy | 92,50% |
| NIAH multi-aguja | Recall | 100,0% (45/45) hasta 134.220 tokens |

Comparaciones declaradas por el autor frente a otras variantes del mismo modelo base:

| Benchmark | Esta edicion (STQ-PAIR1 v8) | 4-bit NVFP4 estandar | Compact-IQ4 GGUF | Blackwell-V2 (~4,2 bpw) |
|---|---|---|---|---|
| MATH-500 | 82,20% | 81,20% | 80,80% | estadisticamente indistinguible (p=0,184) |
| GPQA Diamond | 69,19% | no disponible | no disponible | +0,50 pp por debajo |
| HumanEval+ | 87,20% | no disponible | no disponible | +1,22 pp por debajo |
| MBPP+ | 77,78% | no disponible | no disponible | +1,59 pp por debajo |

Velocidades de decodificacion reportadas en 1x RTX 5060 Ti 16 GB: 187,3 tok/s en conversacion, 250,1 tok/s en codigo, 291,2 tok/s en JSON estructurado, 128,6 tok/s en prosa, 434,1 tok/s de mediana en HumanEval/HumanEval+, y 210,6 tok/s de mediana con `thinking=on`.

## Requisitos de hardware

- VRAM: el pack completo ocupa 26,56 GiB en disco, pero el autor declara que el 100% de los expertos enrutados (11,78 GiB) cabe en 16 GB de VRAM con 0% de spill a RAM.
- GPU recomendadas: una unica GPU Blackwell `sm_120` de 16 GB — RTX 5060 Ti, RTX 5070 Ti o RTX 5080. El cuantizador Viterbi esta implementado especificamente para `sm_120`, por lo que no se garantiza su funcionamiento en generaciones anteriores.
- Cabe en GPU de consumo: si, en las tres tarjetas citadas.
- Opciones de despliegue: el formato `.aether` requiere la libreria `aether` de Hadrian Labs; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 187,3 tok/s en conversacion, 250,1 tok/s en codigo, 291,2 tok/s en JSON estructurado, 128,6 tok/s en prosa, 434,1 tok/s de mediana en HumanEval/HumanEval+, y 210,6 tok/s de mediana con `thinking=on`, todo sobre una RTX 5060 Ti 16 GB.
- Decodificacion especulativa: soporta `--spec 12` con DFlash2 y grafos CUDA sin sincronizaciones (`zero-doorbell`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| HadrianLabs/Qwen4-35B-A3B-Aether (esta edicion) | 35B totales / 3B activos | 134.220 tokens verificados | `.aether`, STQ-PAIR1 v8, 3,102 bpw | apache-2.0 | 1x 16 GB Blackwell |
| HadrianLabs/Qwen4-35B-A3B-Blackwell-V2-Aether | 35B totales / 3B activos | no disponible | `.aether`, H-NVFP4 + MXFP8, ~4,2 bpw | apache-2.0 (segun modelo base) | 1x 32 GB |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | safetensors (presumible) | no disponible | no disponible |
| Compact-IQ4 GGUF (variante citada por el autor) | 35B totales / 3B activos | no disponible | GGUF, IQ4 | no disponible | no disponible |

Frente a Blackwell-V2 (~4,2 bpw, 31,97 GiB en disco y 17,93 GiB de expertos), esta edicion reduce el peso a 26,56 GiB y 11,78 GiB de expertos, lo que permite caber en 16 GB en lugar de 32 GB, a cambio de una precision media inferior (3,102 bpw frente a ~4,2 bpw). El autor reporta que iguala o supera a Blackwell-V2 en 7 de 8 benchmarks `thinking=off`, con diferencias de +0,50 pp en GPQA Diamond, +1,22 pp en HumanEval+ y +1,59 pp en MBPP+, y empate en HumanEval y JSON/Tool-Calling. En MATH-500, la diferencia con Blackwell-V2 no es estadisticamente significativa (p=0,184).

## Limitaciones y advertencias

- Todos los resultados de benchmarks son declarados por el autor y figuran como `verified: false`; no hay evaluacion independiente disponible.
- La cuantizacion a 3,102 bpw media introduce perdida de precision frente al modelo base en safetensors; el impacto por tarea no esta cuantificado de forma independiente.
- El cuantizador STQ-PAIR1 v8 esta implementado para `sm_120` (Blackwell); no se documenta compatibilidad con GPUs Ampere, Ada u otras arquitecturas.
- El formato `.aether` y la libreria `aether` son propietarios de Hadrian Labs; no se menciona soporte en ecosistemas estandar como llama.cpp, vLLM, Ollama o TGI, lo que limita la portabilidad.
- El modelo solo soporta cinco idiomas (en, zh, fr, de, ja); no hay datos de rendimiento en castellano.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- La licencia apache-2.0 permite uso comercial, pero las condiciones del modelo base Qwen/Qwen4-35B-A3B no se detallan en la informacion proporcionada y conviene verificarlas antes de un despliegue comercial.
- El contexto maximo de 134.220 tokens esta verificado con NIAH multi-aguja, pero no se documenta el rendimiento en tareas de razonamiento con contextos cercanos a ese limite.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopcion practicamente nula y ausencia de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Aether
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Blackwell-V2: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Hadrian-Blackwell-V2-Aether
- Variante Single-GPU (enlace citado en la model card): https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Hadrian-Single-GPU-Aether
- Repositorio de Hadrian Labs: https://github.com/hadrian-labs
