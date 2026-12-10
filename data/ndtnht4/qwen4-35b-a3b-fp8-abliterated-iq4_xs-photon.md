# NDTNHT4/Qwen4-35B-A3B-FP8-Abliterated-IQ4_XS-PHOTON

## Resumen

Qwen4-35B-A3B-FP8-Abliterated-IQ4_XS-PHOTON es un paquete experimental publicado por el usuario NDTNHT4 en Hugging Face, derivado del modelo base Qwen/Qwen4-35B-A3B-FP8 mediante cuantizacion IQ4_XS y la adicion de una tabla de embeddings por capa (PLE, Per-Layer Embedding) en formato Q8_0. El autor lo describe como un bundle del marco PHOTON (Parallel Hierarchical Operation for Top-down Networks, arXiv:2512.20687) y lo etiqueta explicitamente como roto en su propia model card.

El modelo base es un Mixture of Experts de Qwen con 35.000 millones de parametros nominales y 3.000 millones activos por token (segun la nomenclatura A3B), del que este repositorio conserva 20.480.458.752 parametros en safetensors tras el proceso de cuantizacion. El repositorio ocupa 41,4 GB e incluye un contenedor PHOTON v1 de aproximadamente 18,28 GiB con el GGUF IQ4_XS (1053 tensores) y un GGUF separado de embeddings PLE de unos 20,27 GiB.

Es relevante unicamente como artefacto de investigacion sobre tecnicas de cuantizacion y sidecars de embeddings, no como modelo listo para produccion. La propia model card advierte de que el resultado esta practicamente roto, y el repositorio no incluye informacion sobre idiomas, pipeline ni evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (heredada del base Qwen4-35B-A3B); contenedor PHOTON v1 con sidecar PLE |
| Parametros totales | 20.480.458.752 (safetensors del repo); 35B nominales A3B en el modelo base |
| Parametros activos | 3B (segun nomenclatura A3B del base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (base), Q8_0 (tabla PLE) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF dentro de contenedor .photon; GGUF separado para PLE |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token. Este repositorio no reentrena el modelo: aplica una cuantizacion IQ4_XS sobre los pesos del base (etiquetado como "Abliterated", lo que sugiere una modificacion previa de pesos por parte de la cadena de derivacion) y anade una tabla de embeddings por capa (PLE) en Q8_0 con forma [128, 160003584].

El componente PHOTON se describe como una red jerarquica top-down con un sidecar HierGen calibrado nativamente (chunk_size=64, prefix_tokens=4, prompt_tail_tokens=16, training_steps=8). La tabla PLE se mantiene en un GGUF separado para que llama.cpp pueda mapear y precargar filas bajo demanda sin inflar el contenedor principal. No se dispone de informacion sobre el dataset de entrenamiento del base, el numero de tokens, ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento: heredadas teoricamente del base Qwen4-35B-A3B, aunque el autor declara el bundle como practicamente roto.
- Codigo y matematicas: no verificadas en este artefacto.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: integracion de tabla PLE por capa con precarga bajo demanda en llama.cpp; contenedor PHOTON v1.

## Casos de uso

- Investigacion sobre cuantizacion extrema: analizar el impacto de IQ4_XS combinado con sidecar PLE Q8_0 en la calidad de salida frente al base FP8.
- Estudio de contenedores PHOTON: evaluar el formato .photon v1 como alternativa de empaquetado para modelos MoE con tablas auxiliares.
- Pruebas de mmap y precarga selectiva en llama.cpp: medir el rendimiento de cargar filas PLE bajo demanda sin residentar los 20,27 GiB completos.
- Reproducibilidad de derivaciones comunitarias: documentar la cadena base -> Abliterated -> IQ4_XS -> PHOTON para auditar tecnicas de la comunidad.
- Benchmark de degradacion por cuantizacion: comparar perplejidad y calidad frente al Qwen4-35B-A3B-FP8 original en tareas controladas.
- Analisis de sidecars de embeddings: estudiar el efecto de una tabla PLE de 128 filas por 160 millones de columnas en el coste de memoria y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica ademas que el modelo esta practicamente roto, por lo que cualquier evaluacion cuantitativa requeriria reproducir la inferencia de forma independiente.

## Requisitos de hardware

- VRAM estimada: el contenedor .photon ocupa unos 18,28 GiB y la tabla PLE Q8_0 unos 20,27 GiB; en conjunto se superan los 38 GiB, por lo que no cabe comodamente en GPUs de 24 GB.
- GPU recomendadas: A100 40/80 GB, H100, o configuraciones multi-GPU consumer con al menos 48 GB agregados.
- Cabe en consumer GPU: solo en configuraciones con 48 GB o mas (por ejemplo, dos RTX 4090 con offload parcial) y con riesgo de latencia alta por la precarga PLE.
- Opciones de despliegue: llama.cpp con soporte PHOTON y mmap de la tabla PLE; no se menciona compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-Abliterated-IQ4_XS-PHOTON | 20,48B en safetensors (35B A3B nominales) | no disponible | apache-2.0 | GGUF en contenedor .photon |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B A3B | no disponible | apache-2.0 | safetensors FP8 |
| Qwen4-35B-A3B-FP8-Abliterated | 35B A3B | no disponible | apache-2.0 | no disponible en esta busqueda |

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo esta practicamente roto; no debe usarse en produccion.
- La cuantizacion IQ4_XS sobre un base ya modificado ("Abliterated") acumula degradacion dificil de cuantificar sin evaluaciones.
- La tabla PLE Q8_0 de 20,27 GiB duplica practicamente el peso del contenedor principal y exige gestion de memoria cuidadosa.
- No hay informacion sobre sesgos, alucinacion ni comportamiento multilingue especifico de este artefacto.
- La licencia apache-2.0 se hereda del base, pero la cadena de derivaciones comunitarias puede introducir obligaciones adicionales no documentadas.
- Solo 209 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.
- El soporte de PHOTON en llama.cpp es experimental y puede variar entre versiones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NDTNHT4/Qwen4-35B-A3B-FP8-Abliterated-IQ4_XS-PHOTON
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Paper PHOTON: https://arxiv.org/abs/2512.20687
