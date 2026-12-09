# Jongbin-kr/exaone-luna-medium-fullft-sft-r20-e15-lr2e-5-seed42-20261021

## Resumen

exaone-luna-medium-fullft-sft-r20-e15-lr2e-5-seed42-20261021 es un ajuste fino supervisado (SFT) del modelo EXAONE-3.5-7.8B-Instruct, desarrollado por LG AI Research y publicado en Hugging Face por el usuario Jongbin-kr. El modelo parte de la revisión `553ea250b9a5317231459279d5847d6cf955b9aa` del modelo base y se ha entrenado sobre el dataset VeriReason-Luna-Medium-16K, un conjunto orientado a razonamiento verificable. Se trata de un experimento de investigación más que de un modelo listo para producción: el nombre codifica la receta exacta (full fine-tuning, SFT, ratio de entrenamiento del 20 %, 15 épocas, learning rate 2e-5, semilla 42 y fecha 20261021).

El modelo conserva la arquitectura del EXAONE-3.5-7.8B-Instruct original, un transformer decoder-only de 7.818.448.896 parámetros (aproximadamente 7,8 mil millones), con ventana de contexto de 32 768 tokens según la ficha del modelo base. El ajuste se realizó mediante full fine-tuning (no LoRA ni QLoRA), con 15 épocas completas sobre el subconjunto seleccionado y checkpoint final en el paso 4830. El checkpoint seleccionado como modelo principal es el de mejor pérdida de validación (0,4524), guardado en el paso 258.

Su relevancia es doble: por un lado, documenta una receta reproducible de ajuste fino completo sobre EXAONE-3.5 para tareas de razonamiento verificado; por otro, el repositorio conserva checkpoints intermedios cada 0,2 épocas, lo que permite estudiar la dinámica de entrenamiento y el sobreajuste en un modelo de este tamaño. Con solo 18 descargas y 0 likes en el momento de la consulta, se trata de un artefacto de investigación de nicho, no de un modelo con adopción comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (EXAONE-3.5), segun modelo base |
| Parametros totales | 7.818.448.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens (heredada del modelo base EXAONE-3.5-7.8B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, cuantificables a GGUF/AWQ/GPTQ por herramientas externas) |
| Idiomas soportados | no disponibles (el modelo base soporta coreano e ingles principalmente; no confirmado para este ajuste) |
| Licencia | no disponible |
| Formato de pesos | safetensors (con `custom_code` y tokenizer incluidos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura EXAONE-3.5 de LG AI Research: un transformer decoder-only de 7,8 mil millones de parámetros con atención multi-cabeza estándar, preentrenado por LG sobre datos multilingües (coreano e inglés como idiomas principales) y posteriormente alineado con instrucciones en el modelo base EXAONE-3.5-7.8B-Instruct. El ajuste realizado aquí es un full fine-tuning supervisado (SFT) sobre el dataset `DanielJeongsooLee/VeriReason-Luna-Medium-16K` en su revisión `f3f79a4c8ba376eb5dd0545582f2a53c6cc8366e`, un corpus de 16 000 ejemplos orientado a razonamiento verificable (verireason).

La receta de entrenamiento está completamente especificada en la model card: ratio de entrenamiento del 20 % del dataset, 15 épocas, learning rate de 2e-5, semilla 42, checkpoint final en el paso 4830. Se guardó un checkpoint independiente cada 0,2 épocas (75 checkpoints en total) con su correspondiente commit en el Hub, lo que explica el tamaño del repositorio de 250,2 GB. El estado del optimizador se retuvo localmente y no se publicó. El modelo principal es el seleccionado por menor pérdida de validación (0,45245 en el paso 258), lo que sugiere que el mejor punto de generalización se alcanzó muy pronto en el entrenamiento y que las épocas posteriores probablemente produjeron sobreajuste. No se documenta el uso de RLHF, DPO ni decodificación especulativa en este ajuste.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredadas del modelo base EXAONE-3.5-7.8B-Instruct y reforzadas por el entrenamiento SFT sobre VeriReason.
- Razonamiento verificable: el dataset de ajuste está diseñado para tareas donde la cadena de razonamiento puede comprobarse, lo que orienta al modelo hacia respuestas auditables.
- Generación de código y matemáticas: capacidades presentes en el modelo base EXAONE-3.5, aunque no se han publicado evaluaciones específicas para este ajuste.
- Soporte de tool calling / function calling: no confirmado explícitamente para este ajuste; el modelo base EXAONE-3.5-7.8B-Instruct lo soporta de forma parcial según su documentación oficial.
- Capacidades multilingües: no confirmadas en la información disponible; el modelo base está orientado a coreano e inglés.
- Modo thinking o vision: no disponible en la información proporcionada; el modelo base EXAONE-3.5-7.8B-Instruct no incluye visión (la variante con visión es EXAONE-3.5-2.4B-VL, un modelo distinto).

## Casos de uso

- Investigación sobre sobreajuste en SFT: los 75 checkpoints intermedios cada 0,2 épocas permiten trazar curvas de pérdida de validación y comparar el checkpoint 258 (mejor validación) con el 4830 (final), un recurso valioso para estudiar dinámicas de entrenamiento en modelos de 7,8B.
- Reproducción de recetas de full fine-tuning: la model card documenta la semilla, el learning rate, el ratio de datos y las épocas, lo que facilita replicar el experimento sobre el mismo dataset VeriReason-Luna-Medium-16K.
- Evaluación de razonamiento verificable: el modelo puede usarse como baseline en benchmarks de razonamiento paso a paso donde se exige que la cadena sea comprobable, comparándolo con el EXAONE-3.5-7.8B-Instruct sin ajustar.
- Generación de explicaciones auditables en dominios técnicos: gracias al entrenamiento sobre datos de razonamiento verificado, es adecuado para prototipos donde se requiere justificar cada conclusión, como informes de análisis o resolución de problemas matemáticos.
- Estudio comparativo de estrategias de ajuste: sirve como referencia de full fine-tuning frente a alternativas LoRA/QLoRA sobre el mismo modelo base, midiendo el coste computacional y la ganancia en pérdida de validación.
- Experimentación académica en entornos controlados: al ser un artefacto de investigación con licencia no especificada, su uso queda restringido a laboratorios que puedan verificar los términos del modelo base EXAONE-3.5 antes de desplegarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la pérdida de validación del mejor checkpoint (0,45245 en el paso 258) y el paso final (4830), sin métricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 15,6 GB solo para pesos (7,818 mil millones de parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomiendan 24 GB o más para contexto largo.
- Cuantización a 8 bits: unos 8 GB de pesos, viable en GPUs consumer de 12-16 GB (RTX 4070 Ti, RTX 4080) con contexto moderado.
- Cuantización a 4 bits (GGUF Q4_K_M, AWQ, GPTQ): unos 4-5 GB de pesos, cabe en GPUs de 8 GB (RTX 3060 Ti, RTX 4060) y en Apple Silicon con 16 GB de memoria unificada.
- GPUs recomendadas para producción en BF16: A100 40/80 GB, H100 80 GB, L40S 48 GB; para una sola GPU consumer en BF16, RTX 4090 24 GB es el mínimo práctico.
- Opciones de despliegue: vLLM y TGI para serving de alto throughput en BF16/FP8; llama.cpp y Ollama para cuantizaciones GGUF en local; transformers con `trust_remote_code=True` por el flag `custom_code` del repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del backend, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (EXAONE-3.5-7.8B SFT VeriReason) | 7,818B | 32 768 | no disponible | Hugging Face, 18 descargas | Full fine-tuning SFT, 15 epocas, checkpoint seleccionado por validacion |
| LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct | 7,8B | 32 768 | EXAONE AI Model License (no comercial en la mayoria de casos) | Hugging Face, ampliamente descargado | Modelo base sin ajuste, alineado para instrucciones |
| Qwen2.5-7B-Instruct | 7,6B | 131 072 | Apache 2.0 | Hugging Face, muy popular | Contexto mucho mayor y licencia permisiva para uso comercial |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32 768 | Apache 2.0 | Hugging Face, muy popular | Alternativa permisiva con contexto equivalente |

La comparación con Qwen2.5-7B-Instruct y Mistral-7B-Instruct-v0.3 es relevante porque ambos ofrecen licencias permisivas (Apache 2.0) que el modelo base EXAONE no garantiza, y Qwen2.5 multiplica por cuatro la ventana de contexto. No se dispone de métricas de rendimiento para este ajuste que permitan comparar calidad de razonamiento frente a estas alternativas.

## Limitaciones y advertencias

- Licencia no especificada: el repositorio no declara licencia propia, por lo que se heredan los términos del modelo base EXAONE-3.5, que restringen el uso comercial en la mayoría de escenarios. Es imprescindible revisar la licencia de LGAI-EXAONE antes de cualquier despliegue.
- Riesgo de sobreajuste: con 15 épocas y un learning rate de 2e-5 sobre un dataset de 16 000 ejemplos, el mejor checkpoint se alcanzó en el paso 258 (muy temprano) frente al paso final 4830; usar el checkpoint final probablemente degrada la generalización.
- Sesgos conocidos: no documentados en la información disponible; el modelo base EXAONE-3.5 puede reflejar sesgos de sus datos de preentrenamiento, mayoritariamente coreano e inglés.
- Riesgo de alucinación: no evaluado; el ajuste sobre datos de razonamiento verificado no garantiza por sí solo la supresión de alucinaciones fuera de dominio.
- Limitaciones de idioma: no se confirma el soporte multilingüe de este ajuste; el dataset VeriReason-Luna-Medium-16K no especifica su composición lingüística en la información disponible.
- Repositorio de gran tamaño (250,2 GB) por los 75 checkpoints intermedios: la descarga completa es costosa; conviene descargar solo el checkpoint deseado.
- Requiere `trust_remote_code=True` por el flag `custom_code`, lo que implica ejecutar código del autor del repositorio; auditar antes de usar en producción.
- Artefacto de investigación con 18 descargas y 0 likes: sin validación comunitaria ni mantenimiento documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jongbin-kr/exaone-luna-medium-fullft-sft-r20-e15-lr2e-5-seed42-20261021
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct
- Dataset de ajuste: https://huggingface.co/datasets/DanielJeongsooLee/VeriReason-Luna-Medium-16K
- Repositorio oficial de EXAONE: https://github.com/LG-AI-EXAONE/EXAONE-3.5
- Blog de LG AI Research sobre EXAONE 3.5: https://www.lgresearch.ai/blog/view?seq=545
