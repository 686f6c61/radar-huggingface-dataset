# IteraCompute/Qwen3.5-4B-3D-Coder-NVFP4

## Resumen

Qwen3.5-4B-3D-Coder-NVFP4 es una cuantizacion NVFP4 (W4A16, formato `compressed-tensors`) del modelo multimodal `ccore/Qwen3.5-4B-3D-Coder`, un fine-tune de `Qwen/Qwen3.5-4B` especializado en generacion de codigo Three.js y escenas 3D interactivas. El trabajo lo publica IteraCompute, que reduce el peso de los pesos en precision completa de 8,46 GiB a 3,68 GiB (-56,5%) manteniendo en FP16 nativo el codificador visual de 24 bloques, las puertas recurrentes Gated DeltaNet y las normas, de modo que el modelo cabe en una GPU de consumo de 6-8 GB.

El modelo base combina 32 capas hibridas DeltaNet + atencion completa con un vocabulario ligado de 248.320 tokens y una ventana de contexto maxima de 262.144 tokens. La propuesta es relevante porque permite ejecutar un VLM de codigo 3D con contexto largo en hardware modesto (RTX 3060, 4060 o GPU de portatil) usando el kernel Marlin FP4 de vLLM sobre Ampere, Ada, Hopper y Blackwell, con licencia Apache 2.0 heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (`Qwen3_5ForConditionalGeneration`, `qwen3_5`) con 32 capas: Gated DeltaNet + atencion completa, mas codificador visual de 24 bloques |
| Parametros totales | No disponible de forma verificada (el recuento de parametros del repo no esta verificado; `hidden_size=2560`, `intermediate_size=9216`, vocabulario ligado de 248.320) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens maximos en el modelo base; ejemplo de despliegue con `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4 W4A16 de dos niveles (E2M1, grupo 16, escala de bloque FP8 E4M3 y escala global FP32), 200 matrices lineales del decodificador cuantizadas; vision encoder, puertas DeltaNet, embeddings y normas en FP16 |
| Idiomas soportados | Ingles y chino (`en`, `zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato `compressed-tensors` `nvfp4-pack-quantized`), 1 shard, 3,95 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `Qwen/Qwen3.5-4B`: 32 capas hibridas que alternan Gated DeltaNet (estado recurrente con puertas `in_proj_a`, `in_proj_b`, `conv1d`, `A_log` y `dt_bias`) y atencion completa, con `hidden_size=2560`, `intermediate_size=9216` y embeddings ligados de 248.320 tokens. Sobre esa base, `ccore/Qwen3.5-4B-3D-Coder` anade un codificador visual de 24 bloques (`hidden_size=1024`) con merger espacial y fue afinado para generacion interactiva de escenas Three.js y 3D a partir de `ccore/ThreeJS-3D-Scenes`. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La innovacion de esta publicacion es la cuantizacion selectiva: IteraCompute cuantiza a NVFP4 200 matrices lineales del decodificador (1,87 GiB empaquetados) y protege en FP16 nativo 1,81 GiB de tensores criticos, incluidos todo el bloque `model.visual.*`, las puertas recurrentes de las 24 capas DeltaNet, los embeddings ligados, las QK-norms y las LayerNorms. Las proyecciones hermanas (`gate_proj`/`up_proj`, `q/k/v_proj`, `in_proj_qkv`/`in_proj_z`) comparten tensores `weight_global_scale` para permitir la carga sin avisos en los kernels Marlin FP4 de vLLM. La reconstruccion de pesos medida alcanza un SQNR medio de 20,456 dB (minimo 20,44 dB, RMSE equivalente del 9,49%) sobre 1.123 tensores de salida frente a la revision `4b9f05f3` del modelo upstream.

## Capacidades

- Generacion de codigo Three.js y escenas 3D interactivas a partir de texto e imagen (pipeline `image-text-to-text`).
- Razonamiento multimodal: entrada de imagen y texto con grounding visual a geometria 3D gracias al codificador visual en FP16.
- Generacion de texto conversacional multi-turno con ventana de contexto de hasta 262.144 tokens.
- Manejo de archivos de escena Three.js largos (la model card cita 8K-32K+ tokens) con estabilidad del estado recurrente DeltaNet.
- Soporte multilingue limitado a ingles y chino.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Generacion de escenas Three.js desde una descripcion o una imagen de referencia: el modelo produce codigo de escena 3D interactiva; el contexto de 262.144 tokens permite mantener archivos de escena completos en una sola pasada.
- Prototipado de visores 3D en el navegador: integrado en un pipeline de desarrollo, genera y edita componentes Three.js con coherencia geometrica gracias al merger espacial del codificador visual.
- Asistente de codigo 3D en portatil o GPU de consumo: con 3,68 GiB de pesos cabe en una RTX 3060/4060 de 6-8 GB, lo que habilita inferencia local sin servidor.
- Revision de codigo de escenas 3D: el modelo puede analizar un archivo Three.js largo (8K-32K+ tokens) y proponer correcciones manteniendo el contexto completo.
- Generacion de activos 3D a partir de bocetos o capturas: la entrada image-text-to-text permite convertir una imagen en codigo de escena.
- Despliegue en produccion con vLLM: el formato `compressed-tensors` NVFP4 W4A16 es compatible con vLLM >= 0.8.5 sobre Ampere, Ada, Hopper y Blackwell, lo que facilita servir el modelo con `--max-model-len 32768` y `--gpu-memory-utilization 0.90`.
- Educacion y demos interactivas de programacion 3D: el bajo requisito de VRAM permite ejecutar el modelo en aulas o entornos de demostracion con GPU modesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El `model-index` del autor declara una entrada sin resultados (`results: []`). El unico dato de rendimiento publicado es la telemetria de cuantizacion: SQNR medio de 20,456 dB (minimo 20,44 dB, RMSE equivalente 9,49%) medido sobre 1.123 tensores de salida frente al modelo upstream en FP16.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos de 3,68 GiB (3,95 GB); con overhead de runtime y KV cache, el objetivo minimo declarado es una GPU de 6-8 GB.
- GPU recomendadas: RTX 3060, RTX 4060 o GPU de portatil RTX para el minimo; el kernel Marlin FP4 de vLLM soporta Ampere, Ada, Hopper y Blackwell.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB segun el autor.
- Opciones de despliegue: vLLM >= 0.8.5 con `compressed-tensors` (comando de ejemplo en la model card), y Transformers >= 4.51.0 con `compressed-tensors`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Qwen3.5-4B-3D-Coder-NVFP4 | No verificado (base 4B, `hidden_size=2560`) | 262.144 | NVFP4 W4A16, 3,68 GiB | Apache 2.0 | Hugging Face, vLLM, Transformers |
| ccore/Qwen3.5-4B-3D-Coder (upstream FP16) | No verificado (base 4B) | 262.144 | FP16, 8,46 GiB | Apache 2.0 | Hugging Face |
| IteraCompute/Qwen3.5-4B-3D-Coder-MXFP4 | No verificado (base 4B) | 262.144 | MXFP4 (OCP) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | No verificado (4B) | 262.144 | FP16 y cuantizaciones de terceros | Apache 2.0 | Hugging Face |

La ventaja de la variante NVFP4 frente al upstream FP16 es la reduccion del 56,5% en huella de pesos (de 8,46 GiB a 3,68 GiB), lo que baja el requisito de GPU de 12-16 GB a 6-8 GB. Frente a la edicion MXFP4 del mismo autor, la NVFP4 usa escalas de bloque FP8 E4M3 con kernel Marlin FP4 en vLLM. No se dispone de datos de benchmarks para comparar calidad entre variantes.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce error de reconstruccion de pesos con SQNR medio de 20,456 dB (RMSE equivalente 9,49%); no hay evaluaciones publicadas de calidad downstream tras la cuantizacion.
- El modelo solo soporta ingles y chino; no se documenta soporte de castellano.
- Riesgo de alucinacion en generacion de codigo 3D no evaluado en la informacion disponible.
- El recuento de parametros del repo no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de `Qwen/Qwen3.5-4B` y `ccore/Qwen3.5-4B-3D-Coder`, cuyas condiciones deben verificarse en los repositorios upstream.
- El despliegue requiere vLLM >= 0.8.5 con `compressed-tensors`; no hay soporte documentado para llama.cpp, Ollama o TGI.
- El pipeline declarado es `image-text-to-text`; no se documentan capacidades de tool calling ni de agentes.
- El ejemplo de despliegue limita `--max-model-len` a 32.768 tokens aunque el modelo base soporte 262.144; el uso de contexto completo puede requerir ajustes de memoria no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Qwen3.5-4B-3D-Coder-NVFP4
- Modelo upstream: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Edicion MXFP4: https://huggingface.co/IteraCompute/Qwen3.5-4B-3D-Coder-MXFP4
- Coleccion de cuantizaciones FP4 y FP8 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/41_colab_qwen3_5_4b_3d_coder_nvfp4_mxfp4.ipynb
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
