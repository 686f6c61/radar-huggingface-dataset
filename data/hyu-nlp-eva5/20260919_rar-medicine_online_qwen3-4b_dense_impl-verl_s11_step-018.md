# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-018

## Resumen

Este repositorio contiene un checkpoint denso de Qwen3-4B-Instruct-2507 afinado con el método RaR (Rubrics as Rewards) sobre datos de medicina, en el marco de la ejecución `phase1-online-rubrics-medicine-full-dense-20260919-seed11`. Lo publica el usuario `hyu-nlp-eva5`, aparentemente dentro de una suite de evaluación interna, y corresponde al paso de entrenamiento 18. El modelo base es Qwen3-4B-Instruct-2507, un transformer denso de 4.022.468.096 parámetros con capacidad de generación de texto conversacional.

El interés de este checkpoint radica en que documenta el efecto de un refuerzo por recompensas basadas en rúbricas aplicado a un modelo pequeño (4B) sobre un dominio restringido, la medicina. Al estar construido sobre Qwen3-4B-Instruct-2507, hereda el formato de pesos safetensors, la licencia Apache 2.0 y el ecosistema transformers/text-generation-inference del modelo original. Se trata, sin embargo, de un artefacto de investigación con cero descargas y cero «likes» en el momento de la consulta, pensado para inspección experimental y no para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), según el modelo base Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (se publican pesos en BF16; cuantizaciones derivadas no documentadas) |
| Idiomas soportados | no disponible (no declarados en el repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (raíz del repositorio en BF16) y checkpoint original de veRL en `original_checkpoint/` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507: un transformer denso de aproximadamente 4.000 millones de parámetros en línea con la familia Qwen3. Sobre esa base, el checkpoint ha sido afinado mediante el método RaR («Rubrics as Rewards») en una fase denominada `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, con el entrenamiento gestionado por veRL (el repositorio incluye el directorio `original_checkpoint/` con los ficheros nativos de veRL, que contiene únicamente los parámetros del modelo). La denominación «online» y «rubrics» apunta a un esquema de recompensas generadas o evaluadas en línea por rúbricas para un dominio médico.

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset médico, ni details sobre si se aplicó RLHF, DPO o un algoritmo concreto de refuerzo por rúbricas más allá de lo que sugiere el nombre de la ejecución. Tampoco hay datos sobre innovaciones técnicas adicionales. El checkpoint corresponde al paso 18 del entrenamiento, lo que sugiere un artefacto intermedio o de evaluación temprana dentro de la fase 1.

## Capacidades

- Generación de texto conversacional en inglés o multilingüe según las capacidades heredadas del modelo base.
- Razonamiento y respuesta a preguntas de dominio médico, presumiblemente reforzado por el entrenamiento con rúbricas.
- Instrucciones de estilo «Instruct» heredadas de Qwen3-4B-Instruct-2507, incluyendo formato de chat.
- Capacidades de tool calling, agentes y razonamiento multi-paso potencialmente heredadas del modelo base, aunque no están verificadas en este repositorio.
- Capacidades de codigo y matematicas heredadas del base, no documentadas específicamente.
- No hay evidencia en la información disponible de capacidades de visión, audio o modo «thinking» adicional.

## Casos de uso

- Evaluación experimental del efecto de RaR en modelos pequeños: el checkpoint sirve para comparar el rendimiento en tareas médicas frente al base sin afinar, en un pipeline de investigación.
- Análisis de trayectorias de entrenamiento: al ser el paso 18 de una ejecución con nombre de semilla, permite estudiar la evolución de la curva de recompensa y la degradación de capacidades generales.
- Pruebas de formatos de recompensa por rúbricas: investigadores que implementen esquemas similares pueden inspeccionar los ficheros nativos de veRL para reproducir el entrenamiento.
- Validación de pipelines de Text Generation Inference: el tag `text-generation-inference` y `endpoints_compatible` permiten desplegar el modelo en entornos compatibles TGI para pruebas de integración.
- Generación de respuestas de referencia en dominios clínicos restringidos dentro de un entorno supervisado, siempre que se acompañe de revisión humana.
- Reproducción de experimentos: el repositorio incluye el checkpoint veRL original, útil para reanudar el entrenamiento o continuar la fase 2.
- Generación de datos sintéticos de dominio médico en cantidades pequeñas, únicamente en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB para los pesos (4.022 millones × 2 bytes) más memoria para KV cache y activaciones, situándose en torno a 10-16 GB según la longitud de contexto.
- Cuantización a 8 bits o 4 bits no están documentadas, pero serían viables con herramientas estándar (bitsandbytes, llama.cpp).
- GPU recomendadas: A100, H100 o L40S para inferencia en BF16 con contexto razonable; una RTX 4090 de 24 GB (o RTX 3090) podría cargar el modelo en BF16 en inferencia básica; en GPU consumer con menos memoria sería necesaria cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference y endpoints compatibles con la API de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (Qwen3-4B + RaR medicina, paso 18) | 4,02B | no disponible | Apache 2.0 | Público, 0 descargas, 0 likes |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible | Apache 2.0 | Público, ampliamente descargado |
| Otros modelos 4B de dominio médico | no disponible | no disponible | no disponible | no disponible |

El único comparador identificable con datos fiables es el propio modelo base. El checkpoint puede considerarse una variante especializada pero experimental del base; la ausencia de benchmarks y de descargas impide hacer comparaciones cuantitativas con alternativas médicas de tamaño similar.

## Limitaciones y advertencias

- Sesgos: se heredan los sesgos del modelo base Qwen3-4B-Instruct-2507; no hay documentación de mitigaciones específicas.
- Riesgo de alucinación: elevado en dominios médicos si el entrenamiento por rúbricas no cubre adecuadamente la verificación de hechos clínicos.
- Limitación de contexto e idiomas: no disponibles en el repositorio; no se garantiza cobertura multilingüe más allá del base.
- Licencia: Apache 2.0, pero la model card indica explícitamente «Research use only», lo que introduce una restricción de facto para uso comercial que conviene verificar legalmente antes de cualquier despliegue.
- Es el paso 18 de una ejecución; puede representar un estado intermedio del entrenamiento, no un modelo final validado.
- Sin resultados de benchmarks ni evaluación de seguridad clínica.
- Repositorio con tamaño de 25.7 GB, incluyendo el checkpoint veRL original, lo que encarece el almacenamiento y la descarga.
- Al tratarse de un modelo especializado en medicina, no debe usarse para diagnóstico ni consejo clínico sin supervisión profesional.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-018
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
