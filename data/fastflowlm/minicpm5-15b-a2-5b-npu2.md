# FastFlowLM/MiniCPM5-15B-A2.5B-NPU2

## Resumen

MiniCPM5-15B-A2.5B-NPU2 es una cuantización del modelo MiniCPM5-15B-A2.5B de OpenBMB, empaquetada por FastFlowLM para ejecutarse en la NPU AMD XDNA 2 (presente en los procesadores Ryzen AI de AMD). El modelo base es un transformer de tipo mixture-of-experts (MoE) con 15 000 millones de parámetros totales y aproximadamente 2500 millones activos por token, lo que permite un equilibrio entre capacidad y coste computacional. Esta versión concreta no es un modelo nuevo, sino una distribución de pesos en formato propietario `q4nx` del runtime FLM, pensada exclusivamente para inferencia en NPU.

El problema que resuelve es la ejecución local eficiente de un modelo de 15B en hardware de consumo con NPU integrada, sin necesidad de GPU dedicada. FastFlowLM ha aplicado una cuantización Q4_K guiada por una importance matrix publicada por bartowski, logrando una divergencia KL de 0,097 en WikiText-2 y 0,052 en código respecto al modelo BF16, con un paquete de 9,2 GB. La relevancia actual radica en que permite desplegar un modelo con ventana de 128K tokens y soporte de tool calling en portátiles y mini-PC con Ryzen AI MAX+, un nicho en crecimiento para inferencia local privada.

La arquitectura del modelo base combina 28 capas (una densa y 27 con 160 expertos enrutados, 16 activos más uno compartido), atención con grouped-query attention y output gate, y un vocabulario de 130 560 tokens. El modelo soporta modo de razonamiento (thinking) activado por defecto y desactivable por petición, además de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (28 capas: 1 densa + 27 con 160 expertos enrutados, 16 activos + 1 compartido), grouped-query attention con output gate |
| Parametros totales | 15B (aproximado) |
| Parametros activos | ~2.5B por token |
| Longitud de contexto | 128K tokens (por defecto) |
| Tipos de cuantizacion | Q4_K (4.5 bits/peso) en atención, FFN densa y expertos; lm_head Q8_0; embeddings BF16; router BF16 (sesgo de experto FP32); norms BF16. Formato propietario `q4nx` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `q4nx` (formato propio de FastFlowLM, no cargable por otros runtimes) |
| Vocabulario | 130 560 tokens |
| Tamano del paquete | 9.2 GB |
| Runtime requerido | FLM >= v1.0.15 |
| Hardware objetivo | NPU AMD XDNA 2 (Ryzen AI) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B emplea una arquitectura transformer con mezcla de expertos: de sus 28 capas, la primera es densa y las 27 restantes contienen 160 expertos enrutados cada una, de los cuales 16 se activan por token junto con un experto compartido. La atención usa grouped-query attention con una compuerta de salida (output gate), y el vocabulario alcanza los 130 560 tokens. Esta configuración permite 15B parámetros totales con solo ~2.5B activos, reduciendo el coste de inferencia manteniendo la capacidad del modelo.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card de esta distribución se centra exclusivamente en el proceso de cuantización: FastFlowLM cuantizó el GGUF BF16 de bartowski usando la importance matrix `MiniCPM5-15B-A2.5B-imatrix.gguf` (calculada sobre el set de calibración `MiniCPM5-15B-A2.5B-calibration-v6.txt`), asignando Q4_K a todas las matrices, Q8_0 al lm_head y BF16 a embeddings, router y norms. La innovación técnica destacable es la ejecución completa de prefill y decode (incluido el lm_head) en la NPU, con kernels Q4_K nativos y una divergencia KL de 0,005 a 0,020 respecto a una ejecución CPU de los mismos pesos.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 128K tokens.
- Modo de razonamiento (thinking) activado por defecto según la plantilla de chat, desactivable por petición mediante etiquetas think.
- Tool calling / function calling, según los tags del modelo y la model card.
- Razonamiento multi-paso y uso en agentes (implícito por el soporte de tool calling y thinking).
- Generación de código (la model card reporta métricas de divergencia KL específicas para prompts de código).
- Razonamiento matemático (métricas de KL reportadas para prompts de matemáticas).
- Procesamiento de documentos largos (hasta 2.7K tokens en las pruebas de KL, con contexto de hasta 128K).
- Entrada y salida exclusivamente de texto (text in, text out); sin visión ni audio.
- Capacidades multilingües: no disponible (no se especifican idiomas).

## Casos de uso

- Asistente conversacional local en portátiles con Ryzen AI: el modelo se ejecuta íntegramente en la NPU XDNA 2 con ~16 GB de memoria, permitiendo un asistente privado sin GPU dedicada ni conexión a la nube, con decodificación de 24,9 tokens/s a contexto 1K.
- Automatización de agentes con tool calling: el soporte de function calling y modo thinking permite construir agentes que invocan APIs externas y razonan en varios pasos, con la ventaja de ejecutarse en hardware de consumo.
- Procesamiento de documentos largos: la ventana de 128K tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o expedientes completos en una sola pasada, aunque el rendimiento decae a 12,4 tokens/s a 32K de contexto.
- Generación de código en entornos con requisitos de privacidad: el modelo puede asistir en tareas de programación dentro de un IDE local sin enviar código a servicios externos, aprovechando la decodificación en NPU.
- Atención al cliente automatizada en infraestructura propia: conversaciones multi-turno con contexto largo y tool calling para consultar sistemas internos, desplegado con `flm serve` en un equipo con Ryzen AI MAX+.
- Prototipado e investigación en edge AI: investigadores que necesitan evaluar modelos MoE de 15B en hardware sin GPU pueden usar esta distribución para medir latencia, throughput y calidad en NPU, con `flm bench` como herramienta de referencia.
- Despliegue en mini-PC y estaciones de trabajo silenciosas: el bajo consumo de la NPU frente a una GPU dedicada hace viable el modelo en entornos de oficina o embebidos donde el ruido y la potencia son limitados.

## Benchmarks y rendimiento

La model card no reporta benchmarks estándar (MMLU, HumanEval, GSM8K) del modelo base. Sí proporciona métricas de fidelidad de cuantización (divergencia KL respecto a BF16, menor es mejor):

| Pesos | WikiText-2 (KL) | Código (KL) |
|---|---:|---:|
| GGUF Q4_K_M oficial (Q4_K / Q6_K mixto) | 0.053 | 0.032 |
| Todo Q4_K, sin importance matrix | 0.189 | 0.095 |
| Todo Q4_K con imatrix de bartowski (este paquete) | 0.097 | 0.052 |

Rendimiento en NPU (AMD Ryzen AI MAX+ PRO 395, Strix Halo, 128 GB, FLM v1.0.15, modo Performance):

| Contexto | 1K | 2K | 4K | 8K | 16K | 32K |
|---|---:|---:|---:|---:|---:|---:|
| Prefill (tokens/s) | 1032 | 1267 | 1331 | 1132 | 867 | 594 |
| Decode (tokens/s) | 24.9 | 24.2 | 22.7 | 20.2 | 16.7 | 12.4 |

Divergencia KL en NPU (bf16 compute) respecto a CPU con los mismos pesos Q4_K: 0,005 a 0,020 en prompts cortos de chat, multi-turno, matemáticas, código, tool-call y documentos de 2,7K tokens.

## Requisitos de hardware

- NPU AMD XDNA 2 obligatoria (procesadores Ryzen AI); el formato `q4nx` no es cargable por otros runtimes.
- Memoria: ~16 GB una vez cargado con contexto de 128K por defecto; hasta ~21,5 GB al mantener un prompt completo de 128K.
- GPU dedicada: no necesaria; el modelo no está pensado para GPU (formato propietario).
- Cabe en equipos con Ryzen AI MAX+ (Strix Halo, 128 GB); en configuraciones con menos memoria unificada, el contexto máximo se verá limitado por el consumo de ~21,5 GB.
- Despliegue: exclusivamente mediante FastFlowLM (`flm`), versión >= v1.0.15. Comandos: `flm run minicpm5:15b-a2.5b` o `flm serve minicpm5:15b-a2.5b`.
- No compatible con vLLM, llama.cpp, Ollama ni TGI (el formato `q4nx` es propio de FLM).
- Throughput medido: prefill de 594 a 1331 tokens/s según contexto; decode de 12,4 a 24,9 tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Runtime / formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-NPU2 (este) | 15B | ~2.5B | 128K | Apache 2.0 | FLM, `q4nx`, NPU XDNA 2 |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B | ~2.5B | 128K | Apache 2.0 | safetensors/GGUF, GPU/CPU |
| bartowski/MiniCPM5-15B-A2.5B-GGUF | 15B | ~2.5B | 128K | Apache 2.0 | GGUF, llama.cpp y derivados |

La comparativa se limita a las variantes del mismo modelo base, ya que la información proporcionada no incluye datos de rendimiento de modelos alternativos de otros autores. No se dispone de benchmarks estándar para comparar calidad entre el modelo base y esta cuantización más allá de las métricas de divergencia KL.

## Limitaciones y advertencias

- Formato propietario: los pesos `q4nx` solo funcionan con FastFlowLM >= v1.0.15; no se pueden cargar en vLLM, llama.cpp, Ollama ni otros runtimes, lo que limita la portabilidad.
- Dependencia de hardware: requiere una NPU AMD XDNA 2; no se ejecuta en GPU NVIDIA/AMD ni en CPU genérica.
- Solo texto: no hay soporte de visión, audio ni otras modalidades.
- Idiomas soportados no especificados: no se puede garantizar calidad multilingüe sin evaluación adicional.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se reportan evaluaciones de factualidad en la información disponible.
- Sesgos: no se documentan sesgos conocidos en la model card; el modelo base tampoco los detalla en la información proporcionada.
- Pérdida de calidad por cuantización: la divergencia KL de 0,097 en WikiText-2 frente a BF16 implica una degradación medible, mayor que la del GGUF Q4_K_M oficial (0,053), aunque menor que una cuantización Q4_K sin imatrix (0,189).
- Rendimiento decreciente con contexto: decode cae de 24,9 a 12,4 tokens/s entre 1K y 32K de contexto, lo que puede afectar a aplicaciones interactivas con prompts largos.
- Consumo de memoria elevado en contexto máximo: hasta ~21,5 GB con un prompt de 128K, lo que puede exceder la memoria unificada de equipos con menos de 32 GB.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del runtime FLM y del hardware NPU condiciona el despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FastFlowLM/MiniCPM5-15B-A2.5B-NPU2
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio de FastFlowLM: https://github.com/FastFlowLM/FastFlowLM
- GGUF e imatrix de bartowski: https://huggingface.co/bartowski/MiniCPM5-15B-A2.5B-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
