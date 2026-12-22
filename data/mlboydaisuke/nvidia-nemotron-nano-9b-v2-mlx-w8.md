# mlboydaisuke/NVIDIA-Nemotron-Nano-9B-v2-MLX-w8

## Resumen

NVIDIA-Nemotron-Nano-9B-v2-MLX-w8 es una version cuantizada a 8 bits del modelo nvidia/NVIDIA-Nemotron-Nano-9B-v2, publicada por el usuario mlboydaisuke en Hugging Face. Se trata de una conversion para la libreria MLX de Apple, pensada para ejecutar inferencia en Mac con Apple silicon mediante mlx-lm. La cuantizacion emplea cuantizacion afina (affine quantization) con 8 bits y group_size 32 en todas las capas lineales del cuerpo, en el token embedding y en el output head, mientras que los tensores pequenos como las normalizaciones (219 tensores) se mantienen en bfloat16.

El modelo base pertenece a la familia Nemotron Nano v2 de NVIDIA y esta etiquetado con la arquitectura nemotron_h, que corresponde a un diseno hibrido con atencion y capas de estado recurrente (Mamba-2). El objetivo de esta publicacion concreta es servir de referencia en el benchmark edge-llm-bench, que compara runtimes solo cuando el cuerpo, el embedding y la cabeza de salida comparten el mismo ancho de cuantizacion. Su relevancia practica radica en que ofrece pesos de 8 bits compatibles con MLX cuyo esquema de cuantizacion coincide con el del archivo int8 de LiteRT y con el Q8_0 de GGUF de bartowski, lo que permite comparaciones justas entre runtimes sobre el mismo modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (hibrida, segun el tag del modelo base) |
| Parametros totales | no disponible (el nombre del modelo base indica 9B, dato no verificado en esta ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (affine, group_size 32) en cuerpo, embedding y output head; bfloat16 en 219 tensores pequenos (normas) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (NVIDIA Open Model License Agreement, ultima modificacion 24 de octubre de 2025) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura declarada en los tags es nemotron_h, que en la familia Nemotron Nano v2 de NVIDIA corresponde a un modelo hibrido que combina capas de atencion con capas de estado recurrente (Mamba-2). Esta publicacion no reentrena el modelo: parte de los archivos de nvidia/NVIDIA-Nemotron-Nano-9B-v2 en la revision 6533e8de2c68e4536bf7c411d7a3ce5734111476 y aplica una conversion con mlx-lm 0.32.2 usando cuantizacion afina a 8 bits con group_size 32.

La innovacion tecnica de esta ficha es exclusivamente el proceso de cuantizacion: el predicado de cuantizacion aplica 8 bits y group_size 32 de forma uniforme a backbone.embeddings, lm_head y todas las capas lineales con metodo to_quantized, dejando las normas y otros tensores pequenos en bfloat16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO, ya que la model card de esta publicacion no lo detalla.

## Capacidades

- Generacion de texto conversacional, segun el pipeline text-generation y los tags conversational.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, no verificadas de forma especifica en esta publicacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas del modelo no estan declarados.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Ejecucion en Apple silicon mediante mlx-lm y, segun la model card, tambien en CPU Linux x86_64 con mlx-lm 0.32.2, donde respondio correctamente a cuatro preguntas cortas en una comprobacion funcional basica.

## Casos de uso

- Inferencia local en Mac con Apple silicon: el modelo se ejecuta con mlx-lm 0.32.2 mediante `mlx_lm.generate`, lo que permite generar texto en un portatil o sobremesa Apple sin GPU dedicada, aprovechando la memoria unificada del chip.
- Comparacion de runtimes en edge-llm-bench: al compartir ancho de cuantizacion (8 bits) con el archivo int8 de LiteRT y el Q8_0 de GGUF, este modelo sirve para medir throughput y latencia de MLX frente a LiteRT y llama.cpp sobre pesos equivalentes.
- Prototipado de asistentes conversacionales en local: el pipeline text-generation y la etiqueta conversational permiten desplegar un chatbot de pruebas en un Mac sin enviar datos a la nube.
- Validacion de cuantizacion: los desarrolladores pueden usar esta ficha como referencia para comprobar si la cuantizacion a 8 bits con group_size 32 degrada la calidad respecto al modelo base en tareas cortas de generacion.
- Pruebas de integracion en CI con CPU Linux: la model card indica que el modelo funciona en CPU x86_64 con mlx-lm 0.32.2, lo que permite incluirlo en comprobaciones funcionales basicas de pipelines de integracion.
- Evaluacion comparativa de modelos hibridos: al estar basado en nemotron_h, permite estudiar el comportamiento de arquitecturas hibridas atencion-Mamba cuantizadas a 8 bits en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una comprobacion funcional basica en CPU Linux x86_64 con mlx-lm 0.32.2, en la que el modelo respondio correctamente a cuatro preguntas cortas, sin cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el tamano del repositorio es de 10.0 GB, dato que incluye los pesos en 8 bits y los tensores en bfloat16, pero no se infiere VRAM a partir de el.
- GPU recomendadas: no disponible; el modelo esta orientado a Apple silicon mediante MLX, no a GPU NVIDIA o AMD.
- Cabe en consumer GPU: no disponible; el formato MLX esta disenado para memoria unificada de Apple silicon, no para VRAM de GPU dedicada.
- Opciones de despliegue: mlx-lm 0.32.2 (comando `mlx_lm.generate`), tanto en Apple silicon como en CPU Linux x86_64 segun la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA-Nemotron-Nano-9B-v2-MLX-w8 (esta ficha) | 8 bits, group_size 32 | MLX (mlx-lm) | nvidia-open-model-license | Hugging Face, 92 descargas |
| NVIDIA-Nemotron-Nano-9B-v2_int8.litertlm (litert-community) | 8 bits | LiteRT | nvidia-open-model-license (heredada del base) | Hugging Face |
| nvidia_NVIDIA-Nemotron-Nano-9B-v2-Q8_0.gguf (bartowski) | Q8_0 (8 bits) | llama.cpp | nvidia-open-model-license (heredada del base) | Hugging Face |
| nvidia/NVIDIA-Nemotron-Nano-9B-v2 (modelo base) | sin cuantizar | no disponible | nvidia-open-model-license | Hugging Face |

Los tres modelos cuantizados comparten el mismo esquema de 8 bits en cuerpo, embedding y output head, lo que los hace directamente comparables en rendimiento entre runtimes. No se dispone de datos de benchmarks para establecer diferencias de calidad entre ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos del modelo base ni de la cuantizacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser una cuantizacion a 8 bits, puede introducir degradacion adicional respecto al modelo base, no medida.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan declarados en esta publicacion.
- Restricciones de licencia: la NVIDIA Open Model License Agreement exige que los redistribuidores entreguen una copia del acuerdo y el archivo NOTICE con la atribucion. Si se elude, desactiva o reduce la eficacia de cualquier limitacion tecnica, salvaguarda de seguridad, cifrado, DRM o mecanismo de autenticacion sin una salvaguarda equivalente, los derechos bajo el acuerdo terminan automaticamente. El uso debe ser coherente con los terminos Trustworthy AI de NVIDIA.
- Caveat para produccion: esta ficha es una conversion de terceros (mlboydaisuke), no una publicacion oficial de NVIDIA; la calidad y el soporte dependen del autor de la conversion.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- La model card solo reporta una comprobacion funcional de cuatro preguntas cortas; no hay evaluacion exhaustiva de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/NVIDIA-Nemotron-Nano-9B-v2-MLX-w8
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-9B-v2
- Revision del modelo base usada: https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-9B-v2/blob/6533e8de2c68e4536bf7c411d7a3ce5734111476/README.md
- Benchmark edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
- Version LiteRT int8: https://huggingface.co/litert-community/NVIDIA-Nemotron-Nano-9B-v2
- Version GGUF Q8_0 de bartowski: https://huggingface.co/bartowski/nvidia_NVIDIA-Nemotron-Nano-9B-v2-GGUF
- Terminos Trustworthy AI de NVIDIA: https://www.nvidia.com/en-us/agreements/trustworthy-ai/terms/
