# Florbian/Wan2.2-T2V-A14B-bf16-Diffusers

## Resumen

Wan2.2-T2V-A14B-bf16-Diffusers es una conversion a precision bfloat16 del modelo de generacion de video texto-a-video Wan2.2-T2V-A14B-Diffusers, publicado originalmente por Wan-AI y redistribuido por el usuario Florbian. La ficha describe una variante de cuantizacion, no un modelo nuevo: los dos submodelos transformer (transformer y transformer_2) se han redondeado de fp32 a bf16, mientras que los bloques rope, time_embedder, scale_shift_table, norm1, norm2 y norm3 permanecen en fp32 tal como los calcula diffusers. El text encoder, el VAE y la configuracion no se han modificado.

El modelo completo declara 14.288.491.584 parametros en los metadatos del Hub y un tamano de repositorio de 69,2 GB, aproximadamente la mitad que la version original en fp32. Al cargarse con `torch_dtype=torch.bfloat16`, los pesos son bit-identicos al original, por lo que la calidad de generacion se mantiene mientras se reduce el coste de descarga, almacenamiento y carga en memoria.

Es relevante para equipos que ya trabajan con el pipeline `WanPipeline` de diffusers y necesitan desplegar generacion de video texto-a-video en infraestructura con VRAM limitada, sin renunciar a la fidelidad numerica del modelo base. La licencia Apache-2.0 se hereda del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-video con doble transformer (transformer y transformer_2), pipeline `WanPipeline` de diffusers |
| Parametros totales | 14.288.491.584 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 en los transformers; fp32 en rope, time_embedder, scale_shift_table, norm1, norm2 y norm3; fp32 en text encoder y VAE |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria diffusers) |
| Tamano del repositorio | 69,2 GB |
| Modelo base | Wan-AI/Wan2.2-T2V-A14B-Diffusers |
| Pipeline | text-to-video |

## Arquitectura y entrenamiento

La arquitectura corresponde a un modelo de difusion para generacion de video a partir de texto, estructurado en diffusers como `WanPipeline` con dos componentes transformer (`transformer` y `transformer_2`). La model card no detalla el numero de capas, dimensiones internas, mecanismo de atencion ni el esquema de difusion concreto (DDPM, flow matching, etc.). Tampoco se indica si los dos transformers operan en cascada, en paralelo o como etapas de ruido distintas.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens o frames procesados, la composicion de los datos, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La unica innovacion tecnica documentada en esta ficha es la conversion de precision: los pesos de los dos transformers se redondean a bf16, mientras que los modulos sensibles a la precision numerica (rope, time_embedder, scale_shift_table y las normalizaciones norm1, norm2, norm3) se mantienen en fp32, replicando el comportamiento por defecto de diffusers y garantizando pesos bit-identicos al original al cargar con `torch_dtype=torch.bfloat16`.

## Capacidades

- Generacion de video a partir de prompts de texto mediante el pipeline `text-to-video` de diffusers.
- Compatibilidad directa con la libreria diffusers (`WanPipeline`), lo que permite integrarlo en scripts y servicios existentes.
- Carga en bf16 con `torch_dtype=torch.bfloat16` manteniendo equivalencia numerica con el modelo original en fp32.
- Reduccion aproximada del 50 % del tamano en disco y en memoria respecto al modelo base en fp32.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento, al tratarse de un modelo generativo de video.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de clips publicitarios cortos: el pipeline texto-a-video permite producir tomas a partir de descripciones textuales, y la version bf16 reduce el coste de carga en nodos de inferencia dedicados.
- Prototipado de storyboards: equipos de produccion audiovisual pueden iterar rapidamente sobre descripciones de escena antes de rodar, usando el modelo en una GPU unica con bf16 para acelerar el ciclo de carga.
- Creacion de contenido para redes sociales: generacion automatizada de videos cortos a partir de prompts, integrada en un servicio que invoque `WanPipeline` con el checkpoint bf16 para minimizar el tiempo de arranque en frio.
- Investigacion en generacion de video: punto de partida reproducible y numericamente equivalente al original para experimentar con prompts, seeds y parametros de muestreo sin penalizacion de precision.
- Despliegue en infraestructura con VRAM limitada: al ocupar aproximadamente la mitad que la version fp32, permite ejecutar el modelo en GPUs donde el original no cabe, manteniendo los modulos criticos en fp32.
- Fine-tuning o adaptacion con LoRA: el checkpoint bf16 sirve como base para entrenamientos posteriores con menor huella de memoria, aunque la model card no documenta recetas de entrenamiento.
- Evaluacion comparativa de variantes de precision: util para medir el impacto real de bf16 frente a fp32 en calidad visual y latencia dentro de un mismo pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 69,2 GB en disco, por lo que la carga completa en bf16 requiere del orden de decenas de GB de VRAM, sin que la model card concrete la cifra.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del checkpoint se infiere que se necesita hardware de centro de datos (A100, H100, H200) o GPUs consumer de gama alta con suficiente VRAM, pero no hay confirmacion en la ficha.
- Compatibilidad con GPU consumer: no confirmada; el tamano del modelo hace inviable su ejecucion en GPUs de 8-16 GB sin tecnicas adicionales de offload o cuantizacion no documentadas.
- Opciones de despliegue: diffusers con `WanPipeline` (unica opcion documentada). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de video.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Florbian/Wan2.2-T2V-A14B-bf16-Diffusers | 14.288.491.584 | no disponible | Apache-2.0 | safetensors (bf16) | Conversion bf16 del original; repo de 69,2 GB |
| Wan-AI/Wan2.2-T2V-A14B-Diffusers | 14.288.491.584 (mismo modelo base) | no disponible | Apache-2.0 | safetensors (fp32) | Modelo original; aproximadamente el doble de tamano |
| Otros modelos texto-a-video | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La unica comparativa solida es frente al modelo base del que deriva: misma arquitectura, mismos parametros y misma licencia, con la diferencia de que esta variante reduce el tamano a la mitad al redondear los transformers a bf16.

## Limitaciones y advertencias

- Es una conversion de precision, no un modelo nuevo: cualquier limitacion del modelo base Wan2.2-T2V-A14B-Diffusers se hereda integramente.
- La model card no documenta sesgos conocidos, tasas de alucinacion visual ni limitaciones de contexto o idioma.
- El redondeo a bf16 de los transformers introduce una perdida de precision numerica respecto a fp32; la model card afirma equivalencia bit-identica al cargar con `torch_dtype=torch.bfloat16`, pero no se aportan metricas de calidad visual que lo respalden.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia: no hay evidencia comunitaria de uso ni validacion independiente.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de cualquier componente (text encoder, VAE) incluido en el pipeline.
- El despliegue requiere diffusers y un pipeline especifico (`WanPipeline`); no hay soporte documentado para runtimes alternativos.
- El tamano de 69,2 GB implica tiempos de descarga y carga significativos y requisitos de almacenamiento y VRAM elevados.
- No se dispone de informacion sobre requisitos de hardware, latencia ni throughput, lo que dificulta planificar capacidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Florbian/Wan2.2-T2V-A14B-bf16-Diffusers
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B-Diffusers
