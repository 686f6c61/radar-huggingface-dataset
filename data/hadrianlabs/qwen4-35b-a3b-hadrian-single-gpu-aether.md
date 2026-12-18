# HadrianLabs/Qwen4-35B-A3B-Hadrian-Single-GPU-Aether

## Resumen

Hadrian-Qwen4-35B-A3B-Single-GPU es una version cuantizada del modelo MoE Qwen/Qwen4-35B-A3B, publicada por Hadrian Labs (Nueva Zelanda) bajo el formato propietario Aether. Su objetivo es permitir que los 10.240 expertos enrutados del modelo quepan integramente en una unica GPU Blackwell de 16 GB (RTX 5060 Ti, 5070 Ti o 5080) sin desbordamiento a RAM del sistema ni trafico de expertos por PCIe, algo que las cuantizaciones de 4 bits convencionales no consiguen.

La clave tecnica es un cuantizador Trellis mixto denominado STQ-PAIR1 v8, calibrado con Hessianos reales por capa, que asigna a cada experto una tasa de bits propia entre 2,50 y 4,00 bpw (media de 3,102 bpw). El resultado es un paquete `.aether` de 26,56 GiB con solo 11,78 GiB dedicados a expertos enrutados, un 34,3 % menos que NVFP4 de 4 bits, lo que desbloquea grafos CUDA sin "doorbell", decodificacion especulativa DFlash2 con `--spec 12` y contexto largo verificado de hasta 134.220 tokens en una sola tarjeta.

Es relevante porque demuestra que un MoE de 35B parametros totales puede ejecutarse en hardware de consumo de gama media-alta con calidad cercana a 4 bits, abriendo la inferencia local de modelos de razonamiento y codigo a equipos de desarrollo sin acceso a A100/H100. La ficha se basa exclusivamente en los datos declarados por el autor, no verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) derivada de Qwen4-35B-A3B; cuantizacion Trellis STQ-PAIR1 v8 |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun sufijo A3B del modelo base) |
| Longitud de contexto | Hasta 134.220 tokens verificados en prueba NIAH (contexto maximo nominal no disponible) |
| Tipos de cuantizacion | Trellis mixta con tasa por experto entre 2,50 y 4,00 bpw (media 3,102 bpw) |
| Idiomas soportados | en, zh, fr, de, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | Aether (`.aether`, libreria `aether`) |
| Tamano del repo | 28,5 GB (paquete `.aether` de 26,56 GiB; 11,78 GiB en expertos enrutados) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Hardware objetivo | 1x GPU Blackwell 16 GB (RTX 5060 Ti / 5070 Ti / 5080) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del Qwen4-35B-A3B: 35B parametros totales con 3B activos por token y 10.240 expertos enrutados. Sobre esa base, Hadrian Labs aplica una cuantizacion post-entrenamiento Trellis de precision mixta. El cuantizador STQ-PAIR1 v8 se implementa para `sm_120` (Blackwell) y emplea una busqueda exacta de Viterbi para asignar codigos Trellis, calibrando cada experto con Hessianos reales de capa. La tasa de bits no es uniforme: cada experto recibe un presupuesto entre 2,50 y 4,00 bpw, con una media de 3,102 bpw, optimizando el compromiso entre tamano y fidelidad numerica.

No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre si Hadrian Labs realizo ajuste fino adicional mas alla de la cuantizacion. La innovacion destacable es la residencia completa de expertos en 16 GB con 0,0 GiB de desbordamiento, lo que habilita grafos CUDA sin sincronizacion "doorbell" y decodificacion especulativa DFlash2 (`--spec 12`). El autor declara 3.241 peticiones de evaluacion sin errores de servidor.

## Capacidades

- Generacion de texto en ingles, chino, frances, aleman y japones.
- Razonamiento cientifico y de conocimiento amplio (evaluado en GPQA Diamond y MMLU-Pro).
- Generacion de codigo con ejecucion estricta (HumanEval, HumanEval+, MBPP+).
- Razonamiento matematico (MATH-500 con equivalencia SymPy).
- Seguimiento de instrucciones complejas (IFEval).
- Modo de razonamiento extendido ("thinking"), con mejoras medibles en IFEval y MMLU-Pro al activarlo.
- Recuperacion multi-aguja en contextos largos (NIAH hasta 134.220 tokens, 45/45 aciertos).
- Salida estructurada JSON y tool calling (92,50 % declarado).
- Decodificacion especulativa DFlash2 con `--spec 12` para acelerar la generacion.
- No se declara soporte de vision ni audio.

## Casos de uso

- Asistente de codigo en estacion de trabajo local: con 92,07 % en HumanEval y 250,1 tok/s en codigo sobre una RTX 5060 Ti, el modelo puede integrarse en un IDE o plugin de autocompletado y refactorizacion sin depender de la nube, manteniendo el codigo propietario en la maquina del desarrollador.
- Generacion de salida estructurada para pipelines de datos: el 92,50 % en JSON y tool calling y los 291,2 tok/s en JSON lo hacen adecuado para extraer campos de documentos, validar esquemas o alimentar funciones de backend en un servicio local.
- Razonamiento cientifico asistido: el 69,19 % en GPQA Diamond con "thinking=off" permite usarlo como apoyo en revision de literatura, formulacion de hipotesis o resolucion de problemas tecnicos en entornos de investigacion con GPU de consumo.
- Analisis de documentos largos: los 134.220 tokens de contexto verificado en NIAH permiten resumir contratos, informes o bases de codigo extensas en una sola pasada, sin fragmentar el contexto y sin desbordar a RAM.
- Atencion al cliente y soporte multi-turno en instalaciones on-premise: la ventana de contexto larga y el soporte multilingue (en, zh, fr, de, ja) permiten mantener conversaciones con historial extenso en despliegues con requisitos de privacidad.
- Tutorizacion matematica: con 82,20 % en MATH-500, puede resolver y explicar problemas de nivel universitario, generando paso a paso con el modo "thinking" activado cuando se requiere mayor rigor.
- Prototipado de agentes con tool calling: la combinacion de salida JSON fiable y decodificacion especulativa permite construir agentes locales que invocan APIs o herramientas en bucles multi-paso con latencia baja (187,3 tok/s conversacional).
- Evaluacion comparativa de cuantizaciones: el modelo sirve como referencia para equipos que investigan el impacto de la cuantizacion mixta Trellis frente a NVFP4 o GGUF IQ4 en tareas de codigo y razonamiento.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | Valor | Modo |
|---|---|---|---|
| WikiText-2 Raw (ctx=512) | Perplexity | 7,6128 | - |
| GPQA Diamond | Accuracy pass@1 | 69,19 % | thinking=off |
| HumanEval | pass@1 estricto | 92,07 % | thinking=off |
| HumanEval+ | pass@1 EvalPlus estricto | 87,20 % | thinking=off |
| MBPP+ | pass@1 EvalPlus estricto | 77,78 % | thinking=off |
| MATH-500 | Accuracy (SymPy) | 82,20 % | thinking=off |
| IFEval | Prompt-Level Strict | 79,67 % | thinking=off |
| IFEval | Prompt-Level Loose | 84,66 % | thinking=off |
| IFEval | Prompt-Level Strict | 83,36 % | thinking=on |
| IFEval | Prompt-Level Loose | 87,43 % | thinking=on |
| MMLU-Pro (n=700 estratificado) | Accuracy | 83,14 % | thinking=on |
| NIAH multi-aguja | Recall | 100,0 % (45/45) | hasta 134.220 tokens |
| JSON & Tool-Calling | - | 92,50 % | - |

Rendimiento declarado en una RTX 5060 Ti 16 GB: 187,3 tok/s conversacional, 250,1 tok/s en codigo, 291,2 tok/s en JSON estructurado, 128,6 tok/s en prosa, 210,6 tok/s de decodificacion mediana con thinking=on y 434,1 tok/s mediana en HumanEval/HumanEval+.

## Requisitos de hardware

- VRAM estimada: el paquete `.aether` ocupa 26,56 GiB en disco, pero los expertos enrutados (11,78 GiB) residen integramente en 16 GB de VRAM con 0,0 GiB de desbordamiento a RAM.
- GPU recomendadas: una unica RTX 5060 Ti 16 GB, RTX 5070 Ti o RTX 5080 (arquitectura Blackwell, `sm_120`). El cuantizador esta compilado especificamente para `sm_120`.
- Cabe en GPU de consumo: si, en las tres tarjetas Blackwell de 16 GB citadas.
- Opciones de despliegue: libreria Aether (formato `.aether`); no se declara compatibilidad con vLLM, llama.cpp, Ollama o TGI. La decodificacion especulativa DFlash2 se activa con `--spec 12`.
- Latencia y throughput: 187,3 tok/s conversacional, 250,1 tok/s en codigo, 291,2 tok/s en JSON, 128,6 tok/s en prosa y 434,1 tok/s mediana en HumanEval/HumanEval+, segun el autor.
- Nota: al ser un formato propietario, el despliegue requiere el runtime de Hadrian Labs; no hay pesos GGUF ni safetensors publicados en esta ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo | Rendimiento destacado |
|---|---|---|---|---|---|---|
| Hadrian-Qwen4-35B-A3B-Single-GPU | 35B totales / 3B activos | 134.220 tokens verificados | Aether (Trellis mixta 3,102 bpw) | Apache 2.0 | 1x 16 GB Blackwell | 92,07 % HumanEval, 69,19 % GPQA, 82,20 % MATH-500 |
| Hadrian-Qwen4-35B-A3B-Blackwell-V2 | 35B totales / 3B activos | no disponible | Aether (4 bits, 31,97 GiB) | Apache 2.0 | 1x 16 GB Blackwell (con mayor presion) | Base de comparacion del autor; Single-GPU iguala o supera en 7 de 8 benchmarks thinking=off |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors (pesos completos) | Apache 2.0 | Multi-GPU o GPU de gran memoria | Referencia original sin cuantizar |
| Compact-IQ4 GGUF (mencionado por el autor) | 35B totales / 3B activos | no disponible | GGUF IQ4 | Apache 2.0 | GPU consumer con posible desbordamiento | 80,80 % MATH-500 (frente a 82,20 % de Single-GPU) |
| Standard 4-bit NVFP4 (mencionado por el autor) | 35B totales / 3B activos | no disponible | NVFP4 | Apache 2.0 | GPU Blackwell | 81,20 % MATH-500 (frente a 82,20 % de Single-GPU) |

La comparativa se limita a las variantes citadas por el propio autor; no se dispone de datos independientes de modelos de terceros de la misma categoria.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; el campo `verified` es `false` en todos los resultados del model-index.
- El formato Aether es propietario y la libreria `aether` no es estandar; el despliegue queda ligado al runtime de Hadrian Labs y a GPU Blackwell (`sm_120`). No hay pesos GGUF ni safetensors en esta ficha.
- La cuantizacion Trellis mixta con tasas de hasta 2,50 bpw puede degradar tareas no evaluadas (razonamiento largo, idiomas distintos del ingles, generacion creativa), aunque el autor no publica datos al respecto.
- Contexto maximo nominal no disponible: los 134.220 tokens corresponden a una prueba NIAH, no a una especificacion oficial de ventana.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo de lenguaje, puede generar contenido plausible pero incorrecto, especialmente con "thinking=off".
- Idiomas declarados: en, zh, fr, de, ja. No se declara soporte de espanol; el rendimiento en castellano es desconocido.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del runtime propietario Aether puede condicionar la portabilidad en produccion.
- No se declara soporte de vision, audio ni multimodalidad.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no existe validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Hadrian-Single-GPU-Aether
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4 bits Blackwell-V2: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Hadrian-Blackwell-V2-Aether
- Repositorio de Hadrian Labs: https://github.com/hadrian-labs
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
