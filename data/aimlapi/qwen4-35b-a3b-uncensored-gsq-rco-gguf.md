# aimlapi/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GSQ/RCO GGUF es una redistribución de cuantizaciones GGUF del modelo Qwen4-35B-A3B Uncensored, un modelo de mezcla de expertos (MoE) de la familia Qwen4 con 35B parámetros totales y aproximadamente 3B activos por token. El trabajo de edición de rechazos (abliteration), cuantización y evaluación corresponde a AtomicChat; el repositorio lo publica aimlapi como espejo sin cambios, orientado a su uso con llama.cpp y a su servicio gestionado vía API compatible con OpenAI.

La relevancia de esta ficha está en la optimización de cuantizaciones: los archivos IQ3_S compactos (28,13 GB) reducen el tamaño un 9,5% respecto al IQ3_S estándar (31,09 GB) manteniendo una calidad similar en MMLU (145/200 frente a 142/200, diferencia dentro del ruido de muestreo) y mejorando la velocidad de decodificación en H100. Se incluyen dos variantes de asignación de bits: RCO (asignación por tensor según el esquema ISTA) y GSQ (re-redondeo de 3.317 filas de la capa de salida).

El modelo base es un MoE de la serie Qwen4 con contexto de 262.144 tokens y salida de hasta 32.768 tokens, con modo de razonamiento previo a la respuesta. La licencia es Apache 2.0. El repositorio tiene 255,1 GB y, en el momento de la consulta, cero descargas y un like, lo que indica una publicación muy reciente (diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, familia Qwen4 |
| Parametros totales | 56.376.690.560 (según safetensors del modelo base); 35B nominales según nomenclatura |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ1_S, IQ2_S, IQ3_XXS, Q2_K_XL, IQ3_S (variantes RCO y GSQ) en GGUF; BF16 en el modelo base |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 en el repositorio base |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos: 35B parámetros totales con aproximadamente 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 3B pero con la capacidad representacional de un modelo mucho mayor. El contexto alcanza 262.144 tokens y la generación de salida llega a 32.768 tokens. El modelo razona antes de responder, por lo que consume tokens en una fase interna de pensamiento previa a la respuesta final.

Sobre el modelo base, AtomicChat aplicó una edición de rechazos (abliteration) para eliminar comportamientos de negativa, generando los pesos BF16 Uncensored. A partir de ahí se producen las cuantizaciones GGUF de este repositorio mediante dos técnicas: RCO, que asigna el número de bits por componente del modelo siguiendo el esquema de asignación ISTA IQ3_S (documentado en el paper arXiv:2605.00649), y GSQ, que re-redondea 3.317 filas de la capa de salida eligiendo para cada fila la versión de menor error entre los códigos originales, GPTQ y redondeo Gumbel-Softmax (paper arXiv:2604.18556). El resultado son archivos más pequeños y rápidos sin cambiar el tamaño ni el número de parámetros. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las fases de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (262.144 tokens).
- Razonamiento previo a la respuesta (modo de pensamiento interno); es necesario reservar tokens para esa fase si se fija `max_tokens`.
- Razonamiento matemático y de propósito general evaluado en MMLU (resultados en la sección de benchmarks).
- Soporte de decodificación especulativa mediante MTP (multi-token prediction) en llama.cpp, con ganancias de velocidad medidas.
- Compatibilidad con la API de AI/ML API en formatos OpenAI Chat Completions, OpenAI Responses y Anthropic Messages.
- Capacidades multilingües limitadas: la model card declara únicamente inglés.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni uso como agente multi-paso; deben considerarse no disponibles salvo verificación directa.

## Casos de uso

- Despliegue local en GPU de 24-28 GB: el archivo IQ3_S (28,13 GB) o IQ2_S (24,91 GB) permite ejecutar un MoE de 35B en tarjetas consumer de gama alta o en A100 de 40 GB, con calidad MMLU de 145/200 y 144/200 respectivamente.
- Servicio de inferencia con llama.cpp: `llama-server` con el archivo RCO recomendado y `--spec-type draft-mtp --spec-draft-n-max 3` ofrece decodificación de hasta 136,4 tok/s en H100 PCIe, adecuado para prototipos y entornos de desarrollo.
- Evaluación de cuantizaciones: los pares RCO/GSQ con métricas KL y MMLU publicadas permiten comparar estrategias de asignación de bits en un MoE real antes de adoptar una en producción.
- Generación de texto sin restricciones de rechazo: el abliteration elimina las negativas del modelo base, útil en investigación sobre seguridad, red teaming y análisis de comportamiento de modelos.
- Integración vía API compatible con OpenAI: el identificador `aimlapi/qwen4-35b-a3b-uncensored` permite usar el modelo sin hardware local desde SDK de OpenAI, con contexto de 262.144 tokens para documentos largos.
- Procesamiento de documentos extensos: la ventana de 262.144 tokens admite resúmenes y análisis de contratos, informes o bases de código de gran tamaño en una sola pasada.
- Investigación sobre cuantización extrema: los archivos IQ1_S (21,48 GB) permiten estudiar la degradación de calidad (99/200 en MMLU) en escenarios de memoria muy limitada.

## Benchmarks y rendimiento

Resultados publicados por el autor (MMLU sobre 200 preguntas; velocidad en tokens/s de decodificación):

| Archivo | Tamano (GB) | MMLU / 200 | MTP off (tok/s) | MTP on (tok/s) | Hardware |
|---|---:|---:|---:|---:|---|
| IQ3_S RCO | 28,13 | 145 | 130,1 | 136,4 | H100 PCIe 80 GB |
| IQ3_S GSQ | 28,13 | 145 | 125,8 | 135,1 | H100 PCIe 80 GB |
| IQ3_S estandar (AD) | 31,09 | 142 | 123,9 | 126,6 | H100 PCIe 80 GB |
| IQ3_XXS RCO | 27,06 | 136 | 106,0 | 121,7 | A100 SXM4 40 GB |
| IQ3_XXS GSQ | 27,06 | 136 | 106,2 | 121,3 | A100 SXM4 40 GB |
| Q2_K_XL RCO | 25,98 | 142 | 106,8 | 121,5 | A100 SXM4 40 GB |
| Q2_K_XL GSQ | 25,98 | 142 | 106,9 | 124,4 | A100 SXM4 40 GB |
| IQ2_S RCO | 24,91 | 145 | 108,0 | 116,2 | A100 SXM4 40 GB |
| IQ2_S GSQ | 24,91 | 144 | 108,1 | 116,0 | A100 SXM4 40 GB |
| IQ1_S RCO | 21,48 | 99 | 113,0 | 116,9 | A100 SXM4 40 GB |
| IQ1_S GSQ | 21,48 | 98 | 113,1 | 117,8 | A100 SXM4 40 GB |

Métricas KL de divergencia respecto al modelo de referencia: IQ3_XXS 0,24115 (RCO) y 0,24122 (GSQ); Q2_K_XL 0,29754 y 0,29766; IQ2_S 0,36221 y 0,36240; IQ1_S 0,94056 y 0,94074. El autor advierte que las tres respuestas correctas adicionales de los archivos compactos están dentro del ruido de muestreo y no deben interpretarse como una mejora de calidad. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 28,13 GB para IQ3_S; 27,06 GB para IQ3_XXS; 25,98 GB para Q2_K_XL; 24,91 GB para IQ2_S; 21,48 GB para IQ1_S. Añadir margen para el contexto y el estado de la KV cache.
- GPU recomendadas: H100 PCIe 80 GB (mediciones del autor), A100 SXM4 40 GB (mediciones de las variantes pequeñas). Cualquier GPU con 24-28 GB o más puede ejecutar los archivos compactos.
- GPU consumer: los archivos IQ2_S e IQ3_S caben en tarjetas de 24 GB (RTX 3090, RTX 4090) con margen ajustado; IQ1_S permite configuraciones de 21-22 GB.
- Despliegue: llama.cpp con build compatible con Qwen4 (commit 72a780e6a6b5e64aee96379f67765760003d7948), mediante `llama-server`; también disponible como servicio gestionado en AI/ML API con identificador `aimlapi/qwen4-35b-a3b-uncensored`. No se documentan opciones para vLLM, TGI u Ollama en la información proporcionada.
- Throughput: hasta 136,4 tok/s en H100 con MTP activado (IQ3_S RCO); entre 106 y 124 tok/s en A100 SXM4 40 GB según archivo y MTP. La latencia no se publica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (200) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored IQ3_S RCO (este) | 35B totales / ~3B activos | 262.144 | 145 | Apache 2.0 | GGUF en HF, API gestionada |
| Qwen4-35B-A3B Uncensored IQ3_S estandar | 35B totales / ~3B activos | 262.144 | 142 | Apache 2.0 | GGUF en HF (AtomicChat) |
| Qwen4-35B-A3B Uncensored BF16 | 35B totales / ~3B activos | 262.144 | no disponible | Apache 2.0 | BF16 en HF (AtomicChat) |

No se dispone en la información proporcionada de datos de otros modelos de la misma categoría (por ejemplo, otros MoE de ~35B con ~3B activos) para una comparación cruzada. Los datos de la tabla anterior proceden exclusivamente de las mediciones del autor.

## Limitaciones y advertencias

- El proceso de abliteration elimina las negativas de rechazo del modelo base; esto puede facilitar la generación de contenido dañino o no deseado y requiere filtros y políticas de uso adicionales en producción.
- La model card declara únicamente inglés; el rendimiento en castellano u otros idiomas no está verificado y puede degradarse.
- Riesgo de alucinación inherente a los modelos de lenguaje, sin mitigaciones documentadas en la información disponible.
- El modo de razonamiento consume tokens antes de la respuesta; si se fija `max_tokens` sin margen, la respuesta puede devolverse vacía.
- IQ1_S pierde calidad de forma severa (99/200 en MMLU frente a 145/200 del IQ3_S); solo debe usarse si no cabe ningún archivo mayor.
- Las diferencias de MMLU entre archivos compactos y el estándar están dentro del ruido de muestreo; no deben interpretarse como mejoras de calidad.
- Las velocidades publicadas corresponden a H100 PCIe 80 GB y A100 SXM4 40 GB; no son extrapolables a GPU consumer.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado y sobre el cumplimiento normativo recae en el desplegador.
- El repositorio tiene cero descargas y un like en el momento de la consulta; se trata de una publicación muy reciente sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aimlapi/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Modelo base (BF16): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-BF16
- GGUFs estándar de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Ficha API del modelo: https://huggingface.co/aimlapi/Qwen4-35B-A3B-Uncensored
- Asignación RCO ISTA: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/blob/5ad37d0645bfce69cab202c1077fad1243e25bed/tensor-allocation/Qwen4-35B-A3B-GSQ-RCO-IQ3_S.rco-allocation.txt
- Paper RCO: https://arxiv.org/abs/2605.00649
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Build de llama.cpp compatible: https://github.com/ggml-org/llama.cpp/tree/72a780e6a6b5e64aee96379f67765760003d7948
- Servicio API: https://aimlapi.com/models/aimlapi-qwen4-35b-a3b-uncensored
