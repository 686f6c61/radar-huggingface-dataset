# 1bit-MONSTER/NVIDIA-Nemotron-3-Nano-4B-GGUF

## Resumen

Repositorio espejo en formato GGUF del modelo NVIDIA Nemotron-3 Nano 4B, publicado por el usuario 1bit-MONSTER. No se trata de una cuantización propia: el autor rehospeda sin modificar los bytes del archivo Q4_K_M generado por NVIDIA en el repositorio oficial `nvidia/NVIDIA-Nemotron-3-Nano-4B-GGUF`, en una revisión concreta, y anade mediciones de rendimiento para su motor de inferencia (1bit engine) sobre hardware Strix Halo.

El modelo base tiene 3.973.556.832 parámetros (aproximadamente 4B) y se distribuye bajo la NVIDIA Nemotron Open Model License. El repositorio ocupa 2,8 GB e incluye un único archivo cuantizado a 4 bits (Q4_K_M), pensado para ejecución en CPU/GPU integrada mediante llama.cpp o motores compatibles con GGUF. Es relevante para desarrolladores que quieran desplegar un modelo conversacional de ~4B en hardware modesto, aunque el propio autor advierte que la calidad de esta cuantización queda por debajo de su umbral interno.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del repositorio; no se dispone de información sobre arquitectura interna, datos de entrenamiento ni benchmarks del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Nemotron-3 Nano; detalles no publicados en la informacion disponible) |
| Parametros totales | 3.973.556.832 (~4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido en este repo) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-nemotron-open-model-license (license: other) |
| Formato de pesos | GGUF |
| Tamano del repositorio | 2,8 GB |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 |
| Revision espejo | nvidia/NVIDIA-Nemotron-3-Nano-4B-GGUF@ba223d14e45525f7fae81db77ea8cabeb2fc6c25 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, atencion, capas, cabezas, contexto nativo) ni sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO). La model card de este repositorio espejo no describe el modelo original: se limita a documentar el rehospedaje del archivo GGUF y las mediciones de rendimiento en el motor 1bit.

El unico dato tecnico relevante aportado por el autor es la evaluacion de calidad de la cuantizacion: el archivo `NVIDIA-Nemotron3-Nano-4B-Q4_K_M.gguf` obtiene un 94,2 % de coincidencia en top-1 (KLD medio de 0,0122) frente al GGUF de precision completa del vendedor, usando 16 ventanas de 512 tokens sobre wikitext-2 en CPU (medicion del 2026-11-29). El autor fija su umbral de calidad para una cuantizacion anunciada en el 95 %, por lo que marca explicitamente este archivo como "por debajo de su liston de calidad" y recomienda usar Q8_0 o superior si se prioriza la fidelidad.

## Capacidades

- Generacion de texto conversacional: el repositorio esta etiquetado como `conversational` y `endpoints_compatible`, lo que indica uso previsto en chat multi-turno.
- Ejecucion local en formato GGUF mediante llama.cpp y motores compatibles (incluido el 1bit engine del autor).
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible` en el Hub).
- Razonamiento, codigo, matematicas, tool calling, agentes, vision, audio y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el Hub no declara idiomas).

## Casos de uso

- Chat local en equipos de escritorio o portatiles: al ser un GGUF Q4_K_M de ~2,8 GB, el modelo cabe en memoria de GPU integrada o en RAM de sistema y puede servirse con llama.cpp para asistentes conversacionales sin conexion.
- Asistente embebido en aplicaciones de escritorio: la etiqueta `conversational` y el formato GGUF permiten integrarlo en clientes tipo Ollama o llama.cpp dentro de una app nativa sin depender de APIs externas.
- Prototipado rapido de pipelines de IA generativa: util para validar prompts, plantillas de chat y flujos de inferencia antes de migrar a un modelo mayor o a una cuantizacion de mayor precision.
- Inferencia en hardware Strix Halo con el 1bit engine: el autor proporciona el comando `1bit serve -m NVIDIA-Nemotron3-Nano-4B-Q4_K_M.gguf --device hrx` para ejecutarlo en la ruta HRX GPU del motor.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas reproducibles (top-1 y KLD sobre wikitext-2) que sirven como referencia para comparar Q4_K_M frente a Q8_0 o BF16 en tareas de fidelidad de distribucion.
- Despliegue en entornos con restricciones de memoria: con ~4B parametros en 4 bits, es adecuado para contenedores o dispositivos con menos de 4 GB de VRAM dedicada, siempre que se acepte la perdida de calidad documentada.
- Base para fine-tuning o evaluacion academica de modelos pequenos: al ser un espejo fiel del GGUF oficial, puede usarse como punto de partida reproducible en experimentos que requieran un checkpoint fijo por revision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta mediciones de inferencia y de fidelidad de cuantizacion:

| Metrica | Valor | Contexto |
|---|---|---|
| pp512 (prefill) | 1638 tok/s | Strix Halo, backend Vulkan, 2026-09 |
| tg128 (generacion) | 57,6 tok/s | Strix Halo, backend Vulkan, 2026-09 |
| Coincidencia top-1 vs BF16 | 94,2 % | 16 x 512 wikitext-2, CPU, 2026-11-29 |
| KLD medio vs BF16 | 0,0122 | 16 x 512 wikitext-2, CPU, 2026-11-29 |

Nota del autor: las cifras de Strix Halo se midieron con el backend Vulkan del motor, que ya ha sido eliminado; las mediciones en la ruta HRX GPU estan pendientes de repetirse.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,8 GB para el archivo Q4_K_M, mas overhead de contexto y runtime (habitualmente 0,5-1 GB adicionales segun longitud de contexto y backend).
- GPU recomendadas: no hay recomendaciones oficiales en la informacion disponible. El autor reporta ejecucion en Strix Halo (GPU integrada AMD) mediante Vulkan y en la ruta HRX GPU de su motor.
- Cabe en GPU de consumo: si, al tratarse de un archivo de ~2,8 GB en 4 bits; deberia caber en GPUs con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060, entre otras), aunque no se han publicado mediciones en esas tarjetas.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), 1bit engine (`1bit serve --device hrx`), y previsiblemente cualquier runtime compatible con GGUF (Ollama, LM Studio, koboldcpp); no se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: 1638 tok/s de prefill y 57,6 tok/s de generacion en Strix Halo con Vulkan (medicion de 2026-09, backend retirado). No hay datos de latencia en otras plataformas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de sus alternativas en la informacion proporcionada, por lo que la comparativa se limita a aspectos estructurales verificables.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA Nemotron-3 Nano 4B (este repo, Q4_K_M) | ~4B | no disponible | GGUF | NVIDIA Nemotron Open Model License | Hugging Face (espejo 1bit-MONSTER) |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-GGUF | ~4B | no disponible | GGUF | NVIDIA Nemotron Open Model License | Hugging Face (oficial) |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | ~4B | no disponible | BF16 (safetensors, presumiblemente) | NVIDIA Nemotron Open Model License | Hugging Face (oficial) |
| unsloth/NVIDIA-Nemotron-3-Nano-4B-GGUF | ~4B | no disponible | GGUF | NVIDIA Nemotron Open Model License | Hugging Face (terceros) |

La diferencia practica entre este repositorio y los anteriores es que aqui solo se ofrece Q4_K_M con mediciones de calidad y rendimiento del motor 1bit, mientras que el repositorio oficial y el de unsloth ofrecen el modelo como referencia de cuantizacion. No se dispone de comparativas con modelos de otros fabricantes (por ejemplo, Llama, Qwen o Gemma de tamano similar) en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral del autor: 94,2 % de coincidencia top-1 frente al 95 % que el propio publicador exige; recomienda Q8_0 o superior para uso donde la fidelidad importe.
- Licencia restrictiva: NVIDIA Nemotron Open Model License (`license: other`), con terminos que deben revisarse antes de cualquier uso comercial; el repositorio no incluye archivo LICENSE porque el upstream tampoco lo incluye.
- Sin informacion sobre sesgos, alucinacion, idiomas o contexto: la model card no documenta estos aspectos, por lo que no pueden evaluarse a priori.
- Modelo espejo sin soporte del autor original: 1bit-MONSTER no cuantiza ni mantiene el modelo; los bytes provienen de una revision fija del repositorio de NVIDIA y cualquier problema de calidad debe contrastarse con el upstream.
- Mediciones de rendimiento obsoletas: las cifras de Strix Halo se tomaron con un backend Vulkan ya retirado; las de la ruta HRX GPU estan pendientes.
- Repositorio con muy poca traccion (628 descargas, 0 likes en el momento de la consulta), lo que reduce la probabilidad de soporte comunitario o actualizaciones.
- Uso en produccion: al no haber benchmarks publicados ni documentacion de capacidades (tool calling, agentes, multilingue), no se recomienda desplegarlo en produccion sin evaluacion propia previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/NVIDIA-Nemotron-3-Nano-4B-GGUF
- Modelo base (BF16): https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- GGUF oficial de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-GGUF
- GGUF de referencia de unsloth: https://huggingface.co/unsloth/NVIDIA-Nemotron-3-Nano-4B-GGUF
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familia de modelos del autor: https://huggingface.co/1bit-MONSTER#families
