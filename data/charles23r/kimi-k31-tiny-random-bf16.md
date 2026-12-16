# charles23r/kimi-k31-tiny-random-bf16

## Resumen

`charles23r/kimi-k31-tiny-random-bf16` es un modelo de pruebas de tamaño diminuto (16,2 millones de parámetros) publicado por el usuario charles23r en Hugging Face. No es un modelo utilizable para generación de texto real: se trata de un fixture de validación cuyo objetivo es verificar que una implementación de inferencia lee correctamente la configuración `dsa_config` y calcula el indexador de posiciones DSA (atención dispersa) de forma idéntica a la referencia.

El modelo parte de `charles23r/kimi-k3-tiny-random-bf16` y le añade el indexador de posiciones por capa de Kimi-K3.1-Pro en sus dos capas de atención (`dsa_layers: [4, 6]`), con 4 cabezas de índice de 8 características cada una y una selección top-k de 4 posiciones por consulta. Los pesos se almacenan en bf16 y el tokenizador se copia sin cambios del modelo Kimi-K3 de Moonshot AI.

Su relevancia es exclusivamente técnica: Moonshot AI no publica el código de modelado en Python de Kimi-K3.1-Pro, por lo que este repositorio sirve como referencia ejecutable (con `reference.json` y `make_k31_fixture.py`) para desarrolladores que implementan el indexador DSA en vLLM o llama.cpp y necesitan comprobar paridad numérica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con indexador DSA (atención dispersa) en capas 4 y 6; `model_type: kimi_k31` |
| Parametros totales | 16.184.412 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos almacenados en bf16); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el tokenizador procede de Kimi-K3 bajo Kimi K3 License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer diminuto de 16,2 millones de parámetros derivado de `charles23r/kimi-k3-tiny-random-bf16`, al que se le ha extendido el bloque de atención con el indexador DSA de Kimi-K3.1-Pro. La configuración añade `text_config.dsa_config` con `index_num_heads: 4`, `index_head_dim: 8`, `index_rope_dim: 0`, `index_k_norm_type: "layernorm"`, `index_topk_freq: 1` e `index_topk: 4`, de modo que un prompt de 12 tokens ejercita la selección de posiciones.

Los tensores del indexador (`self_attn.indexer.wq_b.weight`, `wk.weight`, `k_norm.weight`, `k_norm.bias`, `weights_proj.weight`) se inicializan con semilla y se almacenan en bf16 junto al resto de pesos. La implementación de referencia en `make_k31_fixture.py` sigue las propuestas de vLLM #66030 y llama.cpp #31779: consultas sin rotar derivadas del latente de consulta normalizado, claves con LayerNorm a `rms_norm_eps`, puntuaciones por cabeza ponderadas con ReLU y escaladas por `(index_num_heads * index_head_dim)^-0.5`, y selección top-k causal. No hay entrenamiento: los pesos son aleatorios y el modelo genera ruido por diseño.

## Capacidades

- Generación de texto: técnicamente soportada por la pipeline `text-generation`, pero el modelo produce ruido aleatorio y no texto coherente.
- Indexador DSA: calcula selección top-k de 4 posiciones por consulta en las capas de atención 4 y 6.
- Verificación de implementaciones: sirve como fixture para comprobar paridad numérica con `reference.json` (ids exactos y logits con tolerancia de ~1e-3).
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso

- Validación de kernels DSA en vLLM: comparar la salida del modelo contra `reference.json` (primer token `27958`, distinto del `131845` de K3) para confirmar que el indexador y la atención enmascarada coinciden con la referencia.
- Integración continua en llama.cpp: usar el fixture como test de regresión tras cambios en la implementación del indexador top-k.
- Desarrollo de código de modelado en Python: servir de base ejecutable para quien implemente `KimiK3ForConditionalGeneration` con `dsa_config`, dado que Moonshot AI no publica el código de Kimi-K3.1-Pro.
- Verificación de cuantización: comprobar que conversiones bf16 a otros formatos preservan la selección top-k (el margen mínimo entre puntuaciones en el corte top-k es 0,027).
- Pruebas de carga y memoria: modelo de 16,2 M de parámetros útil para validar pipelines de despliegue (carga de safetensors, tokenizador tiktoken) sin coste de GPU.
- Debug de tokenizador: validar la compatibilidad del tokenizador `tiktoken.model` copiado de Kimi-K3 en el pipeline de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo documenta la salida de referencia: el primer token generado de forma greedy es `27958`, con un margen mínimo de 0,021 entre los dos logits más altos y de 0,027 en el corte top-k.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en bf16 (16,2 M de parámetros, unos 32 MB de pesos); cabe en CPU.
- GPU recomendadas: cualquiera; no requiere GPU dedicada.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (librería declarada), vLLM y llama.cpp como destino de las implementaciones que valida.
- Latencia y throughput: no disponible; la referencia se ejecutó en f32 token a token con el kernel recurrente delta de fla-core.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia |
|---|---|---|---|---|
| charles23r/kimi-k31-tiny-random-bf16 | 16,2 M | no disponible | Fixture de validación del indexador DSA | no disponible |
| charles23r/kimi-k3-tiny-random-bf16 | no disponible | no disponible | Fixture base sin indexador DSA | no disponible |
| moonshotai/Kimi-K3 | no disponible | no disponible | Modelo real de Moonshot AI (referencia de tokenizador y arquitectura) | Kimi K3 License |

El modelo no es comparable en rendimiento con modelos de producción: su función es la paridad numérica con la referencia, no la generación de texto.

## Limitaciones y advertencias

- Genera ruido: los pesos son aleatorios; no debe usarse para texto, producción ni evaluación de calidad.
- Licencia no disponible en los metadatos del repositorio; el tokenizador copiado de Kimi-K3 está sujeto a la Kimi K3 License, lo que condiciona su redistribución.
- Longitud de contexto e idiomas no documentados.
- La referencia se ejecutó en f32 sobre los valores almacenados en bf16; las comparaciones deben hacerse con tolerancia de ~1e-3 en logits e igualdad exacta en ids.
- Depende de `dsa_config` y de la implementación del indexador DSA; una lectura incorrecta de la configuración produce salidas divergentes sin error explícito.
- Sin datos de sesgos, alucinación o rendimiento multilingüe porque el modelo no está entrenado.

## Enlaces

- Hugging Face: https://huggingface.co/charles23r/kimi-k31-tiny-random-bf16
- Modelo base: https://huggingface.co/charles23r/kimi-k3-tiny-random-bf16
- Kimi-K3 (Moonshot AI): https://huggingface.co/moonshotai/Kimi-K3
- vLLM PR #66030: https://github.com/vllm-project/vllm/pull/66030
- llama.cpp PR #31779: https://github.com/ggml-org/llama.cpp/pull/31779
