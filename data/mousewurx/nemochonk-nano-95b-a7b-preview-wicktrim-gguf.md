# MouseWurX/NemoChonk-Nano-95B-A7B-Preview-WickTrim-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-WickTrim-GGUF es una familia de cuantizaciones GGUF del modelo Mistral 5 Nano "NemoChonk" (95B totales, 7B activos, arquitectura MoE), publicada por MouseWurX bajo el método propio WickTrim. El objetivo es reducir el peso del modelo original de Mistral (cuyo release oficial ocupa 53 GB) hasta rangos de 27 a 46 GB para que pueda ejecutarse en equipos domésticos con llama.cpp, sacrificando la menor fidelidad posible frente al modelo completo.

WickTrim combina imatrix, precisión mixta y un proceso de "recorte" (trimming) que busca minimizar la divergencia de distribución de probabilidad respecto al modelo de referencia. El autor publica métricas de error (distancia entre la predicción del siguiente token del modelo cuantizado y la del modelo completo) sobre texto de Wikipedia, código C y otro código, y compara sus ficheros con los de Xylolabs (GSQ-RCO) y Unsloth.

La relevancia actual es práctica: permite servir un MoE de 95B con 7B activos en GPUs de consumo o configuraciones híbridas GPU+CPU (`--cpu-moe`), con cinco tamaños escalonados que cubren desde 27,3 GB hasta 45,9 GB. El autor advierte de que las pruebas se han hecho solo con texto, no con imágenes, y de que los ficheros de 27 y 34 GB pueden entrar en bucles de repetición en respuestas largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) basada en transformer; modelo base Mistral NemoChonk Nano 95B-A7B |
| Parametros totales | 95.192.439.439 (95,2B) |
| Parametros activos | 7B (según denominación A7B del modelo base) |
| Longitud de contexto | No especificada en la información disponible; el ejemplo de ejecución usa `-c 32768` |
| Tipos de cuantizacion | IQ2_XXS, IQ2_M, IQ3_XXS, IQ3_M (variantes WickTrim con imatrix y precisión mixta) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | GGUF (compatible con llama.cpp) |

Variantes publicadas y tamaño de descarga:

| Fichero | Tamano | Error Wikipedia | Error C | Error otro codigo |
|---|---|---|---|---|
| WICK-27GB-R-IQ2_XXS | 27,3 GB | 0,128 | 0,215 | 0,171 |
| WICK-2-R-IQ2_XXS | 29,8 GB | 0,114 | 0,200 | 0,160 |
| WICK-34GB-R-IQ2_M | 34,0 GB | 0,071 | 0,144 | 0,108 |
| WICK-40GB-R-IQ3_XXS | 40,0 GB | 0,032 | 0,076 | 0,057 |
| WICK-46GB-R-IQ3_M | 45,9 GB | 0,019 | 0,048 | 0,035 |

El "error" mide cuánto se aleja el modelo cuantizado del modelo completo al predecir el siguiente token; menor es mejor y 0 sería una copia perfecta.

## Arquitectura y entrenamiento

El modelo subyacente es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un MoE de Mistral con 95,2B parámetros totales y 7B activos por token. Esta ficha corresponde a una cuantización derivada (`base_model_relation: quantized`), no a un modelo entrenado desde cero: no se ha realizado entrenamiento adicional, sino compresión de pesos mediante el método WickTrim del autor.

WickTrim emplea calibración con imatrix para estimar la importancia de cada tensor, cuantización de precisión mixta (asignando bits distintos según sensibilidad) y una etapa de ajuste orientada a minimizar la divergencia entre la distribución del modelo pequeño y la del completo. El autor publica un informe técnico, repositorio de código y vídeo explicativo. Los detalles de composición del dataset de calibración, número de tokens de entrenamiento original y uso de RLHF/DPO en el modelo base no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional en formato GGUF con plantilla Jinja (`--jinja`).
- Razonamiento y generación de código, evaluados por el autor en métricas de error sobre C y otro código, no en benchmarks de ejecución.
- Ejecución eficiente por activación dispersa: al ser un MoE con 7B activos, el coste por token es mucho menor que el de un modelo denso de 95B.
- Despliegue híbrido GPU/CPU mediante `--cpu-moe` en llama.cpp, manteniendo los expertos en memoria del sistema.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y aplicaciones construidas sobre llama.cpp.
- Capacidades de visión: no verificadas; el autor indica explícitamente que solo ha probado texto, no imágenes.
- Soporte de tool calling, agentes o modo pensamiento: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE de 95B en una estación de trabajo con una GPU de 48 GB (por ejemplo, RTX 6000 Ada o A6000) usando el fichero de 40 GB, aprovechando los 7B activos para obtener latencia de un modelo mucho menor.
- Despliegue híbrido en equipos de consumo: con una RTX 4090 de 24 GB y 64 GB de RAM del sistema, cargar el fichero de 27,3 GB activando `--cpu-moe` para mantener los expertos en RAM.
- Servidor de chat interno con llama-server: el ejemplo documentado (`llama-server -m ... --jinja -ngl 99 -c 32768`) sirve una API compatible con OpenAI para prototipos y pruebas de producto.
- Evaluación de cuantizaciones en investigación: los ficheros y las métricas de error publicadas permiten reproducir comparativas frente a Xylolabs y Unsloth en tareas de modelado de lenguaje sobre Wikipedia y código.
- Generación asistida de código en entornos con recursos limitados, priorizando el fichero de 40 o 46 GB, que reduce el error en C a 0,076 y 0,048 respectivamente.
- Sustitución de un modelo denso grande en pipelines de procesamiento por lotes donde la memoria es el cuello de botella: el tamaño reducido (27-46 GB frente a 53 GB del release oficial) permite mayor caché de pesos y menor tráfico de E/S.
- Experimentación con arquitecturas MoE en docencia o laboratorio, usando el fichero de 27 GB como punto de entrada con la advertencia de posibles repeticiones en respuestas largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica únicamente métricas de error de cuantización (divergencia en la predicción del siguiente token) frente al modelo completo:

| Fichero | Error Wikipedia | Error C | Error otro codigo |
|---|---|---|---|
| WICK-27GB-R-IQ2_XXS | 0,128 | 0,215 | 0,171 |
| Xylolabs GSQ-RCO 28 GB | 0,133 | 0,838 | 0,526 |
| Unsloth 27 GB | 0,263 | 0,336 | 0,246 |
| WICK-34GB-R-IQ2_M | 0,071 | 0,144 | 0,108 |
| Xylolabs GSQ-RCO 32 GB | 0,087 | 0,725 | 0,406 |
| WICK-40GB-R-IQ3_XXS | 0,032 | 0,076 | 0,057 |
| Unsloth 50 GB | 0,009 | 0,015 | 0,010 |
| Xylolabs GSQ-RCO 50 GB | 0,008 | 0,015 | 0,012 |
| WICK-46GB-R-IQ3_M | 0,019 | 0,048 | 0,035 |

El autor señala que, a partir de 50 GB, las cuantizaciones de Unsloth y Xylolabs presentan aproximadamente la mitad del error de su fichero más grande en texto de Wikipedia y un tercio en código.

## Requisitos de hardware

- VRAM según tamaño del fichero: 27,3 GB (IQ2_XXS), 29,8 GB (IQ2_XXS), 34,0 GB (IQ2_M), 40,0 GB (IQ3_XXS) y 45,9 GB (IQ3_M), más overhead de contexto KV y runtime.
- GPU recomendadas: A100 80GB, H100, RTX 6000 Ada (48 GB) o A6000 (48 GB) para los ficheros de 40-46 GB; RTX 4090/5090 (24 GB) solo con `--cpu-moe` o bases cuantizadas.
- En GPU de consumo: no cabe completo en 24 GB; requiere el modo híbrido `--cpu-moe`, que mantiene los expertos (la mayor parte del peso) en RAM del sistema.
- Despliegue: llama.cpp (llama-server, llama-cli) y cualquier aplicación construida sobre llama.cpp; vLLM, TGI u Ollama no están verificados en la información disponible.
- Latencia y throughput: no disponibles; el autor indica que no ha medido tiempos en modo `--cpu-moe`.
- Nota de fiabilidad: los ficheros de 27 y 34 GB repitieron texto en 1 de cada 4 respuestas largas en las pruebas del autor.

## Comparativa con modelos similares

| Modelo / fichero | Tamano | Error Wikipedia | Error C | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WickTrim 27,3 GB (IQ2_XXS) | 27,3 GB | 0,128 | 0,215 | Mistral 5 Ecosystem | Hugging Face, MouseWurX |
| Xylolabs GSQ-RCO 28 GB | 28 GB | 0,133 | 0,838 | Mistral 5 Ecosystem | Hugging Face |
| Unsloth 27 GB | 27 GB | 0,263 | 0,336 | Mistral 5 Ecosystem | Hugging Face |
| WickTrim 40 GB (IQ3_XXS) | 40,0 GB | 0,032 | 0,076 | Mistral 5 Ecosystem | Hugging Face, MouseWurX |
| Xylolabs GSQ-RCO 38 GB | 38 GB | 0,056 | 0,517 | Mistral 5 Ecosystem | Hugging Face |
| Unsloth 38 GB | 38 GB | 0,059 | 0,104 | Mistral 5 Ecosystem | Hugging Face |
| WickTrim 45,9 GB (IQ3_M) | 45,9 GB | 0,019 | 0,048 | Mistral 5 Ecosystem | Hugging Face, MouseWurX |
| Unsloth UD-Q3_K_XL | ~50 GB | 0,009 | 0,015 | Mistral 5 Ecosystem | Hugging Face |
| Xylolabs Q3_K_XL | ~50 GB | 0,008 | 0,015 | Mistral 5 Ecosystem | Hugging Face |
| Release oficial de Mistral | 53 GB | no disponible | no disponible | Mistral 5 Ecosystem | Hugging Face |

ISTA DASLab no tiene ficheros publicados para este modelo según la información del autor.

## Limitaciones y advertencias

- Solo se han probado con texto: no hay validación de capacidades multimodales (visión) ni de las tareas de razonamiento o tool calling del modelo base.
- Los ficheros de 27 y 34 GB pueden entrar en bucles de repetición en respuestas largas (1 de cada 4 en las pruebas del autor).
- Por debajo de 46 GB no hay comparación a favor en tamaños de 50 GB: las versiones de Unsloth y Xylolabs son más precisas en ese rango.
- Los modos híbridos con `--cpu-moe` no tienen mediciones de rendimiento publicadas.
- La licencia mistral-5-ecosystem-open-weight-license impone condiciones de uso comercial específicas que deben revisarse en `LICENSE.md` antes de desplegar en producción.
- Los sesgos y tasas de alucinación del modelo base no están documentados en la información disponible.
- Al tratarse de una cuantización de baja precisión (IQ2/IQ3), la fidelidad en idiomas distintos del inglés y en tareas de código especializado puede degradarse más que las métricas globales sugieren.
- El error medido es una divergencia de distribución de probabilidad, no una evaluación de calidad funcional.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/MouseWurX/NemoChonk-Nano-95B-A7B-Preview-WickTrim-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Informe técnico (Space): https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Código (GitHub): https://github.com/MouseWurX/WickTrim
- Perfil del autor: https://huggingface.co/MouseWurX
- Vídeo explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Cuantizaciones alternativas de Unsloth: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Cuantizaciones alternativas de Xylolabs: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Referencia arXiv citada en las etiquetas: https://arxiv.org/abs/2505.22988
- Referencia arXiv citada en las etiquetas: https://arxiv.org/abs/2611.26157
