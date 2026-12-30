# arbicity/Qwen4-35B-A3B-arbi-4.53bpw-fp4

## Resumen

Qwen4-35B-A3B-arbi-4.53bpw-fp4 es un checkpoint cuantizado del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) con 39.597.777.274 parametros totales y aproximadamente 3.000 millones activos por token (indicado por el sufijo A3B). Lo publica el usuario arbicity en Hugging Face el 29 de diciembre de 2026 bajo licencia Apache 2.0, y esta empaquetado en el formato y la libreria propios arbi-serve.

El checkpoint aplica cuantizacion hibrida: los pesos de los expertos MoE se almacenan en NVFP4 (algoritmo W4A16_NVFP4) y el resto de capas cuantizadas usan arbi v1 en modo trellis_2d_l16_r10 con codebook w20lloyd-tb y rotacion Walsh-Hadamard de bloque 128. La precision efectiva de pesos declarada es de 4,5278 bits por peso (bpw), aunque el repositorio ocupa 63,6 GB porque incluye las tablas Per-Layer Embedding de Qwen4 y las capas que se mantienen en precision densa.

Su relevancia es de nicho: es una variante experimental para servir un modelo MoE de ~40B en GPUs de menor capacidad de memoria mediante precisiones sub-5 bits. El propio autor advierte de que la fidelidad y el rendimiento de este checkpoint concreto no se han publicado y que la evaluacion esta en curso, recomendando el checkpoint arbi-4.15bpw para una version ya medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE); el repositorio no detalla el numero de capas, dimension oculta ni cabezas de atencion |
| Parametros totales | 39.597.777.274 (~39,6B) |
| Parametros activos | ~3B por token (deducido de la denominacion A3B; cifra exacta no disponible) |
| Longitud de contexto | No disponible (etiquetado como long-context en los tags, sin cifra publicada) |
| Tipos de cuantizacion | NVFP4 para expertos (W4A16_NVFP4); arbi v1 trellis_2d_l16_r10 para el resto de capas cuantizadas; precision efectiva 4,5278 bpw; rotacion Walsh-Hadamard con bloque 128; codebook w20lloyd-tb |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria arbi-serve) |

## Arquitectura y entrenamiento

Se trata de un modelo Qwen4 con arquitectura MoE: en lugar de activar todos los parametros en cada paso, moviliza aproximadamente 3.000 millones de parametros por token de un total de 39,6B. La model card menciona explicitamente tablas Per-Layer Embedding propias de Qwen4 y capas que se mantienen en precision densa, lo que confirma un diseno con embeddings de gran tamano separados del bloque MoE. No hay datos publicados sobre numero de capas, dimension de atencion ni mecanismo de atencion concreto.

El entrenamiento del modelo base Qwen4-35B-A3B no se describe en la informacion disponible: no consta numero de tokens de preentrenamiento, composicion del dataset, ni si se utilizo RLHF, DPO u otra etapa de alineamiento. La innovacion que documenta el checkpoint es la cuantizacion: los expertos se comprimen con NVFP4, el formato de punto flotante de 4 bits de NVIDIA con escalas por bloque, y las capas no expertas usan una representacion en rejilla de trellis bidimensional (trellis_2d_l16_r10) con un codebook entrenado (w20lloyd-tb). Antes de cuantizar se aplica una rotacion Walsh-Hadamard por bloques de 128 canales para redistribuir valores atipicos. No hay informacion sobre decodificacion especulativa ni sobre si el checkpoint concreto fue calibrado tras cuantizar.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas (el inventario de idiomas no esta publicado).
- Conversacion multi-turno, segun el pipeline declarado (`text-generation`) y el tag `conversational`.
- Razonamiento de tipo mixture-of-experts con ~3B de parametros activos por token, aunque el modelo base Qwen4-35B-A3B no publica en esta ficha datos de razonamiento ni matematicas.
- Soporte de contexto largo: los tags incluyen `long-context`, sin cifra de ventana publicada.
- Capacidad de codigo, tool calling y uso agente: no disponible; la informacion proporcionada no los menciona.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es unicamente de texto.
- Modo de razonamiento extenso con etiquetas think: no se menciona en la model card proporcionada.

## Casos de uso

- Inferencia en un unico servidor con GPU de 48-80 GB: el checkpoint reduce los pesos a una precision efectiva de 4,53 bpw, lo que permite cargar un MoE de ~40B en una sola GPU profesional (A6000, L40S, H100 de 80 GB) y servirlo con arbi-serve via Docker o uvx.
- Evaluacion de tecnicas de cuantizacion sub-5 bits: el checkpoint combina NVFP4 para expertos con trellis 2D arbi y rotacion Hadamard, por lo que es un punto de comparacion util frente al checkpoint medido arbi-4.15bpw para estudiar la relacion entre bpw, fidelidad y latencia.
- Investigacion sobre cuantizacion de modelos MoE: al mantener los expertos en NVFP4 y las capas densas en precision distinta, el checkpoint sirve para analizar el impacto de cuantizar cada componente por separado en calidad de generacion.
- Despliegue de prototipos de chat: el tag `conversational` y el pipeline `text-generation` permiten levantar un endpoint HTTP (puerto 8000 en el ejemplo del autor) para pruebas internas de generacion de texto.
- Pruebas de memoria y throughput en hardware de NVIDIA con soporte de FP4, como las generaciones Blackwell, para medir el ahorro frente a pesos en BF16/FP8 en el mismo modelo base.
- Escenarios con ventana de contexto larga: el tag `long-context` sugiere procesamiento de documentos extensos, aunque la longitud exacta no esta publicada y habria que validarla empíricamente antes de usarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la fidelidad y el throughput de este checkpoint concreto no se han publicado y que la evaluacion esta en curso.

## Requisitos de hardware

- El repositorio ocupa 63,6 GB, aunque la precision efectiva de los pesos cuantizados es de 4,5278 bpw; parte de ese tamano corresponde a tablas Per-Layer Embedding y capas que se mantienen densas.
- VRAM estimada para inferencia: no disponible de forma oficial; con ~39,6B de parametros a 4,53 bpw los pesos ocupan aproximadamente 22,4 GB en el formato comprimido, pero el tamano real en memoria tras desempaquetar los expertos NVFP4 y cargar las capas densas sera mayor. Conviene reservar al menos 40-48 GB de VRAM para margen de contexto y buffers de atencion.
- GPU recomendadas: NVIDIA con soporte nativo de FP4 (generacion Blackwell) para aprovechar el formato NVFP4 de los expertos; en generaciones anteriores (A100, H100) la eficiencia de NVFP4 dependera del kernel de desempaquetado de arbi-serve.
- Cabe en GPU de consumo: no es esperable en tarjetas de 24 GB (RTX 4090) dado el tamano del repositorio de 63,6 GB y las capas densas; no hay datos publicados de despliegue en 48 GB consumer (RTX 6000 Ada).
- Opciones de despliegue: arbi-serve (via Docker con `--gpus all` o `uvx arbi-serve`). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, al ser un formato de cuantizacion propio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-arbi-4.53bpw-fp4 (este) | ~39,6B totales, ~3B activos | No disponible | NVFP4 expertos + arbi 4,5278 bpw | Apache 2.0 | Experimental, sin evaluacion publicada |
| Qwen4-35B-A3B-arbi-4.15bpw (`arbicity/Qwen4-35B-A3B-arbi-4.15bpw`) | ~39,6B totales, ~3B activos | No disponible | arbi a 4,15 bpw | No especificada en esta ficha | Checkpoint medido, recomendado por el autor |
| Qwen4-35B-A3B base | ~39,6B totales, ~3B activos | No disponible | Precision original | No especificada en esta ficha | No disponible |
| Otras alternativas comparables (Llama, DeepSeek, Mistral de ~40B MoE) | No disponible | No disponible | No disponible | No disponible | No se dispone de datos en la informacion proporcionada |

La comparativa mas relevante es interna a la familia arbicity: el propio autor recomienda arbi-4.15bpw para casos que requieran fidelidad medida, mientras que esta variante de 4,53 bpw con expertos NVFP4 se orienta a maximizar eficiencia en hardware FP4.

## Limitaciones y advertencias

- Estado experimental: la model card advierte de que la fidelidad y el throughput de este checkpoint no se han publicado y que la evaluacion esta en curso. No conviene usarlo en produccion sin validacion propia.
- Tatacion y alucinacion: al ser un modelo generativo de ~40B cuantizado a 4,5 bpw, es esperable degradacion de calidad respecto al modelo base y riesgo de alucinacion; no hay estudios de fidelidad publicados para esta version.
- Idiomas: el inventario de idiomas soportados no esta disponible; no se puede asumir cobertura multilingue.
- Contexto: el modelo se etiqueta como `long-context`, pero la longitud de ventana no esta publicada, por lo que no se debe asumir un tamano concreto sin verificarlo.
- Dependencia de la libreria: el checkpoint usa el formato arbi y la libreria arbi-serve; no es compatible directamente con vLLM, llama.cpp, Ollama o TGI, lo que limita las opciones de despliegue y la portabilidad.
- Cuantizacion propietaria: NVFP4 requiere soporte de hardware y kernels especificos; en GPUs sin soporte nativo de FP4 el rendimiento real puede ser menor que el esperado.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener condiciones adicionales que esta ficha no recoge; conviene revisar la licencia del modelo original antes de distribuirlo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: supone un riesgo de mantenimiento y de soporte comunitario bajo.

## Enlaces

- Hugging Face: https://huggingface.co/arbicity/Qwen4-35B-A3B-arbi-4.53bpw-fp4
- Checkpoint medido de la misma familia: https://huggingface.co/arbicity/Qwen4-35B-A3B-arbi-4.15bpw
- Repositorio de la libreria arbi-serve: https://github.com/arbicity/arbi-serve
- Imagen Docker: registry.arbicity.com/arbi-serve
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
