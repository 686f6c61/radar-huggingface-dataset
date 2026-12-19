# FastFlowLM/Ornith-1.5-9B-NPU2

## Resumen

Ornith-1.5-9B-NPU2 es una cuantizacion del modelo Ornith-1.5-9B de Ornith AI, empaquetada por FastFlowLM en formato `q4nx` para ejecutarse en la NPU XDNA 2 de los procesadores AMD Ryzen AI. El modelo base es un transformer denso de 9.000 millones de parametros y 32 capas que combina atencion lineal Gated DeltaNet (24 capas) con atencion completa (8 capas), e incorpora una torre de vision identica a la de Qwen3.5-9B. Esta pensado para agentes de programacion que leen texto e imagenes, invocan herramientas y razonan antes de responder.

La relevancia de esta ficha reside en que demuestra la viabilidad de ejecutar un modelo multimodal de 9B con contexto de 32.768 tokens integramente en la NPU de un portatil Copilot+ con 64 GB de DRAM, sin GPU dedicada. La cuantizacion Q4_K con matriz de importancia de bartowski mantiene una coincidencia top-1 del 94,2 % frente al modelo BF16 en 3.754 posiciones evaluadas, con un coste de decodificacion de 6,8 a 9,2 tokens por segundo segun la longitud de contexto.

El modelo se distribuye bajo licencia MIT sin restricciones de uso, y requiere FastFlowLM v1.0.17 o superior. Los ficheros `q4nx` no son cargables por otros runtimes como llama.cpp o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas Gated DeltaNet (atencion lineal) + 8 capas de atencion completa, con torre de vision |
| Parametros totales | 9B (denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (valor por defecto) |
| Tipos de cuantizacion | Q4_K para matrices de atencion, Gated DeltaNet y MLP; Q8_0 para la cabeza de salida; BF16 para proyecciones alpha/beta de DeltaNet, embeddings, normas y torre de vision |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `q4nx` (formato propio de FastFlowLM, no compatible con otros runtimes) |
| Vocabulario | 248.000 tokens |
| Entrada / salida | Texto e imagenes como entrada; texto como salida |
| Repositorio | 8,2 GB en total; `model.q4nx` 7,13 GB, `vision_weight.q4nx` 1,03 GB |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B parte de Qwen3.5-9B y se entrena adicionalmente sobre la misma arquitectura para tareas de agentes de programacion. La arquitectura combina 24 capas de Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente que reduce el coste de contexto largo, con 8 capas de atencion completa intercaladas. El vocabulario es de 248.000 tokens y la torre de vision es identica a la de Qwen3.5-9B, lo que permite procesar imagenes junto con texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal de esta publicacion no esta en el modelo base sino en el pipeline de cuantizacion y despliegue: FastFlowLM cuantiza los pesos a Q4_K usando la matriz de importancia publicada por bartowski, mantiene en BF16 las partes sensibles (embeddings, normas, proyecciones alpha/beta de DeltaNet y torre de vision) y compila kernels especificos para la NPU XDNA 2 de AMD con los kernels de Qwen3.5-9B. El resultado son dos ficheros `q4nx` (pesos del modelo y pesos de vision) que se ejecutan mediante `flm run` o `flm serve`. El modo de razonamiento (etiquetas think) esta activado por defecto y se puede desactivar por peticion con `"think": false`.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento activado por defecto (etiquetas think), desactivable por peticion.
- Comprension de imagenes: entrada image-text-to-text con torre de vision heredada de Qwen3.5-9B.
- Generacion de codigo y tareas de programacion orientadas a agentes.
- Tool calling en formato XML de Qwen3.5, devuelto como `tool_calls` de OpenAI.
- Soporte de agentes: la plantilla de chat conserva el razonamiento de turnos anteriores del asistente, que debe reenviarse como `reasoning_content`.
- Contexto de 32.768 tokens, adecuado para conversaciones multi-turno y documentos largos.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Ejecucion en NPU AMD Ryzen AI (XDNA 2) mediante FastFlowLM, con fallback de calculo en CPU para ciertas proyecciones.

## Casos de uso

- Agentes de programacion en local: el modelo puede leer fragmentos de codigo e imagenes de diagramas o capturas, invocar herramientas mediante tool calling y razonar antes de proponer cambios, todo dentro de una NPU de portatil sin GPU dedicada.
- Asistente de desarrollo integrado en el IDE: con 32.768 tokens de contexto y conservacion del razonamiento previo, puede mantener sesiones largas de refactorizacion o depuracion reenviando `reasoning_content` en cada turno.
- Atencion al cliente multimodal: admite texto e imagenes en la entrada, por lo que puede gestionar consultas con capturas de pantalla o fotografias de producto en conversaciones multi-turno.
- Automatizacion de tareas de oficina en portatiles Copilot+: al ejecutarse en la NPU con 64 GB de DRAM compartida, permite procesar documentos y capturas sin depender de la nube ni de una GPU.
- Analisis de documentacion tecnica con imagenes: la torre de vision permite extraer informacion de diagramas, tablas escaneadas y figuras tecnicas junto con el texto circundante.
- Prototipado de pipelines de agentes con tool calling: el formato XML de Qwen3.5 y la salida en `tool_calls` de OpenAI facilitan la integracion con frameworks de agentes existentes.
- Evaluacion de modelos en entornos con restricciones de privacidad: al ser MIT y ejecutarse localmente en NPU, es apto para datos que no pueden salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye una evaluacion de fidelidad de la cuantizacion frente al modelo BF16, con decodificacion forzada por profesor sobre 3.754 posiciones en 8 familias de tareas:

| Familia de tarea | Posiciones | KL vs BF16 | Coincidencia top-1 |
|---|---:|---:|---:|
| sweep | 446 | 0,0857 | 85,4 % |
| chat | 177 | 0,0359 | 94,9 % |
| reason | 1.846 | 0,0232 | 97,2 % |
| code | 384 | 0,0370 | 95,1 % |
| tools | 191 | 0,2206 | 93,7 % |
| long | 192 | 0,0703 | 92,2 % |
| vision | 320 | 0,0597 | 94,1 % |
| multi | 198 | 0,0867 | 87,4 % |
| **Total** | **3.754** | **0,0515** | **94,2 %** |

En CPU con llama.cpp, los pesos cuantizados solos alcanzan KL 0,0477 y top-1 del 94,7 % frente a BF16. Las cifras no son comparables con mediciones sobre texto de corpus, ya que se calculan alimentando al modelo con la propia salida greedy del BF16 en cada posicion.

Rendimiento medido en un AMD Ryzen AI 9 HX 370 (Strix Point, 64 GB DRAM), Ubuntu 24.04, FLM v1.0.17, modo de energia por defecto (Performance), media de 3 ejecuciones con `flm bench`:

| Contexto | 1k | 2k | 4k | 8k | 16k | 32k |
|---|---:|---:|---:|---:|---:|---:|
| Prefill (tokens/s) | 397 | 425 | 441 | 446 | 451 | 420 |
| Decode (tokens/s) | 9,2 | 9,1 | 8,9 | 8,4 | 7,8 | 6,8 |

## Requisitos de hardware

- NPU AMD XDNA 2 (Ryzen AI) obligatoria para el formato `q4nx`; el modelo no es cargable en llama.cpp, vLLM u otros runtimes.
- Memoria: el repositorio ocupa 8,2 GB (`model.q4nx` 7,13 GB + `vision_weight.q4nx` 1,03 GB + 12,8 MB de tokenizer, plantilla y configuracion). La configuracion de referencia usa 64 GB de DRAM compartida.
- Hardware de referencia: AMD Ryzen AI 9 HX 370 (Strix Point) con 64 GB DRAM. No se especifican otros procesadores compatibles.
- No cabe en GPU consumer ni en GPU de datacenter: el formato de pesos es exclusivo de la NPU de AMD.
- Despliegue: FastFlowLM v1.0.17 o superior, con `flm run ornith1.5:9b` o `flm serve ornith1.5:9b`. No hay soporte para Ollama, TGI, vLLM ni llama.cpp con estos ficheros.
- Rendimiento: prefill entre 397 y 451 tokens/s segun contexto; decodificacion entre 9,2 tokens/s a 1k y 6,8 tokens/s a 32k.

## Comparativa con modelos similares

No se dispone de datos de comparativas con otros modelos en la informacion proporcionada. Como referencia estructural, el modelo base Ornith-1.5-9B deriva de Qwen3.5-9B (misma arquitectura hibrida Gated DeltaNet + atencion completa, misma torre de vision y mismo vocabulario de 248.000 tokens), pero no se han publicado cifras comparativas de rendimiento entre ambos en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Formato / runtime |
|---|---|---|---|---|
| Ornith-1.5-9B-NPU2 | 9B denso | 32.768 | MIT | `q4nx` / FastFlowLM en NPU AMD |
| Ornith-1.5-9B (base) | 9B denso | No disponible | MIT | No disponible |
| Qwen3.5-9B | 9B denso | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los ficheros `q4nx` solo funcionan con FastFlowLM v1.0.17 o superior sobre NPU AMD XDNA 2; no hay portabilidad a otros runtimes ni a GPU.
- La cuantizacion introduce divergencia frente al BF16: la familia `tools` presenta el mayor KL (0,2206) y la menor coincidencia top-1 (93,7 %), seguida de `sweep` (85,4 %) y `multi` (87,4 %). En tareas de invocacion de herramientas y razonamiento multi-paso la fidelidad es menor que en `reason` (97,2 %).
- El modo de pensamiento esta activado por defecto y consume tokens adicionales; debe desactivarse explicitamente con `"think": false` cuando no se necesite.
- La plantilla de chat conserva el razonamiento de turnos previos del asistente; si no se reenvia como `reasoning_content`, el comportamiento del modelo puede degradarse.
- No se especifican idiomas soportados; no hay garantia documentada de rendimiento multilingue fuera del ingles.
- El throughput de decodificacion cae de 9,2 a 6,8 tokens/s al pasar de 1k a 32k de contexto, lo que limita la interactividad en conversaciones largas.
- No hay datos publicados de sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- La licencia MIT no impone restricciones de uso comercial, pero el modelo base y la matriz de importancia proceden de terceros (Ornith AI, Qwen, bartowski) cuyas condiciones deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FastFlowLM/Ornith-1.5-9B-NPU2
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repositorio FastFlowLM: https://github.com/ROCm/FastFlowLM
- Guia del modelo: https://fastflowlm.com/docs/models/ornith1.5/
- Benchmarks: https://fastflowlm.com/docs/benchmarks/ornith1.5_results/
- Matriz de importancia (bartowski): https://huggingface.co/bartowski/Ornith-1.5-9B-GGUF
- Organizacion Ornith AI: https://huggingface.co/ornith-ai
- Organizacion bartowski: https://huggingface.co/bartowski
