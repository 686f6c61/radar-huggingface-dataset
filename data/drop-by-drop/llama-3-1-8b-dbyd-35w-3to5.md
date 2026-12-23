# Drop-by-Drop/Llama-3.1-8B-DbyD-35W-3to5

## Resumen

Llama-3.1-8B-DbyD-35W-3to5 es una version cuantizada del modelo Llama-3.1-8B de Meta, publicada por el grupo Drop-by-Drop (DbyD) y asociada al articulo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks" (ICLR 2027, arXiv:2606.12876). Su rasgo diferencial es que un unico checkpoint puede ejecutarse a 3, 4 o 5 bits por peso sin recuantizar: las precisiones bajas son prefijos de las altas, de modo que el operador puede cambiar el bitwidth en tiempo de ejecucion segun la memoria o la latencia disponibles.

La cuantizacion se basa en cinco codebooks aditivos con codigos de 8 bits y grupos de 8 pesos, combinados con una rotacion Block-Hadamard (bloque de 256, signos aleatorios) y calibracion por capas sobre WikiText-2. El checkpoint ocupa 6,5 GB en el Hub y declara 5.417.930.752 parametros en los metadatos, coherente con un modelo de 8B almacenado en precision mixta de 3 a 5 bits.

Es relevante para desarrolladores e investigadores que necesitan desplegar Llama 3.1 8B en entornos con restricciones de VRAM y quieren ajustar dinamicamente el compromiso entre calidad y huella de memoria, o estudiar metodos de cuantizacion de precision arbitraria ("any-precision") frente a esquemas estaticos como GPTQ o AWQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantizacion aditiva DbyD |
| Parametros totales | 8B (modelo base); 5.417.930.752 en metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens en evaluacion; contexto nativo de Llama 3.1: 128K (no verificado en este checkpoint) |
| Tipos de cuantizacion | 3, 4 y 5 bits por peso (un unico checkpoint, conmutables) |
| Idiomas soportados | No disponible (heredados del modelo base Llama 3.1: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.1-8B, un transformer decoder-only denso con atencion por grupos (GQA) y contexto nativo de 128K tokens. Sobre ese modelo se aplica la cuantizacion Drop-by-Drop: cinco codebooks aditivos con codigos de 8 bits y agrupacion de 8 pesos, precedidos de una rotacion Block-Hadamard de bloque 256 con signos aleatorios que reduce los valores atipicos antes de cuantizar. La calibracion se realiza capa por capa sobre el conjunto de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens), sin ajuste fino extremo a extremo.

La innovacion principal es la estructura de prefijos anidados: los bits de menor precision forman un prefijo de los de mayor precision, por lo que un mismo archivo de pesos puede ejecutarse a 3, 4 o 5 bits y cambiarse en caliente mediante `model.set_bits()` sin recargar el modelo. No se menciona en la informacion disponible el uso de RLHF, DPO ni datos adicionales de entrenamiento mas alla del modelo base.

## Capacidades

- Generacion de texto autoregresiva en ingles y multilingue (capacidades heredadas de Llama 3.1 8B).
- Razonamiento, matematicas y generacion de codigo propios del modelo base.
- Soporte de tool calling y function calling heredado de Llama 3.1.
- Uso en flujos de agentes y razonamiento multi-paso (capacidad del modelo base, no verificada especificamente en el checkpoint cuantizado).
- Precision ajustable en tiempo de ejecucion: 3, 4 o 5 bits por peso sin recuantizar.
- Integracion con transformers mediante el cargador `load_dbyd` del repositorio GitHub del autor.
- Compatibilidad declarada con text-generation-inference y endpoints (tags del Hub).

## Casos de uso

- Despliegue en GPU de consumo: ejecutar Llama 3.1 8B a 4 bits en una RTX 4090 o similar, aprovechando el checkpoint unico para bajar a 3 bits si la VRAM es insuficiente, sin descargar otro modelo.
- Servidores con presupuesto de memoria variable: alternar entre 5 bits (mayor calidad) y 3 bits (menor huella) segun la carga concurrente mediante `set_bits()`, sin recargar pesos.
- Investigacion en cuantizacion: comparar en igualdad de condiciones el efecto de 3, 4 y 5 bits sobre perplexity y tareas generativas usando el mismo checkpoint.
- Prototipado de asistentes conversacionales: usar el modelo a 4-5 bits para tareas de chat y soporte con contexto de hasta 4096 tokens en entornos de desarrollo con una sola GPU.
- Evaluacion de pipelines de generacion de codigo: integrar el modelo con tool calling en scripts de asistencia a programadores, aceptando la perdida de calidad de la cuantizacion a 4 bits.
- Educacion y demos: ejecutar el modelo en portatiles con GPU de 8-12 GB a 3 bits para demostraciones de LLM sin infraestructura de servidor.
- Benchmarking de tecnicas any-precision: servir de referencia para comparar DbyD frente a GPTQ, AWQ o cuantizacion de 4 bits estandar en condiciones de contexto 4096.

## Benchmarks y rendimiento

Perplexity reportada por el autor (contexto 4096; menor es mejor; una sola ejecucion):

| Precision | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 5.84 | 8.43 |
| 5 bits | 5.01 | 5.97 | 8.63 |
| 4 bits | 4.01 | 6.49 | 9.40 |
| 3 bits | 3.01 | 8.13 | 11.52 |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): aproximadamente 3,0 GB a 3 bits, 4,0 GB a 4 bits y 5,0 GB a 5 bits, mas overhead de activaciones y cache KV (crece con el contexto; a 4096 tokens es moderado).
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para uso individual con margen amplio.
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB a 3-4 bits con contexto moderado; en 24 GB a cualquier precision del checkpoint.
- Opciones de despliegue: transformers con el cargador `load_dbyd` del repositorio GitHub; compatibilidad declarada con text-generation-inference y endpoints. No se indica soporte para llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-3.1-8B-DbyD-35W-3to5 | 8B | 4096 (evaluado) | 3/4/5 bits conmutables | Llama 3.1 Community | Un checkpoint, cambio de precision en caliente |
| meta-llama/Llama-3.1-8B | 8B | 128K | FP16/BF16 | Llama 3.1 Community | Modelo base sin cuantizar |
| Cuantizaciones GPTQ/AWQ de Llama 3.1 8B | 8B | 128K (segun implementacion) | 4 bits fijos | Llama 3.1 Community | Precision unica, requieren checkpoint distinto por bitwidth |

No se dispone de datos comparativos de rendimiento frente a GPTQ o AWQ en la informacion proporcionada.

## Limitaciones y advertencias

- La perplexity se degrada de forma notable a 3 bits (8.13 en WikiText-2 frente a 5.84 en FP16); 4 y 5 bits son mas cercanos al base.
- Los resultados proceden de una unica ejecucion; el propio autor remite al articulo para la varianza entre ejecuciones.
- La evaluacion reportada usa contexto 4096; no se verifica el comportamiento a contextos largos (hasta 128K del modelo base).
- La calibracion se hizo solo con WikiText-2 (ingles); el impacto en otros idiomas no esta medido.
- Requiere codigo externo (`hf.dbyd_hf.load_dbyd`) del repositorio GitHub del autor; no es un checkpoint estandar cargable con `AutoModelForCausalLM` sin ese cargador.
- Licencia Llama 3.1 Community: restricciones de uso comercial y obligaciones de atribucion segun los terminos de Meta; los pesos han sido modificados por cuantizacion.
- Riesgo de alucinacion y sesgos heredados del modelo base Llama 3.1 8B, potencialmente amplificados por la cuantizacion.
- Modelo con muy poca traccion en el Hub (95 descargas, 0 likes en el momento de la consulta); soporte y mantenimiento no garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/Drop-by-Drop/Llama-3.1-8B-DbyD-35W-3to5
- Repositorio GitHub del metodo: https://github.com/liza-babaoglu/Drop-by-Drop
- Articulo (arXiv): https://arxiv.org/abs/2606.12876
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
