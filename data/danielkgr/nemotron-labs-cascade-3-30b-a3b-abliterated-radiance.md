# Danielkgr/Nemotron-Labs-Cascade-3-30B-A3B-Abliterated-Radiance

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-Abliterated-Radiance es un paquete de pesos en formato RAD2 (propietario de Radiance) derivado del GGUF Q8_0 de BoldingBuilds, que a su vez parte del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B. El modelo original es un transformer de tipo Mixture-of-Experts (MoE) con arquitectura híbrida Nemotron-H (Mamba + atención), 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según se desprende del sufijo A3B del nombre. La variante "Abliterated" modifica el comportamiento de rechazo del modelo original para eliminar restricciones de contenido.

El paquete está orientado a su ejecución en Radiance 2.11.0 sobre GPUs AMD ROCm (Radeon AI PRO R9700), mediante un plugin específico `nemotronh.so` y un contenedor Docker con dos GPUs en paralelo de tensores. La ventana de contexto configurada es de 262.144 tokens, con un tope de salida de 16.384 tokens, y el modelo es solo de texto. Es relevante para desarrolladores que trabajan en entornos ROCm y necesitan un MoE de gran contexto con cuantización Q8_0 y comportamiento sin filtros de rechazo, aunque su ecosistema de ejecución es muy restringido y no está integrado en vLLM, llama.cpp ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (hibrida Mamba + atencion), Mixture-of-Experts |
| Parametros totales | 30B (segun nombre del modelo) |
| Parametros activos | 3B (segun sufijo A3B) |
| Longitud de contexto | 262.144 tokens (configuracion incluida) |
| Tipos de cuantizacion | Q8_0 (GGUF de origen), RAD2 con matrices Q8_0 y tensores BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (modelo base); plugin y scripts bajo Apache 2.0 |
| Formato de pesos | RAD2 (`.rad`), derivado de GGUF Q8_0 |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, construido sobre NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16. La arquitectura Nemotron-H combina capas Mamba (state space models) con capas de atención y un bloque MoE con expertos enrutados; el importador del paquete mapea 401 tensores GGUF a 6.243 entradas de checkpoint, separando expertos fusionados, reconstruyendo `A_log` de Mamba y aislando slices de entrada. Los expertos tienen anchura 1.856 en el GGUF original, expandida a 1.920 con padding de ceros para alinear kernels.

La cuantización Q8_0 cubre 6.016 matrices (incluidas 5.888 matrices de expertos enrutados), con 31.212.797.952 valores cuantizados verificados como idénticos al GGUF fuente; los 70 tensores BF16 y 191 FP32 restantes incluyen embeddings, convoluciones, entradas de timestep, normas y pesos de enrutamiento. La auditoría es de pesos, no de equivalencia de logits extremo a extremo con llama.cpp. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. La variante "Abliterated" aplica una modificación de los pesos para alterar el comportamiento de rechazo del modelo original.

## Capacidades

- Generación de texto en inglés y posiblemente multilingüe (idiomas no declarados en la ficha).
- Razonamiento de tipo "thinking" con etiquetas think, desactivado por defecto en la plantilla; el benchmark de codificación se ejecutó a "medium reasoning effort".
- Generación y depuración de código: en el benchmark se le pidió corregir un bug y respondió con una corrección a temperatura 0,2.
- Recuperación de información en contexto largo: recuperó tres hechos situados al 10 %, 50 % y 90 % de un prompt de 254.228 tokens.
- Aritmética básica en contexto largo (con temperatura 0 y thinking off).
- API compatible con OpenAI (`/v1/chat/completions`) mediante el servidor Radiance.
- Solo texto; no hay capacidades de visión ni audio.
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Análisis de repositorios y sesiones de codificación largas: con 262.144 tokens de contexto puede ingerir un codebase mediano completo y mantener conversaciones multi-turno sobre él, como demuestra el benchmark de 99.743 tokens de prompt inicial.
- Depuración asistida de código en un entorno local ROCm: el modelo identificó y corrigió un bug en el benchmark; adecuado para equipos con GPUs AMD que quieran un asistente de código sin depender de la nube.
- Recuperación de información en documentos extensos: la prueba con 254.228 tokens y hechos al 10/50/90 % muestra que puede localizar datos dispersos en contratos, informes o expedientes largos.
- Generación de resúmenes y extracción estructurada sobre entradas de gran longitud, aprovechando el prefill a ~2.150 tokens/s en dos R9700.
- Investigación sobre comportamiento de modelos "abliterated": útil para estudiar cómo la eliminación del rechazo afecta a la calidad y a la seguridad en un MoE de 30B.
- Prototipado de pipelines de inferencia en ROCm: el paquete incluye plugin, Dockerfile, script de compilación y configuración reproducible, útil para equipos que desarrollan sobre Radiance.
- Evaluación de cuantización Q8_0 frente a BF16 en arquitecturas híbridas Mamba+MoE, gracias a la auditoría de pesos incluida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas de ejecución en dos AMD Radeon AI PRO R9700 con Radiance 2.11.0, batch cap de 4.096 tokens y decodificación ordinaria:

| Métrica | Temperatura 0,2 (por defecto) | Temperatura 1,0 |
|---|---:|---:|
| Prompt inicial | 99.743 tokens | 99.743 tokens |
| Prefill inicial | 46,214 s | 45,961 s |
| Tasa de prefill | 2.158,3 tokens/s | 2.170,1 tokens/s |
| Prompt de retorno (mediana) | 0,947 s | 0,569 s |
| Generación agrupada | 129,32 tokens/s | 132,00 tokens/s |
| Tokens generados | 1.460 | 1.284 |

A temperatura 0,2 el modelo corrigió el bug pero identificó mal el llamador en la pregunta de seguimiento; a temperatura 1,0 alcanzó el límite de pasos sin corregir. La muestra es pequeña y el shell simulado devolvía salidas prefijadas, por lo que la comparación es limitada. En una petición de 254.228 tokens recuperó los tres hechos colocados al 10 %, 50 % y 90 %. El pico de VRAM fue de 20,38 GiB y 20,33 GiB, y la carga del modelo tardó unos 12 segundos.

## Requisitos de hardware

- VRAM estimada: ~20,4 GiB de pico en el benchmark con Q8_0 y dos GPUs en paralelo de tensores; el archivo RAD2 ocupa 34.999.319.552 bytes (~32,6 GiB), por lo que el peso completo debe residir en memoria distribuida.
- GPUs recomendadas: dos AMD Radeon AI PRO R9700 (medido). No hay datos para NVIDIA A100, H100 ni RTX 4090.
- No cabe en una GPU consumer convencional de 24 GB con Q8_0 completo; requeriría cuantizaciones menores no incluidas en este paquete.
- Despliegue: exclusivamente Radiance 2.11.0 con el plugin `nemotronh.so` incluido, en host Linux ROCm con Docker, Git y compilador C++20. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill ~2.160 tokens/s, generación ~130 tokens/s, carga ~12 s en dos R9700 con enlaces PCIe x16 y x4 y memoria de host fijada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-Abliterated-Radiance (este) | 30B totales / 3B activos (MoE) | 262.144 tokens | OpenMDW 1.1 | Solo Radiance + ROCm |
| NVIDIA Nemotron-Labs-Cascade-3-30B-A3B (original) | 30B totales / 3B activos (MoE) | no disponible | OpenMDW 1.1 | Pesos en Hugging Face, ecosistema NVIDIA |
| BoldingBuilds/Nemotron-Labs-Cascade-3-30B-A3B-Abliterated-GGUF | 30B totales / 3B activos (MoE) | no disponible | no disponible | GGUF, ejecutable en llama.cpp y derivados |
| NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 | 30B totales / 3B activos (MoE) | no disponible | no disponible | BF16 en Hugging Face |

El paquete Radiance se diferencia del GGUF de BoldingBuilds en el formato (RAD2 frente a GGUF) y en el runtime (Radiance ROCm frente a llama.cpp), con el mismo origen de pesos cuantizados Q8_0.

## Limitaciones y advertencias

- Modelo "abliterated": el autor advierte explícitamente de que es un modelo sin censura que puede generar contenido inexacto, ofensivo o dañino; es responsabilidad del usuario revisar las salidas.
- Riesgo de alucinación no cuantificado; en el benchmark de codificación a temperatura 1,0 no logró corregir el bug y a 0,2 identificó mal el llamador.
- Idiomas soportados no declarados; no se garantiza un rendimiento multilingüe más allá del inglés.
- Licencia OpenMDW 1.1: es necesario revisar sus términos para uso comercial; el plugin y los scripts de compilación están bajo Apache 2.0.
- Dependencia estricta de Radiance 2.11.0 y del plugin `nemotronh.so`: la versión estándar de Radiance 2.11.0 apunta a otra variante de Nemotron-H, por lo que sin el plugin el modelo no carga.
- El runtime requiere ROCm y dos GPUs; no hay ruta documentada para CUDA ni para GPUs consumer de 24 GB.
- La auditoría de conversión es de pesos, no de equivalencia de logits extremo a extremo con llama.cpp, por lo que puede haber divergencias numéricas no medidas.
- El propio autor señala que el shell simulado del benchmark devolvía salidas prefijadas, lo que limita la validez de las métricas de codificación.
- Compilar el plugin con un libstdc++ o glibc más reciente que el runtime puede producir un binario incompatible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Danielkgr/Nemotron-Labs-Cascade-3-30B-A3B-Abliterated-Radiance
- Modelo GGUF base: https://huggingface.co/BoldingBuilds/Nemotron-Labs-Cascade-3-30B-A3B-Abliterated-GGUF
- Modelo original NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Metadatos fijados de NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B/tree/69f8b672dd1512d2c3025183798d2276ef400c52
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Imagen Docker de Radiance: `stilldeadcode/radiance@sha256:b56da29bb34220667a785a6f0c576ab4ba8d5a371dfea884c1f62b3f79502c51`
- Notas de compilación del repositorio: `./build/CHANGES.md` (incluido en el paquete)
- Licencia Apache 2.0 del plugin: `./build/LICENSE` (incluido en el paquete)
