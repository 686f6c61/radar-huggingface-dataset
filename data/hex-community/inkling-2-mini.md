# hex-community/inkling-2-mini

## Resumen

Inkling 2 Mini es un modelo de mezcla de expertos (MoE) desarrollado por Thinking Machines Lab que acepta texto e imágenes como entrada y produce texto como salida. Con 26.400 millones de parámetros totales y 5.400 millones activos por token, se posiciona como una alternativa de tamaño medio para cargas multimodales. Esta ficha concreta, publicada por hex-community, no es un modelo nuevo: es una conversión del checkpoint original de Thinking Machines Lab al contenedor HNF v10 para el motor de inferencia local Héctor, escrito en C++/CUDA.

La relevancia de esta publicación es de ingeniería más que de modelado: demuestra que es posible ejecutar un MoE multimodal de 26,4B parámetros en una GPU de consumo (RTX 4070 Ti, 12 GB de VRAM) manteniendo los expertos en su cuantización original NVFP4 y MXFP8, sin requerir tensor cores FP4. El motor decodifica esos bytes con aritmética ordinaria, lo que amplía la compatibilidad a todas las series RTX, desde Turing hasta Blackwell.

La ficha incluye mediciones de fidelidad frente a la implementación oficial en transformers con cómputo fp32: un 97,4 % de coincidencia en el token más probable y una KL de 0,0051 sobre 2.997 posiciones de cuatro textos. Es importante subrayar que estas cifras miden fidelidad al modelo original, no calidad de respuesta. El soporte en el motor está todavía en desarrollo y esta subida está pensada para pruebas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con torre de visión; 24 capas, 128 expertos por capa, 8 activos; capas 6-17 se ejecutan tres veces por token |
| Parametros totales | 26,4 mil millones |
| Parametros activos | 5,4 mil millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos en NVFP4 (capas 0-19) y MXFP8 (capas 20-23, `down`); `gate_up` de las cuatro capas MXFP8 en HQ52; texto denso en HQ8; torre de visión en FP16 (0,64 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | HNF v10 (contenedor del motor Héctor); no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 24 capas, 128 expertos por capa y 8 expertos activos por token, lo que da 5,4B parámetros activos sobre 26,4B totales. Una particularidad destacable es que las capas 6 a 17 se ejecutan tres veces por token, un esquema de recurrencia parcial que aumenta la profundidad efectiva sin incrementar el número de capas almacenadas. La entrada es multimodal (texto e imagen) y la salida es solo texto.

Esta ficha no aporta información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni si hubo RLHF o DPO; esos detalles corresponden a la model card original de Thinking Machines Lab, que no se incluye en la información disponible. La conversión a HNF v10 renombra y reempaqueta los tensores, cuantiza el texto denso a HQ8, conserva la codificación NVFP4 y MXFP8 original de los expertos (salvo el `gate_up` de las cuatro capas MXFP8, recuantizado a HQ52) y une las proyecciones q, k y v de cada capa de visión en una sola matriz. La cabeza de predicción multi-token (MTP) del modelo original no se incluye en este archivo.

## Capacidades

- Generación de texto a partir de entradas de texto e imagen (pipeline image-text-to-text).
- Razonamiento y generación de código, según se desprende de las pruebas de fidelidad realizadas sobre prosa técnica, prosa narrativa, una model card en inglés y código Python.
- Procesamiento de imágenes mediante una torre de visión en FP16 de 0,64 GB, cuya salida se mantiene dentro del 0,7 % de la referencia.
- Conversaciones multi-turno a través de la plantilla de chat incluida dentro del propio archivo HNF.
- Tokenizador incluido en el contenedor, lo que simplifica el despliegue.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; solo se confirma el uso en español e inglés en las pruebas de fidelidad, sin que ello implique cobertura oficial.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia local multimodal en GPU de consumo: con 12 GB de VRAM y 30 GB de RAM se puede ejecutar el modelo manteniendo 80 de los 128 expertos por capa en VRAM, lo que lo hace adecuado para prototipos y demostraciones en estaciones de trabajo con RTX 4070 Ti o superiores.
- Procesamiento de documentos con imágenes: al aceptar image-text-to-text, puede describir o razonar sobre capturas, diagramas o páginas escaneadas combinadas con instrucciones textuales, siempre que el motor Héctor esté integrado en el pipeline.
- Asistencia de código en local: las pruebas de fidelidad sobre Python muestran un 99,0 % de coincidencia con la implementación de referencia, lo que respalda su uso en tareas de autocompletado y generación de código dentro de entornos sin conexión.
- Evaluación de motores de inferencia: esta ficha está pensada explícitamente para probar el motor Héctor (`inkling2_dump`), por lo que sirve como banco de pruebas para validar conversiones HNF y comparar fidelidad frente a transformers.
- Investigación sobre cuantización: al conservar los bytes NVFP4 y MXFP8 originales y decodificarlos sin tensor cores FP4, es un caso de estudio útil para analizar el impacto de distintas estrategias de cuantización en la fidelidad de un MoE.
- Generación de texto técnico y narrativo en español: las pruebas cubren prosa técnica y narrativa en español con una coincidencia del 96,3-96,4 %, lo que permite usar el modelo para redacción asistida en esos registros, con la cautela de que la métrica mide fidelidad, no calidad.
- Despliegue en entornos con hardware heterogéneo: al funcionar en todas las series RTX (Turing a Blackwell), encaja en parques de GPUs mixtas donde no se dispone de tensor cores FP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo aporta métricas de fidelidad frente a la implementación oficial en transformers con cómputo fp32, evaluadas de forma teacher-forced sobre 2.997 posiciones:

| Texto | Coincidencia | KL |
|---|---:|---:|
| Español, técnico | 96,4 % | 0,0059 |
| Español, narrativo | 96,3 % | 0,0080 |
| Model card en inglés | 98,0 % | 0,0022 |
| Código Python | 99,0 % | 0,0031 |
| Total | 97,4 % | 0,0051 |

Con imagen, la salida de la torre de visión se mantiene dentro del 0,7 % de la referencia y el texto posterior conserva la misma fidelidad (KL 0,0048 en la pregunta que sigue a la imagen).

## Requisitos de hardware

- VRAM estimada: el archivo pesa 17,2 GB; en la prueba con RTX 4070 Ti (12 GB) se mantienen 80 de los 128 expertos por capa en VRAM y el resto en RAM.
- RAM del sistema: 30 GB en la configuración probada.
- GPU recomendadas: RTX 4070 Ti como mínimo validado; compatible con toda la serie RTX (Turing a Blackwell) al no requerir tensor cores FP4. Para GPUs de datacenter (A100, H100) no hay datos de rendimiento en la información disponible.
- ¿Cabe en GPU de consumo? Sí, con descarga parcial de expertos a RAM; la VRAM de 12 GB es suficiente para el conjunto probado.
- Opciones de despliegue: motor Héctor (C++/CUDA), a través de la herramienta de prueba `inkling2_dump`. El soporte en `helios_runtime` y Hex está en curso y todavía no funciona según la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato HNF.
- Latencia y throughput: aproximadamente 44 tokens/s con 80 expertos por capa en VRAM y 34 tokens/s con 64 expertos por capa, medidos en una RTX 4070 Ti.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, el propio modelo base `thinkingmachines/Inkling-2-Mini` es la alternativa directa en formato transformers, pero no se han facilitado sus parámetros de contexto, licencia ni rendimiento más allá de lo ya citado.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| hex-community/inkling-2-mini | 26,4B totales / 5,4B activos | no disponible | Apache 2.0 | HNF v10 |
| thinkingmachines/Inkling-2-Mini | 26,4B totales / 5,4B activos | no disponible | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- El soporte en el motor Héctor está en progreso: `main` (commit `efece74` y posteriores) lee el archivo y ejecuta texto e imágenes en `inkling2_dump`, pero todavía no a través de `helios_runtime` ni de Hex. Esta subida es para pruebas.
- La cabeza de predicción multi-token (MTP) del modelo original no está incluida, lo que puede afectar a la decodificación especulativa o a esquemas que dependan de ella.
- Las métricas de calidad publicadas miden fidelidad al modelo original, no calidad de respuesta; no deben interpretarse como rendimiento en tareas.
- No hay información sobre sesgos, riesgo de alucinación, longitud de contexto ni cobertura de idiomas en la información disponible.
- La licencia es Apache 2.0, pero la model card remite a la política de uso aceptable de Thinking Machines Lab, que puede imponer restricciones adicionales al uso comercial.
- El formato HNF v10 es específico del motor Héctor; no es portable a otras pilas de inferencia sin conversión.
- El rendimiento medido (44 tokens/s) corresponde a una configuración concreta de VRAM y RAM y a una sola GPU; no hay datos de escalado a otras configuraciones.
- Solo se ha validado en una RTX 4070 Ti; el resto de la serie RTX es compatible en teoría, pero no está verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hex-community/inkling-2-mini
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor Héctor: https://github.com/andres-agv/Hector-engine-v1.1
- Política de uso aceptable de Thinking Machines Lab: https://thinkingmachines.ai/model-acceptable-use-policy/
