# galinilin/esmc-6b-nf4

## Resumen

ESM C 6B en NF4 es una versión cuantizada a 4 bits del modelo de lenguaje de proteínas ESM C 6B desarrollado por Chan Zuckerberg Biohub. La cuantización, publicada por el usuario galinilin, convierte las capas lineales del modelo original a formato bitsandbytes NF4 (bloques de 64, cómputo en fp16) manteniendo la cabeza de masked-LM en precisión completa. El resultado reduce el peso de los pesos de 12,1 GB a 3,0 GB, permitiendo ejecutar un modelo de 6.352 millones de parámetros en una GPU T4 gratuita de 16 GB.

El modelo resuelve el problema del acceso a representaciones de proteínas de alta calidad en hardware de consumo: ESM C 6B es un modelo de lenguaje enmascarado especializado en secuencias de aminoácidos, útil para predecir propiedades de proteínas, generar embeddings por proteína y realizar análisis de residuos enmascarados. La cuantización NF4 hace viable su uso en investigación y docencia sin infraestructura de datacenter.

La relevancia actual radica en que la pérdida de calidad medida es mínima: la correlación de Spearman en la predicción de temperatura de fusión (FLIP Meltome) pasa de 0,762 en fp16 a 0,758 en NF4, con un intervalo de confianza pareado de [−0,007; 0,000]. La licencia MIT del modelo original se mantiene, lo que facilita su uso académico y comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ESM C), masked language model |
| Parametros totales | 6.352.005.184 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo usa hasta 4.096 tokens por lote) |
| Tipos de cuantizacion | NF4 (4 bits, bloques de 64, computo fp16) en capas lineales; cabeza masked-LM en precision completa |
| Idiomas soportados | No disponible (modelo de secuencias de proteínas, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 3,6 GB; carpeta de 3,3 GB) |

## Arquitectura y entrenamiento

El modelo base ESM C 6B es un transformer encoder de tipo masked language model entrenado sobre secuencias de proteínas, con 6.352 millones de parámetros. La versión aquí descrita no reentrena el modelo: aplica cuantización post-entrenamiento de tipo NF4 (NormalFloat 4-bit) de bitsandbytes sobre las capas lineales, con bloques de cuantización de 64 elementos y cómputo en fp16. La cabeza de predicción masked-LM se mantiene en precisión completa para preservar la calidad de las predicciones de residuos.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en la información proporcionada; estos datos corresponden al modelo original biohub/ESMC-6B-hf y no se detallan en la model card de la cuantización. La innovación técnica destacable es la propia cuantización: se demuestra que NF4 preserva la calidad de representación con una pérdida mínima y mejora la velocidad frente a int8 (3,1 proteínas/s frente a 2,5) manteniendo un uso de memoria de 3,8 GB de pico.

## Capacidades

- Generación de embeddings por proteína a partir de la media de los estados ocultos de los residuos (excluyendo tokens especiales).
- Predicción de residuos enmascarados (fill-mask) sobre secuencias de aminoácidos.
- Predicción de propiedades de proteínas mediante regresión sobre embeddings (por ejemplo, temperatura de fusión).
- Análisis de representaciones internas mediante hidden states.
- Procesamiento por lotes de hasta 4.096 tokens por lote en el benchmark de memoria y velocidad.
- No soporta tool calling, function calling ni razonamiento multi-step: es un modelo de representación de proteínas, no un LLM generativo de propósito general.
- No dispone de capacidades multilingües de lenguaje natural ni visión o audio.

## Casos de uso

- Predicción de temperatura de fusión de proteínas: se extraen embeddings medios por proteína y se ajusta una regresión ridge; el benchmark de la model card reporta Spearman de 0,758 en el conjunto de test de 3.134 proteínas, adecuado para cribados de estabilidad.
- Análisis de estabilidad proteica en investigación académica: el modelo cabe en una T4 de 16 GB, lo que permite ejecutar experimentos en entornos Colab gratuitos sin infraestructura dedicada.
- Generación de features para modelos downstream: los embeddings de 6B parámetros sirven como entrada a clasificadores de función proteica, predicción de interacciones o detección de mutaciones.
- Docencia y formación: al reducir el peso a 3,0 GB y requerir solo una GPU consumer, facilita demostraciones prácticas de modelos de lenguaje de proteínas en cursos de bioinformática.
- Predicción de residuos enmascarados para validación de secuencias: la coincidencia top-1 de residuo enmascarado es del 93–99 % frente a fp16 en las proteínas de prueba, útil para tareas de imputación de aminoácidos.
- Cribado de propiedades a escala media: con 3,1 proteínas/s en T4, se pueden procesar miles de proteínas en un tiempo razonable para priorizar candidatos antes de simulaciones más costosas.
- Análisis de similitud entre proteínas: la similitud coseno de embeddings medios (0,994–0,996 frente a fp16) permite agrupar y comparar proteínas con fidelidad casi idéntica al modelo completo.

## Benchmarks y rendimiento

Resultados medidos en una Colab T4 frente al mismo modelo en fp16, según la model card:

| Metrica | fp16 | NF4 | Diferencia NF4 − fp16 |
|---|---|---|---|
| Spearman (FLIP Meltome, 3.134 proteinas test) | 0,762 [0,743; 0,780] | 0,758 [0,739; 0,777] | [−0,007; 0,000] |
| Pesos | 12,1 GB | 3,0 GB | −9,1 GB |
| Pico de memoria GPU | 12,4 GB | 3,8 GB | −8,6 GB |
| Proteinas/s (512 Meltome, hasta 4.096 tokens/lote) | 3,2 | 3,1 | −0,1 |

Comparación adicional con int8: pesos de 6,1 GB, pico de 6,5 GB y 2,5 proteínas/s. En tres proteínas (ubiquitina, lisozima, tiorredoxina), la similitud coseno de embedding medio frente a fp16 es de 0,994–0,996 y la coincidencia top-1 de residuo enmascarado del 93–99 %.

## Requisitos de hardware

- VRAM estimada para inferencia: 3,8 GB de pico en NF4 (frente a 12,4 GB en fp16 y 6,5 GB en int8).
- GPU recomendadas: NVIDIA T4 (16 GB) es suficiente y es la plataforma de referencia; también cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y GPUs de datacenter (A100, H100).
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM libre, incluidas T4, RTX 3060 y superiores.
- Opciones de despliegue: transformers con bitsandbytes (versiones probadas: transformers 5.22, bitsandbytes 0.50); requiere GPU CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 3,1 proteínas/s en T4 con lotes de hasta 4.096 tokens; ligeramente inferior a fp16 (3,2 proteínas/s) pero superior a int8 (2,5 proteínas/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Peso en disco | Hardware minimo |
|---|---|---|---|---|---|
| galinilin/esmc-6b-nf4 | 6.352 M | No disponible | MIT | 3,0 GB (NF4) | GPU 4 GB+ |
| biohub/ESMC-6B-hf (fp16) | 6.352 M | No disponible | MIT | 12,1 GB | GPU 12,4 GB+ |
| Version int8 del mismo modelo | 6.352 M | No disponible | MIT | 6,1 GB | GPU 6,5 GB+ |

No se dispone en la información proporcionada de comparativas con otros modelos de proteínas (por ejemplo, ESM-2 u otros) ni de sus parámetros, contexto o rendimiento, por lo que no se incluyen datos no verificados.

## Limitaciones y advertencias

- Modelo especializado en proteínas: no es un LLM de propósito general y no debe usarse para generación de texto, código o conversación.
- No evaluado para uso clínico: la model card indica explícitamente que no es para uso clínico.
- Pérdida de calidad por cuantización: aunque mínima, existe una degradación medible (Spearman −0,004 en el punto central, intervalo pareado hasta −0,007); en tareas sensibles conviene validar frente a fp16.
- Requiere GPU CUDA y bitsandbytes: no funciona en CPU de forma directa según la model card (device_map a GPU 0 y dependencia de bitsandbytes).
- Contexto máximo no documentado: el benchmark usa hasta 4.096 tokens por lote, pero no se especifica la longitud máxima de secuencia soportada.
- Riesgo de alucinación: en predicción de residuos enmascarados puede producir aminoácidos plausibles pero incorrectos; la coincidencia top-1 del 93–99 % frente a fp16 no garantiza corrección biológica.
- Sesgos: no se documentan sesgos específicos del dataset de entrenamiento en la información proporcionada.
- Licencia MIT permite uso comercial, pero se debe citar la release original de ESM C al usar el modelo.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/galinilin/esmc-6b-nf4
- Modelo base original: https://huggingface.co/biohub/ESMC-6B-hf
