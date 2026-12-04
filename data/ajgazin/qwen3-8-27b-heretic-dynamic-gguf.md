# ajgazin/Qwen3.8-27B-Heretic-Dynamic-GGUF

## Resumen

Qwen3.8-27B-Heretic-Dynamic-GGUF es una coleccion de cuantizaciones GGUF dinamicas del modelo Qwen3.8-27B de 27.320 millones de parametros, en su variante "abliterated" (sin censura) generada por el usuario llmfan46 mediante la tecnica Heretic MPOA (Magnitude-Preserving Orthogonal Ablation). El autor de este repositorio, ajgazin, aplica sobre ese BF16 abliterado la receta de cuantizacion dinamica por tensor de Unsloth (Dynamic v3.0) junto con su importance matrix, algo que los quants estaticos del repositorio fuente no incorporan. El resultado son ficheros mas pequenos y con menor divergencia KL que un K-quant estatico equivalente.

El modelo base es un transformer denso de Qwen con 27.320.697.856 parametros, capacidades nativas de vision-lenguaje (proyector visual separado en `mmproj-BF16.gguf`) y 15 tensores MTP (Multi-Token Prediction) preservados intactos tras la abliteracion. Se distribuye en cuatro tamanos (UD-Q4_K_XL, UD-Q5_K_M, UD-Q6_K_XL y UD-Q8_K_XL) bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en que combina tres elementos poco frecuentes juntos: un modelo de 27B con vision, una eliminacion de censura que preserva el entrenamiento original (MTP incluido) y una cuantizacion dinamica medida objetivamente mediante divergencia KL. Para desarrolladores que necesitan un modelo local sin filtros de rechazo y con calidad cercana al BF16 en hardware de consumo, es una opcion concreta y verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.8) con vision-lenguaje nativo y 15 tensores MTP |
| Parametros totales | 27.320.697.856 (27,32B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (los ejemplos de uso emplean `-c 8192`) |
| Tipos de cuantizacion | UD-Q4_K_XL, UD-Q5_K_M, UD-Q6_K_XL, UD-Q8_K_XL (dinamicas por tensor, con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector visual en `mmproj-BF16.gguf` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.8-27B: un transformer denso de 27,32B parametros con capacidad nativa de vision-lenguaje, donde el codificador visual reside en un fichero separado (`mmproj-BF16.gguf`, 0,9 GiB) que se carga solo cuando se necesita entrada de imagen o video. El modelo conserva los 15 tensores MTP (Multi-Token Prediction) del entrenamiento original, lo que permite decodificacion especulativa multi-token; la abliteracion Heretic no los elimina. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF/DPO del modelo original.

La innovacion de este repositorio es puramente de cuantizacion. Sobre el BF16 abliterado de llmfan46 (Heretic v2.0.0.dev0, variante de Magnitude-Preserving Orthogonal Ablation) se aplica `llama-quantize --allow-requantize` con el `imatrix_unsloth.gguf` publicado por Unsloth y un `--tensor-type-file` por tensor generado a partir del GGUF de Unsloth del modelo original. Cada tamano verifica que su distribucion de tipos de tensor es identica a la de su equivalente Unsloth (866/866 tensores, 0 discrepancias). La matriz de importancia se calibro sobre el modelo original no abliterado, asumiendo que sigue siendo un proxy valido dada la cercania entre ambos, la misma suposicion que emplean otros quants dinamicos abliterados.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de 8192 tokens o superior (el limite exacto no esta documentado en la informacion disponible).
- Razonamiento y modo "thinking" con parametros de muestreo recomendados por Qwen3.8: temperature 1.0, top_p 0.95, top_k 20, min_p 0.0.
- Entrada de imagen y video mediante el proyector visual `mmproj-BF16.gguf` cargado con `llama-mtmd-cli`.
- Decodificacion multi-token (MTP) gracias a los 15 tensores preservados, con potencial de aceleracion en inferencia especulativa.
- Comportamiento sin censura (abliterated): el modelo no aplica los rechazos tipicos del ajuste original ante contenido sensible.
- Generacion de codigo y matematicas: presumible por la familia Qwen3.8, aunque no se aportan benchmarks especificos en la informacion disponible.
- Soporte de tool calling y function calling: no confirmado explicitamente en la model card; tratarlo como no disponible hasta verificacion.

## Casos de uso

- Asistente conversacional local sin filtros: desplegado con llama.cpp u Ollama en una estacion de trabajo con GPU de 24 GB, usando UD-Q4_K_XL (16,4 GiB) y contexto amplio para dialogos multi-turno donde el modelo original rechazaria peticiones.
- Analisis de imagenes y documentos escaneados: cargando `mmproj-BF16.gguf` con `llama-mtmd-cli`, el modelo procesa capturas, diagramas o fotogramas de video junto a instrucciones de texto, util para extraccion de informacion en pipelines internos.
- Generacion de codigo en entornos de desarrollo: con UD-Q5_K_M (18,4 GiB) en una RTX 4090, integrado como backend local de un IDE o agente de refactorizacion, sin dependencia de APIs externas ni coste por token.
- Investigacion sobre alineacion y abliteracion: el repositorio documenta la metodologia de cuantizacion y las metricas KLD, lo que permite reproducir el proceso y estudiar el impacto de la abliteracion frente a la cuantizacion de forma aislada.
- Escritura creativa y roleplay sin restricciones tematicas: el modelo mantiene la coherencia de Qwen3.8 pero sin los rechazos del ajuste original, adecuado para ficcion adulta o narrativa que el modelo base bloquearia.
- Prototipado de agentes con decodificacion especulativa: los tensores MTP permiten experimentar con generacion multi-token en llama.cpp para reducir latencia en tareas de razonamiento de varios pasos.
- Despliegue en hardware de consumo con 32 GB: UD-Q6_K_XL (23,6 GiB) cabe en GPUs de 32 GB o en configuraciones con offload parcial, ofreciendo calidad cercana al BF16 para uso personal o de pequeno equipo.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K). Si aporta una medicion de divergencia KL frente a una referencia Unsloth Q8_0 no abliterada (wikitext-2 test, `-c 8192`, KV en f16):

| Quant Q5 del modelo Heretic | KLD media | KLD mediana | KLD percentil 99 | Same top-1 | Tamano |
|---|---|---|---|---|---|
| Este repo (Unsloth dinamico) | 0,070421 | 0,008692 | 0,898 | 92,327 % | 18,4 GiB |
| Q5_K_M estatico (repo fuente) | 0,076442 | 0,010440 | 0,985 | 91,886 % | 18,7 GiB |

Como referencia, el Q5 dinamico de Unsloth del modelo original no abliterado obtiene 0,021978 de KLD media y 96,933 % de same top-1 frente a la misma base; la diferencia restante corresponde a la abliteracion intencionada, no a la cuantizacion. El suelo de autocontrol del metodo es KLD media 0,000000 y top-1 99,994 %.

## Requisitos de hardware

- VRAM estimada para inferencia: UD-Q4_K_XL 16,4 GiB (cabe en 24 GB con contexto amplio); UD-Q5_K_M 18,4 GiB; UD-Q6_K_XL 23,6 GiB (ideal para 32 GB); UD-Q8_K_XL 29,3 GiB (requiere mas de 32 GB o offload parcial). El proyector visual anade 0,9 GiB si se usa vision.
- GPU recomendadas: RTX 4090 (24 GB) para Q4 y Q5; A100 40 GB, H100 o RTX 5090 para Q6 y Q8; GPUs de 32 GB para Q6.
- Cabe en GPU de consumo: si, desde una RTX 3090/4090 de 24 GB con Q4_K_XL, o GPUs de 16 GB con cuantizaciones mas agresivas no incluidas en este repositorio.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli` para vision), Ollama y cualquier runtime compatible con GGUF; el repo esta marcado como `endpoints_compatible`.
- Latencia y throughput: no disponibles. La presencia de tensores MTP sugiere margen de aceleracion mediante decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-Heretic-Dynamic (este) | 27,32B | no disponible | Si (mmproj) | Apache-2.0 | GGUF dinamico | Abliterado, MTP preservado, KLD medida |
| Qwen3.8-27B original (Qwen) | 27,32B | no disponible | Si | Apache-2.0 | safetensors, GGUF | Con censura, sin abliteracion |
| Qwen3.8-27B-Ultra-Uncensored-Heretic (llmfan46) | 27,32B | no disponible | Si | Apache-2.0 | BF16, GGUF estatico | Fuente de la abliteracion; quants K estaticos |
| Qwen3.8-27B Unsloth Dynamic (original) | 27,32B | no disponible | Si | Apache-2.0 | GGUF dinamico | Sin abliterar; KLD media 0,021978 en Q5 |

No se dispone de datos de benchmarks comparativos de tareas entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos de seguridad: el modelo puede generar contenido sensible, ofensivo o danino sin filtro. No es adecuado para aplicaciones de cara al publico sin moderacion externa.
- La matriz de importancia se calibro sobre el modelo original no abliterado; aunque el autor lo justifica, es una aproximacion y no una calibracion exacta sobre los pesos finales.
- Riesgo de alucinacion inherente a los modelos de 27B, no cuantificado en la model card.
- No se documentan los idiomas soportados; el soporte multilingue debe validarse empiricamente antes de usarlo en produccion.
- La longitud de contexto no esta especificada; los ejemplos usan 8192 tokens, pero el maximo real del modelo base no se confirma.
- Los quants Q4 y Q5 introducen perdida medible (KLD media 0,070 en Q5); para tareas de alta precision conviene Q6 o Q8.
- El repositorio pesa 95 GB y las descargas parciales requieren seleccionar el fichero concreto; el proyector visual es opcional pero necesario para vision.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad legal sobre el contenido generado sin censura recae en el desplegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ajgazin/Qwen3.8-27B-Heretic-Dynamic-GGUF
- Modelo base abliterado: https://huggingface.co/llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de Unsloth (receta de cuantizacion dinamica e imatrix): no disponible en la informacion proporcionada
- Paper de Heretic (Magnitude-Preserving Orthogonal Ablation): no disponible en la informacion proporcionada
- Documentacion de llama.cpp: no disponible en la informacion proporcionada
