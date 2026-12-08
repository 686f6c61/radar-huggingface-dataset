# minicx/CTRL-15B-A2.5B-LoRA-GGUF

## Resumen

CTRL-15B-A2.5B-LoRA-GGUF es un adaptador LoRA en formato GGUF extraído por el usuario minicx a partir de la diferencia de pesos entre el fine-tune expedient-ai/CTRL-15B-A2.5B y su modelo base openbmb/MiniCPM5-15B-A2.5B. No es un modelo completo, sino un adaptador standalone de rango 32 (alpha = 32, unos 26,4 millones de parámetros) que puede aplicarse sobre el modelo base cuantizado en llama.cpp mediante el flag `--lora`.

El interés del artefacto es técnico: el autor original publicó únicamente el checkpoint fusionado en BF16, de modo que este repositorio reconstruye el adaptador mediante una SVD de rango 32 sobre la diferencia de pesos, aprovechando que la fusión fue lineal (W + B·A) y que el resto de pesos (expertos enrutados, router, embeddings y normalizaciones) permaneció inalterado. El resultado es un fichero F16 de 53,94 MiB con 448 tensores que reproduce el comportamiento del fine-tune sobre el modelo base MiniCPM5-15B-A2.5B, un MoE de 15B parámetros totales y 2,5B activos.

Es relevante ahora porque permite desplegar el fine-tune CTRL sobre el modelo base cuantizado en llama.cpp sin necesidad de disponer del checkpoint fusionado completo, y porque se puede apilar sobre otras variantes GGUF del mismo base (por ejemplo, la versión Unbound que preserva router y embeddings) y sobre adaptadores de transformer en bucle (`.loopbin`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32, alpha 32) sobre MiniCPM5 MoE; arquitectura GGUF `minicpm5_moe` |
| Parametros totales | 28.262.400 (adaptador LoRA); modelo base: 15B (según nomenclatura del base) |
| Parametros activos | 2,5B en el modelo base (MoE); no aplica al adaptador |
| Longitud de contexto | 262.144 tokens en el ejemplo de uso del autor (depende del modelo base y de la configuración) |
| Tipos de cuantizacion | Adaptador en F16; el modelo base admite cuantizaciones GGUF (ejemplo del autor: Q5_K_M) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA standalone; `adapter.type = lora`, `adapter.lora.alpha = 32.0`) |

## Arquitectura y entrenamiento

El adaptador se extrae mediante SVD de rango 32 de la diferencia entre el checkpoint fusionado CTRL-15B-A2.5B y el base MiniCPM5-15B-A2.5B. Cubre 224 pesos objetivo: en las capas 0 a 27 las proyecciones de atención (`attn_q`, `attn_gate` —separada de `self_attn.q_proj` según la implementación `MiniCPM5MoEModel` de llama.cpp—, `attn_k`, `attn_v` y `attn_output`); en la capa 0 el MLP denso (`ffn_gate`, `ffn_up`, `ffn_down`); y en las capas 1 a 27 los expertos compartidos (`ffn_gate_shexp`, `ffn_up_shexp`, `ffn_down_shexp`). Los expertos enrutados, el router, los embeddings y las normalizaciones no se modificaron en el fine-tune original y por tanto no aparecen en el adaptador.

El entrenamiento original lo realizó expedient-ai como un LoRA de rango 32 con alpha 32 y 26,4M de parámetros, y publicó solo el resultado fusionado en BF16. No se dispone de información sobre el dataset, el número de tokens, la composición de los datos ni si hubo RLHF o DPO. La innovación destacable de este repositorio es metodológica: la recuperación limpia del adaptador mediante SVD aprovechando la linealidad de la fusión, lo que permite reutilizar el fine-tune sobre cualquier cuantización GGUF del base.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base MiniCPM5-15B-A2.5B, con el sesgo de estilo introducido por el fine-tune CTRL.
- Soporte de tool calling y function calling: el ejemplo del autor usa `--jinja`, lo que habilita el uso de plantillas de chat con herramientas en llama.cpp.
- Capacidad de agentes y razonamiento multi-paso: depende del modelo base; el adaptador no añade ni elimina esta capacidad.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Visión y audio: no disponibles; el pipeline declarado es text-generation.
- Compatibilidad con transformer en bucle: el autor indica que se apila con adaptadores `.loopbin`.

## Casos de uso

- Despliegue del fine-tune CTRL en llama.cpp sin checkpoint fusionado: aplicar el adaptador con `--lora` sobre una cuantización Q5_K_M del base permite reproducir el comportamiento del fine-tune en hardware de consumo, evitando almacenar el modelo completo en BF16.
- Servicio de chat con contexto largo: el ejemplo del autor configura `-c 262144`, adecuado para conversaciones multi-turno extensas, análisis de documentos largos o resúmenes de repositorios completos.
- Integración en pipelines con tool calling: gracias a `--jinja` y a las capacidades del base, se puede usar como motor de agentes que invocan funciones en flujos de automatización.
- Evaluación comparativa de fine-tunes: al ser un adaptador ligero de 54 MiB, permite alternar entre el base y la variante CTRL en el mismo servidor llama.cpp para medir el efecto del fine-tune sin duplicar pesos.
- Experimentación con adaptadores apilados: combinarlo con la variante Unbound (que preserva router y embeddings) o con adaptadores `.loopbin` para estudiar interacciones entre modificaciones.
- Distribución de bajo coste: el tamaño reducido del adaptador facilita su versionado y distribución en entornos con ancho de banda limitado, frente a los varios GB de un checkpoint fusionado.
- Prototipado en local con GPU de consumo: el base Q5_K_M más este LoRA cabe en GPUs de 24 GB con `-ngl 99`, lo que permite probar el fine-tune en una RTX 4090.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del modelo base cuantizado. Con Q5_K_M, un MoE de 15B totales requiere aproximadamente 10-12 GB de pesos más overhead de contexto; el adaptador F16 añade unos 54 MiB.
- GPU recomendadas: RTX 4090 (24 GB) para Q5_K_M con contexto moderado; A100 40/80 GB o H100 para contexto completo de 262.144 tokens.
- Cabe en GPU de consumo: sí, en RTX 4090 y potencialmente en GPUs de 16 GB con cuantizaciones más agresivas y contexto reducido.
- Opciones de despliegue: llama.cpp (requiere soporte `minicpm5_moe`, PR #32644 o superior); `llama-server` con `--lora`, `-ngl 99`, `--jinja`, `--temp 1.0 --top-p 0.95`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| CTRL-15B-A2.5B-LoRA-GGUF (este) | 28,26M (adaptador) sobre base 15B/2,5B activos | 262.144 (config. ejemplo) | GGUF LoRA F16 | Apache-2.0 | Requiere base MiniCPM5-15B-A2.5B en llama.cpp |
| expedient-ai/CTRL-15B-A2.5B | 15B (2,5B activos) | no disponible | BF16 fusionado | Apache-2.0 | Checkpoint completo; no requiere aplicar LoRA |
| openbmb/MiniCPM5-15B-A2.5B | 15B (2,5B activos) | no disponible | safetensors | Apache-2.0 | Modelo base sin el fine-tune CTRL |
| nokeepai/MiniCPM5-15B-A2.5B-Unbound-GGUF | 15B (2,5B activos) | no disponible | GGUF | no disponible | Variante que preserva router y embeddings; compatible con este adaptador |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base MiniCPM5-15B-A2.5B en formato GGUF y una versión de llama.cpp con soporte `minicpm5_moe` (PR #32644 o superior); versiones anteriores fallarán al cargarlo.
- La reconstrucción por SVD de rango 32 asume que la fusión fue estrictamente lineal y que el resto de pesos no cambió; cualquier discrepancia respecto al checkpoint original no está documentada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria publicada.
- No hay información sobre sesgos, riesgo de alucinación ni evaluación de seguridad del fine-tune CTRL.
- Idiomas soportados no documentados; el comportamiento multilingüe depende del base y no está verificado para esta variante.
- El contexto de 262.144 tokens del ejemplo exige VRAM considerable; en GPUs de consumo habrá que reducirlo y verificar la ventana efectiva del base.
- Licencia Apache-2.0 permite uso comercial, pero conviene conservar la atribución a expedient-ai y openbmb según indica el autor.
- El adaptador no modifica router, embeddings ni expertos enrutados, por lo que los cambios de comportamiento se limitan a atención, MLP denso de la capa 0 y expertos compartidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/minicx/CTRL-15B-A2.5B-LoRA-GGUF
- Fine-tune original: https://huggingface.co/expedient-ai/CTRL-15B-A2.5B
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Variante Unbound GGUF: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound-GGUF
- PR de llama.cpp con soporte `minicpm5_moe`: #32644 (referenciado en la model card; no se proporciona URL directa)
