# jerrywangTT/DeepSeek-V4.1-Flash-1017-GPTQ-BFP4-experts

## Resumen

DeepSeek-V4.1-Flash-1017-GPTQ-BFP4-experts es un artefacto de pesos cuantizados publicado por el usuario jerrywangTT en Hugging Face. No se trata de un modelo completo listo para usar, sino de un subconjunto de pesos: concretamente los pesos de los expertos enrutados (routed experts) de las 40 capas de un modelo denominado DeepSeek-V4.1-Flash-1017, cuantizados mediante GPTQ sobre la rejilla numérica BFP4 propia de los aceleradores Tenstorrent.

La publicación está orientada a la ejecución del modelo sobre hardware Tenstorrent (familia de aceleradores con arquitectura propia), dentro del ecosistema tt-metal, la pila de software de código abierto de dicha compañía. El autor indica que los pesos se ajustaron usando hessianos extraídos de las propias entradas MoE del chip, en 20 ejecuciones de prefill de 4096 tokens, y que el resultado reduce el error de salida frente al redondeo BFP4 simple.

El interés de esta ficha es limitado para el desarrollador convencional: el repositorio no incluye pesos completos, tokenizador, configuración de inferencia ni model card funcional, y su uso requiere el runner de prefill de V4.1 en una rama concreta de tt-metal. Los datos disponibles sobre el modelo base (arquitectura, contexto, licencia, idiomas) no están publicados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con expertos enrutados; arquitectura completa no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ sobre rejilla BFP4 (16 salidas comparten un exponente, 3 bits de mantisa); almacenamiento `jw_gptq_store` con codigos int4 por proyeccion, exponentes por cada 16 y bits de mantisa |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `layer_L.pt` (formato propietario `jw_gptq_store`), layout desplegado sin gamma de ffn_norm plegada; no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente los pesos de los expertos enrutados (w1, w2 y w3) de las 384 expertos, divididos en dos directorios: `layers_00-19` para las 20 capas del codificador y `layers_20-39` para las 20 capas del decodificador. La cuantización se realizó con GPTQ, ajustando los pesos a la rejilla BFP4 de Tenstorrent, en la que cada grupo de 16 salidas comparte un exponente y dispone de 3 bits de mantisa.

El proceso de calibración utilizó hessianos obtenidos de las entradas MoE reales del chip, recogidas en 20 ejecuciones de prefill de 4096 tokens. Según el autor, el error de salida en datos retenidos frente al redondeo BFP4 simple se reduce un 74 % en las proyecciones gate y up, y un 83 % en la proyección down, medido en 19 de las capas 0-19. La deriva de generación respecto al modelo exacto, medida como divergencia KL sobre las 40 capas, pasa de 0,068 a 0,042. No se dispone de información sobre el entrenamiento del modelo base ni sobre el número de tokens, composición del dataset o técnicas de alineación.

## Capacidades

- No se pueden verificar capacidades funcionales del modelo base a partir de la información disponible.
- El artefacto publicado solo contiene pesos de expertos enrutados, por lo que por sí solo no permite ejecutar inferencia.
- El formato está pensado para el runner de prefill de V4.1 en la rama `jerrywang/dsv41p_1017_prefill_opt` de tt-metal.
- Soporte de tool calling, agentes, multilingüismo o modos de razonamiento: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Evaluación de cuantización GPTQ sobre rejilla BFP4: el repositorio sirve para reproducir y comparar la metodología de ajuste de hessianos descrita por el autor en hardware Tenstorrent.
- Investigación en aceleradores Tenstorrent: permite probar el runner de prefill de V4.1 con pesos cuantizados en tt-metal y medir deriva KL frente al modelo exacto.
- Reproducción de resultados: el autor documenta el procedimiento de reconstrucción en la sección 3f de `models/demos/deepseek_v3_d_p/tools/jw_prefill_opt/README.md`, lo que facilita replicar las métricas publicadas.
- Estudio de formatos de almacenamiento: el formato `jw_gptq_store` con códigos int4, exponentes compartidos por 16 y bits de mantisa es útil para quienes diseñan esquemas de compresión para aceleradores con rejillas numéricas no estándar.
- Benchmarking de precisión numérica: comparar el error de salida del ajuste GPTQ-BFP4 frente al redondeo directo en las proyecciones gate, up y down de un MoE de 384 expertos.
- Integración en pipelines de investigación de tt-metal: validar la carga de las 40 capas mediante las variables de entorno `V41_PREFILL_GPTQ_STORE` para las capas 0-19 y su equivalente para las 20-39.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Reduccion de error en datos retenidos (gate, up), capas 0-19 | 74 % menos frente a redondeo BFP4 simple |
| Reduccion de error en datos retenidos (down), capas 0-19 | 83 % menos frente a redondeo BFP4 simple |
| Deriva de generacion (KL) frente al modelo exacto, 40 capas, antes | 0,068 |
| Deriva de generacion (KL) frente al modelo exacto, 40 capas, despues | 0,042 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El artefacto está diseñado para aceleradores Tenstorrent, no para GPU convencionales.
- VRAM estimada para inferencia: no disponible; el repositorio ocupa 305,8 GB y contiene solo los pesos de los expertos enrutados.
- GPU recomendadas: no aplicable; el formato `jw_gptq_store` y la rejilla BFP4 son específicos de Tenstorrent.
- Compatibilidad con GPU de consumo: no disponible; no se documenta soporte para llama.cpp, Ollama, vLLM ni TGI.
- Opciones de despliegue: tt-metal, rama `jerrywang/dsv41p_1017_prefill_opt`, con el runner de prefill de V4.1 y la variable de entorno `V41_PREFILL_GPTQ_STORE`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-GPTQ-BFP4-experts | no disponible | no disponible | GPTQ sobre BFP4 | no disponible | Pesos parciales (expertos enrutados) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo ejecutable de forma autónoma: faltan pesos de atención, capas densas, embeddings, tokenizador y configuración.
- La licencia no está publicada, por lo que no se puede confirmar el uso comercial ni la redistribución.
- El formato de pesos es propietario (`jw_gptq_store`) y depende de una rama concreta de tt-metal, lo que limita la portabilidad.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas del modelo base.
- La cuantización BFP4 con 3 bits de mantisa introduce una pérdida de precisión medible (deriva KL de 0,042 frente al modelo exacto), que puede afectar a tareas sensibles a la fidelidad numérica.
- El repositorio no tiene descargas ni likes y fue creado y actualizado el mismo día, lo que sugiere que no ha pasado por una validación comunitaria.
- No se proporcionan garantías de reproducibilidad más allá de la documentación del autor en tt-metal.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jerrywangTT/DeepSeek-V4.1-Flash-1017-GPTQ-BFP4-experts
- Rama de tt-metal con el código y los resultados: `jerrywang/dsv41p_1017_prefill_opt`
- Documentación de reconstrucción: `models/demos/deepseek_v3_d_p/tools/jw_prefill_opt/README.md`, sección 3f (dentro del repositorio tt-metal)
