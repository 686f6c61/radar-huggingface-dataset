# Genghan/PTXBench-Qwen3.6-27B-s3

## Resumen

PTXBench-Qwen3.6-27B-s3 es un adaptador LoRA de tipo PEFT publicado por el usuario Genghan sobre el modelo base Qwen/Qwen3.6-27B. No se trata de un modelo completo, sino de un ajuste fino de bajo rango (rank 32) entrenado especificamente para tareas de generacion y reparacion de kernels CUDA y codigo PTX. El repositorio ocupa 1,1 GB y contiene unicamente los pesos del adaptador en formato safetensors, no los pesos completos del modelo base.

El adaptador se entreno sobre la configuracion `s3` del dataset Genghan/PTXBench-Qwen3.6-27B-SFT, con 406 filas de entrenamiento, 5 epocas, una tasa de aprendizaje de 4,65e-4 y una longitud maxima de 65.536 tokens. La receta interna se identifica como `fixit-v4`. El pipeline declarado es image-text-to-text, heredado del caracter multimodal del modelo base, aunque el objetivo del ajuste es la generacion de codigo de bajo nivel.

La relevancia de esta publicacion es acotada: se trata de un experimento de investigacion con 16 descargas y sin licencia declarada, orientado a quien necesite evaluar o reproducir tecnicas de ajuste fino sobre Qwen3.6-27B para dominios muy especificos como la programacion de GPU. Incluye una innovacion tecnica interesante: la fusion de las proyecciones Q/K/V de las capas de atencion lineal en un unico modulo `in_proj_qkv` mediante un adaptador de rango 96 equivalente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.6 con atencion lineal hibrida |
| Parametros totales | no disponible (adaptador LoRA; el base Qwen3.6-27B tiene 27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.6-27B, un modelo que representa cada proyeccion de entrada Q/K/V de las capas de atencion lineal como un unico modulo fusionado `in_proj_qkv` en Transformers. Para mantener la compatibilidad, el autor reescribe cada triplet Q/K/V entrenado de forma independiente con rango 32 como un unico adaptador block-diagonal de rango 96 matematicamente equivalente. El resto de modulos conserva rango 32. Los detalles de la conversion estan documentados en el fichero `FUSION_PROVENANCE.json` del repositorio.

El entrenamiento uso la receta `fixit-v4` sobre la configuracion `s3` del dataset PTXBench-Qwen3.6-27B-SFT: 406 filas, 5 epocas, learning rate 4,65e-4 y longitud maxima de 65.536 tokens. La revision del modelo base empleada para verificar la reconstruccion es `6a9e13bd6fc8f0983b9b99948120bc37f49c13e9`. No se especifican en la informacion disponible detalles sobre composicion del dataset, uso de RLHF/DPO ni tecnicas adicionales de alineamiento.

## Capacidades

- Generacion de codigo CUDA y PTX orientado a kernels de GPU.
- Reparacion de kernels CUDA incorrectos o con errores de compilacion (receta `fixit-v4`).
- Procesamiento multimodal image-text-to-text, heredado del pipeline del modelo base.
- Ventana de contexto larga de hasta 65.536 tokens, adecuada para ficheros de codigo extensos.
- Razonamiento sobre codigo de bajo nivel y estructuras de memoria de GPU.
- No se documentan capacidades de tool calling, agentes multi-paso ni modo thinking en la informacion disponible.

## Casos de uso

- Generacion de kernels CUDA para operaciones matematicas: el adaptador puede producir implementaciones de kernels a partir de descripciones de operaciones, aprovechando el entrenamiento especifico en PTX y CUDA.
- Reparacion automatica de kernels que fallan al compilar: la receta `fixit-v4` esta orientada a corregir errores en codigo CUDA existente, lo que permite integrarlo en un bucle de compilacion-evaluacion.
- Traduccion de codigo PTX a CUDA de alto nivel o viceversa: el ajuste sobre PTX facilita tareas de comprension y reescritura entre niveles de abstraccion.
- Asistencia en entornos de investigacion de compiladores GPU: util para generar variantes de kernels y comparar rendimiento en pipelines experimentales.
- Analisis de ficheros de codigo extensos: la ventana de 65.536 tokens permite procesar modulos CUDA completos con contexto de cabeceras y dependencias.
- Prototipado rapido en docencia o laboratorio: dado su caracter de investigacion, sirve para experimentar con ajuste fino de bajo rango en dominios tecnicos muy acotados.
- Evaluacion de tecnicas de fusion de adaptadores: el repositorio documenta la conversion de triplets Q/K/V a un adaptador block-diagonal de rango 96, util como referencia metodologica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 1,1 GB y requiere descargar el modelo base Qwen3.6-27B completo para su uso.
- VRAM estimada para inferencia en FP16/BF16: aproximadamente 54-60 GB para el modelo base de 27B, mas el overhead del adaptador.
- En cuantizacion de 4 bits, el base podria caber en GPUs consumer de 24 GB (RTX 3090, RTX 4090), aunque no se documenta soporte oficial de cuantizacion para este adaptador.
- GPUs recomendadas para FP16: A100 80 GB, H100 80 GB, o configuraciones multi-GPU.
- Despliegue: la carga se realiza con `peft.PeftModel` y `AutoModelForMultimodalLM` de Transformers. El repositorio incluye `merge_adapter.py` para generar un modelo fusionado, proceso que requiere CPU y disco sustanciales pero no GPU.
- No se documentan latencias ni throughput estimados.
- No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (adaptadores LoRA para generacion de kernels CUDA sobre modelos de ~27B).

## Limitaciones y advertencias

- Licencia no declarada: no se especifican condiciones de uso comercial, por lo que debe contactarse con el autor o asumir el marco del modelo base antes de cualquier uso en produccion.
- El checkpoint esta declarado explicitamente como destinado a investigacion sobre generacion y reparacion de kernels CUDA.
- Puede emitir codigo CUDA incorrecto o inseguro; los kernels generados deben compilarse y evaluarse en un entorno aislado antes de su uso.
- Hereda las limitaciones del modelo base Qwen3.6-27B, incluidas sesgos y riesgo de alucinacion no documentados en esta ficha.
- No se documentan idiomas soportados; el entrenamiento parece orientado a codigo, no a conversacion general.
- El repositorio tiene muy poca traccion (16 descargas, 0 likes) y no ha sido validado por una comunidad amplia.
- El proceso de fusion del adaptador requiere descargar el modelo base completo y disponer de memoria y disco considerables.
- No se documentan evaluaciones de seguridad ni de robustez frente a prompts adversarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Genghan/PTXBench-Qwen3.6-27B-s3
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/Genghan/PTXBench-Qwen3.6-27B-SFT
- Fichero de procedencia de la fusion: `FUSION_PROVENANCE.json` (incluido en el repositorio)
- Script de fusion: `merge_adapter.py` (incluido en el repositorio)
