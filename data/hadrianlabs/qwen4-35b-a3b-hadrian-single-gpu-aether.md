# HadrianLabs/Qwen4-35B-A3B-Hadrian-Single-GPU-Aether

## Resumen
Qwen4-35B-A3B-Hadrian-Single-GPU-Aether es una version cuantizada del modelo MoE Qwen/Qwen4-35B-A3B publicada por Hadrian Labs, un laboratorio de IA con sede en Nueva Zelanda. El modelo emplea una arquitectura Qwen4 MoE con 35.000 millones de parametros totales y 3.000 millones de parametros activos, e incorpora una torre de vision BF16 embebida que lo convierte en un modelo multimodal de tipo image-text-to-text. Hadrian Labs lo distribuye en su formato propietario .aether, generado con su cuantizador STQ-PAIR1 v8 de tipo Trellis y tasa mixta, que asigna a cada experto enrutado una tasa de bits individual entre 2,50 y 4,00 bpw, con una media de 3,102 bpw.

Su principal proposito es permitir la inferencia completa de un modelo de 35B/3B en una unica GPU Blackwell de 16 GB, como la RTX 5060 Ti, 5070 Ti o 5080, con el 100% de los expertos en VRAM y sin spill a RAM. El paquete pesa 27,38 GiB, de los cuales 11,78 GiB corresponden a los expertos enrutados, e incluye una torre de vision BF16. Segun el autor, el modelo mantiene o supera en 7 de 8 benchmarks en modo thinking=off a su propia version completa en 4 bits, con un rendimiento de 187 a 291 tokens por segundo en una sola tarjeta de 16 GB.

Es relevante ahora porque demuestra que la cuantizacion mixta por experto con decodificacion especulativa y vision dinamica permite ejecutar modelos MoE grandes con contexto de 134K tokens en hardware de consumo, algo que hasta hace poco requeria soluciones multi-GPU o volcado de expertos a memoria RAM. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-MoE) con torre de vision BF16 embebida |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 134.220 tokens verificados en NIAH multi-needle (100,0%, 45/45); longitud maxima nominal no disponible |
| Tipos de cuantizacion | STQ-PAIR1 v8 Trellis de tasa mixta, media de 3,102 bpw, rango de 2,50 a 4,00 bpw por experto; torre de vision en BF16 |
| Idiomas soportados | en, zh, fr, de, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | .aether (libreria aether-lib, especifica de Hadrian Labs) |

Datos adicionales: el tamano del repositorio en Hugging Face es de 57,9 GB, mientras que la huella efectiva del paquete es de 27,38 GiB, con 11,78 GiB para los expertos enrutados. El modelo base es Qwen/Qwen4-35B-A3B. La biblioteca de inferencia requerida es aether-lib.

## Arquitectura y entrenamiento
El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, que incluye capacidad multimodal de entrada de imagen y texto. Sobre ese base, Hadrian Labs aplica una cuantizacion Trellis de cuantizacion vectorial con su propio algoritmo STQ-PAIR1 v8, que ajusta de forma independiente la tasa de bits de cada experto enrutado entre 2,50 y 4,00 bpw, con una media de 3,102 bpw. La torre de vision se mantiene en BF16 para no degradar la comprension visual.

No se dispone de informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni la arquitectura interna detallada del modelo base Qwen4-35B-A3B. Hadrian Labs unicamente documenta que su cuantizador se ha optimizado especificamente para el compute capability sm_120 de Blackwell.

Entre las innovaciones tecnicas declaradas por el autor se incluyen: el cuantizador STQ-PAIR1 v8 Trellis con tasas de bits por experto; la integracion de CUDA graphs sin esperas ("zero-doorbell CUDA graphs"); la decodificacion especulativa DFlash2 con `--spec 12`; el modo de vision dinamica `--vision dynamic`, que mantiene 0 GiB de pesos de vision residentes en VRAM de forma permanente; y la ausencia total de volcado de expertos a RAM (0,0 GiB de spill) en una sola GPU de 16 GB.

## Capacidades
- Generacion de texto en cinco idiomas: ingles, chino, frances, aleman y japones.
- Razonamiento cientifico y de conocimiento amplio (evaluado en GPQA Diamond y MMLU-Pro).
- Generacion de codigo con ejecucion estricta (evaluado en HumanEval, HumanEval+ y MBPP+).
- Razonamiento matematico (evaluado en MATH-500 con equivalencia SymPy).
- Seguimiento de instrucciones complejas (evaluado en IFEval en modo estricto y laxo).
- Soporte de JSON y tool calling (92,50% segun el autor).
- Capacidad multimodal de vision: procesa imagenes junto con texto gracias a la torre de vision BF16 embebida y el modo `--vision dynamic`.
- Modo de razonamiento explicito: admite `thinking=on` y `thinking=off`, con las etiquetas think correspondientes.
- Contexto largo verificado de hasta 134.220 tokens en tareas de recuperacion multi-needle (NIAH).
- Soporte de decodificacion especulativa (`--spec 12`) para acelerar la generacion.
- Rapida respuesta en tareas estructuradas: hasta 291,2 tokens por segundo en JSON estructurado.

## Casos de uso
- Atencion al cliente automatizada: con 134K tokens de contexto verificado, el modelo puede mantener conversaciones multi-turno largas con historial extenso y documentacion de producto, gestionando el contexto en una sola GPU de 16 GB. Es adecuado por su modo thinking=on y su capacidad multilingue en cinco idiomas.
- Generacion de codigo en produccion: con 92,07% en HumanEval y 87,20% en HumanEval+, el modelo puede integrarse en pipelines de CI/CD como asistente de codigo autocompletado o revision automatica de cambios. El soporte de tool calling y JSON lo hace apto para invocar herramientas y APIs en los flujos automatizados.
- Analisis de documentos con imagenes: al ser un modelo image-text-to-text con torre de vision BF16 y modo `--vision dynamic`, puede extraer informacion de capturas, diagramas o formularios escaneados y resumirlos o responder preguntas sobre ellos sin ocupar VRAM permanentemente con los pesos de vision.
- Asistente cientifico y tecnico: con 69,19% en GPQA Diamond y 83,14% en MMLU-Pro estratificado, puede resolver preguntas de dominio cientifico, apoyo en investigacion bibliografica y razonamiento tecnico en un portatil con GPU Blackwell de 16 GB.
- Automatizacion con agentes y multi-step reasoning: el soporte de tool calling, JSON estructurado y modo thinking=on permite construir agentes que planifican, invocan herramientas y devuelven resultados en formato estructurado, con la latencia de 187 a 250 tokens por segundo.
- Tutoria de matematicas y resolucion de problemas: con 90,20% en MATH-500 y equivalencia simbolica SymPy, el modelo puede resolver problemas matematicos paso a paso, generar explicaciones y comprobar resultados en entornos educativos o de practica.
- Procesamiento de contextos largos en una sola tarjeta: la recuperacion del 100% (45/45) en NIAH hasta 134.220 tokenspermite resumir libros, contratos o expedientes extensos sin trocear, lo que resulta util en entornos legales o de documentacion tecnica.
- Prototipado rapido de aplicaciones multimodales: con la vision dinamica y el modo thinking diferenciable, desarrolladores pueden prototipar demos de vision-lenguaje en una unica RTX 5060 Ti sin infraestructura de servidor.

## Benchmarks y rendimiento
Los resultados siguientes son los declarados por el autor en el model-index de la model card. Todos los valores de code, matematicas, instrucciones y razonamiento cientifico son con thinking=off salvo donde se indique thinking=on.

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| WikiText-2 Raw (test, ctx=512) | Perplexity | 7,6128 | thinking=no indicado |
| GPQA Diamond | Accuracy pass@1 | 69,19% | thinking=off |
| HumanEval | pass@1 estricto | 92,07% | thinking=off |
| HumanEval+ (EvalPlus) | pass@1 estricto | 87,20% | thinking=off |
| MBPP+ (EvalPlus) | pass@1 estricto | 77,78% | thinking=off |
| MATH-500 | Accuracy (SymPy) | 90,20% | thinking=off |
| IFEval | Strict / Loose | 79,67% / 84,66% | thinking=off |
| IFEval | Strict / Loose | 83,36% / 87,43% | thinking=on |
| MMLU-Pro (estratificado n=700) | Accuracy | 83,14% | thinking=on, IC 95% [80,2%, 85,7%] |
| NIAH multi-needle | Recall | 100,0% (45/45) | contexto hasta 134.220 tokens |
| JSON & Tool-Calling | Accuracy | 92,50% | thinking=no indicado |

Comparaciones declaradas por el autor contra variantes del mismo modelo base: en MATH-500, Qwen4-35B-A3B-Single-GPU-Aether obtiene 90,20%, frente a 88,60% de NVFP4 de 4 bits y 89,40% de Compact-IQ4 GGUF, y queda a una respuesta de Qwen4-35B-A3B-Aether (90,40%). En thinking=off, el modelo supera o iguala a Qwen4-35B-A3B-Aether en 7 de 8 benchmarks: GPQA Diamond +0,50 pp, HumanEval empate, HumanEval+ +1,22 pp, MBPP+ +1,59 pp, IFEval estricto +1,48 pp y laxo +2,04 pp, JSON y tool-calling empate.

Rendimiento de inferencia declarado en una RTX 5060 Ti de 16 GB: 187,3 tok/s conversacional, 250,1 tok/s en codigo, 291,2 tok/s en JSON estructurado, 128,6 tok/s en prosa y 434,1 tok/s de mediana en HumanEval/HumanEval+. La decodificacion con thinking=on alcanza 210,6 tok/s de mediana. El autor indica 0 errores de servidor en 3.241 peticiones de evaluacion.

## Requisitos de hardware
- VRAM estimada: el paquete ocupa 27,38 GiB en total, de los cuales 11,78 GiB son expertos enrutados y el resto incluye otros pesos y la torre de vision BF16 embebida. El autor declara residencia del 100% en VRAM con 0,0 GiB de spill en una GPU de 16 GB, gracias a la gestion de los pesos y al modo `--vision dynamic` que no mantiene pesos de vision residentes de forma permanente.
- GPU recomendadas: una unica GPU Blackwell con compute capability sm_120, en concreto RTX 5060 Ti, RTX 5070 Ti o RTX 5080 de 16 GB. El cuantizador esta optimizado para sm_120. No se documenta soporte para A100, H100 ni otras arquitecturas en la informacion disponible.
- Encaje en consumer GPU: si, en una RTX 5060 Ti de 16 GB (y equivalentes 5070 Ti / 5080) segun el autor, sin volcado a RAM.
- Opciones de despliegue: la biblioteca propietaria aether-lib con el runtime Aether. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: 187,3 tok/s conversacional, 250,1 tok/s en codigo, 291,2 tok/s en JSON estructurado, 128,6 tok/s en prosa, 434,1 tok/s de mediana en HumanEval/HumanEval+ y 210,6 tok/s de mediana con thinking=on, todo en una unica RTX 5060 Ti de 16 GB.
- Caracteristicas de despliegue: CUDA graphs sin esperas, decodificacion especulativa DFlash2 con `--spec 12`, modo de vision dinamica `--vision dynamic` y contexto de 134K tokens en una sola tarjeta.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato y precision | Licencia | Hardware objetivo | Rendimiento destacado |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Hadrian-Single-GPU-Aether | 35B / 3B | 134.220 tokens verificados | .aether STQ-PAIR1 v8, media 3,102 bpw | Apache 2.0 | 1x 16 GB Blackwell | 69,19% GPQA-D, 92,07% HumanEval, 90,20% MATH-500 |
| Qwen4-35B-A3B-Aether (Hadrian Labs) | 35B / 3B | no disponible | .aether, 4 bits completos, 32,81 GiB | Apache 2.0 | no disponible | 90,40% MATH-500; ligeramente superior en resultados generales |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | no disponible | safetensors (pesos originales) | no disponible en la informacion | no disponible | no disponible |
| NVFP4 de 4 bits (variante del base) | 35B / 3B | no disponible | 4 bits NVFP4 | no disponible | no disponible | 88,60% MATH-500 |
| Compact-IQ4 GGUF (variante del base) | 35B / 3B | no disponible | GGUF IQ4 | no disponible | no disponible | 89,40% MATH-500 |

La comparativa se limita a variantes cuantizadas del mismo modelo base Qwen4-35B-A3B, ya que la informacion proporcionada no incluye otros modelos comparables de la misma categoria. En todos los casos, el modelo de esta ficha se presenta como la opcion con menor huella de VRAM (16 GB frente a 32,81 GiB de la variante completa en 4 bits) y con rendimiento en thinking=off que iguala o supera a la variante completa en 7 de 8 benchmarks.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada. Al ser un modelo entrenado principalmente en ingles, chino, frances, aleman y japones, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede generar contenido incorrecto o inventado, especialmente en tareas de conocimiento abierto. Los benchmarks de razonamiento cientifico (69,19% en GPQA Diamond) indican una tasa de error significativa en preguntas complejas.
- Limitaciones de contexto e idioma: la longitud de contexto maxima nominal no se documenta, aunque el autor verifica recall del 100% hasta 134.220 tokens en NIAH. No se garantiza el mismo rendimiento en tareas de razonamiento con contextos tan largos. El modelo solo soporta los cinco idiomas declarados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion. No obstante, la licencia del modelo base Qwen4-35B-A3B no se detalla en la informacion proporcionada y conviene verificarla antes de un uso comercial.
- Dependencia de hardware especifico: el cuantizador STQ-PAIR1 v8 y la biblioteca aether-lib estan optimizados para GPU Blackwell sm_120 (RTX 5060 Ti, 5070 Ti, 5080). No hay evidencia de que el formato .aether sea portable a otras GPUs ni compatible con runtimes estandar como vLLM, llama.cpp y Ollama.
- Formato propietario: los pesos en formato .aether requieren la libreria aether-lib de Hadrian Labs. Esto limita la portabilidad y la integracion con herramientas del ecosistema.
- Verificacion de resultados: los benchmarks del model-index estan marcados como "verified: false" por el autor, por lo que son resultados autodeclarados y no verificados de forma independiente.
- Modo thinking: los mejores resultados en IFEval y MMLU-Pro se obtienen con thinking=on, que implica un mayor coste de computo y latencia (210,6 tok/s de mediana) frente al modo thinking=off.
- El modelo no dispone de descargas ni likes en el momento de la consulta y fue creado en diciembre de 2026, por lo que su madurez y soporte comunitario son limitados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Hadrian-Single-GPU-Aether
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version completa en 4 bits de Hadrian Labs: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Aether
- Organizacion Hadrian Labs en GitHub: https://github.com/hadrian-labs
