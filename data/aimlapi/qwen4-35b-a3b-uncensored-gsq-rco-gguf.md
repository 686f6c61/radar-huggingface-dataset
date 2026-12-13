# aimlapi/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF es una versión cuantizada en formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, a la que se le han eliminado los mecanismos de rechazo mediante la técnica de abliteration. La publica el equipo de aimlapi en colaboración con Atomic Chat, que aporta el adaptador de eliminación de rechazos Uncensored 1.8, fusionado directamente en los pesos del modelo base. El resultado es un modelo de mezcla de expertos (MoE) de 35B parámetros totales con 3B activos por token, pensado para ejecución local en llama.cpp.

El interés técnico principal está en la cuantización: se aplica el método GSQ-RCO de ISTA-DASLab, que asigna bits por tensor en lugar de usar una disposición fija. Según la model card, el archivo IQ3_S pasa de 31,09 GB a 28,13 GB y genera un 5 % más rápido en una H100 en pruebas de respuesta corta (7,7 % con MTP), manteniendo el MMLU dentro del ruido estadístico (145 frente a 142 de 200). El coste es una pequeña deriva respecto al Qwen original: la coincidencia top-1 cae del 86,66 % al 83,97 % y la KL sube de 0,141 a 0,206.

El modelo se distribuye con licencia Apache 2.0 y está etiquetado únicamente para inglés. La model card indica soporte de razonamiento, tool calling y una ventana de contexto de 262K en el endpoint alojado de AI/ML API, aunque esta ficha se centra en los archivos GGUF del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, basada en Qwen4-35B-A3B |
| Parámetros totales | 56.376.690.560 (según safetensors del repo; la model card lo denomina 35B) |
| Parámetros activos | 3B (aproximado, según nomenclatura A3B) |
| Longitud de contexto | 262K (según el endpoint alojado de AI/ML API; no se detalla para los GGUF) |
| Tipos de cuantización | IQ1_S, IQ2_S, IQ3_XXS, IQ3_S, Q2_K_XL, en variantes RCO y GSQ |
| Idiomas soportados | Inglés (etiqueta del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura de mezcla de expertos con 35B parámetros totales y 3B activos por token, lo que permite un coste de inferencia muy inferior al de un modelo denso del mismo tamaño. Sobre esa base, el equipo de Atomic Chat aplica su adaptador de eliminación de rechazos Uncensored 1.8, que se fusiona en los pesos. No se detalla en la información disponible el volumen de tokens de entrenamiento del modelo base ni la composición del dataset; tampoco se especifica si hubo RLHF o DPO en la fase original.

La innovación destacable está en la cuantización. El método RCO (referenciado en el paper arXiv:2605.00649) asigna bits por tensor en lugar de una disposición fija, lo que reduce el tamaño del archivo y mejora la velocidad de decodificación. GSQ (arXiv:2604.18556) es una técnica experimental que re-redondea 3.317 filas de la capa de salida; según la model card, no aporta mejoras en las pruebas realizadas (mismo MMLU, KL ligeramente superior y menor velocidad que RCO), por lo que los autores recomiendan usar los archivos RCO. Todos los archivos incluyen la tabla n-gram IQ4_NL y la cabeza MTP (multi-token prediction) integradas.

## Capacidades

- Generación de texto conversacional en inglés, con el modo de razonamiento del modelo base (etiquetas think) y tool calling, según la model card.
- Razonamiento multi-paso y soporte de agentes, heredado de Qwen4-35B-A3B.
- Tool calling y function calling, indicado en la descripción del endpoint alojado.
- Capacidades multilingües limitadas: el repo solo declara inglés.
- Sin mecanismos de rechazo: el adaptador Uncensored 1.8 elimina las respuestas de negativa del modelo original.
- Decodificación especulativa mediante la cabeza MTP incluida en los archivos GGUF, con ganancias de velocidad medidas de hasta un 7,7 % en H100.
- No se mencionan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un MoE abliterado frente al original, comparando tasas de rechazo, deriva KL y coincidencia top-1 en distintos conjuntos de prompts.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa con temáticas que el modelo base rechazaría, ejecutada localmente en llama.cpp con los archivos IQ3_S de 28,13 GB.
- Despliegue local en estaciones de trabajo: con 28 GB en IQ3_S cabe en GPUs de 40-48 GB (A100 40 GB, RTX 6000 Ada) y ofrece 130 tok/s en H100 según la model card, adecuado para prototipado sin depender de la nube.
- Evaluación de cuantizaciones: el repositorio incluye variantes RCO y GSQ del mismo tamaño, lo que permite medir el impacto del re-redondeo de la capa de salida en MMLU, KL y velocidad en un entorno controlado.
- Fine-tuning posterior sobre dominio específico: al ser Apache 2.0 y estar en GGUF, sirve como referencia para comparar antes y después de un ajuste, aunque el fine-tuning requeriría volver a los pesos originales.
- Pruebas de robustez de pipelines: útil para verificar cómo se comportan sistemas de moderación o filtros de salida frente a un modelo sin rechazos, midiendo falsos negativos y deriva de contenido.
- Servicio de API compatible con OpenAI: la model card indica que el endpoint `aimlapi/qwen4-35b-a3b-uncensored` es compatible con endpoints y ofrece 262K de contexto, con precio de 0,12 USD por millón de tokens de entrada y 0,90 USD por millón de salida tras el periodo gratuito.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a MMLU con 200 preguntas (el azar puntúa unas 50 de 200) y a velocidad de decodificación en tokens por segundo. La tabla de H100 PCIe 80 GB compara el archivo stock anterior con las variantes RCO y GSQ; la tabla de A100 SXM4 40 GB cubre los archivos pequeños y no es comparable en velocidad con la anterior.

| Archivo | Tamaño (GB) | MMLU / 200 | MTP off (tok/s) | MTP on (tok/s) | Hardware |
|---|---:|---:|---:|---:|---|
| Uncensored 1.8 stock (release anterior) | 31,09 | 142 | 123,9 | 126,6 | H100 PCIe 80 GB |
| Uncensored 1.8 IQ3_S RCO layout | 28,13 | 145 | 130,1 | 136,4 | H100 PCIe 80 GB |
| Uncensored 1.8 IQ3_S GSQ head pilot | 28,13 | 145 | 125,8 | 135,1 | H100 PCIe 80 GB |
| IQ2_S RCO | 24,91 | 145 | 108,0 | 116,2 | A100 SXM4 40 GB |
| IQ2_S GSQ | 24,91 | 144 | 108,1 | 116,0 | A100 SXM4 40 GB |
| IQ3_XXS RCO | 27,06 | 136 | 106,0 | 121,7 | A100 SXM4 40 GB |
| IQ3_XXS GSQ | 27,06 | 136 | 106,2 | 121,3 | A100 SXM4 40 GB |
| Q2_K_XL RCO | 25,98 | 142 | 106,8 | 121,5 | A100 SXM4 40 GB |
| Q2_K_XL GSQ | 25,98 | 142 | 106,9 | 124,4 | A100 SXM4 40 GB |
| IQ1_S RCO | 21,48 | 99 | 113,0 | 116,9 | A100 SXM4 40 GB |
| IQ1_S GSQ | 21,48 | 98 | 113,1 | 117,8 | A100 SXM4 40 GB |

Métricas de deriva respecto al Qwen original, según la model card: coincidencia top-1 del 83,97 % (frente al 86,66 % del stock) y KL de 0,206 (frente a 0,141). El archivo IQ3_XXS es el que presenta menor KL entre los pequeños (0,24115). No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 21,5 GB para IQ1_S, 25-28 GB para IQ2_S, IQ3_XXS, Q2_K_XL e IQ3_S, y alrededor de 31 GB para el stock anterior. Hay que sumar el espacio de caché KV según la longitud de contexto utilizada.
- GPU recomendadas: H100 PCIe 80 GB y A100 SXM4 40 GB son las utilizadas en las mediciones de la model card. Para IQ3_S en consumer, una RTX 4090 de 24 GB no basta con contexto largo; cabría en RTX 6000 Ada (48 GB) o en configuraciones multi-GPU.
- Cabe en consumer GPU con los archivos IQ1_S (21,48 GB) e IQ2_S (24,91 GB) en tarjetas de 24 GB como la RTX 4090, a costa de una pérdida notable de calidad en IQ1_S (99/200 en MMLU).
- Opciones de despliegue: llama.cpp es el runtime de referencia (formato GGUF); también es compatible con servidores que consumen GGUF, como Ollama o llama.cpp server. No se mencionan vLLM ni TGI para estos archivos.
- Latencia y throughput: 130,1 tok/s (MTP off) y 136,4 tok/s (MTP on) con IQ3_S RCO en H100 PCIe 80 GB; 108,0 y 116,2 tok/s con IQ2_S RCO en A100 SXM4 40 GB. La cabeza MTP incluida aporta entre un 5 % y un 15 % de mejora según el archivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU (200) | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored 1.8 IQ3_S RCO (este) | 35B MoE / 3B activos | 262K (endpoint) | 145 | Apache 2.0 | GGUF |
| AtomicChat Qwen4-35B-A3B-Uncensored stock (release anterior) | 35B MoE / 3B activos | no disponible | 142 | Apache 2.0 | GGUF |
| ISTA-DASLab Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B MoE / 3B activos | no disponible | no disponible | no disponible | GGUF |
| Qwen/Qwen4-35B-A3B (base, sin abliterar) | 35B MoE / 3B activos | no disponible | no disponible | Apache 2.0 | safetensors |

La comparación se limita a las variantes de la misma familia presentes en la información disponible; no se han publicado datos de benchmarks de alternativas de otros fabricantes en este material.

## Limitaciones y advertencias

- El modelo ha sido abliterado: se han eliminado los rechazos, por lo que puede generar contenido dañino, ofensivo o ilegal sin filtros. No es adecuado para aplicaciones de cara al público sin moderación externa.
- La deriva respecto al Qwen original es medible: coincidencia top-1 del 83,97 % y KL de 0,206, lo que implica pérdida de fidelidad en la distribución de salida.
- El archivo IQ1_S degrada gravemente la calidad (99/200 en MMLU, KL de 0,94); no se recomienda para producción.
- Solo se declara soporte de inglés; el rendimiento en castellano no está documentado.
- La cuantización IQ3_S y menores introduce pérdida adicional frente a los pesos originales en safetensors.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; la responsabilidad recae en el desplegador.
- La model card indica que GSQ es experimental y no aporta mejoras; los archivos GSQ se incluyen solo para comparación.
- El contexto de 262K corresponde al endpoint alojado; no se confirma que los archivos GGUF soporten esa longitud en llama.cpp sin configuración adicional.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aimlapi/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- GGUF stock de Atomic Chat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Paper RCO: https://arxiv.org/abs/2605.00649
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Endpoint alojado: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Documentación de AI/ML API: https://docs.aimlapi.com
- Discord de AI/ML API: https://discord.gg/pnv9K7D3Dg
- X de AI/ML API: https://x.com/aimlapi
