# bottleneckmaxxer/Huihui-gemma-4-12B-it-qat-abliterated-mlx-4bit

## Resumen

Huihui-gemma-4-12B-it-qat-abliterated-mlx-4bit es una cuantizacion en 4 bits para MLX del modelo huihui-ai/Huihui-gemma-4-12B-it-qat-q4_0-unquantized-abliterated, que a su vez es una version "abliterated" (con el filtrado de seguridad eliminado deliberadamente) de google/gemma-4-12B-it-qat-q4_0-unquantized. El autor de esta conversion es bottleneckmaxxer, que se limita a proporcionar el checkpoint convertido a formato MLX; el modelo original procede de Google y la desactivacion del filtrado de huihui-ai.

El modelo es multimodal (pipeline image-text-to-text) y conserva las partes de vision y audio del checkpoint original, por lo que se trata de un checkpoint multimodal completo y no solo de texto. La cuantizacion se realizo con mlx-vlm 0.8.1 en modo affine, con 4 bits y tamano de grupo 64, dando como resultado 4,554 bits por peso y aproximadamente 6,8 GB de pesos.

Es relevante para desarrolladores que trabajan en el ecosistema Apple Silicon (MLX) y necesitan ejecutar localmente un modelo Gemma 4 de 12B multimodal sin filtrado de seguridad, por ejemplo en entornos de investigacion sobre alineacion, red teaming o generacion de contenido sin restricciones. No se han publicado resultados de benchmarks ni evaluaciones de calidad para esta conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer multimodal, tipo gemma4_unified) |
| Parametros totales | 12B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX affine, group size 64 (4,554 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (sujeta a la licencia Gemma 4) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 12B en variante instruct (it) y con cuantizacion consciente del entrenamiento (QAT, q4_0). Sobre esa base, huihui-ai aplico la tecnica de "abliteration", que elimina o atenua la direccion de rechazo en el espacio de activaciones para reducir el comportamiento de negativa ante peticiones sensibles. Esta conversion concreta no reentrena ni modifica los pesos mas alla de la cuantizacion: toma el safetensors bf16 original (23,9 GB) y lo convierte a 4 bits con mlx-vlm 0.8.1.

La innovacion tecnica de este repositorio es exclusivamente la conversion a MLX: cuantizacion affine de 4 bits con grupo de 64, conservando las torres de vision y audio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF/DPO del modelo original en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en formato instruct.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con las partes de vision conservadas en el checkpoint.
- Componentes de audio conservados segun la model card (no evaluados).
- Razonamiento y respuesta multi-turno (heredado de Gemma 4 it).
- Generacion sin filtrado de seguridad (abliterated): responde a peticiones que el modelo original rechazaria.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: ejecutar el modelo en local para estudiar como varian las respuestas al eliminar la direccion de rechazo, comparando con el Gemma 4 original.
- Red teaming y evaluacion de robustez: generar respuestas sin filtro para construir conjuntos de datos de ataques y medir la eficacia de clasificadores de seguridad externos.
- Desarrollo en Apple Silicon: prototipado rapido de aplicaciones multimodales en Mac con MLX, aprovechando los 6,8 GB de pesos para caber en memoria unificada.
- Descripcion de imagenes sin restricciones: tareas de vision-lenguaje donde el filtrado del modelo base bloquea contenido legitimo (por ejemplo, analisis de imagenes medicas o de violencia en entornos de moderacion).
- Generacion de contenido creativo sin censura: ficcion, guiones o material editorial donde se requiere libertad expresiva y el operador asume la revision posterior.
- Integracion en oMLX: usar el modelo como carpeta local en la aplicacion oMLX para flujos de trabajo de escritorio en macOS.
- Experimentacion con cuantizacion: analizar el impacto de la cuantizacion 4-bit MLX sobre la coherencia del modelo abliterated frente al checkpoint bf16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la calidad de la cuantizacion y la entrada de imagen no fueron evaluadas; solo se comprobo que el modelo carga y genera texto coherente con `mlx_vlm generate`.

## Requisitos de hardware

- Pesos en disco: aproximadamente 6,8 GB (4,554 bits por peso).
- VRAM/memoria unificada estimada para inferencia: no disponible; como referencia, los pesos ocupan 6,8 GB y habria que anadir la cache KV y las activaciones, por lo que se recomienda al menos 12-16 GB de memoria unificada para contexto moderado (estimacion orientativa, no publicada por el autor).
- GPU compatibles: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no es compatible con CUDA ni con GPUs NVIDIA (A100, H100, RTX 4090) en este formato.
- Cabe en Mac consumer con memoria unificada de 16 GB o superior; en equipos de 8 GB es probable que resulte ajustado con contexto largo.
- Despliegue: mlx-vlm (comando `python -m mlx_vlm generate`) y oMLX como carpeta local. No es compatible directamente con vLLM, llama.cpp, Ollama o TGI en este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (MLX 4-bit abliterated) | 12B | no disponible | MLX safetensors 4-bit | apache-2.0 / Gemma 4 | Hugging Face, 0 descargas |
| huihui-ai/Huihui-gemma-4-12B-it-qat-q4_0-unquantized-abliterated | 12B | no disponible | safetensors bf16 | apache-2.0 / Gemma 4 | Hugging Face (modelo base) |
| google/gemma-4-12B-it-qat-q4_0-unquantized | 12B | no disponible | safetensors | Gemma 4 | Hugging Face (original con filtrado) |

La comparacion con alternativas de otros ecosistemas (por ejemplo, versiones GGUF del mismo modelo abliterated para llama.cpp) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El filtrado de seguridad se ha eliminado deliberadamente: el modelo puede producir contenido sensible, controvertido o inapropiado. Es necesario revisar las salidas y no usarlo donde eso sea inaceptable.
- Riesgo de alucinacion: no evaluado en esta conversion; la cuantizacion 4-bit puede degradar la coherencia respecto al checkpoint bf16.
- La entrada de imagen no fue evaluada por el autor, aunque las torres de vision se conservan.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- Longitud de contexto no documentada.
- Licencia: aunque la etiqueta indica apache-2.0, el uso esta sujeto a la licencia Gemma 4 (license_link a ai.google.dev), que impone terminos adicionales para uso comercial; conviene revisarla antes de desplegar en produccion.
- Modelo con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- Formato exclusivo MLX: no utilizable en infraestructura CUDA/NVIDIA sin reconvertir.
- El recuento de parametros (12B) procede del nombre del modelo y no ha sido verificado.

## Enlaces

- Hugging Face: https://huggingface.co/bottleneckmaxxer/Huihui-gemma-4-12B-it-qat-abliterated-mlx-4bit
- Modelo base (huihui-ai): https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-qat-q4_0-unquantized-abliterated
- Modelo original de Google: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- MLX: https://github.com/ml-explore/mlx
- oMLX: https://github.com/jundot/omlx
