# FastFlowLM/Ornith-1.5-9B-NPU2

## Resumen

Ornith-1.5-9B-NPU2 es una cuantizacion del modelo Ornith-1.5-9B de Ornith AI, empaquetada por FastFlowLM en formato `q4nx` para ejecutarse en la NPU AMD Ryzen AI (XDNA 2) mediante el runtime `flm`. El modelo base es un transformer denso de 9B parametros derivado de Qwen3.5-9B, con arquitectura hibrida que combina 24 capas de Gated DeltaNet (atencion lineal) con 8 capas de atencion completa, y un tower de vision heredado de Qwen3.5-9B. Su proposito principal es servir como modelo de agentes de codigo capaz de leer texto e imagenes, invocar herramientas y razonar antes de responder.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar modelos de 9B con capacidades de vision y tool calling directamente en la NPU integrada de un procesador Ryzen AI, sin GPU dedicada. Con un contexto de 32.768 tokens y cuantizacion Q4_K, el paquete ocupa 8,16 GB (7,13 GB de pesos del modelo mas 1,03 GB del tower de vision), lo que lo hace desplegable en portatiles y mini-PCs con 64 GB de DRAM. La licencia MIT sin restricciones de uso facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas Gated DeltaNet (atencion lineal) + 8 capas de atencion completa; tower de vision |
| Parametros totales | 9B (denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (valor por defecto) |
| Tipos de cuantizacion | Q4_K para matrices de atencion, DeltaNet y MLP; Q8_0 para output head (reempaquetado a Q4_K en NPU); BF16 para proyecciones alpha/beta de DeltaNet (copia Q8_0 para CPU), embeddings, normas y tower de vision |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | FLM `q4nx` (no cargable por otros runtimes) |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B emplea una arquitectura hibrida de 32 capas: 24 capas de Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente, y 8 capas de atencion completa intercaladas. El vocabulario es de 248.000 tokens. El tower de vision es identico al de Qwen3.5-9B. Sobre esta base, Ornith AI realizo un entrenamiento adicional orientado a agentes de codigo, partiendo de Qwen3.5-9B. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion Q4_K utiliza la matriz de importancia publicada por bartowski para el modelo Ornith-1.5-9B en GGUF. Segun la model card, los pesos cuantizados evaluados en CPU con llama.cpp alcanzan una divergencia KL de 0,0477 y un top-1 del 94,7% frente a BF16. En NPU, con evaluacion teacher-forced sobre 3.751 posiciones en 8 familias de tareas, la divergencia KL media es de 0,0540 y la coincidencia top-1 del 94,3%. La familia con mayor divergencia es `tools` (KL 0,2177, top-1 93,7%), mientras que `reason` obtiene la mejor fidelidad (KL 0,0247, top-1 96,9%).

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto, desactivable por peticion mediante `"think": false`.
- Entrada multimodal: texto e imagenes (pipeline `image-text-to-text`), con salida exclusivamente textual.
- Tool calling y function calling en formato XML de Qwen3.5, devuelto como `tool_calls` compatibles con la API de OpenAI.
- Soporte para agentes y razonamiento multi-paso, orientado especificamente a agentes de codigo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Contexto de 32.768 tokens para conversaciones largas y tareas con documentos extensos.
- El chat template conserva el razonamiento de turnos previos del asistente, que debe reenviarse como `reasoning_content`.

## Casos de uso

- Agentes de codigo en local: el modelo puede ejecutar bucles de razonamiento y tool calling sobre un repositorio, invocando herramientas de edicion y ejecucion de tests, gracias a su entrenamiento especifico para agentes de codigo y su contexto de 32.768 tokens.
- Asistente de desarrollo integrado en IDE: con tool calling en formato OpenAI y modo de pensamiento configurable, puede alternar entre respuestas rapidas (`"think": false`) y analisis profundos segun la tarea.
- Analisis de capturas y diagramas tecnicos: el tower de vision permite interpretar imagenes de interfaz, diagramas de arquitectura o errores en pantalla y generar texto explicativo o codigo correctivo.
- Automatizacion de atencion al cliente con contexto largo: la ventana de 32.768 tokens permite mantener conversaciones multi-turno con historial extenso y documentacion adjunta.
- Procesamiento de documentos con imagenes en entornos sin GPU: al ejecutarse en la NPU de un Ryzen AI, es adecuado para digitalizacion y extraccion de informacion en portatiles o equipos de escritorio con 64 GB de DRAM.
- Prototipado de pipelines multimodales en local: util para desarrolladores que necesitan validar flujos image-text-to-text sin depender de servicios en la nube, con licencia MIT sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta metricas de fidelidad de la cuantizacion frente a BF16:

| Metrica | Valor |
|---|---|
| KL divergence (CPU, llama.cpp) | 0,0477 |
| Top-1 vs BF16 (CPU) | 94,7% |
| KL divergence (NPU, teacher-forced, 3.751 posiciones) | 0,0540 |
| Top-1 vs BF16 (NPU) | 94,3% |

Desglose por familia de tareas en NPU:

| Familia | Posiciones | KL vs BF16 | Top-1 |
|---|---:|---:|---:|
| sweep | 446 | 0,0855 | 86,5% |
| chat | 177 | 0,0386 | 94,4% |
| reason | 1.846 | 0,0247 | 96,9% |
| code | 323 | 0,0368 | 94,4% |
| tools | 191 | 0,2177 | 93,7% |
| long | 192 | 0,0709 | 92,7% |
| vision | 320 | 0,0757 | 94,7% |
| multi | 256 | 0,0812 | 90,2% |
| **total** | **3.751** | **0,0540** | **94,3%** |

Rendimiento medido en AMD Ryzen AI 9 HX 370 (Strix Point, 64 GB DRAM), Ubuntu 24.04, modo de energia Performance:

| Contexto | 1k | 2k | 4k | 8k | 16k | 32k |
|---|---:|---:|---:|---:|---:|---:|
| Prefill (tokens/s) | 2.000 | 2.089 | 2.086 | 2.037 | 1.988 | 1.774 |
| Decode (tokens/s) | 10,0 | 9,9 | 9,7 | 9,2 | 8,4 | 7,2 |

## Requisitos de hardware

- NPU AMD Ryzen AI (XDNA 2) obligatoria: los ficheros `q4nx` no son cargables por otros runtimes.
- Tamano en disco: 8,2 GB en total (7,13 GB `model.q4nx`, 1,03 GB `vision_weight.q4nx`, 12,8 MB de tokenizer y configuracion).
- Memoria del sistema: la medicion de referencia se realizo en un equipo con 64 GB de DRAM (Ryzen AI 9 HX 370).
- No cabe en GPU consumer ni en GPU de datacenter: el formato es exclusivo de la NPU.
- Runtime: FastFlowLM (`flm`) version 1.0.17 o superior, primera version con soporte para este modelo.
- Comandos de ejecucion: `flm run ornith1.5:9b` o `flm serve ornith1.5:9b`.
- Latencia y throughput: prefill de 1.774 a 2.089 tokens/s y decode de 7,2 a 10,0 tokens/s segun contexto (1k a 32k), medidos con `flm bench`.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles para este paquete `q4nx`; el modelo base Ornith-1.5-9B en GGUF si es utilizable con llama.cpp segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-NPU2 | 9B denso | 32.768 | `q4nx` / FastFlowLM en NPU Ryzen AI | MIT | Hugging Face, 143 descargas |
| Ornith-1.5-9B (base) | 9B denso | No disponible | Pesos originales y GGUF (bartowski) | MIT | Hugging Face |
| Qwen3.5-9B | 9B denso | No disponible | Multiples runtimes (mismo layout de cuantizacion) | No disponible | Hugging Face |

El modelo es una cuantizacion especifica de Ornith-1.5-9B, por lo que su comparativa natural es con el modelo base (misma arquitectura y licencia, pero sin restriccion de runtime) y con Qwen3.5-9B (misma arquitectura y kernels, del que Ornith deriva). La ventaja diferencial de esta variante es la ejecucion en NPU con un consumo energetico reducido; la desventaja es la dependencia exclusiva de FastFlowLM y del hardware AMD Ryzen AI.

## Limitaciones y advertencias

- Los ficheros `q4nx` solo son cargables por FastFlowLM; no funcionan en vLLM, llama.cpp, Ollama ni TGI.
- Requiere hardware AMD Ryzen AI con NPU XDNA 2 y FLM >= v1.0.17; no hay soporte para GPU.
- La cuantizacion introduce divergencia respecto a BF16, especialmente en la familia `tools` (KL 0,2177, top-1 93,7%), lo que puede afectar la fiabilidad de llamadas a herramientas en produccion.
- El modo de pensamiento esta activado por defecto y consume tokens adicionales; debe desactivarse explicitamente con `"think": false` cuando no se necesite.
- El chat template conserva el razonamiento de turnos previos; si no se reenvia como `reasoning_content`, el comportamiento del modelo puede degradarse.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingue.
- Licencia MIT sin restricciones de uso comercial, heredada del modelo base.
- El throughput de decode (7,2-10,0 tokens/s) es bajo para aplicaciones interactivas exigentes, especialmente con contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/FastFlowLM/Ornith-1.5-9B-NPU2
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repositorio FastFlowLM: https://github.com/ROCm/FastFlowLM
- Guia del modelo: https://fastflowlm.com/docs/models/ornith1.5/
- Benchmarks: https://fastflowlm.com/docs/benchmarks/ornith1.5_results/
- Cuantizacion GGUF con matriz de importancia: https://huggingface.co/bartowski/Ornith-1.5-9B-GGUF
- Perfil de Ornith AI: https://huggingface.co/ornith-ai
- Perfil de bartowski: https://huggingface.co/bartowski
