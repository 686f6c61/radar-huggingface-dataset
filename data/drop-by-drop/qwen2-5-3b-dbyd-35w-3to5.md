# Drop-by-Drop/Qwen2.5-3B-DbyD-35W-3to5

## Resumen

Qwen2.5-3B-DbyD-35W-3to5 es un checkpoint cuantizado del modelo Qwen2.5-3B de Alibaba Qwen, publicado por el proyecto Drop-by-Drop (DbyD). Su rasgo diferencial es que implementa una cuantizacion "any-precision": un unico fichero de pesos permite ejecutar el modelo a 3, 4 o 5 bits por peso, y las precisiones bajas son prefijos de las altas, de modo que se puede cambiar de bitwidth en tiempo de ejecucion sin recuantizar ni recargar el modelo.

El metodo combina 5 codebooks aditivos con codigos de 8 bits y grupos de 8 pesos, junto con una rotacion Block-Hadamard de bloque 256 con signos aleatorios, y se calibra solo por capas sobre WikiText-2 train (1024 secuencias de 4096 tokens), sin fine-tuning end-to-end. Acompana al articulo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", aceptado en ICLR 2027.

Es relevante ahora porque propone una alternativa practica a los esquemas de cuantizacion fija: en lugar de mantener varios checkpoints (por ejemplo, uno a 4 bits y otro a 3 bits), un solo artefacto cubre varios puntos de la curva calidad/memoria, lo que simplifica el despliegue en entornos con presupuesto de VRAM variable. La licencia heredada del modelo base es Qwen Research, solo para uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizado con codebooks aditivos DbyD |
| Parametros totales | 2.049.940.480 (modelo base Qwen2.5-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto usado en la evaluacion del checkpoint); el maximo nativo del modelo base no se detalla en la informacion disponible |
| Tipos de cuantizacion | 3, 4 y 5 bits por peso en un mismo checkpoint (any-precision); 5 codebooks aditivos, codigos de 8 bits, grupos de 8 pesos |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (uso no comercial) |
| Formato de pesos | safetensors (repo de 2.4 GB, libreria transformers con cargador propio `hf.dbyd_hf`) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen2.5-3B, un transformer decoder-only de aproximadamente 2.050 millones de parametros. Sobre ese modelo se aplica la cuantizacion DbyD: cinco codebooks aditivos con codigos de 8 bits y agrupacion de 8 pesos, mas una rotacion Block-Hadamard (bloque de 256, signos aleatorios) que reduce los valores atipicos antes de cuantizar. La calibracion es exclusivamente por capas sobre WikiText-2 train (1024 secuencias de 4096 tokens), sin ajuste fino end-to-end.

La innovacion principal es la estructura de prefijos: las representaciones de 3 bits son prefijos de las de 4 bits, y estas de las de 5 bits, de modo que un unico conjunto de pesos codifica las tres precisiones y el usuario puede cambiar de bitwidth mediante `model.set_bits()` sin recargar el modelo. El coste medido en bits por peso es 5.02, 4.02 y 3.01 para las configuraciones nominales de 5, 4 y 3 bits respectivamente.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas heredados de Qwen2.5-3B (la lista concreta de idiomas no esta disponible en la informacion proporcionada).
- Razonamiento, codigo y matematicas en el nivel propio de un modelo de 3B, sin mejoras adicionales por la cuantizacion.
- Ajuste dinamico de precision en inferencia: 3, 4 o 5 bits por peso desde el mismo checkpoint.
- Compatibilidad con el ecosistema transformers y con text-generation-inference / endpoints compatibles (segun las etiquetas del Hub).
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento extendido especificas de este checkpoint; dependen del modelo base y no se detallan aqui.

## Casos de uso

- Despliegue con presupuesto de VRAM variable: cargar el checkpoint a 5 bits en una GPU con holgura y bajar a 3 bits en momentos de presion de memoria sin recargar pesos, gracias al diseno de prefijos.
- Prototipado de aplicaciones conversacionales en equipos de investigacion: el modelo de 3B a 4 bits ocupa aproximadamente 1 GB de pesos, lo que permite iterar en GPUs de consumo.
- Evaluacion de metodos de cuantizacion: el checkpoint sirve como referencia reproducible para comparar perplejidad a 3, 4 y 5 bits frente a FP16 (7.45 en WikiText-2).
- Servicio de generacion de texto de bajo coste en entornos academicos no comerciales, aprovechando la licencia Qwen Research.
- Experimentos de inferencia adaptativa: ajustar la precision segun la carga del servidor o la latencia objetivo mediante `set_bits()`.
- Integracion en pipelines de transformers/TGI para tareas de resumen, reescritura o generacion asistida donde un modelo de 3B cuantizado a 4-5 bits es suficiente.

## Benchmarks y rendimiento

Perplejidad medida por el autor (contexto 4096, una sola ejecucion):

| Precision | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 7.45 | 11.14 |
| 5 bits | 5.02 | 7.56 | 11.33 |
| 4 bits | 4.02 | 8.03 | 11.93 |
| 3 bits | 3.01 | 9.62 | 13.96 |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) para este checkpoint.

## Requisitos de hardware

- VRAM estimada para pesos: aproximadamente 1,3 GB a 5 bits, 1,0 GB a 4 bits y 0,8 GB a 3 bits, mas overhead de activaciones y cache KV para contexto de 4096 tokens.
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4070, RTX 4090, entre otras, con margen amplio.
- GPUs de datacenter (A100, H100) sobradas; el modelo no las requiere.
- Opciones de despliegue: transformers con el cargador `hf.dbyd_hf` del repositorio GitHub del proyecto; etiquetas de compatibilidad con text-generation-inference y endpoints. No se documenta soporte para llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-3B-DbyD-35W-3to5 | 2,05 B | 4096 (evaluado) | 3/4/5 bits en un checkpoint | qwen-research (no comercial) | Perplejidad WikiText-2: 9.62 / 8.03 / 7.56 |
| Qwen2.5-3B (base) | 2,05 B | no disponible en la informacion | FP16/BF16 | qwen-research (no comercial) | Perplejidad WikiText-2: 7.45 |
| Otras cuantizaciones de Qwen2.5-3B (GPTQ, AWQ, GGUF) | 2,05 B | no disponible | fija por checkpoint | segun autor | No se aportan datos comparativos en la informacion disponible |

## Limitaciones y advertencias

- Licencia Qwen Research: uso exclusivamente no comercial; no apta para produccion comercial sin licencia adicional de Qwen.
- Los pesos han sido modificados por cuantizacion; la perplejidad empeora de forma notable a 3 bits (9.62 frente a 7.45 en FP16), por lo que 3 bits debe reservarse para escenarios con tolerancia a degradacion.
- Los resultados de perplejidad provienen de una unica ejecucion; el propio autor remite al articulo para la varianza entre ejecuciones.
- No hay datos de benchmarks de tareas ni de evaluaciones de sesgo o alucinacion en la informacion disponible.
- La lista de idiomas soportados no esta documentada en la ficha; debe verificarse contra la model card de Qwen2.5-3B.
- El cargador requiere codigo externo (`liza-babaoglu/Drop-by-Drop`); no es un checkpoint estandar cargable solo con `AutoModelForCausalLM`.
- No se documenta soporte en llama.cpp, Ollama o vLLM, lo que limita las opciones de despliegue fuera de transformers/TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen2.5-3B-DbyD-35W-3to5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Repositorio de codigo: https://github.com/liza-babaoglu/Drop-by-Drop
- Articulo (arXiv): https://arxiv.org/abs/2606.12876
