# Drop-by-Drop/Llama-3.1-8B-DbyD-35W-3to5

## Resumen

Llama-3.1-8B-DbyD-35W-3to5 es una version cuantizada del modelo Llama-3.1-8B de Meta, publicada por el grupo Drop-by-Drop (DbyD). Su particularidad es que implementa una cuantizacion "any-precision" mediante codebooks aditivos: un unico checkpoint puede ejecutarse a 3, 4 o 5 bits por peso, y las precisiones inferiores son prefijos de las superiores, lo que permite cambiar de bitwidth en tiempo de ejecucion sin recuantizar ni recargar los pesos.

El modelo resuelve un problema practico de despliegue: en lugar de mantener varios checkpoints cuantizados a distintas precisiones, se dispone de uno solo que se adapta dinamicamente a las restricciones de memoria o latencia del entorno. El checkpoint ocupa 6,5 GB en el Hub y sus pesos suman 5.417.930.752 parametros segun los metadatos.

Es relevante ahora porque acompana al paper "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", aceptado en ICLR 2027 (arXiv:2606.12876), y porque ofrece una alternativa a esquemas de cuantizacion fijos como GPTQ, AWQ o bitsandbytes. La longitud de contexto heredada del modelo base es de 128.000 tokens, aunque las evaluaciones publicadas en la model card se realizan con contexto de 4096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos cuantizados con codebooks aditivos |
| Parametros totales | 5.417.930.752 (metadatos del Hub); modelo base de 8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; evaluado a 4096 tokens en la model card |
| Tipos de cuantizacion | Any-precision: 3, 4 o 5 bits por peso; 5 codebooks aditivos, codigos de 8 bits, grupos de 8 pesos |
| Idiomas soportados | No disponible (la model card no lo detalla; hereda los del modelo base) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | Safetensors (requiere codigo de carga especifico `load_dbyd` del repositorio DropByDrop) |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.1-8B, un transformer decoder-only con atencion por grupos (GQA) y RoPE, y aplica una cuantizacion post-entrenamiento de tipo aditivo. El metodo emplea 5 codebooks aditivos con codigos de 8 bits y grupos de 8 pesos, combinados con una rotacion Block-Hadamard (bloque de 256, signos aleatorios) que reduce los valores atipicos antes de cuantizar. La calibracion se realiza exclusivamente capa por capa sobre el conjunto de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens), sin fine-tuning end-to-end.

La innovacion clave es la estructura de prefijos: los pesos a 3 bits son un subconjunto de los de 4 bits, y estos a su vez de los de 5 bits. Esto permite cargar el checkpoint a 5 bits y reducir dinamicamente a 4 o 3 bits mediante `model.set_bits(...)` sin recargar el modelo, lo que facilita la gestion de memoria en produccion. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas heredados de Llama 3.1 (la model card no detalla la lista).
- Razonamiento, codigo y matematicas segun las capacidades del modelo base Llama-3.1-8B.
- Cambio dinamico de precision (3, 4 o 5 bits por peso) en tiempo de ejecucion sin recuantizar.
- Compatibilidad con `text-generation-inference` y endpoints compatibles segun los tags del Hub.
- Soporte de tool calling y function calling heredado del modelo base (no verificado en la model card).
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base (no verificadas en la model card).
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Despliegue con presupuesto de memoria variable: un mismo checkpoint permite servir el modelo a 5 bits en GPUs con VRAM holgada y bajar a 3 bits cuando la carga concurrente aumenta, sin recargar pesos ni mantener multiples artefactos.
- Inferencia en GPUs de consumo: a 3 bits el checkpoint ocupa aproximadamente 2 GB de pesos, lo que permite ejecutarlo en tarjetas como RTX 3060, RTX 4060 o RTX 4090 con margen para el KV cache, algo inviable con el modelo en FP16.
- Servidores de bajo coste y edge: la precision de 3 bits reduce el ancho de banda de memoria y el consumo energetico, adecuado para entornos con limites termicos o de alimentacion.
- Investigacion en cuantizacion: el checkpoint sirve como referencia reproducible para comparar metodos de cuantizacion any-precision frente a GPTQ, AWQ o bitsandbytes en tareas de perplexidad y generacion.
- Pipelines de generacion de texto con TGI: los tags indican compatibilidad con text-generation-inference y endpoints, lo que facilita integrarlo en infraestructuras existentes de serving.
- Evaluacion comparativa de calidad frente a precision: permite medir el impacto de 3, 4 y 5 bits sobre la misma base de pesos para decidir el punto de operacion optimo en produccion.
- Prototipado rapido en entornos con una sola GPU: cargar a 5 bits y bajar a 3 bits durante pruebas de carga ayuda a estimar latencias y throughput antes de fijar la configuracion definitiva.

## Benchmarks y rendimiento

Perplexidad publicada en la model card (contexto 4096, menor es mejor):

| Precision | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 5,84 | 8,43 |
| 5 bits | 5,01 | 5,97 | 8,63 |
| 4 bits | 4,01 | 6,49 | 9,40 |
| 3 bits | 3,01 | 8,13 | 11,52 |

Los datos provienen de una unica ejecucion segun el autor; la varianza entre ejecuciones y comparaciones con metodos del estado del arte se remiten al paper (arXiv:2606.12876). No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para pesos: aproximadamente 5 GB a 5 bits, 4 GB a 4 bits y 3 GB a 3 bits, mas el KV cache (que crece con la longitud de contexto; a 4096 tokens es moderado, a 128.000 tokens puede ser considerable).
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) para desarrollo; RTX 3090, 4080 y 4070 Ti funcionan con holgura a 4 o 5 bits.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 8 GB y similares a 3 bits, siempre que el KV cache quepa en el margen restante.
- Opciones de despliegue: `transformers` con el codigo `load_dbyd` del repositorio DropByDrop; compatible con text-generation-inference segun los tags. No se menciona soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-DbyD-35W-3to5 | 5,42B en checkpoint (base 8B) | 128.000 (base); evaluado a 4096 | 3/4/5 bits any-precision | Llama 3.1 Community | Hugging Face (7 descargas, 0 likes) |
| Llama-3.1-8B (base, FP16) | 8B | 128.000 | 16 bits | Llama 3.1 Community | Hugging Face (oficial Meta) |
| Llama-3.1-8B-Instruct-GPTQ | 8B | 128.000 | 4 bits fijos | Llama 3.1 Community | Hugging Face (comunidad) |
| Llama-3.1-8B-Instruct-AWQ | 8B | 128.000 | 4 bits fijos | Llama 3.1 Community | Hugging Face (comunidad) |

La ventaja diferencial del checkpoint DbyD es la flexibilidad de bitwidth en un unico artefacto; las alternativas GPTQ y AWQ ofrecen precision fija y mayor madurez de soporte en herramientas de serving. No se dispone de datos de rendimiento de las alternativas en la informacion proporcionada para comparar directamente.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: a 3 bits la perplexidad en WikiText-2 sube de 5,84 a 8,13 y en C4 de 8,43 a 11,52, lo que puede afectar tareas sensibles a la precision.
- Los numeros de benchmarks provienen de una unica ejecucion; la varianza no esta cuantificada en la model card.
- Requiere codigo de carga especifico (`load_dbyd`) del repositorio GitHub DropByDrop; no es un checkpoint estandar cargable con `AutoModelForCausalLM.from_pretrained` sin ese codigo.
- La licencia Llama 3.1 Community impone restricciones de uso comercial (politica de uso aceptable, atribucion y umbral de usuarios mensuales para licencia adicional); revisar antes de desplegar en produccion.
- Riesgo de alucinacion heredado de Llama-3.1-8B, no evaluado especificamente en el checkpoint cuantizado.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; se heredan los del modelo base.
- El contexto evaluado en la model card es de 4096 tokens, aunque el modelo base soporta 128.000; el comportamiento a contextos largos tras la cuantizacion no esta verificado.
- El checkpoint tiene un uso muy bajo en el Hub (7 descargas, 0 likes), sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Drop-by-Drop/Llama-3.1-8B-DbyD-35W-3to5
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Repositorio de codigo: https://github.com/liza-babaoglu/DropByDrop
- Paper (arXiv): https://arxiv.org/abs/2606.12876
