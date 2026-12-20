# mradermacher/SwiftCut-Qwen4-35B-A3B-v0.2.1-GGUF

## Resumen

SwiftCut-Qwen4-35B-A3B-v0.2.1-GGUF es la version cuantizada en formato GGUF del modelo SwiftCut-Qwen4-35B-A3B-v0.2.1, un modelo de tipo mixture-of-experts (MoE) de la familia Qwen4 obtenido mediante tecnicas de edicion de pesos (weight editing) sobre un modelo base. Lo publica el usuario mradermacher, conocido por producir cuantizaciones GGUF de modelos open source para su uso en llama.cpp y entornos de inferencia local. El modelo original pertenece a cowWhySo y esta etiquetado como research, con licencia Apache 2.0.

El modelo declara 56.376.690.560 parametros totales en los metadatos del Hub, aunque el nombre indica una configuracion MoE de 35B con 3B de parametros activos (A3B). Esta orientacion a investigacion y edicion de pesos lo hace relevante para experimentos de interpretabilidad, poda o modificacion de comportamiento en modelos MoE grandes, mas que para despliegue comercial directo. La disponibilidad de cuantizaciones desde Q2_K hasta Q8_0 y de ficheros mmproj (Q8_0 y f16) sugiere soporte multimodal en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), familia Qwen4 |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub) |
| Parametros activos | 3B (indicado en el nombre del modelo, A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura mixture-of-experts de la familia Qwen4, con 56.376.690.560 parametros totales y aproximadamente 3B activos por token segun la nomenclatura A3B del nombre. El modelo base es cowWhySo/SwiftCut-Qwen4-35B-A3B-v0.2.1, y la version aqui descrita es una cuantizacion estatica generada por mradermacher con la herramienta de cuantizacion de llama.cpp (quantize_version 2, output_tensor_quantised 1, convert_type hf).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La etiqueta weight-editing y la categoria research indican que el modelo se ha obtenido mediante modificaciones sobre los pesos de un modelo Qwen4 base, probablemente con fines de investigacion sobre edicion de pesos en arquitecturas MoE. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta conversational y pipeline no disponible).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo Qwen4 base, no verificadas en la model card.
- Soporte multimodal: la presencia de ficheros mmproj-Q8_0 y mmproj-f16 indica que el modelo base incluye un proyector multimodal, probablemente para vision.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la etiqueta language: en.
- Modo thinking: no documentado.

## Casos de uso

- Investigacion sobre edicion de pesos: el modelo permite estudiar como las modificaciones de pesos en un MoE de 35B (3B activos) afectan al comportamiento, comparando con el modelo Qwen4 original. Es adecuado por su etiqueta research y su publicacion como modelo derivado.
- Experimentos de cuantizacion en MoE: al ofrecer cuantizaciones desde Q2_K hasta Q8_0, permite evaluar el impacto de la precision en un MoE grande con pocos parametros activos, midiendo perplejidad y calidad en cada nivel.
- Inferencia local en consumer GPU: las cuantizaciones Q4_K_S (35,3 GB) y Q4_K_M (36,7 GB) permiten ejecutar el modelo en GPUs con 48 GB de VRAM (por ejemplo, RTX A6000 o dos RTX 4090) usando llama.cpp, aprovechando los 3B activos para una latencia razonable.
- Evaluacion de capacidades multimodales: con los ficheros mmproj se puede probar la comprension de imagenes en entornos locales con llama.cpp, si el modelo base efectivamente soporta vision.
- Base para fine-tuning o destilacion: al ser un MoE de 56B totales con 3B activos, puede servir como punto de partida para investigacion sobre adaptadores LoRA o destilacion hacia modelos mas pequenos.
- Benchmarking de herramientas de cuantizacion: el repositorio ofrece 11 cuantizaciones distintas, util para comparar la calidad de Q_K frente a IQ y medir el efecto de la cuantizacion en un MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 25,7 GB (Q2_K) y 60,4 GB (Q8_0) solo para los pesos; anadir overhead de contexto y KV cache.
- Cuantizaciones recomendadas por el autor: Q4_K_S (35,3 GB) y Q4_K_M (36,7 GB) como "fast, recommended"; Q8_0 (60,4 GB) como "fast, best quality"; Q6_K (51,8 GB) como "very good quality".
- GPU recomendadas: para Q4_K_M se necesita al menos 48 GB de VRAM (RTX A6000, A100 80GB, H100); para Q8_0, 80 GB (A100 80GB, H100). En consumer GPU, dos RTX 4090 (48 GB combinados) pueden ejecutar Q4_K_S/Q4_K_M; una sola RTX 4090 (24 GB) no cabe ni en Q2_K (25,7 GB).
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, y servidores compatibles con GGUF. El tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con 3B activos, el throughput deberia ser superior al de un modelo denso de 35B, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| SwiftCut-Qwen4-35B-A3B-v0.2.1-GGUF | 56,4B | 3B | no disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (base, si existe) | no disponible | 3B | no disponible | no disponible | safetensors |
| Mixtral 8x7B | 46,7B | 12,9B | 32K | Apache 2.0 | GGUF, safetensors |
| Qwen2.5-MoE-A2.7B | 14,3B | 2,7B | 32K | Apache 2.0 | GGUF, safetensors |

La comparativa con modelos de la misma categoria (MoE de ~35B con ~3B activos) no esta disponible en la informacion proporcionada. Los modelos de la tabla son referencias genericas de la categoria MoE; no se dispone de datos de rendimiento del modelo descrito para comparar.

## Limitaciones y advertencias

- Modelo etiquetado como research y weight-editing: no hay garantia de calidad ni de comportamiento estable en produccion.
- Solo soporta ingles segun la etiqueta language: en; el uso en castellano no esta documentado ni garantizado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks; el modelo derivado de edicion de pesos puede presentar degradaciones respecto al Qwen4 original.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y las tecnicas de edicion pueden tener condiciones adicionales no documentadas en esta ficha.
- El modelo tiene 56,4B parametros totales, lo que exige hardware de gama alta (48-80 GB de VRAM) incluso en cuantizaciones Q4; no cabe en una GPU consumer de 24 GB.
- La model card no documenta contexto maximo, tool calling ni modo thinking; no asumir estas capacidades sin verificacion.
- El repo ocupa 413 GB por incluir todas las cuantizaciones; descargar solo el fichero GGUF deseado.

## Enlaces

- Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/SwiftCut-Qwen4-35B-A3B-v0.2.1-GGUF
- Modelo base: https://huggingface.co/cowWhySo/SwiftCut-Qwen4-35B-A3B-v0.2.1
- Cuantizaciones weighted/imatrix: https://huggingface.co/mradermacher/SwiftCut-Qwen4-35B-A3B-v0.2.1-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#SwiftCut-Qwen4-35B-A3B-v0.2.1-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
