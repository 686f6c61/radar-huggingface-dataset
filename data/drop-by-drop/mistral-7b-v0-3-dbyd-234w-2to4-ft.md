# Drop-by-Drop/Mistral-7B-v0.3-DbyD-234W-2to4-FT

## Resumen

Mistral-7B-v0.3-DbyD-234W-2to4-FT es un checkpoint cuantizado del modelo Mistral-7B-v0.3 de Mistral AI, publicado por el grupo Drop-by-Drop (DbyD). Su particularidad es que implementa una cuantizacion multi-precision aditiva: un unico fichero de pesos puede ejecutarse a 2, 3 o 4 bits por peso sin necesidad de recuantizar, ya que las precisiones bajas son prefijos de las altas. Esto permite ajustar el compromiso entre memoria y calidad en tiempo de ejecucion con una simple llamada a `set_bits`.

El modelo acompaña al articulo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", aceptado en ICLR 2027 (arXiv:2606.12876), y se distribuye bajo licencia Apache 2.0, la misma que el modelo base. El repositorio ocupa 4,0 GB y contiene 3.762.819.072 parametros en metadatos del Hub, lo que refleja los pesos cuantizados con codebooks aditivos en lugar de los 7.240 millones de parametros en punto flotante del Mistral-7B original.

Es relevante porque demuestra que es posible servir un mismo checkpoint en varios niveles de precision sin duplicar almacenamiento, algo util en despliegues con restricciones variables de VRAM. La contrapartida es que requiere codigo de carga especifico (no basta con `AutoModelForCausalLM`) y que la calidad a 2 bits se degrada de forma notable frente a FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.3) con pesos cuantizados mediante codebooks aditivos |
| Parametros totales | 3.762.819.072 (pesos cuantizados en el Hub); modelo base de 7,24 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto usado en la evaluacion; el base soporta 32K) |
| Tipos de cuantizacion | 2, 3 y 4 bits por peso en un mismo checkpoint (any-precision, codebooks aditivos de 8 bits, grupos de 8 pesos) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, con cargador `load_dbyd` propio) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-v0.3: un transformer decoder-only con atencion por ventanas deslizantes y grouped-query attention, con contexto nativo de 32K tokens en el modelo base. Sobre esos pesos se aplica el metodo DbyD (Drop-by-Drop), que representa los pesos con 4 codebooks aditivos de codigos de 8 bits sobre grupos de 8 pesos, combinados con una rotacion Block-Hadamard (bloque de 256, signos aleatorios) para reducir valores atipicos antes de cuantizar.

El proceso de cuantizacion consta de una calibracion por capas sobre el conjunto de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens), seguida de un ajuste fino con Matryoshka KL sobre las precisiones de 2, 3 y 4 bits simultaneamente. Esa perdida de tipo Matryoshka es la que garantiza que los prefijos de menor bitwidth sigan siendo funcionales: al truncar los codebooks se obtiene directamente la representacion de 2 o 3 bits sin reentrenar. No se indica en la informacion disponible si el modelo base recibio RLHF o DPO, ni el numero de tokens de entrenamiento del modelo original.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas del modelo base (los idiomas concretos no estan listados en el repositorio).
- Razonamiento y respuesta a instrucciones heredados de Mistral-7B-v0.3.
- Generacion de codigo y matematicas basicas, con el nivel de calidad propio de un modelo de 7B.
- Conmutacion dinamica de precision en tiempo de ejecucion (2, 3 o 4 bits) sin recargar el checkpoint.
- Compatibilidad con text-generation-inference y endpoints compatibles segun los tags del Hub, aunque el cargador DbyD es necesario para interpretar los pesos.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue con presupuesto de VRAM variable: el mismo checkpoint puede servirse a 4 bits en una GPU con holgura y bajar a 2 o 3 bits si la carga del servidor aumenta, sin descargar ni recuantizar pesos, gracias a `set_bits`.
- Prototipado en GPU de consumo: a 2 bits el modelo ocupa aproximadamente 1,9 GB de pesos, lo que permite ejecutarlo en tarjetas de 8 GB junto con el contexto de 4096 tokens.
- Evaluacion comparativa de precisiones: investigadores que quieran medir el impacto de 2, 3 y 4 bits sobre la misma red neuronal sin entrenar tres checkpoints distintos.
- Generacion de texto en entornos con almacenamiento limitado: un unico repositorio de 4,0 GB cubre tres configuraciones de inferencia, util en edge o contenedores con cuotas de disco.
- Servicio de chat o completado en ingles con requisitos moderados de calidad: a 4 bits la perplejidad en WikiText-2 es 5,05 frente a 4,95 en FP16, una degradacion pequena para tareas generales.
- Investigacion sobre cuantizacion aditiva: el checkpoint sirve como referencia reproducible del metodo DbyD descrito en el paper, con calibracion y ajuste fino documentados.

## Benchmarks y rendimiento

| Precision | Bits/weight medidos | WikiText-2 (perplejidad) | C4 (perplejidad) |
|---|---|---|---|
| FP16 (base) | 16 | 4,95 | 7,48 |
| 4 bits | 4,01 | 5,05 | 7,67 |
| 3 bits | 3,01 | 5,31 | 8,09 |
| 2 bits | 2,01 | 6,67 | 10,42 |

Los datos proceden de una unica ejecucion con contexto de 4096 tokens, segun la model card. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para pesos: aproximadamente 3,8 GB a 4 bits, 2,8 GB a 3 bits y 1,9 GB a 2 bits, calculada a partir de los bits/weight medidos (4,01, 3,01 y 2,01) sobre 3.762.819.072 parametros.
- VRAM adicional para activaciones y cache KV: no disponible en la informacion proporcionada; con contexto de 4096 tokens suele requerir entre 1 y 2 GB extra.
- GPU recomendadas: no se especifican en la model card. Por tamano, cabria en RTX 3060/4060 de 8 GB a 2 bits, y en RTX 4090, A100 o H100 con holgura a 4 bits.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 8 GB o superiores a 2 bits, y de 12 GB o superiores a 4 bits, aunque no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: el cargador oficial es `load_dbyd` del repositorio GitHub liza-babaoglu/Drop-by-Drop sobre transformers. Los tags del Hub incluyen text-generation-inference y endpoints compatibles, pero no se documenta compatibilidad con llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Notas |
|---|---|---|---|---|---|
| Mistral-7B-v0.3-DbyD-234W-2to4-FT | 3,76 mil millones (cuantizados) | 4096 en evaluacion (32K en base) | 2/3/4 bits conmutables | Apache 2.0 | Requiere cargador DbyD |
| Mistral-7B-v0.3 (FP16) | 7,24 mil millones | 32K | 16 bits | Apache 2.0 | Referencia de calidad; ~14,5 GB en FP16 |
| Mistral-7B-v0.3-GGUF (p. ej. Q4_K_M) | 7,24 mil millones | 32K | 4 bits fijos | Apache 2.0 | Compatible con llama.cpp, Ollama y LM Studio |
| Mistral-7B-Instruct-v0.3 | 7,24 mil millones | 32K | 16 bits | Apache 2.0 | Version ajustada para instrucciones |

La ventaja de DbyD frente a un GGUF Q4 es la conmutacion de precision sin recargar; su desventaja es el ecosistema de despliegue, mucho mas reducido. No se dispone de datos de benchmarks de otros modelos cuantizados en la informacion proporcionada para comparar perplejidades.

## Limitaciones y advertencias

- La perplejidad a 2 bits sube de 4,95 a 6,67 en WikiText-2 y de 7,48 a 10,42 en C4, una degradacion sustancial que desaconseja ese modo para tareas sensibles a la calidad.
- Los resultados provienen de una unica ejecucion; no hay intervalos de confianza ni evaluaciones en tareas downstream.
- El modelo no es un modelo de instrucciones: es la version base de Mistral-7B-v0.3, por lo que no esta ajustado para seguir instrucciones ni para chat.
- Requiere codigo de carga especifico (`load_dbyd`); `AutoModelForCausalLM` no interpreta correctamente los codebooks aditivos.
- No hay informacion sobre sesgos, riesgos de alucinacion ni evaluaciones de seguridad en el repositorio.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte de que los pesos fueron modificados mediante cuantizacion.
- La longitud de contexto efectiva usada en la evaluacion es de 4096 tokens, inferior a los 32K del modelo base; no se documenta el comportamiento a contextos mayores.
- El repositorio tiene 87 descargas y 0 likes, por lo que no existe validacion comunitaria extensa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Drop-by-Drop/Mistral-7B-v0.3-DbyD-234W-2to4-FT
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Codigo de carga: https://github.com/liza-babaoglu/Drop-by-Drop
- Articulo (arXiv): https://arxiv.org/abs/2606.12876
