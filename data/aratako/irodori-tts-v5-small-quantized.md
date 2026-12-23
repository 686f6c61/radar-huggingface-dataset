# Aratako/Irodori-TTS-v5-Small-Quantized

## Resumen

Irodori-TTS-v5-Small-Quantized es la version cuantizada mediante torchao de Irodori-TTS-v5-Small, un modelo de sintesis de voz (text-to-speech) en japones desarrollado por Aratako. El modelo base incorpora clonacion de voz, diseno de voz a partir de texto con captions separadas de Voice y Style, control basado en etiquetas y continuacion de audio existente. Esta variante cuantizada reduce el checkpoint FP32 del modelo base (4.528 MiB) a entre 1.213 y 1.424 MiB segun el esquema de cuantizacion, manteniendo las mismas entradas y opciones que el original.

La relevancia de esta publicacion radica en que permite desplegar un sistema TTS completo con clonacion de voz en GPUs NVIDIA de gama consumer y en entornos con VRAM limitada, gracias a variantes INT8, INT4 y FP8. El modelo esta publicado bajo licencia MIT, con restricciones eticas adicionales explicitas contra la suplantacion de identidad y la generacion de deepfakes. El repositorio tiene 7,0 GB de tamano total y 4 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base incluye text encoder, caption encoder, speaker reference encoder, prefix encoder y diffusion Transformer) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A16 (int8-weight-only), W8A8 (int8-dynamic), W4A16 group size 128 (int4-weight-only), FP8 weights con activaciones BF16 (float8-weight-only), FP8 dinamico (float8-dynamic) |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT, con restricciones eticas adicionales |
| Formato de pesos | safetensors (cuantizacion torchao) |
| Tamano del checkpoint | 1.213 MiB (int4) a 1.424 MiB (float8-dynamic); base FP32: 4.528 MiB |
| Pipeline | text-to-speech |
| Repositorio | 7,0 GB |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de difusion para TTS que integra varios componentes: un text encoder, un caption encoder, un speaker reference encoder, un prefix encoder y un diffusion Transformer. La cuantizacion post-entrenamiento con torchao actua sobre las capas Linear compatibles de atencion y MLP en todos esos backbones, mientras que los projectors, AdaLN, el timestep embedding, la prediccion de duracion y otras capas no soportadas permanecen en BF16.

Los checkpoints cuantizados se generaron con el script `quantize_checkpoint.py` del repositorio oficial usando su perfil por defecto `core`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La validacion en tiempo de ejecucion se realizo exclusivamente con NVIDIA CUDA: todas las variantes se cargaron y generaron voz, aunque la calidad de salida no se evaluo con benchmarks.

## Capacidades

- Sintesis de voz en japones a partir de texto.
- Clonacion de voz mediante audio de referencia.
- Diseno de voz basado en texto con captions separadas de Voice y Style.
- Control basado en etiquetas (por ejemplo, `[calm, measured narration]`).
- Continuacion de audio existente.
- Cuantizacion selectiva que mantiene capas criticas en BF16 para preservar calidad.
- Compatibilidad con CLI, Gradio, LoRA y flujos de control del repositorio oficial.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada mas alla de la referencia de voz.

## Casos de uso

- Narracion y audiolibros en japones: el modelo permite generar voz con estilo controlado mediante captions de Style, adecuado para produccion de contenido largo con consistencia de voz.
- Clonacion de voz con consentimiento: a partir de un audio de referencia se puede replicar una voz concreta para doblaje o asistencia personal, siempre respetando las restricciones eticas de no suplantacion.
- Asistentes de voz embebidos en japones: las variantes INT4 e INT8 reducen el checkpoint a unos 1,2-1,4 GB, lo que permite desplegar el modelo en GPUs consumer con VRAM limitada.
- Continuacion de audio para edicion: la capacidad de continuar audio existente facilita tareas de doblaje, correccion de tomas o extension de clips sin regenerar desde cero.
- Generacion de voces sinteticas para videojuegos y contenido interactivo: el control por etiquetas permite asignar estilos (calmado, medido, etc.) a distintos personajes sin reentrenar.
- Prototipado rapido de interfaces TTS en investigacion: la licencia MIT y la disponibilidad de variantes cuantizadas facilitan experimentos academicos con requisitos de hardware modestos.
- Integracion en pipelines de generacion de contenido en japones: el soporte CLI y Gradio permite automatizar la produccion de locuciones para videos o podcasts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la calidad de salida no se evaluo con benchmarks y que la validacion se limito a comprobar que cada variante carga y genera voz en NVIDIA CUDA. Para benchmarks del modelo base, se remite a la model card de Aratako/Irodori-TTS-v5-Small.

## Requisitos de hardware

- VRAM estimada: el checkpoint cuantizado ocupa entre 1.213 MiB (int4-weight-only) y 1.424 MiB (float8-dynamic), a lo que hay que sumar el overhead de activaciones y runtime; el modelo base FP32 ocupa 4.528 MiB.
- GPU recomendadas: NVIDIA CUDA en general; int4-weight-only requiere Ampere o superior (compute capability 8.0+); float8-weight-only y float8-dynamic requieren Ada, Hopper o Blackwell (compute capability 8.9+).
- Cabe en GPU consumer: si, las variantes INT8 e INT4 son aptas para GPUs NVIDIA consumer con suficiente VRAM para el checkpoint mas overhead.
- Opciones de despliegue: script `infer.py` del repositorio Irodori-TTS, interfaz Gradio, soporte LoRA; requiere entorno CUDA 12.8 (`uv sync --extra cu128`) y `--model-precision bf16` en inferencia.
- CPU, ROCm e Intel XPU: no validados en esta release; dependen de los kernels disponibles de PyTorch y torchao.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparativa rigurosa. Como referencia interna, la unica comparacion disponible es entre las propias variantes cuantizadas y el modelo base FP32 (4.528 MiB).

## Limitaciones y advertencias

- Solo soporta japones; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion y artefactos de sintesis no evaluado con benchmarks en esta release.
- La cuantizacion puede degradar la calidad de la voz respecto al modelo base FP32; no se han publicado mediciones objetivas.
- Restricciones eticas adicionales a la licencia MIT: prohibido clonar o suplantar voces de personas sin consentimiento explicito; prohibido generar deepfakes o discursos sinteticos enganosos.
- La generacion de voz solo desde texto o captions puede parecerse coincidentemente a una persona real; es un artefacto probabilistico del espacio latente.
- Los desarrolladores no asumen responsabilidad por mal uso; el usuario es responsable del cumplimiento legal.
- Ejecucion en CPU, ROCm e Intel XPU no validada.
- Las variantes FP8 requieren hardware Ada, Hopper o Blackwell; las INT4 requieren Ampere o superior.
- No se documentan capacidades de tool calling, agentes ni vision.

## Enlaces

- Hugging Face: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-Quantized
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Paper (arXiv): https://arxiv.org/abs/2612.20156
- Repositorio GitHub: https://github.com/Aratako/Irodori-TTS
- Guia de inferencia y control: https://github.com/Aratako/Irodori-TTS/blob/main/docs/inference.md
- torchao: https://github.com/pytorch/ao
- Licencia MIT: https://choosealicense.com/licenses/mit/
