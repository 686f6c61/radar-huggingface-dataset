# Drop-by-Drop/Qwen2.5-0.5B-Instruct-DbyD-234W-2to4-FT

## Resumen

Qwen2.5-0.5B-Instruct-DbyD-234W-2to4-FT es una cuantizacion "any-precision" del modelo Qwen2.5-0.5B-Instruct de Alibaba, publicada por el proyecto Drop-by-Drop (DbyD). La innovacion principal es que un unico checkpoint puede ejecutarse a 2, 3 o 4 bits por peso sin recuantizar: las precisiones bajas son prefijos de las altas, de modo que el cambio de bitwidth se hace en memoria (con `model.set_bits()`). El metodo combina cuatro codebooks aditivos con codigos de 8 bits, rotacion Block-Hadamard (bloque 128 con signos aleatorios), calibracion por capas sobre WikiText-2 y un ajuste fino Matryoshka KL sobre 2, 3 y 4 bits.

El modelo esta pensado para escenarios donde el presupuesto de memoria varia en tiempo de ejecucion (servidores con carga variable, dispositivos con VRAM limitada, despliegues edge) y se quiere un solo artefacto en lugar de varios checkpoints por precision. Acompana al paper "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", aceptado en ICLR 2027 (arXiv:2606.12876). El checkpoint ocupa 0,5 GB en el Hub y tiene 317.045.632 parametros segun los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizacion aditiva multi-bitwidth |
| Parametros totales | 317.045.632 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 (usada en la evaluacion de perplejidad) |
| Tipos de cuantizacion | 2, 3 y 4 bits por peso (any-precision, un solo checkpoint); 4 codebooks aditivos, codigos de 8 bits, grupos de 8 pesos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; requiere codigo `hf.dbyd_hf.load_dbyd`) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros con ventana de contexto de 4096 tokens en la evaluacion reportada. Sobre el se aplica la cuantizacion DbyD: cuatro codebooks aditivos con codigos de 8 bits y agrupacion de 8 pesos, mas una rotacion Block-Hadamard de bloque 128 con signos aleatorios para reducir outliers antes de cuantizar. La calibracion se realizo por capas sobre el conjunto de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens).

Tras la calibracion se aplico un ajuste fino Matryoshka KL de forma simultanea sobre 2, 3 y 4 bits, lo que permite que las precisiones bajas sean prefijos de las altas y que el cambio de bitwidth no requiera recargar pesos. El checkpoint resultante mide 4,08, 3,06 y 2,04 bits por peso medidos en las configuraciones nominales de 4, 3 y 2 bits respectivamente.

## Capacidades

- Generacion de texto conversacional (hereda el ajuste instruct del modelo base Qwen2.5-0.5B-Instruct).
- Razonamiento basico y respuesta a instrucciones en el rango propio de un modelo de 0,5B parametros.
- Generacion de codigo y matematicas sencillas, limitada por el tamano del modelo base.
- Soporte multilingue heredado del modelo base (la model card no detalla idiomas).
- Cambio dinamico de precision en tiempo de ejecucion entre 2, 3 y 4 bits sin recargar el checkpoint.
- Compatible con `text-generation-inference` y `endpoints_compatible` segun los tags del Hub.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Despliegue en dispositivos con VRAM muy limitada: con 2 bits por peso el checkpoint ocupa del orden de 80 MB en pesos, lo que permite ejecutar el modelo en GPUs integradas, moviles o CPUs con memoria restringida.
- Servidores con presupuesto de memoria variable: un mismo artefacto sirve para servir a 4 bits cuando hay holgura y degradar a 2 o 3 bits bajo presion de memoria sin recargar pesos, usando `set_bits()`.
- Prototipado y pruebas de inferencia en local: el modelo cabe en cualquier GPU consumer y permite validar pipelines de generacion de texto con un coste de descarga de 0,5 GB.
- Investigacion en cuantizacion: sirve como referencia reproducible del metodo DbyD para comparar perplejidad a 2, 3 y 4 bits frente a otras tecnicas (GPTQ, AWQ, etc.) sobre el mismo modelo base.
- Generacion de texto en entornos edge o embebidos: tareas de autocompletado, clasificacion ligera o respuestas cortas donde el throughput importa mas que la calidad maxima.
- Evaluacion de trade-offs precision-calidad en produccion: permite medir en un mismo sistema el impacto de bajar de 4 a 3 o 2 bits sobre las metricas de negocio antes de fijar una configuracion.
- Educacion y demos: ejemplo practico de cuantizacion any-precision con codigo abierto y paper asociado, util en cursos y talleres sobre eficiencia de LLMs.

## Benchmarks y rendimiento

Perplejidad medida por el autor (contexto 4096, valores menores son mejores):

| Bits | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 13,06 | 17,41 |
| 4 | 4,08 | 13,77 | 18,86 |
| 3 | 3,06 | 16,26 | 22,85 |
| 2 | 2,04 | 33,30 | 48,33 |

El autor indica que estos numeros provienen de una unica ejecucion y remite al paper para metricas adicionales y comparaciones con metodos del estado del arte. No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para pesos: aproximadamente 0,08 GB a 2 bits, 0,12 GB a 3 bits y 0,16 GB a 4 bits (calculado a partir de los bits/peso medidos y 317M parametros); anadir overhead de activaciones, KV cache y runtime.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, GPUs integradas) y en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente.
- Opciones de despliegue: la carga requiere el codigo `hf.dbyd_hf.load_dbyd` del repositorio GitHub `liza-babaoglu/DropByDrop`; los tags indican compatibilidad con `text-generation-inference` y endpoints, pero no se documenta soporte en llama.cpp, Ollama o vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-DbyD-234W-2to4-FT | 317M | 4096 | 2/3/4 bits en un checkpoint | Apache 2.0 | Hugging Face (7 descargas) |
| Qwen2.5-0.5B-Instruct (base) | 494M (0,5B) | 32.768 en el modelo original | FP16/BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen2.5-0.5B-Instruct (GPTQ/AWQ/GGUF) | ~317-494M | depende del runtime | 4 u 8 bits fijos | Apache 2.0 | Hugging Face |

La ventaja diferencial de DbyD frente a cuantizaciones fijas es la capacidad de cambiar de bitwidth sin recargar; la desventaja es que requiere codigo de carga especifico y no esta integrado en los runtimes habituales.

## Limitaciones y advertencias

- La perplejidad a 2 bits se degrada de forma notable (33,30 en WikiText-2 frente a 13,06 en FP16), por lo que 2 bits solo es recomendable en escenarios donde la calidad es secundaria.
- Los resultados provienen de una unica ejecucion y no se han publicado benchmarks de tareas; la evaluacion es limitada.
- El modelo base de 0,5B tiene capacidad reducida de razonamiento, codigo y matematicas; la cuantizacion no mejora esas capacidades.
- Riesgo de alucinacion propio de un modelo pequeno; no apto para tareas que requieran precision factual alta sin verificacion.
- No se documentan sesgos, idiomas soportados ni evaluaciones de seguridad en la informacion disponible.
- Requiere codigo externo (`liza-babaoglu/DropByDrop`) para cargar los pesos; no funciona con `AutoModelForCausalLM` estandar sin ese modulo.
- Licencia Apache 2.0: uso comercial permitido, con las obligaciones habituales de atribucion y aviso de cambios (los pesos fueron modificados por cuantizacion).
- El checkpoint esta pensado para investigacion; solo tiene 7 descargas y 0 likes en el Hub, sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen2.5-0.5B-Instruct-DbyD-234W-2to4-FT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Codigo de carga (GitHub): https://github.com/liza-babaoglu/DropByDrop
- Paper (arXiv): https://arxiv.org/abs/2606.12876
