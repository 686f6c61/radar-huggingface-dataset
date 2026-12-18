# Drop-by-Drop/Llama-3.1-8B-DbyD-234W-2to4-FT

## Resumen

Llama-3.1-8B-DbyD-234W-2to4-FT es una cuantizacion multi-bitwidth del modelo Llama-3.1-8B de Meta, desarrollada por el grupo Drop-by-Drop (DbyD). Su particularidad es que un unico checkpoint puede ejecutarse a 2, 3 o 4 bits por peso sin necesidad de recuantizar: las precisiones bajas son prefijos de las altas, de modo que el cambio de precision se hace en tiempo de ejecucion mediante `set_bits()`.

El modelo resuelve el problema de disponer de una sola copia de pesos que cubra varios presupuestos de memoria, algo util en despliegues donde la VRAM disponible varia entre nodos o donde se quiere degradar la precision dinamicamente. Metodologicamente se basa en codebooks aditivos, rotacion Block-Hadamard y fine-tuning KL tipo Matryoshka, y acompana al articulo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks" (ICLR 2027, arXiv:2606.12876).

El checkpoint ocupa 5,6 GB en el Hub con 4.545.056.768 parametros de pesos completos y hereda la licencia Llama 3.1 Community License del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B), pesos cuantizados con codebooks aditivos |
| Parametros totales | 4.545.056.768 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en la evaluacion publicada (el modelo base Llama 3.1 soporta hasta 131.072) |
| Tipos de cuantizacion | 2, 3 y 4 bits por peso en un mismo checkpoint (any-precision); 4 codebooks aditivos de 8 bits, grupos de 8 pesos |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (repo de 5,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.1-8B, un transformer decoder-only con atencion por grupos de consulta (GQA), y aplica cuantizacion aditiva con 4 codebooks de 8 bits sobre grupos de 8 pesos. Antes de cuantizar se aplica una rotacion Block-Hadamard con bloques de 256 y signos aleatorios, tecnica que reduce los valores atipicos y mejora la robustez de la cuantizacion.

El proceso de calibracion usa el conjunto de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens), seguido de una calibracion capa por capa y un fine-tuning KL tipo Matryoshka que optimiza simultaneamente las precisiones de 2, 3 y 4 bits. Gracias a esa estructura anidada, las representaciones de 2 bits son prefijos de las de 3 y 4 bits, lo que permite cambiar de precision sin recargar el checkpoint. No se indica en la informacion disponible el numero de tokens de preentrenamiento original (corresponde al modelo base de Meta) ni si hubo RLHF o DPO adicional.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas heredados de Llama 3.1 (la model card no detalla la lista de idiomas).
- Razonamiento, codigo y matematicas heredados del modelo base Llama-3.1-8B.
- Cambio dinamico de precision en inferencia (2, 3 o 4 bits por peso) sin recuantizar ni recargar pesos.
- Compatibilidad con la libreria `transformers` y con text-generation-inference / endpoints compatibles (segun los tags del Hub).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Despliegue con presupuesto de VRAM variable: un mismo checkpoint sirve para GPUs con poca memoria (2 bits) y para nodos con mas VRAM (4 bits), seleccionando la precision en tiempo de ejecucion con `set_bits()`.
- Servidores de inferencia con degradacion controlada: en picos de carga se puede bajar a 2 o 3 bits para aumentar el throughput o el numero de instancias concurrentes sin cambiar de artefacto.
- Investigacion en cuantizacion: el checkpoint permite reproducir y comparar las curvas de perplejidad a 2, 3 y 4 bits del articulo DbyD frente a otros metodos.
- Prototipado en estaciones de trabajo con una sola GPU consumer: a 2 bits el modelo cabe en GPUs de gama media, facilitando pruebas locales de generacion de texto.
- Evaluacion de calidad por precision: util para medir el impacto de la cuantizacion en tareas concretas (resumen, codigo, QA) antes de fijar la precision de produccion.
- Fine-tuning ligero o evaluacion comparativa sobre Llama 3.1: al mantener la arquitectura del base, se puede integrar en pipelines existentes de `transformers` que ya usan Llama-3.1-8B.

## Benchmarks y rendimiento

Perplejidad publicada en la model card (contexto 4096, valores menores son mejores):

| Precision | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 5,84 | 8,43 |
| 4 bits | 4,01 | 6,19 | 9,10 |
| 3 bits | 3,01 | 6,99 | 10,44 |
| 2 bits | 2,01 | 11,13 | 17,49 |

Los datos proceden de una unica ejecucion segun el autor. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,6 GB de pesos para el checkpoint completo a 4 bits cargado; en ejecucion a 2 bits el consumo de pesos baja a unos 2,3 GB (2,01 bits/peso sobre 4.545 millones de parametros), a 3 bits unos 3,4 GB y a 4 bits unos 4,6 GB, mas overhead de activaciones y cache KV.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) permite cargar el checkpoint completo con holgura.
- GPU consumer: cabe en GPUs de 8 GB o mas ejecutando a 2 bits; a 4 bits conviene al menos 12-16 GB para dejar margen a activaciones y contexto.
- Opciones de despliegue: `transformers` con el modulo `dbyd_hf` incluido en el repo (carga con `load_dbyd`), text-generation-inference y endpoints compatibles segun los tags del Hub. No se documenta soporte para llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-DbyD-234W-2to4-FT | 4.545 M | 4096 evaluados (base hasta 131.072) | 2/3/4 bits en un checkpoint | Llama 3.1 Community | Hugging Face |
| meta-llama/Llama-3.1-8B (base) | 8.030 M | 131.072 | FP16/BF16 | Llama 3.1 Community | Hugging Face |
| Cuantizaciones GGUF de Llama-3.1-8B (p. ej. Q2_K, Q4_K_M) | 8.030 M | 131.072 | una precision fija por archivo | Llama 3.1 Community | Hugging Face |

La ventaja diferencial de DbyD frente a las cuantizaciones GGUF es el formato any-precision: un solo archivo cubre varias precisiones, mientras que GGUF requiere un fichero distinto por nivel de cuantizacion. No se dispone de comparativas de rendimiento frente a otros metodos en la informacion proporcionada.

## Limitaciones y advertencias

- A 2 bits la perplejidad se degrada notablemente (WikiText-2 pasa de 5,84 a 11,13), por lo que esa precision debe validarse en la tarea concreta antes de usarla en produccion.
- Los resultados publicados provienen de una unica ejecucion y solo cubren perplejidad; no hay evaluaciones de tareas (razonamiento, codigo, matematicas) ni de sesgos.
- La evaluacion se realizo con contexto de 4096 tokens; no se documenta el comportamiento con contextos mas largos del modelo base.
- La lista de idiomas soportados no esta disponible en la model card.
- Licencia Llama 3.1 Community License: impone restricciones de uso comercial (politica de uso aceptable y obligaciones de atribucion); los pesos fueron modificados por cuantizacion, lo que debe reflejarse al redistribuirlos.
- Depende de un modulo de carga propio (`dbyd_hf`) incluido en el repo; no es un checkpoint estandar de `transformers` sin ese codigo.
- Riesgo de alucinacion y sesgos heredados de Llama-3.1-8B, potencialmente amplificados por la cuantizacion a bajas precisiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Drop-by-Drop/Llama-3.1-8B-DbyD-234W-2to4-FT
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Articulo (arXiv): https://arxiv.org/abs/2606.12876
