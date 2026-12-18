# Drop-by-Drop/Qwen2.5-7B-Instruct-DbyD-35W-3to5

## Resumen

Qwen2.5-7B-Instruct-DbyD-35W-3to5 es una cuantizacion multi-precisión del modelo Qwen2.5-7B-Instruct desarrollada por Drop-by-Drop (DbyD). Su rasgo distintivo es que un único checkpoint permite ejecutar el modelo a 3, 4 o 5 bits por peso sin necesidad de recuantizar: las precisiones bajas son prefijos de las altas, de modo que el usuario puede cambiar de nivel de bits en tiempo de ejecución. El método, denominado cuantizacion aditiva con codebooks (Drop-by-Drop), se describe en el articulo arXiv:2606.12876, aceptado en ICLR 2027.

El modelo hereda la arquitectura transformer de Qwen2.5-7B-Instruct, con aproximadamente 5.170 millones de parametros en los pesos del checkpoint y una ventana de contexto de 4096 tokens empleada en la evaluacion. La relevancia actual reside en que ofrece un compromiso flexible entre calidad y huella de memoria: el mismo archivo puede servirse a 5 bits con una perdida minima de perplejidad (6.93 frente a 6.86 en FP16 sobre WikiText-2) o degradarse a 3 bits para entornos con restricciones de VRAM.

La ficha se basa en la informacion publicada en la model card y en los metadatos del Hub; los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, base Qwen2.5-7B-Instruct) |
| Parametros totales | 5.173.163.520 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto usado en la evaluacion; no se especifica el maximo del modelo base) |
| Tipos de cuantizacion | Cuantizacion aditiva multi-precisión: 3, 4 o 5 bits por peso; 5 codebooks aditivos con codigos de 8 bits y grupos de 8 pesos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (misma que el modelo base) |
| Formato de pesos | Safetensors (libreria transformers; modulo `dbyd_hf` para carga) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base Qwen2.5-7B-Instruct, un transformer decoder-only de la familia Qwen2. La cuantizacion emplea 5 codebooks aditivos con codigos de 8 bits y agrupacion en grupos de 8 pesos, combinados con una rotacion Block-Hadamard (bloque de 256, signos aleatorios). La calibracion se realizo exclusivamente capa por capa sobre el conjunto de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens), sin ajuste fino extremo a extremo.

La innovacion tecnica principal es la naturaleza anidada de los codebooks: al cargar el modelo con `max_bits=5` y `bits=4`, se mantienen cargados los 5 niveles y se ejecuta a 4 bits, pudiendo conmutar a 3 o 5 bits mediante `set_bits` sin recargar pesos. El articulo asociado (Multi-Bitwidth Quantization for LLMs Using Additive Codebooks, ICLR 2027) describe el metodo y las comparaciones con metodos del estado del arte.

## Capacidades

- Generacion de texto conversacional, heredada de Qwen2.5-7B-Instruct (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generacion de codigo: capacidades del modelo base, no verificadas de forma independiente en esta cuantizacion.
- Soporte de tool calling y function calling: no documentado en la model card; depende del modelo base.
- Capacidades multilingues: no disponibles en los metadatos del Hub.
- Conmutacion dinamica de precision (3, 4 o 5 bits) en tiempo de ejecucion sin recuantizar.
- Modo de precision mixta: cargar a 5 bits y ejecutar a 4 bits para reducir VRAM manteniendo los pesos de mayor precision disponibles.

## Casos de uso

- Despliegue en GPU de consumo: el checkpoint a 4 bits ocupa aproximadamente 3,5 GB de pesos, lo que permite ejecutar un modelo de 7B en tarjetas con 8 GB de VRAM (por ejemplo, RTX 3060/4060) manteniendo una perplejidad de 7,27 en WikiText-2.
- Servicio con presupuesto de memoria variable: en un servidor con picos de carga, el operador puede arrancar a 5 bits y bajar a 3 bits bajo presion de memoria sin reiniciar el proceso ni recargar el modelo, gracias a la conmutacion con `set_bits`.
- Evaluacion comparativa de metodos de cuantizacion: investigadores que estudian el compromiso bits-calidad pueden usar este checkpoint como referencia multi-precisión frente a cuantizaciones fijas (GPTQ, AWQ) a 3, 4 y 5 bits.
- Prototipado de asistentes conversacionales: con 4096 tokens de contexto evaluados, es adecuado para dialogos multi-turno de longitud moderada en entornos de desarrollo con recursos limitados.
- Inferencia en entornos edge o con GPU compartida: la precision de 3 bits (3,01 bits/peso medidos) reduce la huella a unos 2,6 GB de pesos, util para contenedores con limites estrictos de memoria.
- Integracion en pipelines de transformers: al usar el formato safetensors y la libreria transformers con el modulo `dbyd_hf`, se integra en flujos existentes de Hugging Face sin conversiones adicionales a GGUF.

## Benchmarks y rendimiento

Perplejidad medida en el checkpoint (contexto 4096; menor es mejor), segun la model card:

| Precision | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 6.86 | 10.40 |
| 5 bits | 5.01 | 6.93 | 10.50 |
| 4 bits | 4.01 | 7.27 | 10.91 |
| 3 bits | 3.01 | 8.44 | 12.38 |

Los datos provienen de una unica ejecucion; la model card remite al articulo para la varianza entre ejecuciones y comparaciones con metodos del estado del arte. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para pesos: aproximadamente 3,5 GB a 4 bits, 4,3 GB a 5 bits y 2,6 GB a 3 bits (calculado a partir de los bits/peso medidos y los 5.173 millones de parametros); a esto se suma la memoria de activaciones y cache KV para 4096 tokens.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabe en GPU de consumo como RTX 3060/4060 de 8 GB a 4 bits o menos; a 5 bits conviene 12 GB o mas (RTX 3060 12 GB, RTX 4070). Para mayor throughput, A100 o H100.
- Cabe en GPU de consumo: si, a 3 y 4 bits en tarjetas de 8 GB; a 5 bits con margen ajustado.
- Opciones de despliegue: transformers con el modulo `dbyd_hf` (unica ruta documentada); la etiqueta `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints de Hugging Face, aunque no se documenta el procedimiento. No se mencionan soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Perdida de perplejidad (WikiText-2) | Licencia |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-DbyD-35W-3to5 | 5.173 M | 4096 (evaluado) | 3/4/5 bits conmutable | 6.93 / 7.27 / 8.44 frente a 6.86 FP16 | Apache 2.0 |
| Qwen2.5-7B-Instruct (FP16) | 7.6 B nominales | no disponible en esta ficha | 16 bits | referencia | Apache 2.0 |
| Cuantizaciones fijas del mismo base (GPTQ, AWQ) | 7.6 B nominales | depende del base | fija (4 bits tipico) | no disponible en la informacion proporcionada | Apache 2.0 |

La comparativa con GPTQ y AWQ se menciona en el articulo asociado, pero los numeros concretos no estan en la informacion disponible. La ventaja diferencial de DbyD es la conmutacion de precision sin recuantizar; el modelo base en FP16 sirve como referencia de calidad.

## Limitaciones y advertencias

- La evaluacion se limita a perplejidad (WikiText-2 y C4) en una unica ejecucion; no hay datos de tareas downstream, por lo que el impacto de la cuantizacion en razonamiento, codigo o tool calling no esta cuantificado.
- A 3 bits la degradacion es notable: la perplejidad en WikiText-2 sube de 6.86 a 8.44 (+23 %) y en C4 de 10.40 a 12.38 (+19 %).
- La calibracion se hizo solo con WikiText-2; el rendimiento en dominios alejados de ese corpus (codigo, multilingue, texto tecnico) puede degradarse mas.
- Los idiomas soportados no estan documentados en el Hub; hay que remitirse al modelo base.
- Riesgo de alucinacion: inherente al modelo base Qwen2.5-7B-Instruct; la cuantizacion puede amplificarlo a 3 bits.
- Licencia Apache 2.0: permite uso comercial, pero los pesos han sido modificados por cuantizacion y conviene conservar la atribucion al modelo base y al metodo.
- El checkpoint requiere el modulo `dbyd_hf` incluido en el repositorio; no es un formato estandar de transformers y puede no funcionar con herramientas que esperen pesos convencionales.
- El modelo tiene muy poca traccion en el Hub (1 descarga, 0 likes en el momento de la consulta); no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen2.5-7B-Instruct-DbyD-35W-3to5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Articulo (arXiv): https://arxiv.org/abs/2606.12876
- Cita: Babaoglu, Liza; Chen, Shuangyi; Khisti, Ashish. "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", ICLR 2027.
