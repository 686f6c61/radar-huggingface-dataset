# banyohavlusu23/Qwen4-35B-A3B-PLE-Q8_0-GGUF

## Resumen

Qwen4-35B-A3B-PLE-Q8_0-GGUF es un artefacto GGUF publicado por el usuario banyohavlusu23 que contiene exclusivamente la tabla de embeddings por capa (Per-Layer Embedding, PLE, también llamada tabla Engram) del modelo Qwen4-35B-A3B de Qwen. No se trata de un modelo completo, sino de un fichero auxiliar de aproximadamente 20,8 GB que se empareja con un backbone GGUF del mismo modelo exportado con la opción `--no-ple` para reconstruir el modelo funcional en `llama-server`.

El fichero se ha generado con `convert_hf_to_gguf.py --ple-only` a partir de los pesos BF16 originales y se ha cuantizado a Q8_0. Su interés es práctico: permite separar la tabla de embeddings (que ocupa una fracción muy grande del total de parámetros y es sensible a la cuantización) del resto de la red, de forma que esta última puede cuantizarse de manera más agresiva sin degradar la calidad de los embeddings.

La relevancia es acotada y experimental: el repositorio registra cero descargas y cero likes en el momento de la consulta, el pipeline no está declarado y la model card es mínima. Debe tratarse como un componente técnico para despliegues concretos con llama.cpp, no como un modelo listo para usar de forma autónoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tabla de embeddings por capa (PLE/Engram) extraída de un transformer MoE (Qwen4-35B-A3B) |
| Parametros totales | 20.480.458.752 (solo la tabla PLE; el modelo base completo no está incluido) |
| Parametros activos | no disponible (el fichero no contiene el backbone MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (único incluido en este repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El fichero no contiene una red neuronal completa, sino un tensor de embeddings por capa (`per_layer_token_embd.weight`) extraído del modelo Qwen4-35B-A3B en BF16 y convertido a GGUF mediante `convert_hf_to_gguf.py --ple-only`. La tabla PLE es un mecanismo por el que cada capa del transformer dispone de su propia proyección de embedding de tokens, en lugar de compartir una única matriz de entrada; esto incrementa de forma notable el recuento de parámetros sin aumentar proporcionalmente el coste computacional por token, ya que la consulta a la tabla es una operación de búsqueda.

El proceso de generación es puramente de conversión y cuantización: no hay entrenamiento, ajuste fino ni RLHF asociados a este repositorio. La cuantización aplicada es Q8_0, de 8 bits por peso con escala por bloque, lo que preserva prácticamente la calidad de los embeddings originales a cambio de un tamaño de unos 20,8 GB. El autor no documenta la composición del dataset de entrenamiento del modelo base ni detalles sobre el proceso de alineación, por lo que esos datos deben consultarse en la model card de Qwen/Qwen4-35B-A3B.

## Capacidades

- Almacenamiento y recuperación de embeddings por capa para el modelo Qwen4-35B-A3B en formato GGUF.
- Emparejamiento con un backbone GGUF exportado con `--no-ple` mediante `llama-server --ple Qwen4-35B-A3B-PLE-Q8_0.gguf`.
- Carga con mmap y offload a CPU, según indica la model card, lo que permite mantener la tabla en memoria del sistema en lugar de VRAM.
- No proporciona por sí mismo generación de texto, razonamiento, código, matemáticas, visión ni tool calling: esas capacidades residen en el backbone con el que se empareja.
- No se documentan capacidades multilingües, modo thinking ni funciones de agente en este repositorio.

## Casos de uso

- Despliegue de Qwen4-35B-A3B en llama.cpp con cuantización mixta: se usa la tabla PLE en Q8_0 junto con un backbone cuantizado a Q4_K_M o similar, de modo que los embeddings conservan precisión mientras el resto de la red reduce su huella.
- Servidores con VRAM limitada: al poder cargar la tabla PLE con mmap desde CPU, se libera memoria de GPU para las capas del backbone y para el KV cache, permitiendo contextos más largos en GPUs de gama alta de consumo.
- Evaluación de la degradación por cuantización: comparar la salida del modelo con la tabla PLE en Q8_0 frente a versiones más agresivas permite aislar cuánto contribuye la tabla de embeddings a la pérdida de calidad.
- Pipelines de CI para validación de artefactos GGUF: el fichero sirve para verificar que el proceso `--ple-only` y el emparejamiento con `--no-ple` producen un modelo funcional antes de publicar un release.
- Distribución modular de pesos: en entornos con ancho de banda limitado, separar la tabla PLE del backbone permite actualizar o re-cuantizar una parte sin volver a descargar los 20,8 GB del otro componente.
- Investigación sobre mecanismos Engram/PLE: disponer de la tabla aislada facilita analizar la estructura de los embeddings por capa, su rango dinámico y su sensibilidad a la cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB si la tabla se carga con mmap en CPU, tal como sugiere la model card; en caso de cargarla íntegramente en GPU, unos 21 GB solo para este fichero, a los que se sumaría el backbone y el KV cache.
- GPU recomendadas: no hay datos específicos para este artefacto. Para el modelo completo emparejado se necesitarían, como referencia orientativa, GPUs con 48 GB o más (A6000, L40S, A100 80 GB) si se busca mantener contexto largo en VRAM; con offload parcial son viables RTX 4090 (24 GB) o RTX 3090.
- GPU de consumo: el fichero aislado no requiere GPU; el modelo completo emparejado probablemente no cabe íntegramente en una GPU de consumo y requerirá offload.
- Opciones de despliegue: llama.cpp y llama-server son los únicos soportados explícitamente por la model card, mediante la opción `--ple`. No se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-PLE-Q8_0-GGUF (este repo) | 20,48 B (solo tabla PLE) | no disponible | GGUF Q8_0 | apache-2.0 | Artefacto auxiliar, requiere backbone `--no-ple` |
| Qwen/Qwen4-35B-A3B (modelo base) | no disponible en la informacion | no disponible | safetensors/BF16 | apache-2.0 | Modelo completo MoE, incluye la tabla PLE integrada |
| Backbone GGUF `--no-ple` de Qwen4-35B-A3B | no disponible | no disponible | GGUF | apache-2.0 | Complementario a este fichero; sin él no es funcional |

No se dispone de datos de benchmarks ni de otros artefactos PLE comparables en la información proporcionada.

## Limitaciones y advertencias

- El fichero no es un modelo autónomo: sin un backbone GGUF `--no-ple` del mismo modelo base no genera ninguna salida.
- La model card no documenta sesgos, tasas de alucinación ni comportamiento multilingüe; esas advertencias deben tomarse de la documentación del modelo base Qwen4-35B-A3B.
- El repositorio tiene cero descargas y cero likes, y fue creado y actualizado con dos minutos de diferencia, lo que sugiere que no ha pasado por validación comunitaria.
- No se declaran parámetros de pipeline ni idiomas, y la información sobre contexto y cuantizaciones alternativas es inexistente.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar que el modelo base Qwen4-35B-A3B mantiene la misma licencia y condiciones antes de desplegarlo en producción.
- El emparejamiento entre tabla PLE y backbone debe realizarse con la misma revisión del modelo base; mezclar revisiones distintas puede producir errores de carga o resultados incorrectos.
- El uso de mmap para la tabla PLE depende del sistema operativo y de la memoria RAM disponible; en máquinas con poca RAM el rendimiento puede degradarse notablemente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-PLE-Q8_0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Script de conversión citado en la model card: `convert_hf_to_gguf.py` (incluido en el repositorio de llama.cpp, https://github.com/ggerganov/llama.cpp)
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
