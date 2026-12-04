# Chungulus/Qwen4-35B-A3B-Uncensored-Q6_K-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Q6_K-GGUF es una cuantizacion en formato GGUF de tipo Q6_K del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario Chungulus. Se trata de una variante multimodal (pipeline image-text-to-text) de la familia Qwen4 con arquitectura de mezcla de expertos (MoE), que segun la nomenclatura "35B-A3B" indica aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token. El modelo base ha sido modificado para eliminar los mecanismos de rechazo (uncensored), lo que afecta directamente a su comportamiento en produccion.

La relevancia de esta publicacion es practica: ofrece el modelo en un formato listo para llama.cpp con pesos Q6_K, un archivo separado para el embedding n-gram original de Qwen4 (en Q8_0) y un proyector multimodal (mmproj) en F16 para entrada de imagenes. El repositorio ocupa 51,5 GB y esta dividido en cinco shards. La licencia declarada es Apache 2.0.

No obstante, conviene senalar que el repositorio registra cero descargas y cero likes en el momento de la consulta, y que los datos de parametros reales en safetensors (20.480.458.752) no coinciden con la denominacion "35B" del nombre del modelo, lo que sugiere que la cifra de parametros totales debe tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun nomenclatura A3B; detalles no disponibles |
| Parametros totales | 20.480.458.752 (dato real en safetensors); el nombre indica 35B, discrepancia no aclarada |
| Parametros activos | Aproximadamente 3B por token (inferido de "A3B"; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (este repo); el modelo base admite otras, no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (5 shards) + embedding n-gram en Q8_0 + mmproj F16 |

## Arquitectura y entrenamiento

El modelo base es una variante de Qwen4 con arquitectura MoE, segun la convencion de nombres "35B-A3B" (parametros totales y activos). La model card de esta cuantizacion no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documenta la innovacion tecnica del modelo base mas alla de la mencion al "embedding n-gram original de Qwen4", que se almacena en un archivo independiente (ple-Qwen4-35B-A3B-Uncensored-Q8_0.gguf) para permitir su colocacion separada en disco.

La cuantizacion se genero directamente con llama.cpp a partir del modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored, y el autor afirma haber verificado todas las codificaciones de tensores, la estructura de archivos y los digests SHA-256 subidos. El modelo incorpora un proyector multimodal (mmproj) en F16 para el procesamiento de imagenes, lo que confirma capacidades de vision. No hay mas informacion tecnica disponible en la documentacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento (hereda las capacidades del Qwen4 base, no detalladas).
- Procesamiento de imagen y texto (pipeline image-text-to-text), mediante el archivo mmproj F16.
- Modo de razonamiento configurable: el ejemplo de la model card usa `--reasoning off`, lo que implica la existencia de un modo de razonamiento activable.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles.
- Comportamiento "uncensored": el modelo base ha sido modificado para reducir o eliminar los rechazos, lo que constituye una caracteristica diferencial pero tambien un riesgo.

## Casos de uso

- Investigacion sobre alineacion y censura: el modelo permite estudiar como se comporta una variante sin mecanismos de rechazo frente a la version original, comparando respuestas en tareas sensibles dentro de un entorno controlado.
- Procesamiento de documentos con imagenes: gracias al proyector multimodal, puede extraer informacion de capturas, diagramas o formularios combinando entrada visual y textual en un solo pipeline con llama.cpp.
- Despliegue local en estaciones de trabajo: el formato GGUF con cuantizacion Q6_K permite ejecutar el modelo en hardware de consumo o servidores sin GPU de datacenter, mediante llama-cli o llama-server.
- Prototipado rapido de asistentes conversacionales: la integracion directa con llama.cpp y el modo de razonamiento conmutable facilitan experimentar con distintos modos de respuesta.
- Analisis de contenido sin restricciones editoriales: util para tareas de generacion creativa o analisis de textos donde los filtros de seguridad del modelo original interfieren con el flujo de trabajo.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad de Q6_K frente a otros niveles de cuantizacion del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 51,5 GB en total, incluyendo los cinco shards Q6_K, el embedding n-gram Q8_0 y el mmproj F16; la VRAM necesaria para inferencia completa ronda los 30-40 GB segun el reparto de pesos, aunque no se dispone de cifras oficiales.
- GPU recomendadas: A100 40/80 GB, H100, o configuraciones multi-GPU en consumer (2x RTX 4090 de 24 GB). No confirmado por el autor.
- Cabe en consumer GPU: probablemente no en una sola GPU de 24 GB por el tamano del repo; si en configuraciones con dos o mas GPU o mediante offloading a RAM con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) segun la model card; vLLM, TGI u Ollama no estan confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Q6_K-GGUF (este) | 20,48B reales en safetensors | no disponible | Apache 2.0 | GGUF | Variante uncensored, multimodal |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 20,48B reales | no disponible | Apache 2.0 | safetensors | Modelo fuente sin cuantizar |
| Otras cuantizaciones de Qwen4-35B-A3B | ~35B nominales | no disponible | Apache 2.0 | GGUF / otros | No disponibles en la informacion |

La comparativa con alternativas de la misma categoria no puede completarse con los datos proporcionados; no se dispone de informacion sobre otros modelos Qwen4 cuantizados ni sobre variantes uncensored comparables.

## Limitaciones y advertencias

- El modelo es "uncensored": se ha modificado para reducir los rechazos, lo que aumenta el riesgo de generar contenido danino, ilegal o sesgado; no es apto para produccion sin filtros adicionales.
- Riesgo elevado de alucinacion, comun en modelos sin alineacion estricta y agravado por la ausencia de mecanismos de rechazo.
- Discrepancia entre el nombre "35B" y los parametros reales en safetensors (20,48B); conviene verificar el modelo base antes de confiar en las cifras nominales.
- No hay informacion sobre idiomas soportados, contexto maximo ni calidad multilingue.
- Cero descargas y cero likes: sin validacion de la comunidad, lo que reduce la confianza en la calidad de la cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero el caracter uncensored puede incumplir politicas de plataformas o normativas locales; el usuario asume la responsabilidad legal.
- El autor no documenta el proceso de cuantizacion mas alla de la verificacion de digests; no hay benchmarks que confirmen la fidelidad respecto al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-Q6_K-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Commit del modelo base referenciado: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/5b438b32b6332ddaafd8ce9a61ff52c86c2dfcff
- llama.cpp: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
