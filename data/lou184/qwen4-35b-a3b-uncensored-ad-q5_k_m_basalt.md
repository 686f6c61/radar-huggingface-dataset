# Lou184/Qwen4-35B-A3B-Uncensored-AD-Q5_K_M_basalt

## Resumen

`Lou184/Qwen4-35B-A3B-Uncensored-AD-Q5_K_M_basalt` es un repositorio de pesos publicado en Hugging Face por el usuario Lou184 el 16 de diciembre de 2026. Por el identificador se deduce que se trata de una cuantizacion en formato Q5_K_M (5 bits, esquema K-quants) de un modelo denominado Qwen4-35B-A3B, con las etiquetas "Uncensored", "AD" y "basalt" que sugieren un ajuste o ablacion orientada a eliminar rechazos de contenido y una variante de cuantizacion concreta.

El modelo base aparente, Qwen4-35B-A3B, corresponderia a la familia Qwen de Alibaba, con 35.000 millones de parametros totales y 3.000 millones activos, lo que encaja con una arquitectura de mezcla de expertos (MoE). Sin embargo, el repositorio no incluye model card descriptiva, pipeline declarado ni idiomas soportados, y no se ha publicado informacion tecnica adicional en la fuente consultada.

La relevancia de este repositorio es limitada y debe interpretarse con cautela: registra cero descargas y cero likes en el momento de la consulta, no aporta documentacion sobre el proceso de cuantizacion ni sobre el ajuste "uncensored", y no incluye resultados de evaluacion. Se trata, por tanto, de un artefacto de pesos sin validacion publica asociada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el identificador sugiere MoE, no confirmado en la fuente) |
| Parametros totales | 35B (inferido del identificador; no confirmado en la fuente) |
| Parametros activos | 3B (inferido del identificador "A3B"; no confirmado en la fuente) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q5_K_M (segun el identificador del repositorio) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (Q5_K_M corresponde tipicamente a GGUF, no confirmado) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card del repositorio, que se limita a la linea de licencia `apache-2.0`. El identificador "35B-A3B" sugiere un modelo de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, patron habitual en la familia Qwen MoE, pero no hay confirmacion documental en la fuente consultada.

Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens, el uso de RLHF o DPO, ni sobre el procedimiento seguido para el ajuste "Uncensored-AD". La cuantizacion Q5_K_M es un esquema de cuantizacion de 5 bits con cuantizacion mixta por bloques, habitual en el ecosistema llama.cpp/GGUF, pero el repositorio no especifica la herramienta empleada ni los parametros exactos.

## Capacidades

- No se ha documentado ninguna capacidad en la informacion disponible.
- No hay confirmacion de soporte de tool calling, function calling ni modo agente.
- No hay confirmacion de capacidades multilingues ni de modo de razonamiento extendido (etiquetas think).
- No hay confirmacion de capacidades de vision, audio u otras modalidades.
- El etiquetado "Uncensored" sugiere un ajuste para reducir rechazos de contenido, pero no se documenta el alcance ni el metodo.

## Casos de uso

- Evaluacion de cuantizaciones Q5_K_M: el repositorio puede servir para medir la perdida de calidad de una cuantizacion de 5 bits frente a los pesos originales en tareas de generacion de texto, siempre que se disponga del modelo base para comparar.
- Inferencia local en equipos con VRAM limitada: una cuantizacion de 5 bits de un modelo de 35B totales reduce el espacio de pesos respecto a FP16, lo que permite probar despliegues en GPU de consumo alta o en configuraciones con offload a CPU mediante llama.cpp.
- Experimentacion con ajustes "uncensored": util para investigadores que estudian el efecto de ablaciones de seguridad sobre el comportamiento del modelo, comparando respuestas frente a la version alineada.
- Pruebas de reproducibilidad de cuantizaciones: como artefacto de referencia para verificar que una cuantizacion Q5_K_M concreta produce salidas consistentes en un pipeline dado.
- Banco de pruebas de infraestructura de serving: para validar el arranque y el rendimiento de un servidor de inferencia (llama.cpp, Ollama u otros) con un modelo MoE de este tamano antes de pasar a produccion.
- Analisis de riesgos en entornos controlados: para documentar que tipo de contenido se genera con un modelo sin filtros y disenar mitigaciones en la capa de aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la fuente. Como referencia orientativa, una cuantizacion de 5 bits de un modelo de 35B totales ocupa del orden de 22-25 GB solo en pesos, a lo que hay que sumar la cache KV y el overhead del runtime; esta cifra es una estimacion general y no un dato del repositorio.
- GPU recomendadas: no disponible. Por el volumen de pesos, cabria esperar GPU de 24 GB o mas con offload parcial, o GPU de 40-80 GB (A100, H100) para inferencia completa en GPU.
- GPU de consumo: no confirmado. Un modelo de este tamano en Q5_K_M no cabe integramente en GPU de 16 GB sin offload a CPU.
- Opciones de despliegue: no disponibles en la fuente. Si los pesos son GGUF, serian compatibles con llama.cpp, Ollama y servidores basados en llama.cpp; no hay confirmacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos verificables del modelo base ni de sus alternativas en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lou184/Qwen4-35B-A3B-Uncensored-AD-Q5_K_M_basalt | 35B totales / 3B activos (inferido) | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card solo contiene la licencia, sin descripcion de arquitectura, datos de entrenamiento ni evaluacion.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni de validacion por parte de la comunidad.
- El ajuste "Uncensored" implica un riesgo elevado de generar contenido inapropiado o danoso; no se documenta ningun mecanismo de mitigacion.
- Riesgo de alucinacion: no evaluado, sin datos de benchmarks que permitan estimarlo.
- La cuantizacion Q5_K_M introduce perdida de precision respecto a los pesos originales; no se documenta la magnitud de esa perdida.
- La licencia Apache 2.0 permite uso comercial, pero se aplica al artefacto publicado y no necesariamente a los pesos originales del modelo base, cuya licencia no se detalla en la fuente.
- No se especifican idiomas soportados, por lo que el rendimiento en castellano es desconocido.
- El identificador del modelo ("Qwen4") no se corresponde con ninguna familia publicada y verificada en la informacion disponible; conviene tratar la procedencia del modelo base como no confirmada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lou184/Qwen4-35B-A3B-Uncensored-AD-Q5_K_M_basalt
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
