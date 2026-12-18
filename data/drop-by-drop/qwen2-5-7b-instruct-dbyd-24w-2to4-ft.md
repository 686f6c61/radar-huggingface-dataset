# Drop-by-Drop/Qwen2.5-7B-Instruct-DbyD-24W-2to4-FT

## Resumen

Qwen2.5-7B-Instruct-DbyD-24W-2to4-FT es una version cuantizada del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, publicada por el autor Drop-by-Drop. La particularidad del checkpoint es que implementa una cuantizacion "any-precision" mediante codebooks aditivos (metodo DbyD, Drop-by-Drop): un unico conjunto de pesos permite ejecutar el modelo a 2, 3 o 4 bits por peso, y las precisiones bajas son prefijos de las altas, de modo que se puede cambiar de bits sin recuantizar ni recargar el modelo.

El modelo resuelve un problema practico de despliegue: en lugar de mantener varios checkpoints cuantizados a distintas precisiones, se dispone de uno solo que se adapta dinamicamente a la memoria disponible en tiempo de inferencia. El checkpoint ocupa 5,5 GB en el Hub y declara 4.357.101.056 parametros en los metadatos, coherente con un modelo de 7B cuantizado.

Es relevante ahora porque acompana al articulo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", aceptado en ICLR 2027 (arXiv:2606.12876), y porque propone una alternativa a esquemas estaticos como GPTQ o AWQ para escenarios donde la VRAM disponible varia entre despliegues o incluso entre peticiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, decoder-only) con cuantizacion aditiva any-precision |
| Parametros totales | 4.357.101.056 (metadatos del Hub, pesos cuantizados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto usado en la evaluacion del checkpoint); la del modelo base no se detalla en la informacion disponible |
| Tipos de cuantizacion | 2, 3 y 4 bits por peso en un mismo checkpoint (any-precision); 4 codebooks aditivos, codigos de 8 bits, grupos de 8 pesos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; carga mediante `dbyd_hf.load_dbyd`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only de la familia Qwen2.5. Sobre esa base, Drop-by-Drop aplica una cuantizacion aditiva con cuatro codebooks de codigos de 8 bits y grupos de 8 pesos, combinada con una rotacion Block-Hadamard (bloque de 256, signos aleatorios). La calibracion se realizo sobre el conjunto de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens), seguida de una calibracion capa por capa y un ajuste fino con Matryoshka KL en 2 y 4 bits.

La innovacion clave es la estructura de prefijos: las representaciones a 2 bits son un subconjunto de las de 3 bits, y estas a su vez de las de 4 bits. Esto permite que el mismo checkpoint opere a distinta precision con `set_bits(n)` sin recargar pesos, lo que facilita la gestion de memoria en produccion. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO en esta version cuantizada.

## Capacidades

- Generacion de texto conversacional, heredada de Qwen2.5-7B-Instruct.
- Razonamiento, codigo y matematicas segun las capacidades del modelo base (no se detallan metricas especificas en la informacion disponible).
- Cambio dinamico de precision (2, 3 o 4 bits) en tiempo de ejecucion mediante `set_bits`, sin recargar el checkpoint.
- Carga con `max_bits` para mantener los pesos a una precision mayor en memoria y ejecutar a una menor.
- Compatibilidad con el pipeline `text-generation` de transformers y con text-generation-inference (segun los tags del Hub).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada (depende del modelo base, no se confirma aqui).
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue con VRAM variable: en entornos donde distintos nodos tienen GPUs con memoria diferente, el mismo checkpoint puede ejecutarse a 4 bits en nodos con mas VRAM y a 2 bits en nodos mas limitados, sin mantener artefactos separados.
- Servicio de inferencia con presupuesto de memoria dinamico: cargar a 4 bits y bajar a 2 o 3 bits bajo picos de concurrencia para aumentar el numero de instancias o el tamano de batch.
- Evaluacion comparativa de cuantizacion: util para investigadores que quieran medir el impacto de la precision (2/3/4 bits) sobre perplejidad en WikiText-2 y C4 con un unico modelo, reduciendo la variabilidad entre checkpoints.
- Prototipado en GPUs de consumo: a 2 bits el checkpoint cabe con holgura en GPUs consumer de 8-12 GB, permitiendo experimentar con un modelo de 7B en hardware modesto.
- Fine-tuning o adaptacion ligera sobre pesos cuantizados: el checkpoint sirve como base para estudiar tecnicas de ajuste sobre modelos any-precision (no se documenta un flujo de entrenamiento en la informacion disponible).
- Investigacion en metodos de cuantizacion: referencia reproducible del metodo DbyD para comparar con GPTQ, AWQ u otros esquemas en tareas de generacion de texto.
- Integracion en pipelines de transformers: al usar la libreria estandar y safetensors, puede incorporarse a flujos existentes de `text-generation` con un wrapper `dbyd_hf`.

## Benchmarks y rendimiento

Perplejidad medida en el checkpoint (contexto 4096, valores menores son mejores; una sola ejecucion segun el autor):

| Precision | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 6.86 | 10.40 |
| 4 bits | 4.01 | 6.99 | 10.71 |
| 3 bits | 3.01 | 7.62 | 11.69 |
| 2 bits | 2.01 | 9.79 | 15.08 |

No se han publicado en la informacion disponible resultados de benchmarks como MMLU, HumanEval o GSM8K para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-2,5 GB a 2 bits, 3-3,5 GB a 3 bits y 4-4,5 GB a 4 bits para los pesos, mas overhead de activaciones y KV cache (el repo ocupa 5,5 GB porque almacena los codebooks completos a 4 bits).
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) para desarrollo con margen amplio.
- Cabe en GPU consumer: si, en GPUs de 8 GB o superiores a 2 bits; a 4 bits es comodo en 12 GB o mas.
- Opciones de despliegue: transformers con el modulo `dbyd_hf` proporcionado en el repo; text-generation-inference segun los tags; no se documenta soporte para llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-DbyD-24W-2to4-FT | 4.357.101.056 (cuantizado) | 4096 (evaluado) | 2/3/4 bits any-precision | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct (base) | 7B aprox. | no disponible en esta ficha | FP16/BF16 | Apache 2.0 | Hugging Face |
| GPTQ/AWQ de Qwen2.5-7B | 7B aprox. | segun base | 4 u 8 bits fijos | Apache 2.0 | Hugging Face (comunidad) |

La ventaja diferencial del checkpoint DbyD frente a cuantizaciones fijas es la capacidad de cambiar de precision sin recargar; frente al modelo base, la reduccion de memoria a costa de un aumento de perplejidad (6,86 a 6,99 en WikiText-2 a 4 bits, 9,79 a 2 bits).

## Limitaciones y advertencias

- La perplejidad a 2 bits se degrada de forma notable (9,79 frente a 6,86 en WikiText-2), por lo que 2 bits debe reservarse para escenarios con restricciones severas de memoria.
- Los resultados publicados provienen de una unica ejecucion segun el autor; no hay validacion independiente en la informacion disponible.
- El checkpoint requiere el modulo `dbyd_hf` incluido en el repo; no es un modelo transformers estandar y puede no funcionar con herramientas que esperen pesos convencionales.
- No se documenta soporte para llama.cpp, Ollama o vLLM, lo que limita las opciones de despliegue en produccion.
- Los idiomas soportados no estan declarados en la ficha del Hub; conviene verificar el comportamiento multilingue contra el modelo base.
- Riesgo de alucinacion y sesgos: heredados del modelo base Qwen2.5-7B-Instruct, no evaluados especificamente en esta version cuantizada.
- Licencia Apache 2.0 permite uso comercial, pero el autor advierte de que los pesos han sido modificados por cuantizacion.
- El checkpoint fue creado en diciembre de 2026 y tiene 1 descarga y 0 likes en el momento de la consulta; es un artefacto de investigacion reciente con poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen2.5-7B-Instruct-DbyD-24W-2to4-FT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Articulo: https://arxiv.org/abs/2606.12876 (Multi-Bitwidth Quantization for LLMs Using Additive Codebooks, ICLR 2027)
