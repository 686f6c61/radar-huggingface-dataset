# Gabt123/Huihui-Qwen4-35B-A3B-abliterated-IQ3_XXS-Ninfer-V3-3090

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-IQ3_XXS-Ninfer-V3-3090 es un artefacto de inferencia en formato `.ninfer` v3, generado por Gabt123 a partir del modelo abliterado Huihui-Qwen4-35B-A3B-abliterated-GGUF. No se trata de un modelo nuevo ni de una recuantización: es un import del GGUF original al contenedor propietario del motor NInfer-3090, conservando los bancos de expertos tal y como los escribió llama.cpp. El modelo subyacente es una ablación (eliminación de rechazos) del Qwen4-35B-A3B, con 78 proyecciones de escritura del residual stream modificadas en las capas 3 a 31.

El interés de esta ficha es doble. Por un lado, documenta un caso práctico de empaquetado para hardware consumer: el artefacto está compilado para arquitectura `sm_86` (RTX 3090) y ocupa 18,7 GB, lo que permite ejecutar un MoE multimodal de 35B parámetros en una GPU de 24 GB recurriendo a residencia parcial en RAM. Por otro, ilustra el ecosistema de cuantizaciones dinámicas UD-IQ3_XXS de unsloth aplicadas a modelos abliterados, con mezcla de bloques IQ3_XXS, IQ3_S, IQ4_XS y Q4_K según capa.

La relevancia es acotada: 23 descargas, 1 like y un estado de validación explícitamente incompleto. El autor advierte que solo se verificó carga y generación con el build `sm_86` sobre una GPU `sm_120` (RTX PRO 4500 Blackwell), sin medir rendimiento real en 3090, sin pruebas de perplejidad, sin contexto largo más allá de 32K y sin serving por lotes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (texto + vision + MTP drafter), Qwen4-35B-A3B |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de serving); no verificado mas alla de 32K |
| Tipos de cuantizacion | UD-IQ3_XXS dinamica (3,06–4,25 bits por peso); mezcla IQ3_XXS, IQ3_S, IQ4_XS, Q4_K en expertos; Q8_0/Q6_K en atencion y shared experts; BF16 en vision |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | `.ninfer` v3 (contenedor propietario del motor NInfer-3090) + volumen `.ninfer.ngram` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 35B parametros totales y aproximadamente 3B activos por token, al que se anade una torre de vision y un drafter MTP (multi-token prediction). La ablacion de huihui-ai modifica 78 proyecciones de escritura del residual stream en las capas 3 a 31, lo que elimina el comportamiento de rechazo del modelo original. La cuantizacion UD-IQ3_XXS de unsloth aplica una mezcla dinamica por capa: los expertos enrutados se almacenan como `ggml_rec_iq3_xxs_iq3_s` (24 objetos), `ggml_rec_iq3_s_iq4_xs` (8), `ggml_rec_iq4_xs_q4_k` (8) y `ggml_rec_q4_k_q4_k` (1); la atencion, GDN, shared experts y el drafter MTP usan Q8_0 (191 objetos) y Q6_K (61); la torre de vision y el merger van en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo original Qwen4-35B-A3B. El artefacto documenta unicamente el proceso de conversion: 1198 objetos, 37,2 segundos en CPU, con verificacion de checksums SHA-256 de los tres ficheros de entrada (dos shards GGUF y el proyector de vision). El autor senala que el shard 2 contiene la parte independiente del modelo, por lo que los pesos abliterados residen enteramente en el shard 1.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Procesamiento de imagen y texto (`image-text-to-text`), con torre de vision opt-in activable mediante `--vision` en el serving.
- Capacidades de codigo y matematicas heredadas del Qwen4-35B-A3B base (no documentadas explicitamente en la model card).
- Decodificacion especulativa mediante drafter MTP incluido en el artefacto.
- Comportamiento sin rechazos (abliterated): el modelo no declina peticiones por contenido sensible, lo que puede ser util para investigacion sobre alineacion pero tambien incrementa el riesgo de contenido problematico.
- No hay evidencia documentada de soporte de tool calling, function calling ni razonamiento multi-paso agentico en esta ficha.

## Casos de uso

- Investigacion sobre alineacion y abliteracion: el modelo permite estudiar como la eliminacion de 78 proyecciones del residual stream afecta al comportamiento de rechazo, comparando respuestas con el Qwen4-35B-A3B original en tareas controladas.
- Despliegue en RTX 3090 con residencia parcial en RAM: el artefacto esta disenado para GPUs de 24 GB con `--partial-ram-residency` y cache de expertos en RAM fijada, lo que permite servir un MoE de 35B en hardware consumer.
- Procesamiento de documentos con imagen y texto: la torre de vision opt-in permite extraer informacion de capturas, diagramas o formularios combinada con contexto de 32K tokens.
- Generacion de contenido en ingles y chino sin restricciones de rechazo: util para entornos editoriales o creativos donde el filtrado del modelo base resulta limitante, siempre con revision humana.
- Evaluacion comparativa de cuantizaciones: el artefacto sirve como referencia para medir el impacto de UD-IQ3_XXS frente a Q4_K_M o Q8_0 en calidad de generacion sobre el mismo modelo base.
- Pruebas de integracion del motor NInfer-3090: desarrolladores del motor pueden usar este artefacto como caso de prueba de carga, conversion y serving con vision y MTP en arquitecturas sm_86 y superiores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ejecutaron pruebas de perplejidad, contexto largo mas alla de 32K, serving por lotes ni DFlash2 drafting, y que no se midieron velocidad, memoria ni comportamiento de scheduling en hardware sm_70/sm_80/sm_86/sm_89.

## Requisitos de hardware

- VRAM estimada: 18,7 GB para el artefacto completo; en GPUs de 8 GB el motor mantiene una porcion en VRAM y el resto en RAM fijada del host.
- GPU objetivo: RTX 3090 (`sm_86`, 24 GB). El artefacto tambien incluye PTX `compute_86` para JIT en arquitecturas superiores.
- GPU verificada: NVIDIA RTX PRO 4500 Blackwell (`sm_120`, 32 GB) mediante JIT del PTX embebido; no se probo en 3090 real.
- Cabe en GPU consumer: si, en RTX 3090 con 24 GB; en GPUs de 8 GB requiere residencia parcial en RAM.
- Despliegue: motor NInfer-3090 (`ninfer-serve`), revision `76f53100f`. No compatible con vLLM, llama.cpp, Ollama ni TGI, al usar contenedor `.ninfer` propietario.
- Configuracion recomendada en 8 GB: `--max-context 32768 --kv-dtype int8 --partial-ram-residency --expert-cache-mib 3800 --prefill-cpu-share 0.4 --max-concurrency 1`.
- Requisito de sistema: `ulimit -l unlimited` o `--ulimit memlock=-1` en Docker, ya que los slots de expertos en RAM son memoria fijada; sin ello el arranque falla con "the memory-lock limit is 0.0 GiB".
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-IQ3_XXS-Ninfer-V3-3090 | 35B (3B activos) | 32K | UD-IQ3_XXS | Apache-2.0 | `.ninfer` | Hugging Face, 23 descargas |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF | 35B (3B activos) | no disponible | GGUF (varias) | Apache-2.0 | GGUF | Hugging Face, modelo base |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | no disponible | BF16 original | no disponible | safetensors | Hugging Face, modelo original |

La comparativa se limita a la cadena de derivacion del propio artefacto, ya que no se dispone de datos de rendimiento para contrastar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Estado de validacion incompleto: solo se verifico carga y generacion con el build `sm_86` sobre GPU `sm_120`; no se probo en 3090 real ni en sm_70/sm_80/sm_89.
- Sin mediciones de perplejidad, contexto largo mas alla de 32K, serving por lotes ni DFlash2 drafting.
- El autor recomienda validar el artefacto en la propia tarjeta antes de confiar en el: "Use this artifact at your own risk".
- Modelo abliterado: la eliminacion de rechazos puede producir contenido inapropiado, ofensivo o danino sin advertencia; requiere filtrado externo en produccion.
- Sesgos conocidos: no documentados en la model card; heredados del Qwen4-35B-A3B base.
- Riesgo de alucinacion: no cuantificado; inherente a modelos de lenguaje de este tamano.
- Idiomas limitados a ingles y chino; no se garantiza calidad en castellano.
- El volumen `.ninfer.ngram` debe mantenerse junto al artefacto principal; el flag `--ngram-volume` es rechazado y aborta el arranque.
- La torre de vision es opt-in: sin `--vision` no se activa, lo que reduce el consumo pero deshabilita el pipeline `image-text-to-text`.
- Licencia Apache-2.0 permite uso comercial, pero la naturaleza abliterada puede incumplir politicas de plataformas o legislacion sobre contenido.
- No compatible con ecosistemas estandar (llama.cpp, vLLM, Ollama, TGI): dependencia total del motor NInfer-3090.

## Enlaces

- Hugging Face: https://huggingface.co/Gabt123/Huihui-Qwen4-35B-A3B-abliterated-IQ3_XXS-Ninfer-V3-3090
- Modelo base GGUF: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor NInfer-3090: https://github.com/ashalliants/ninfer-3090
