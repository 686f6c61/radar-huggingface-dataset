# esatapedico/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantizacion de pesos de tipo NVFP4A16 del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba y convertido por el autor independiente esatapedico. El artefacto mantiene la arquitectura MoE (mezcla de expertos) del modelo base, con las 40 pilas de expertos enrutados cuantizadas a NVFP4 (FP4 E2M1 con escalas de bloque FP8-E4M3/16 y escala global) mientras el resto de componentes permanece en BF16. El objetivo es reducir el peso en disco y la huella de memoria para facilitar el despliegue en hardware Blackwell sin recalibrar.

El modelo base declara 35B parametros en su nomenclatura (A3B indica aproximadamente 3B parametros activos por token), aunque el recuento real de safetensors es de 56.823.261.843 parametros totales. El repositorio ocupa 67,4 GB repartidos en tres shards de safetensors mas una cabeza MTP separada. Es relevante ahora porque permite ejecutar un MoE multimodal (image-text-to-text) en GPUs consumer de gama alta y en entornos de servidor con requisitos de memoria mas ajustados que el checkpoint BF16 original.

La ficha describe el artefacto cuantizado, no el modelo base. No se han publicado resultados de benchmarks propios de esta conversion; la validacion del autor se limita a compuertas de igualdad de bytes sobre la tabla PLE y la cabeza MTP, y a una medida de perplejidad (4,11) sobre el GGUF derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion GDN + QSA, SSM e hyper-connections |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4A16 (FP4 E2M1 + escalas FP8-E4M3/16 + escala global) en expertos enrutados; BF16 en el resto |
| Idiomas soportados | en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3 shards + model_mtp.safetensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos con componentes hibridos: atencion GDN y QSA, modulos SSM, hyper-connections, una tabla PLE (n-gram) y una cabeza MTP (multi-token prediction). La cuantizacion realizada por el autor es weight-only, sin calibracion, aplicada de forma secuencial sobre los modulos `Linear` de los expertos enrutados. Se excluyen explicitamente embeddings, normas, routers, atencion, SSM, hyper-connections, la tabla PLE y la cabeza MTP. El proceso genera 30.720 tensores cuantizados que se expanden a triples empaquetados/escala por experto.

No se ha entrenado ni ajustado nada: la conversion es puramente de cuantizacion. Como compuertas de validacion posteriores al guardado, el autor verifica el censo de nombres contra el mapa de pesos fuente y comprueba que la tabla PLE (128/128 shards) y la cabeza MTP (31/31 tensores) son byte-identicas al checkpoint original. No se detalla el volumen de tokens de entrenamiento ni la composicion del dataset del modelo base, ya que esa informacion no aparece en la model card proporcionada.

## Capacidades

- Generacion de texto y razonamiento en el modelo base, conservado a traves de la cuantizacion de expertos.
- Procesamiento image-text-to-text (multimodal), segun el tag de pipeline del repositorio.
- Capacidades multilingues (etiqueta "multilingual"; el unico idioma listado explicitamente es en).
- Cabeza MTP (multi-token prediction) preservada en BF16, util para decodificacion especulativa.
- Tabla PLE (n-gram) intacta, que puede emplearse para mecanismos de prediccion de siguiente token.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Modo de pensamiento explicito (etiquetas think): no disponible en la informacion.

## Casos de uso

- Despliegue de un MoE multimodal en GPU Blackwell: la cuantizacion NVFP4 reduce la huella frente al BF16 y aprovecha las unidades FP4 de las GPU Blackwell, lo que permite servir el modelo en un nodo con menos memoria.
- Generacion de texto a gran escala en servidor: al mantener routers y atencion en BF16, se preserva la calidad de enrutamiento mientras los expertos ocupan menos memoria, lo que facilita un mayor throughput por GPU.
- Prototipado de pipelines image-text-to-text: el tag image-text-to-text indica soporte de entrada de imagen y texto, adecuado para tareas de descripcion, VQA o extraccion de informacion de documentos.
- Decodificacion especulativa: la cabeza MTP byte-identica permite usar multi-token prediction para acelerar la generacion en produccion.
- Conversion a GGUF para inferencia en CPU/consumer: el autor indica que este artefacto es el origen del que deriva la familia GGUF del repositorio hermano `-GGUF`, util para entornos con llama.cpp y arquitectura `qwen4exp`.
- Experimentacion e investigacion: al ser una cuantizacion weight-only sin calibracion, sirve como referencia para estudiar el impacto de NVFP4 en un MoE de este tamano sobre hardware Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medida reportada es la perplejidad del GGUF derivado sobre un payload de texto diverso: 4,11. El autor aclara que la cuantizacion se valido mediante compuertas de igualdad de bytes y no mediante una ejecucion de perplejidad independiente, y que la cifra debe tratarse como observacion inicial, no como afirmacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 67,4 GB; en NVFP4A16 los expertos ocupan aproximadamente 4 bits por peso, mientras el resto (atencion, routers, SSM, PLE, MTP) permanece en BF16. El total en memoria sera inferior a un checkpoint BF16 equivalente, pero no se proporciona una cifra exacta de VRAM.
- GPU recomendadas: hardware Blackwell (el autor etiqueta el modelo con "blackwell"), necesario para aprovechar las unidades FP4. En GPUs sin soporte FP4 nativo la cuantizacion no aporta la misma ventaja.
- Cabe en consumer GPU: no disponible; el tamano de 67,4 GB supera la VRAM de las GPU consumer habituales de 24 GB, por lo que no cabe en una sola RTX 4090 sin offloading o conversion a GGUF.
- Opciones de despliegue: `transformers>=5.26` con `Qwen4MoeForConditionalGeneration` y `trust_remote_code=True`; conversion a GGUF con un llama.cpp compatible con Qwen4 (arquitectura `qwen4exp`); el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. Soporte de vLLM, TGI u Ollama: no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | 56.823.261.843 | no disponible | NVFP4A16 + BF16 | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | BF16 | apache-2.0 | Hugging Face |
| GGUF derivado (repo hermano `-GGUF`) | no disponible | no disponible | GGUF (perplejidad 4,11) | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- La cuantizacion es weight-only y sin calibracion; no se ha validado con una ejecucion de perplejidad propia, solo con compuertas de igualdad de bytes sobre PLE y MTP.
- La cifra de perplejidad (4,11) corresponde al GGUF derivado, no a este checkpoint safetensors, y el autor la califica como observacion inicial.
- El rendimiento puede degradarse respecto al modelo BF16 en tareas sensibles a la precision de los expertos; no se han publicado evaluaciones que lo cuantifiquen.
- El tag de idiomas solo lista "en" de forma explicita; el alcance real de "multilingual" no esta detallado.
- Riesgo de alucinacion inherente al modelo base; no se aportan datos especificos.
- Sesgos conocidos: no disponible en la informacion.
- Limitaciones de contexto: la longitud de contexto no esta disponible.
- Licencia apache-2.0, identica al artefacto original, lo que permite uso comercial; "Qwen" es marca de Alibaba y este repositorio no esta afiliado ni respaldado por Alibaba.
- La model card fue redactada por un asistente de IA a peticion del autor; el propio autor advierte de posibles errores y recomienda verificar hashes, tamanos y comandos contra los ficheros.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/esatapedico/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor: https://www.esatapedico.com
- Repositorio hermano GGUF: no disponible como URL en la informacion (referenciado como `-GGUF` en la model card)
