# Drop-by-Drop/Qwen2.5-7B-Instruct-DbyD-234W-2to4-FT

## Resumen

Qwen2.5-7B-Instruct-DbyD-234W-2to4-FT es una version cuantizada del modelo Qwen2.5-7B-Instruct publicada por el grupo Drop-by-Drop (DbyD). Su particularidad es que implementa una cuantizacion "any-precision" con codebooks aditivos: un unico checkpoint puede ejecutarse a 2, 3 o 4 bits por peso, y las precisiones bajas son prefijos de las altas, de modo que se puede cambiar de bitwidth en tiempo de ejecucion sin recuantizar ni recargar los pesos.

El modelo esta pensado para escenarios en los que se necesita ajustar dinamicamente el compromiso entre calidad y consumo de memoria: por ejemplo, servir a 4 bits cuando hay VRAM disponible y degradar a 3 o 2 bits bajo presion de memoria. Mantiene la licencia Apache 2.0 del modelo base y se distribuye en formato safetensors para la libreria transformers.

El checkpoint acompania al articulo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", aceptado en ICLR 2027 (arXiv:2606.12876), y pesa 5,5 GB en el repositorio de Hugging Face, con 4.357.101.056 parametros de pesos completos segun los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizacion any-precision con codebooks aditivos |
| Parametros totales | 4.357.101.056 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; los resultados de perplejidad se miden con contexto de 4096 tokens |
| Tipos de cuantizacion | 2, 3 y 4 bits por peso en un mismo checkpoint; 4 codebooks aditivos con codigos de 8 bits y grupos de 8 pesos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, con modulo `dbyd_hf` incluido en el repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only de la familia Qwen2. La cuantizacion DbyD utiliza cuatro codebooks aditivos con codigos de 8 bits aplicados sobre grupos de 8 pesos, combinados con una rotacion Block-Hadamard (bloque de 256, signos aleatorios) para reducir valores atipicos. La calibracion se realizo sobre el conjunto de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens).

Tras la calibracion capa por capa se aplico un ajuste fino con perdida KL estilo Matryoshka sobre 2, 3 y 4 bits simultaneamente. Esta construccion anidada es la que permite que las precisiones menores sean prefijos de las mayores y que el usuario pueda cambiar el bitwidth en caliente mediante `model.set_bits(n)` sin recargar el modelo. El metodo se describe en el articulo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks" (ICLR 2027).

## Capacidades

- Generacion de texto conversacional, heredada de Qwen2.5-7B-Instruct.
- Razonamiento, generacion de codigo y matematicas: capacidades del modelo base, aunque degradadas de forma creciente al bajar a 3 y 2 bits.
- Soporte de tool calling / function calling: no disponible como dato explicito en la ficha; depende de las capacidades del modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible como dato explicito en la ficha.
- Capacidades multilingues: no disponible; la ficha no detalla los idiomas soportados.
- Capacidad especial: conmutacion dinamica de precision (2, 3 o 4 bits) en un unico checkpoint sin recuantizar.
- Etiquetas think: no se mencionan en la informacion disponible.

## Casos de uso

- Servicio de inferencia con presupuesto de VRAM variable: cargar el checkpoint a 4 bits y bajar a 3 o 2 bits cuando la carga del servidor aumenta, sin reiniciar el proceso ni recargar pesos, gracias a `model.set_bits()`.
- Despliegue en GPU de consumo: ejecutar a 2 o 3 bits para reducir la huella de memoria y encajar en tarjetas con menos VRAM que las necesarias para FP16.
- Experimentacion en investigacion sobre cuantizacion: comparar la calidad a 2, 3 y 4 bits con un mismo checkpoint y la misma calibracion, facilitando estudios controlados de compromiso precision-rendimiento.
- Evaluacion de pipelines de generacion de texto en transformers: el modelo se carga con la libreria estandar y un modulo auxiliar `dbyd_hf`, por lo que se integra en flujos existentes de text-generation.
- Prototipado de asistentes conversacionales: usar la variante a 4 bits como aproximacion cercana al modelo base (perplejidad en WikiText-2 de 7,00 frente a 6,86 en FP16) para pruebas de calidad.
- Escenarios de memoria limitada en edge o servidores compartidos: operar a 2 bits (perplejidad 9,91 en WikiText-2) cuando la prioridad es reducir memoria aunque se acepte una degradacion notable de calidad.

## Benchmarks y rendimiento

Perplejidad del checkpoint con contexto de 4096 tokens (menor es mejor), segun la model card:

| Precision | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 6,86 | 10,40 |
| 4 bits | 4,01 | 7,00 | 10,69 |
| 3 bits | 3,01 | 7,49 | 11,53 |
| 2 bits | 2,01 | 9,91 | 15,38 |

Los datos proceden de una unica ejecucion segun el autor. No se han publicado en la informacion disponible resultados de benchmarks como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 5,5 GB. A 4 bits los pesos rondan los 2,2 GB, a 3 bits unos 1,6 GB y a 2 bits unos 1,1 GB, sin contar overhead de activaciones y KV cache (estimacion a partir de los bits/peso medidos).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas a 4 bits; no se detalla en la ficha.
- Opciones de despliegue: transformers con el modulo `dbyd_hf` incluido en el repositorio; el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints, aunque no se documenta el procedimiento. No se menciona soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia |
|---|---|---|---|---|
| Qwen2.5-7B-Instruct-DbyD-234W-2to4-FT | 4.357.101.056 | no disponible (evaluado a 4096) | 2/3/4 bits en un checkpoint | Apache 2.0 |
| Qwen2.5-7B-Instruct (base) | ~7,6B (no confirmado en la ficha) | no disponible en la ficha | FP16/BF16 original | Apache 2.0 |
| Otras cuantizaciones de Qwen2.5-7B-Instruct (GPTQ, AWQ, GGUF) | mismo modelo base | no disponible | 4/8 bits fijos por artefacto | Apache 2.0 |

No se dispone en la informacion proporcionada de comparativas numericas frente a metodos de cuantizacion de estado del arte; la model card remite al articulo arXiv:2606.12876 para esas comparaciones.

## Limitaciones y advertencias

- La degradacion de calidad al bajar de precision es significativa: la perplejidad en WikiText-2 pasa de 6,86 en FP16 a 9,91 a 2 bits, y en C4 de 10,40 a 15,38.
- Los resultados publicados provienen de una unica ejecucion y solo cubren perplejidad; no hay evaluaciones de tareas como codigo, matematicas o razonamiento.
- Riesgo de alucinacion: inherente al modelo base Qwen2.5-7B-Instruct; no se documenta en la ficha.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible en la ficha; conviene consultar la model card del modelo base.
- Restricciones de licencia: Apache 2.0, igual que el modelo base, por lo que el uso comercial esta permitido con las obligaciones de la licencia; los pesos han sido modificados mediante cuantizacion.
- Caveat de produccion: la carga requiere un modulo auxiliar `dbyd_hf` incluido en el repositorio y no se documenta compatibilidad con motores de inferencia habituales como vLLM, llama.cpp o Ollama.
- El modelo tiene muy poca traccion en el Hub (1 descarga, 0 likes en el momento de la consulta), lo que reduce la validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen2.5-7B-Instruct-DbyD-234W-2to4-FT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Articulo (arXiv): https://arxiv.org/abs/2606.12876
