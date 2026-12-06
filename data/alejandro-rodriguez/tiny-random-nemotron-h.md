# alejandro-rodriguez/tiny-random-nemotron-h

## Resumen

`alejandro-rodriguez/tiny-random-nemotron-h` es un modelo de pesos aleatorios de muy pequeno tamano (16.919.928 parametros, unos 0,2 GB de repositorio) construido con la arquitectura NemotronH de NVIDIA. No es un modelo entrenado ni utilizable para tareas reales: se ha generado con semilla fija (`torch.manual_seed(42)`) y pesos inicializados al azar, con el proposito explicito de servir como fixture de pruebas para la integracion de OpenVINO en `optimum-intel`.

Su interes tecnico no esta en las capacidades, sino en la cobertura estructural: reproduce un patron hibrido completo que incluye bloques Mamba2 (atencion lineal), bloques de mezcla de expertos (MoE), bloques de atencion completa y bloques MLP densos, siguiendo el patron `ME*M-*` (Mamba2, MoE, atencion, Mamba2, MLP, atencion). El tokenizer, en cambio, si es real: se toma de `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16`, por lo que el vocabulario y las reglas de tokenizacion coinciden con el modelo grande de referencia.

Es relevante ahora porque NemotronH es la arquitectura hibrida Mamba-Transformer-MoE que NVIDIA esta desplegando en su familia Nemotron 3, y disponer de un checkpoint diminuto que ejercita todos los tipos de bloque facilita validar exportaciones, conversiones y kernels sin necesidad de GPUs de gran memoria. La model card documenta ademas un detalle de compatibilidad entre versiones de transformers (renombrado de `layers_block_type` a `hybrid_override_pattern` y del nombre de los pesos de embeddings), lo que lo convierte en una referencia util para depurar cargas de checkpoints NemotronH.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH hibrida (Mamba2 / atencion completa / MoE / MLP), patron `ME*M-*` |
| Parametros totales | 16.919.928 |
| Parametros activos | no disponible (MoE con 8 expertos enrutados y top-2 por token, pero sin cifra publicada de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos guardados en float32; el autor no publica variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (tokenizer heredado de NVIDIA-Nemotron-3-Nano-30B-A3B-BF16) |
| Licencia | nvidia-nemotron-open-model-license (etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors (`model.safetensors`), float32 |

Parametros de configuracion relevantes: `hidden_size=64`, `num_attention_heads=4`, `num_key_value_heads=2`, `head_dim=32`, `intermediate_size=128`, `mamba_num_heads=8`, `mamba_head_dim=8`, `n_groups=2`, `ssm_state_size=16`, `conv_kernel=4`, `chunk_size=8`, `n_routed_experts=8`, `num_experts_per_tok=2`, `moe_intermediate_size=32`, `moe_shared_expert_intermediate_size=64`, `routed_scaling_factor=2.5`, `n_group=1`, `topk_group=1`, `tie_word_embeddings=False`.

## Arquitectura y entrenamiento

El modelo implementa la arquitectura NemotronH tal como la define la clase `NemotronHConfig` de transformers (generado con la version 5.15.1). Se trata de un transformer hibrido en el que las capas alternan cuatro tipos de bloque: atencion lineal tipo Mamba2 (con estado SSM de tamano 16, kernel de convolucion 4 y chunking de 8 para el scan SSD de referencia), atencion completa multi-cabeza con GQA (4 cabezas de consulta, 2 de clave/valor, dimension de cabeza 32), capas de mezcla de expertos con 8 expertos enrutados, seleccion top-2, un experto compartido y factor de escalado 2.5, y capas MLP densas. El patron guardado es `ME*M-*`.

No hay entrenamiento: los pesos se inicializan aleatoriamente con semilla 42 y se guardan en float32. Por tanto no existen datos de preentrenamiento, tokens procesados, composicion del dataset ni fases de RLHF, DPO o ajuste de instrucciones. La unica innovacion tecnica destacable es de compatibilidad: el autor guarda el patron como `hybrid_override_pattern` en lugar de `layers_block_type`, porque transformers 5.13 renombro los tipos de bloque ("mamba" a "linear_attention", "attention" a "full_attention") y las versiones 5.6 a 5.12 solo aceptan los nombres antiguos, mientras que las versiones con soporte NemotronH convierten el patron automaticamente. Ademas, los embeddings se almacenan como `backbone.embeddings.weight` (igual que los checkpoints de NVIDIA) en lugar de `backbone.embedding.weight`, que es lo que guarda transformers 5.15 y que las versiones 5.16 y posteriores ya no cargan.

## Capacidades

- Generacion de texto: nominalmente soportada por el pipeline `text-generation`, pero sin valor practico porque los pesos son aleatorios.
- Razonamiento, codigo, matematicas y vision: no disponibles; el modelo no ha sido entrenado y no incluye torre de vision.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: no evaluadas; el tokenizer es el de NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, pero el modelo no produce lenguaje coherente.
- Capacidad especial: ejercitar en pruebas todos los tipos de bloque de NemotronH (Mamba2, MoE, atencion completa, MLP) y validar la carga de checkpoints con el esquema de nombres de NVIDIA.
- Modo thinking: no disponible.

## Casos de uso

- Pruebas de integracion de OpenVINO en optimum-intel: es el proposito declarado del checkpoint; permite ejecutar la conversion y la inferencia de un grafo NemotronH completo en CI sin depender de GPUs grandes.
- Validacion de exportaciones a distintos backends: al contener Mamba2, MoE y atencion completa en un unico grafo de 16,9 M de parametros, sirve para comprobar que un conversor (ONNX, OpenVINO, TensorRT) cubre todos los tipos de capa.
- Pruebas de regresion de carga de checkpoints en transformers: reproduce el esquema `backbone.embeddings.weight` y el patron `hybrid_override_pattern`, util para detectar roturas entre versiones 5.6 y 5.16 o posteriores.
- Test de kernels SSM y de scan SSD: el `chunk_size=8` y el estado SSM de 16 permiten forzar multiples chunks en el scan de referencia con prompts cortos.
- Verificacion de enrutamiento MoE: con 8 expertos, top-2 y experto compartido, permite comprobar el reparto de tokens y el factor de escalado 2.5 en implementaciones nuevas.
- Pruebas de tokenizer en pipelines de CI: al reutilizar el tokenizer de NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, se puede validar el preprocesado y el vocabulario del modelo grande sin cargar sus pesos.
- Benchmark de arranque y latencia de frameworks: su tamano minimo permite medir overhead de carga de modelo y de inicializacion de runtime de forma rapida y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un modelo con pesos aleatorios, cualquier metrica de calidad (MMLU, HumanEval, GSM8K) careceria de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (16,9 M de parametros, unos 68 MB de pesos mas estados de activacion y cache); en la practica cabe en cualquier GPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en GPU consumer: si, en todas las del mercado actual, y tambien en CPU y en entornos sin acelerador.
- Opciones de despliegue: transformers (libreria declarada), con `endpoints_compatible` en el Hub; el proposito del checkpoint es la ruta OpenVINO de optimum-intel. No se documentan recetas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia |
|---|---|---|---|---|
| alejandro-rodriguez/tiny-random-nemotron-h | 16,9 M | no disponible | Fixture de tests (pesos aleatorios) | nvidia-nemotron-open-model-license |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B (A3B, MoE) | no disponible en la informacion proporcionada | Modelo real de la familia Nemotron 3 | nvidia-nemotron-open-model-license |
| Checkpoints "tiny-random-*" de transformers (p. ej. tiny-random-LlamaForCausalLM) | del orden de 1-20 M | no disponible | Fixtures de tests de la libreria | segun el modelo base |

La comparacion con el modelo de referencia de NVIDIA es la mas informativa: comparten tokenizer, esquema de nombres de pesos y familia de licencia, pero el tiny solo conserva la estructura. Frente a los tiny-random genericos de transformers, la diferencia es la cobertura de bloques hibridos (Mamba2 y MoE), que los fixtures convencionales no incluyen.

## Limitaciones y advertencias

- Pesos aleatorios: el modelo no genera texto coherente ni responde a instrucciones; cualquier salida es ruido estadistico.
- No apto para produccion ni para evaluacion de calidad: no debe usarse como sustituto del modelo Nemotron real en ninguna tarea de usuario final.
- Sesgos: no evaluables, al no haber entrenamiento; tampoco se han realizado analisis de sesgo.
- Alucinacion: total por construccion, ya que no existe conocimiento factual en los pesos.
- Contexto e idiomas: no disponibles; no se documenta longitud de contexto ni cobertura linguistica.
- Licencia: `nvidia-nemotron-open-model-license`, con implicaciones para uso comercial que deben revisarse en el enlace oficial; el Hub la etiqueta como `other`.
- Compatibilidad entre versiones de transformers: el checkpoint depende de que la version cargue `backbone.embeddings.weight` y acepte `hybrid_override_pattern`; transformers 5.16 y posteriores ya no cargan el nombre de embeddings guardado aqui.
- Mantenimiento: creado en octubre de 2026 y actualizado en noviembre de 2026, con 71 descargas y 0 likes; es un artefacto auxiliar sin garantia de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alejandro-rodriguez/tiny-random-nemotron-h
- Modelo de referencia (tokenizer y esquema de pesos): https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Pull request de transformers sobre el nombre de los embeddings: https://github.com/huggingface/transformers/pull/48075
