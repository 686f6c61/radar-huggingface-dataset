# Drop-by-Drop/Mistral-7B-v0.3-DbyD-24W-2to4-FT

## Resumen

Mistral-7B-v0.3-DbyD-24W-2to4-FT es una version cuantizada del modelo Mistral-7B-v0.3 de Mistral AI, publicada por el proyecto Drop-by-Drop (DbyD). Su particularidad es que implementa cuantizacion aditiva de precision arbitraria ("any-precision"): un unico checkpoint puede ejecutarse a 2, 3 o 4 bits por peso, y las precisiones bajas son prefijos de las altas, de modo que se puede cambiar de precision en tiempo de ejecucion sin recuantizar ni recargar los pesos. La arquitectura subyacente es la del transformer decoder-only de Mistral-7B-v0.3, con aproximadamente 7.248 millones de parametros en el modelo base (los metadatos del Hub reportan 3.762.819.072 parametros en el checkpoint cuantizado).

La relevancia de esta ficha radica en el enfoque de despliegue: permite ajustar el compromiso entre calidad y memoria en inferencia sin disponer de varios checkpoints, algo util en entornos con VRAM limitada o en servicios que necesitan degradar precision dinamicamente segun la carga. El metodo combina cuatro codebooks aditivos con codigos de 8 bits, rotacion Block-Hadamard (bloque de 256, signos aleatorios), calibracion sobre WikiText-2 y un ajuste fino Matryoshka KL a 2 y 4 bits. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.3) con cuantizacion aditiva DbyD |
| Parametros totales | 7.248 millones (modelo base); 3.762.819.072 en el checkpoint cuantizado segun metadatos del Hub |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 4096 tokens (contexto usado en la evaluacion de perplejidad) |
| Tipos de cuantizacion | 2, 3 y 4 bits por peso (any-precision, un solo checkpoint); codebooks aditivos de 8 bits, grupos de 8 pesos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Mistral-7B-v0.3, un transformer decoder-only con atencion por ventana deslizante y contexto de 4096 tokens. Sobre ese base, Drop-by-Drop aplica una cuantizacion aditiva con cuatro codebooks y codigos de 8 bits agrupados de 8 en 8 pesos. Antes de cuantizar se aplica una rotacion Block-Hadamard con bloques de 256 y signos aleatorios, tecnica habitual para reducir valores atipicos y mejorar la distribucion de los pesos antes de la cuantizacion.

El proceso de calibracion utiliza el conjunto de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens). Tras una calibracion capa por capa, se realiza un ajuste fino Matryoshka KL a 2 y 4 bits, lo que permite que las precisiones menores sean prefijos de las mayores y que el cambio de bits en inferencia sea inmediato. La model card no detalla el numero total de tokens de entrenamiento del modelo base ni la composicion del dataset original de Mistral-7B-v0.3.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas del modelo base (idiomas no listados explicitamente en la ficha).
- Razonamiento y generacion de codigo heredados de Mistral-7B-v0.3.
- Cambio dinamico de precision (2, 3 o 4 bits) en tiempo de ejecucion mediante `set_bits`, sin recargar el modelo.
- Inferencia con un unico checkpoint para varios niveles de memoria y calidad.
- Compatible con text-generation-inference y endpoints compatibles segun los tags del Hub.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue en GPU de consumo con VRAM ajustada: ejecutar el checkpoint a 2 o 3 bits permite cargar el modelo en tarjetas de 8-12 GB, cambiando a 4 bits cuando hay margen de memoria.
- Servicios con degradacion controlada de precision: en picos de carga se puede bajar a 2 bits para aumentar el throughput y volver a 4 bits cuando la carga disminuye, sin reiniciar el proceso.
- Evaluacion comparativa de cuantizacion: util para investigadores que quieren medir el impacto de la precision en perplejidad sobre un mismo checkpoint.
- Generacion de texto en entornos de investigacion con presupuesto de memoria limitado, aprovechando el contexto de 4096 tokens.
- Prototipado de pipelines de inferencia con transformers y text-generation-inference, gracias a la compatibilidad declarada con endpoints.
- Experimentacion con metodos de cuantizacion any-precision y ajuste Matryoshka KL como referencia para nuevos desarrollos.

## Benchmarks y rendimiento

Perplejidad medida por el autor del checkpoint (contexto 4096, valores menores son mejores):

| Bits | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 4.95 | 7.48 |
| 4 | 4.01 | 5.04 | 7.66 |
| 3 | 3.01 | 5.39 | 8.21 |
| 2 | 2.01 | 6.52 | 10.21 |

Los datos provienen de una unica ejecucion segun la model card. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB a 2 bits, 2,7 GB a 3 bits y 3,6 GB a 4 bits solo en pesos (el repo ocupa 4,0 GB); a anadir KV cache y overhead de runtime.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090, RTX 3090 o RTX 4080 para uso local.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores a 2-3 bits, y en 12-16 GB a 4 bits con contexto completo.
- Opciones de despliegue: transformers con el modulo `dbyd_hf` (carga mediante `load_dbyd`), text-generation-inference y endpoints compatibles segun los tags; no se documenta soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia |
|---|---|---|---|---|
| Mistral-7B-v0.3-DbyD-24W-2to4-FT | 7.248 M (base) | 4096 | 2/3/4 bits any-precision | Apache 2.0 |
| mistralai/Mistral-7B-v0.3 | 7.248 M | 4096 (base) | FP16/BF16 | Apache 2.0 |
| Mistral-7B-Instruct-v0.3 | 7.248 M | 4096 | FP16/BF16 | Apache 2.0 |

La ventaja diferencial frente al modelo base y a la variante instruct es la capacidad de operar a 2, 3 o 4 bits con un solo checkpoint y cambio dinamico de precision. No se dispone de comparativas con otros metodos de cuantizacion (GPTQ, AWQ, bitsandbytes) en la informacion proporcionada.

## Limitaciones y advertencias

- La perplejidad se degrada notablemente a 2 bits (6,52 en WikiText-2 frente a 4,95 en FP16), por lo que 2 bits debe reservarse para escenarios con tolerancia a perdida de calidad.
- Los resultados de perplejidad provienen de una unica ejecucion y no se han validado con benchmarks de tareas.
- Riesgo de alucinacion inherente al modelo base Mistral-7B-v0.3, no evaluado en esta version cuantizada.
- Idiomas soportados no documentados en la ficha; el modelo base esta orientado principalmente al ingles.
- Requiere cargar codigo personalizado (`dbyd_hf`) desde el repositorio, lo que implica ejecutar codigo de terceros.
- La citacion del paper esta sin completar (campos TODO), lo que dificulta la trazabilidad academica del metodo.
- Licencia Apache 2.0 permite uso comercial, pero los pesos han sido modificados por cuantizacion y no hay garantias de calidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Drop-by-Drop/Mistral-7B-v0.3-DbyD-24W-2to4-FT
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
