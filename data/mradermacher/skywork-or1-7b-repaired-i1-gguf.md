# mradermacher/Skywork-OR1-7B-Repaired-i1-GGUF

## Resumen

Skywork-OR1-7B-Repaired-i1-GGUF es una colección de cuantizaciones en formato GGUF (generadas con el método i1 de imatrix) del modelo base Skywork-OR1-7B-Repaired, un transformador denso de aproximadamente 7.615 millones de parámetros. La publicación corre a cargo de mradermacher, conocido por distribuir cuantizaciones GGUF de modelos open source para su uso en llama.cpp y entornos de inferencia local. El modelo de referencia procede de rjellis/Skywork-OR1-7B-Repaired, una variante reparada de la familia Skywork-OR1 orientada al razonamiento.

El problema que resuelve este repositorio es facilitar el despliegue del modelo en hardware con recursos limitados: ofrece 24 variantes de cuantización que abarcan desde IQ1_S (aproximadamente 1-2 bits por peso) hasta Q6_K, permitiendo ajustar el equilibrio entre calidad y memoria consumida. Es relevante para desarrolladores que quieren ejecutar un modelo de 7B con capacidades conversacionales y de razonamiento en GPU de consumo o incluso en CPU.

Los metadatos del Hub confirman la arquitectura de pesos completa de 7.615.616.512 parámetros y un tamaño de repositorio de 11,1 GB, coherente con la suma de las 24 cuantizaciones. El pipeline, la licencia y los idiomas soportados no están declarados en la ficha del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Skywork-OR1-7B-Repaired) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 24 variantes: Q4_0, Q4_1, Q5_K_S, Q5_K_M, Q6_K, Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, small-IQ4_NL |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (safetensors disponibles en el modelo de origen rjellis/Skywork-OR1-7B-Repaired) |

## Arquitectura y entrenamiento

El repositorio no contiene el modelo original sino sus cuantizaciones. La arquitectura subyacente es un transformador denso de 7.615 millones de parámetros, correspondiente al modelo Skywork-OR1-7B en su variante "Repaired", que a su vez deriva de la familia Skywork-OR1 orientada al razonamiento. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF, DPO o entrenamiento con recompensa verificable.

La innovación técnica de este repositorio es el proceso de cuantización i1 con imatrix (matriz de importancia calculada a partir de datos de calibración), una técnica de llama.cpp que permite asignar un número variable de bits por tensor según su sensibilidad, reduciendo el impacto de la cuantización en modelos pequeños. Se ofrecen además variantes "small" (small-IQ4_NL) y cuantizaciones muy agresivas (IQ1_S, IQ1_M) para escenarios de memoria extremadamente restringida.

## Capacidades

- Generación de texto conversacional, según la etiqueta "conversational" del repositorio.
- Razonamiento de múltiples pasos y modo de pensamiento ("thinking"), heredado de la familia Skywork-OR1; la model card no detalla el formato exacto, aunque se menciona que el modelo de origen pertenece a una serie de razonamiento.
- Compatibilidad con endpoints de inferencia estándar (etiqueta "endpoints_compatible"), lo que sugiere integración con APIs compatibles con OpenAI en plataformas de despliegue.
- Ejecución local mediante llama.cpp y derivados (Ollama, LM Studio, koboldcpp), al estar en formato GGUF.
- Capacidades multilingües: no disponibles en los metadatos.
- Tool calling y function calling: no disponibles.
- Visión o audio: no disponibles.

## Casos de uso

- Inferencia local en portátil o equipo de escritorio sin GPU dedicada: usando la cuantización IQ3_M o Q4_K_S, el modelo cabe en 4-6 GB de RAM y se ejecuta con llama.cpp, permitiendo asistentes conversacionales offline.
- Prototipado de aplicaciones de razonamiento en GPU de consumo: con Q4_K_M (aproximadamente 4,5-5 GB), un modelo 7B de razonamiento puede ejecutarse en una RTX 3060 de 12 GB o RTX 4070, suficiente para pruebas de agentes y cadenas de pensamiento.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 24 variantes del mismo modelo, lo que permite medir la degradación de calidad entre IQ1_S y Q6_K en tareas de razonamiento con un mismo prompt y comparar latencia y memoria.
- Despliegue en servidores con vLLM o llama.cpp server: la etiqueta "endpoints_compatible" indica que las cuantizaciones pueden servirse a través de endpoints compatibles con la API de OpenAI, integrándose en pipelines existentes sin cambiar el cliente.
- Docencia e investigación sobre cuantización: útil para estudiar el efecto de imatrix y de cuantizaciones de 1-2 bits en modelos de 7B, comparando curvas de perplejidad y precisión en benchmarks de razonamiento.
- Asistentes de chat para entornos con privacidad estricta: al ejecutarse localmente en GGUF, los datos no salen del equipo, lo que encaja en escenarios sanitarios, jurídicos o de desarrollo interno donde no se permite enviar prompts a la nube.
- Evaluación de modelos de razonamiento en CPU con muchos hilos: las variantes Q2_K o IQ2_M permiten ejecutar el modelo en servidores sin GPU, sacrificando calidad para obtener respuestas de razonamiento en entornos de bajo presupuesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia según cuantización (cifras aproximadas basadas en 7,6B parámetros y el tamaño del repo de 11,1 GB):
  - IQ1_S / IQ1_M: aproximadamente 1,8-2,5 GB.
  - IQ2_XXS / IQ2_XS / IQ2_S / IQ2_M: aproximadamente 2,3-3,1 GB.
  - Q2_K / Q2_K_S: aproximadamente 2,8-3,0 GB.
  - IQ3_XXS / IQ3_XS / IQ3_S / IQ3_M / Q3_K_S / Q3_K_M / Q3_K_L: aproximadamente 3,2-4,2 GB.
  - Q4_0 / Q4_1 / Q4_K_S / Q4_K_M / IQ4_XS / small-IQ4_NL: aproximadamente 4,2-4,9 GB.
  - Q5_K_S / Q5_K_M: aproximadamente 5,2-5,7 GB.
  - Q6_K: aproximadamente 6,2-6,5 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para Q4_K_M y superiores; A100/H100 no son necesarias pero pueden usarse para servir múltiples instancias.
- Cabe en GPU de consumo: sí, incluso en tarjetas de 6-8 GB con Q3_K_M o Q4_K_S; en tarjetas de 4 GB con IQ2_M o Q2_K; en CPU con 8-16 GB de RAM usando cualquier cuantización hasta Q6_K.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, koboldcpp, llama-cpp-python, y servidores compatibles con GGUF como llama.cpp server; vLLM requiere conversión o el modelo en safetensors.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skywork-OR1-7B-Repaired-i1-GGUF (este) | 7,6B | No disponible | GGUF (24 cuantizaciones) | No disponible | Hugging Face, 0 descargas, 1 like |
| rjellis/Skywork-OR1-7B-Repaired (origen) | 7,6B | No disponible | Safetensors | No disponible | Hugging Face |
| Skywork-OR1-7B (modelo base de la familia) | 7,6B | No disponible | Safetensors | No disponible | Hugging Face (referenciado en la model card) |
| Otras cuantizaciones GGUF de modelos 7B de razonamiento (p. ej. Qwen2.5-7B-Instruct GGUF) | 7,6B | 32K o superior según el modelo | GGUF | Apache 2.0 o similar según el modelo | Amplia disponibilidad |

La comparativa con modelos concretos alternativos no está respaldada por datos de la información proporcionada; los datos de contexto, licencia y rendimiento de los modelos comparados no están disponibles en la ficha del repositorio.

## Limitaciones y advertencias

- Las cuantizaciones de 1-2 bits (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad de razonamiento; no se recomiendan para tareas de precisión como matemáticas o código.
- El modelo subyacente es una versión "Repaired" de Skywork-OR1-7B, pero no se documenta en la información proporcionada qué reparaciones se aplicaron ni su impacto en el rendimiento.
- No se especifica la licencia, lo que impide confirmar si el uso comercial está permitido; debe verificarse en el repositorio de origen (rjellis/Skywork-OR1-7B-Repaired) antes de usarlo en producción.
- No se documentan los idiomas soportados; el modelo puede tener un rendimiento inferior en castellano frente a inglés.
- Longitud de contexto no disponible: no se puede asumir una ventana larga sin verificar la configuración del modelo base.
- Riesgo de alucinación inherente a los modelos de 7B, especialmente en cuantizaciones agresivas; conviene usar verificaciones externas o RAG en producción.
- El repositorio tiene 0 descargas y 1 like, por lo que no hay evidencia comunitaria de que las cuantizaciones se hayan validado extensamente.
- La model card no incluye resultados de evaluación de las cuantizaciones; no se conoce la pérdida de precisión frente al modelo en safetensors.
- La etiqueta "conversational" sugiere un formato de chat, pero no se detalla la plantilla exacta; es necesario consultar el modelo de origen para configurar correctamente el prompt.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Skywork-OR1-7B-Repaired-i1-GGUF
- Modelo de origen: https://huggingface.co/rjellis/Skywork-OR1-7B-Repaired
- Familia Skywork-OR1: no disponible en la información proporcionada (la model card solo menciona el modelo de origen de rjellis).
- Paper, blog o demo: no disponibles en la información proporcionada.
