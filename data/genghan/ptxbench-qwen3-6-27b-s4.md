# Genghan/PTXBench-Qwen3.6-27B-s4

## Resumen

PTXBench-Qwen3.6-27B-s4 es un adaptador LoRA de PEFT publicado por el usuario Genghan sobre el modelo base Qwen/Qwen3.6-27B. No se trata de un modelo completo, sino de un fine-tuning orientado a la generacion y reparacion de kernels CUDA y codigo PTX (Parallel Thread Execution, el ensamblador intermedio de NVIDIA). El adaptador se entrena sobre el subconjunto `s4` del dataset Genghan/PTXBench-Qwen3.6-27B-SFT con rango 32 y un maximo de 65.536 tokens de longitud, lo que sugiere un enfasis en contextos largos de codigo.

El modelo hereda del base Qwen3.6-27B su arquitectura hibrida con proyecciones de atencion lineal (los modulos `in_proj_qkv` fusionados) y su capacidad multimodal image-text-to-text. La relevancia de esta publicacion es acotada: se trata de un experimento de investigacion con 8 descargas y sin licencia declarada, pensado para estudiar la generacion automatica de kernels CUDA, no para uso en produccion.

La publicacion incluye un detalle tecnico interesante: el adaptador reescribe tripletas Q/K/V entrenadas de forma independiente (rango 32 cada una) como un unico adaptador block-diagonal de rango 96 equivalente matematicamente, para encajar con el modulo `in_proj_qkv` fusionado de Qwen3.6. El resto de modulos mantiene rango 32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.6-27B; el base es un transformer hibrido con atencion lineal y capacidades multimodales |
| Parametros totales | No disponible (adaptador LoRA; el base Qwen3.6-27B tiene 27.000 millones) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 65.536 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; cuantizacion dependera del base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA de PEFT; repo de 1,1 GB) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3.6-27B, un modelo con proyecciones de atencion lineal donde cada proyeccion de entrada Q/K/V se representa como un unico modulo fusionado `in_proj_qkv`. Para mantener la equivalencia matematica con el entrenamiento original (tres adaptadores de rango 32 independientes), el autor reescribe las tripletas como un adaptador block-diagonal de rango 96, mientras que el resto de modulos permanece en rango 32. Los detalles de conversion estan en `FUSION_PROVENANCE.json`.

La receta de entrenamiento, denominada internamente `fixit-v5`, usa 170 filas de entrenamiento, 5 epocas, tasa de aprendizaje 4,65e-4 y longitud maxima de 65.536 tokens. El dataset es el subconjunto `s4` de Genghan/PTXBench-Qwen3.6-27B-SFT. No se documenta composicion del dataset, numero total de tokens ni uso de RLHF/DPO. La revision base probada para la reconstruccion es `6a9e13bd6fc8f0983b9b99948120bc37f49c13e9`.

## Capacidades

- Generacion de codigo CUDA y PTX: el objetivo declarado del fine-tuning es la generacion y reparacion de kernels CUDA.
- Reparacion de kernels: la receta `fixit-v5` y el nombre del dataset sugieren tareas de correccion de codigo.
- Contexto largo: entrenado con longitud maxima de 65.536 tokens, adecuado para ficheros de kernel extensos y contexto de compilacion.
- Capacidad multimodal heredada: el pipeline es image-text-to-text, por lo que conserva la entrada de imagen del base.
- Soporte de tool calling y agentes: no documentado especificamente para este adaptador.
- Capacidades multilingues: no documentadas.
- Modo thinking: no documentado en la informacion disponible.

## Casos de uso

- Generacion de kernels CUDA para investigacion: el adaptador puede producir borradores de kernels a partir de descripciones o de codigo de referencia, util para estudiar la viabilidad de modelos abiertos en esta tarea. Requiere compilacion y evaluacion en entorno aislado.
- Reparacion automatica de kernels que no compilan: dado un kernel con errores, el modelo puede proponer correcciones, aprovechando la receta `fixit-v5` orientada a arreglos.
- Generacion de codigo PTX: traduccion o generacion de ensamblador PTX para experimentos de compiladores y analisis de bajo nivel.
- Investigacion sobre adaptadores LoRA fusionados: el repositorio documenta la conversion de tripletas Q/K/V a un adaptador block-diagonal de rango 96, util como referencia metodologica para quienes adapten modelos con `in_proj_qkv` fusionado.
- Evaluacion comparativa de modelos abiertos en generacion de codigo GPU: sirve como punto de comparacion frente a modelos generalistas en tareas de codigo CUDA.
- Prototipado de pipelines de sintesis de codigo de bajo nivel: integrable en flujos que combinen generacion, compilacion y test en sandbox, aunque sin garantias de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA pesa 1,1 GB y requiere descargar el modelo base Qwen3.6-27B completo para la inferencia.
- VRAM estimada para inferencia: depende del base y de la cuantizacion elegida; no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de 27.000 millones en FP16 requiere del orden de 54 GB solo para pesos, por lo que no cabe en GPUs de consumo sin cuantizacion.
- GPU recomendadas: A100 80 GB o H100 para FP16; GPUs de consumo (RTX 4090, 24 GB) solo con cuantizacion agresiva del base.
- La fusion del adaptador (`merge_adapter.py`) no requiere GPU, pero si descarga completa del base y memoria y disco considerables.
- Opciones de despliegue: la model card solo documenta carga con `peft` y `transformers` (`AutoModelForMultimodalLM` + `PeftModel`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PTXBench-Qwen3.6-27B-s4 | Adaptador sobre 27B | 65.536 | Generacion/reparacion CUDA y PTX | No disponible | Hugging Face, 8 descargas |
| Qwen/Qwen3.6-27B (base) | 27B | No disponible | Modelo generalista multimodal | No disponible en esta ficha | Hugging Face |
| Alternativas especializadas en codigo CUDA | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de modelos comparables verificados en la informacion proporcionada.

## Limitaciones y advertencias

- Puede emitir CUDA incorrecto o inseguro; la model card exige compilar y evaluar los kernels en un entorno aislado antes de usarlos.
- Licencia no declarada: no hay autorizacion explicita para uso comercial; debe consultarse con el autor.
- Entrenado con solo 170 filas y 5 epocas: riesgo elevado de sobreajuste y de generalizacion limitada fuera del dataset `s4`.
- Idiomas no documentados; el comportamiento multilingue no esta garantizado.
- Requiere el modelo base completo y una revision concreta (`6a9e13bd...`) para la reconstruccion probada; otras revisiones pueden no ser compatibles.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Proyecto de investigacion con muy poca traccion (8 descargas, 0 likes): sin mantenimiento ni soporte comunitario documentado.
- Riesgo de alucinacion inherente al modelo base, agravado en tareas de codigo de bajo nivel donde los errores son silenciosos.

## Enlaces

- Hugging Face: https://huggingface.co/Genghan/PTXBench-Qwen3.6-27B-s4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/Genghan/PTXBench-Qwen3.6-27B-SFT
- Fichero de procedencia de la fusion: `FUSION_PROVENANCE.json` en el repositorio
- Script de fusion: `merge_adapter.py` en el repositorio
