# MouseWurX/Qwen4-35B-A3B-WickTrim-GGUF

## Resumen

Wicked Qwen4 35B A3B GGUF es una cuantización GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario MouseWurX bajo la técnica propietaria WickTrim. Se trata de una mezcla de expertos (MoE) de aproximadamente 56.400 millones de parámetros totales con unos 3.000 millones activos por token, orientada a generación de texto conversacional. El objetivo es reducir el peso del modelo lo suficiente para ejecutarlo en hardware doméstico manteniendo la fidelidad al modelo original.

La relevancia de esta ficha radica en que compara, archivo a archivo, la coincidencia de predicción del siguiente token frente al modelo original con la receta estándar de llama.cpp al mismo tamaño. WickTrim ofrece mejoras de entre 2 y 9 puntos porcentuales según el archivo (por ejemplo, 92,1 % frente a 88,9 % en Wikipedia con Q4_K_M). La cuantización admite modo de visión añadiendo un archivo extra y despliegue con `--cpu-moe` para ejecutar los expertos en memoria del sistema.

Es una versión no oficial: el modelo base es de Alibaba Qwen, y Alibaba no avala esta cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) del modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (según metadatos del Hub) |
| Parametros activos | aproximadamente 3B (denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_M, Q2_K, IQ3_XXS, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors solo en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos de tipo transformer, con 56.400 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Los detalles internos de entrenamiento del modelo base (número de tokens, composición del dataset, técnicas de alineación como RLHF o DPO) no están disponibles en la información proporcionada.

La cuantización WickTrim emplea cuantización con matriz de importancia (imatrix) y precisión mixta, una técnica propia distinta de la receta estándar de llama.cpp, tal como indica el título "Trimming the wick lets it burn brighter with less". Las etiquetas arXiv incluidas en el modelo abarcan referencias sobre cuantización de modelos MoE, aunque no se detalla el contenido de cada artículo. La documentación menciona además soporte de visión mediante un archivo adicional, lo que implica capacidad multimodal en el modelo base Qwen4-35B-A3B.

## Capacidades

- Generación de texto conversacional y razonamiento en modo texto.
- Capacidad de visión al añadir un archivo de proyección adicional (según la propia model card).
- Soporte de formato conversacional (tag `conversational` en metadatos).
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Funcionamiento en CPU mediante `--cpu-moe` en llama.cpp, desplazando los expertos a memoria del sistema.
- Capacidades funcionales adicionales (tool calling, agentes, multilingüismo, matemáticas) no están documentadas explícitamente para esta cuantización.

## Casos de uso

- Ejecución local en equipos de desarrollo: con archivos de 24-37 GB y 12-25 GB de VRAM para el modelo, el modelo puede ejecutarse en GPUs de consumo de gama alta o mediante `--cpu-moe` en entornos con poca VRAM, manteniendo los expertos en RAM.
- Asistentes de código locales: el modelo presenta alta coincidencia en predicción de código (91,6 % con IQ2_M hasta 96,6 % con Q5_K_M frente al original), por lo que es adecuado para completado y generación de código en entornos offline.
- Prototipado conversacional con contexto moderado: la etiqueta conversacional y el soporte de llama.cpp permiten desplegar chatbots locales con un único binario y archivo GGUF.
- Despliegue en entornos sin acceso a infraestructura de nube: la cuantización GGUF funciona con llama.cpp, Ollama y otros runners sin GPU dedicada, con los expertos en CPU.
- Evaluación comparativa de técnicas de cuantización: la model card documenta la coincidencia con el original archivo a archivo, por lo que resulta útil como referencia en estudios de pérdida de calidad por cuantización.
- Aplicaciones multimodal emergentes: la opción de visión mediante archivo adicional permite probar escenarios de preguntas sobre imágenes en entornos locales.
- Integración en pipelines de inferencia mediante endpoints compatibles: la etiqueta `endpoints_compatible` facilita su uso en servidores de inferencia con API compatible con OpenAI.

## Benchmarks y rendimiento

La model card proporciona una métrica de fidelidad: porcentaje de veces que el archivo GGUF predice el mismo siguiente token que el modelo original, medida sobre Wikipedia y código.

| Archivo | Tamaño de descarga | VRAM del modelo | Wikipedia, WickTrim | Wikipedia, llama.cpp | Código, WickTrim | Código, llama.cpp |
|---|---|---|---|---|---|---|
| 24.1GB-IQ2_M | 24 GB | 12 GB | 83,3 % | 75,3 % | 91,6 % | 88,6 % |
| 25.1GB-Q2_K | 25 GB | 13 GB | 85,6 % | 76,4 % | 92,5 % | 88,9 % |
| 26.1GB-IQ3_XXS | 26 GB | 14 GB | 86,9 % | 80,8 % | 93,4 % | 90,4 % |
| 27.2GB-IQ3_S | 27 GB | 15 GB | 88,3 % | 83,3 % | 94,0 % | 92,2 % |
| 29.4GB-Q3_K_M | 29 GB | 17 GB | 90,4 % | 84,6 % | 95,1 % | 92,8 % |
| 31.1GB-IQ4_XS | 31 GB | 19 GB | 91,3 % | 87,9 % | 95,5 % | 94,5 % |
| 33.7GB-Q4_K_M | 34 GB | 21 GB | 92,1 % | 88,9 % | 96,2 % | 94,8 % |
| 37.0GB-Q5_K_M | 37 GB | 25 GB | 92,9 % | 91,4 % | 96,6 % | 96,1 % |

## Requisitos de hardware

- VRAM para el modelo con expertos en GPU: entre 12,3 GB (IQ2_M) y 25,2 GB (Q5_K_M), según las cifras detalladas en la model card.
- VRAM con expertos fuera de la GPU (`--cpu-moe`): entre 2,0 GB y 2,5 GB según el archivo, más el espacio para el contexto de chat.
- GPU recomendadas: GPUs de consumo con 24 GB de VRAM en adelante (por ejemplo, RTX 4090) para los archivos Q4_K_M y Q5_K_M; para los archivos inferiores (IQ2_M a IQ3_S) caben en GPUs de 12-16 GB.
- GPUs de datacenter como A100 o H100 ejecutan con holgura los archivos de mayor tamaño.
- Opciones de despliegue: llama.cpp (recomendado por el autor), Ollama y otros runners compatibles con GGUF; etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo base oficial de Alibaba Qwen |
| Qwen4-35B-A3B-WickTrim-GGUF (este) | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Cuantizado, 8 archivos de 24 a 37 GB |
| Receta llama.cpp estándar (mismo tamaño) | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Inferior en fidelidad según tabla del autor |

## Limitaciones y advertencias

- Es una cuantización no oficial: Alibaba Qwen no avala el modelo, y el rendimiento puede diferir respecto al original.
- La cuantización introduce pérdida de fidelidad (del 7,9 % al 16,7 % de discrepancias en Wikipedia según el archivo).
- Tamaño de repo muy grande (444,9 GB) por contener todos los archivos; descargar un solo archivo, no el repo completo.
- No se documentan idiomas soportados en la ficha de la cuantización; consultar el modelo base.
- No hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K) ni de latencia/throughput.
- El soporte de visión requiere archivo adicional y no está detallado.
- Licencia Apache 2.0 permite uso comercial, pero Conviene verificar las restricciones del modelo base.
- Riesgo de alucinación y sesgos del modelo base no evaluados en esta cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MouseWurX/Qwen4-35B-A3B-WickTrim-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Paper técnico (Space): https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Código WickTrim: https://github.com/MouseWurX/WickTrim
- Repositorio Lamplight: https://github.com/MouseWurX/lamplight
- Repositorio Lightsmith: https://github.com/MouseWurX/Lightsmith
- Paper Lightwell: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Vídeo explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Perfil MouseWurX en Hugging Face: https://huggingface.co/MouseWurX
- Anuncio de Qwen: https://x.com/Alibaba_Qwen/status/2128672205282435077
- Historial de subidas: https://huggingface.co/Qwen/Qwen4-35B-A3B/commits/main
