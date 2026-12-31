# HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Q1

## Resumen

NemoChonk-Nano-95B-A7B-Preview-DT-Q1 es una cuantizacion comunitaria del checkpoint Mistral NemoChonk-Nano-95B-A7B-Preview que publica el usuario HCHs. Parte de la release nativa verificada de Mistral y solo recuantiza los pesos W1 y W2 de las 14.336 FFN enrutadas principales de un modelo Mixture-of-Experts. El resultado es un conjunto de pesos que ocupa 39,061 GB con una media efectiva de 2,097 bits por peso enrutado principal, incluyendo escalas.

El modelo mantiene intactos el nucleo compartido (expertos compartidos, atencion, routing, pesos MTP y tokenizador) y los 512 expertos borrador MXFP4, lo que preserva la decodificacion especulativa. Se ejecuta con el motor doit sobre ROCm y usa un formato propietario `.dt` con ficheros separados para core, expertos y vision. No se realizo fine-tuning.

La relevancia practica del modelo reside en que permite desplegar un MoE de ~95.000 millones de parametros en un regimen de muy baja precision (1 bit de signo mas selector de magnitud de cuatro elementos) manteniendo los expertos vecinos del MTP a precision MXFP4. Es un lanzamiento experimental de preview, con un objetivo claro: reducir el peso en disco y la presion de memoria frente a los formatos BF16 o FP8 sin reconstruir los pesos de atencion ni los expertos compartidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con MTP y vision encoder; 14.336 FFN enrutadas principales |
| Parametros totales | ~95B (segun el identificador del modelo; no disponible cifra oficial) |
| Parametros activos | ~7B (segun el identificador del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q1 propio del formato doit (signo de 1 bit + selector de magnitud de 4 elementos; IDs vectoriales de 6 bits en W1 y 2 bits en W2); expertos MTP en MXFP4; KV cache en BF16, FP8 E4M3FN o FP4 E2M1 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `license: other`) |
| Formato de pesos | Ficheros `.dt` propietarios de doit: `nano-core.dt`, `nano-experts.dt`, `nano-vision.dt` (no GGUF ni safetensors) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 14.336 capas FFN enrutadas principales, un banco de expertos compartidos, encoder de vision y una cabeza MTP (multi-token prediction) con 512 expertos. En esta cuantizacion solo se modifican los pesos W1 y W2 de los expertos enrutados principales: los expertos compartidos, la atencion, el routing, los pesos comunes de la MTP y el tokenizador permanecen byte a byte identicos a la release Native. La vision tambien se conserva intacta y se carga bajo demanda.

La cuantizacion Q1 almacena un bit de signo por peso y selecciona una magnitud de entre cuatro posibles mediante un identificador vectorial de 6 bits para W1 y de 2 bits para W2. Las escalas originales E8M0 se comprimen sin perdida a un flujo de codigos de 2 bits con excepciones. El coste efectivo es de 2,097 bits por peso principal incluyendo escalas. Los 512 expertos MTP conservan sus bytes MXFP4 originales, lo que permite usar decodificacion especulativa sin degradar el borrador. No se aplico fine-tuning ni ajuste posterior; el unico procesos es la recuantizacion selectiva guiada por sensibilidad.

El runtime debe ser ROCm con HIP RTC y las dependencias del repositorio doit. Las cache KV de la rama principal y de la MTP aceptan BF16, FP8 E4M3FN o FP4 E2M1 de forma independiente. Las revisiones recientes del motor incorporan mejoras de prefill (tiles WMMA para RDNA 3, FlashAttention partido en BF16, FlashDecoding con Split-K) y de reutilizacion de prefijos y snapshots de KV, sin modificar los ficheros `.dt`.

## Capacidades

- Generacion de texto con un MoE de ~95B de parametros totales y ~7B activos.
- Atencion multimodal: el fichero `nano-vision.dt` incluye encoder y adaptador de vision que se cargan bajo demanda.
- Decodificacion especulativa mediante MTP con 512 expertos en MXFP4.
- Reutilizacion de prefijos y snapshots de KV en cache para conversaciones con contexto repetido.
- Cache KV configurable por rama en tres precisiones (BF16, FP8 E4M3FN, FP4 E2M1).
- Funciones de razonamiento y generacion de codigo delegadas en el modelo base, aunque no se documentan formalmente en la ficha disponible.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el runtime consulta rutado de expertos para gestionar el presupuesto de memoria.
- Capacidades multilingues: no disponibles como lista formal; el tokenizador se hereda del modelo base.

## Casos de uso

- Despliegue en estaciones de trabajo ROCm con GPU de gama alta: es el unico escenario soportado oficialmente, ya que el runtime exige ROCm/HIP; permite servir un MoE de ~95B con ~39 GB de pesos en disco.
- Evaluacion de cuantizacion a extrema baja precision: util para investigadores que comparan Q1 frente a Q3, Q2 o el modelo Native midiendo primero-token y throughput con `verify_quant.py --bits 1`.
- Analisis multimodal con carga diferida del encoder de vision: `nano-vision.dt` se carga solo cuando hay entradas de imagen, lo que permite mantener el conjunto de pesos mas ligero en tareas exclusivamente de texto.
- Servicio local con la interfaz web de doit (Chat y Monitor) para pruebas de calidad generativa y comparacion de hashes de respuesta.
- Decodificacion especulativa en produccion experimental: los 512 expertos MTP en MXFP4 actuan como borrador y el nucleo comparte cache de prefijos, adecuado para cargas con prompts repetidos.
- Investigacion sobre el compromiso entre precision de W1 y W2 y calidad: al exigir los expertos principales Q1 y mantener los compartidos, el modelo sirve de banco de pruebas para estudiar el impacto de la cuantizacion en el routing.
- Benchmarking de kernels HIP: las mediciones publicadas en el repositorio doit (727,59 PP tok/s en un documento de 4.044 tokens, frente a 328,38 anterior) permiten reproducir comparativas de prefill y latencia de primer token.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Prefill (PP tok/s) | 727,59 | Documento de 4.044 tokens, todos los expertos en GPU, revision 985795f |
| Prefill (PP tok/s) | 328,38 | Misma tarea antes de los kernels WMMA (revision anterior) |
| Tiempo a primer token | 5,567 s | Documento de 4.044 tokens (frente a 12,329 s antes) |
| Reutilizacion de prefijo | 0,789 s y 2,16 GB | Pregunta que comparte 4.029 tokens, sobre pesos Native |
| Prefill reference Native | 311,14 PP tok/s | Documento inicial de 4.044 tokens, referencia fija |
| Time to first token Native | 13,02 s | Misma referencia Native |
| Unit tests | 60 | Revision c92d2b7 del motor debe |
| Checks de generacion | 12 | Corta generacion en Q3, Q2 y Q1 |
| Hashes de respuesta | 6/6 coincidentes | Verificacion del efecto de los kernels |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las cifras anteriores son de rendimiento del motor debe.

## Requisitos de hardware

- Tamano del repositorio: 39,1 GB; peso efectivo de los expertos principales: 39,061 GB.
- Plataforma obligatoria: ROCm con HIP RTC; no se documenta soporte CUDA ni CPU.
- GPU recomendadas: tarjetas AMD con soporte ROCm; el codigo menciona tiles WMMA para RDNA 3 y fallbacks escalares para gfx12, por lo que se esperan arquitecturas RDNA 3 y superiores.
- Cabe en consumer GPU?: no se especifica; los 39 GB de pesos mas cache KV BF16, FP8 o FP4 requieren GPU de alta capacidad de memoria. No hay datos para confirmar si cabe en una tarjeta de 24 GB.
- Opciones de despliegue: servidor propio del repositorio doit (`python server.py --model-dir ... --model doit-nano-q1`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 727,59 PP tok/s en prefill de 4.044 tokens con todos los expertos residentes en GPU; 5,567 s hasta el primer token. No se publica velocidad de decodificacion por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-DT-Q1 | ~95B totales, ~7B activos | no disponible | `.dt` Q1 + MXFP4 | mistral-5-ecosystem-open-weight-license | Esta ficha; 39,061 GB |
| NemoChonk-Nano-95B-A7B-Preview-DT-Native | ~95B totales, ~7B activos | no disponible | `.dt` Native | igual a la anterior | Referencia de origen; sin cuantizar |
| NemoChonk-Nano-95B-A7B-Preview | ~95B totales, ~7B activos | no disponible | checkpoint Mistral | mistral-5-ecosystem-open-weight-license | Checkpoint original en Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview-DT-Q3 / Q2 | ~95B totales, ~7B activos | no disponible | `.dt` Q3 / Q2 | igual a la anterior | Perfiles de mayor precision del mismo motor |

No se dispone de datos publicados de comparacion frente a otras familias MoE de tamano similar ni de metricas de calidad que permitan una comparativa numerica.

## Limitaciones y advertencias

- Es una release preview; no se documentan evaluaciones de calidad frente al modelo base (MMLU, HumanEval, GSM8K ni similares).
- La cuantizacion Q1 de los expertos principales asume degradacion controlada, pero no se aportan hashes de comparacion de calidad frente al modelo Native mas alla de los 6 hashes de respuesta de la prueba de rendimiento.
- El formato `.dt` es propietario del proyecto doit y no es compatible con motores de inferencia estandar como llama.cpp, vLLM u Ollama.
- El runtime requiere ROCm y HIP RTC, lo que excluye de facto el despliegue en GPU NVIDIA o en CPU.
- La licencia es `mistral-5-ecosystem-open-weight-license` (etiqueta `license: other`); las condiciones concretas de uso comercial no se detallan en la informacion disponible y deben consultarse en `LICENSE.md`.
- No se especifican los idiomas soportados ni la longitud de contexto; ambos dependen del checkpoint original.
- El modelo no documenta soporte de tool calling ni de agentes; las tareas de razonamiento y codigo no tienen benchmarks publicados.
- La cuantizacion de solo W1 y W2 de las FFN enrutadas no afecta al resto del modelo, pero la comparabilidad de las metricas frente a otros formatos de cuantizacion es limitada.
- No se realizo fine-tuning; si el checkpoint base tiene sesgos o alucinaciones, se heredan sin mitigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Q1
- Repositorio doit: https://github.com/hanchangha1127/doit
- Guia de setup (agent.md): https://github.com/hanchangha1127/doit/blob/main/agent.md
- Documentacion de sensibilidad y formato: https://github.com/hanchangha1127/doit/blob/main/docs/quant.md
- Documentacion de benchmarks: https://github.com/hanchangha1127/doit/blob/main/docs/benchmarks.md
- Benchmark de prefill WMMA: https://github.com/hanchangha1127/doit/blob/main/docs/benchmarks.md#wmma-prefill-and-vectorized-kernels
- Benchmark de reutilizacion de prefijos: https://github.com/hanchangha1127/doit/blob/main/docs/benchmarks.md#prefill-and-prefix-reuse
- Informe de comparativa PP: https://github.com/hanchangha1127/doit/blob/main/reports/pp-wmma-comparison.json
- Informe smoke Q1: https://github.com/hanchangha1127/doit/blob/main/reports/pp-wmma-nano-q1-smoke.json
- Mediciones Native: https://github.com/hanchangha1127/doit/blob/main/reports/pp-runtime-native.json
- Checks de generacion: https://github.com/hanchangha1127/doit/blob/main/reports/pp-runtime-checks.json
- Revision 985795f del motor: https://github.com/hanchangha1127/doit/tree/985795f7a2388fc8b613c02faaa734b3bf23f1fc
- Revision 0327379 del motor: https://github.com/hanchangha1127/doit/tree/0327379edbec85b297fbbe35eb9e3fc15ba3df1c
- Revision c92d2b7 del motor: https://github.com/hanchangha1127/doit/tree/c92d2b7c53faf69b461082299b8769c327fb4670
- Guia de reproduccion: https://github.com/hanchangha1127/doit/blob/main/agent.md#6-verification-and-performance
- Checkpoint original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/001e8a39c5a0559a4da5683056bcc5547f0a2a18
- Modelo base cuantizado: https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Native
- Fichero nano-core.dt: https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Q1/resolve/main/nano-core.dt
- Fichero nano-experts.dt: https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Q1/resolve/main/nano-experts.dt
- Fichero nano-vision.dt: https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Q1/resolve/main/nano-vision.dt
