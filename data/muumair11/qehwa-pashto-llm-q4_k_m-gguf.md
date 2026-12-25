# muumair11/Qehwa-Pashto-LLM-Q4_K_M-GGUF

## Resumen

Qehwa-Pashto-LLM-Q4_K_M-GGUF es una cuantizacion en formato GGUF del modelo Qehwa Pashto LLM, un modelo de generacion de texto afinado para responder en pashto (ps) a instrucciones formuladas en pashto o en ingles. El modelo original fue desarrollado por Junaid Aslam (junaid008) a partir de Qwen2.5-7B, y esta version comunitaria ha sido convertida y cuantizada por muumair11 para su uso en inferencia local con llama.cpp.

El artefacto contiene 7.615.616.512 parametros (segun los metadatos del Hub), 339 tensores y 28 bloques transformer, en un unico fichero GGUF de 4.683.077.344 bytes. La cuantizacion utilizada es Q4_K_M, generada con llama.cpp b13712; no se realizo entrenamiento adicional durante la conversion.

Su relevancia radica en que ofrece un modelo de 7B especializado en pashto, un idioma con escasa representacion en modelos abiertos, en un formato ligero (Q4_K_M) ejecutable en hardware de consumo y con licencia Apache 2.0, lo que facilita su adopcion en entornos de investigacion y desarrollo sin infraestructura dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen2.5-7B; 28 bloques transformer, 339 tensores) |
| Parametros totales | 7.615.616.512 (segun metadatos del Hub) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | ps (pashto), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico de 4.683.077.344 bytes) |

Datos adicionales: SHA-256 del fichero `72e181017e10a4b0362f6c6dce43b2f76de571c78510ae1e5170a6dde8441ee7`; tamano del repositorio 4,7 GB; modelo base `junaid008/qehwa-pashto-llm`; revision fuente `2b01ac62e1bc02cd52ba5db35d0657a6c5f12a08`.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer de Qwen2.5-7B, con 28 bloques transformer y 339 tensores en el fichero exportado. El modelo base Qehwa Pashto LLM fue desarrollado por Junaid Aslam con el objetivo de aceptar instrucciones en pashto o ingles y responder en pashto, empleando un formato de prompt de tipo instruccion con secciones `### Instruction:` y `### Response:`.

Esta version concreta no ha sido reentrenada: muumair11 convirtio la revision fuente a GGUF en BF16 y posteriormente la cuantizo a Q4_K_M con llama.cpp b13712. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas en la informacion proporcionada.

## Capacidades

- Generacion de texto en pashto a partir de instrucciones en pashto o en ingles.
- Seguimiento de instrucciones en formato prompt de tipo instruccion (`### Instruction:` / `### Response:`).
- Capacidad multilingue limitada al par ps/en: entrada en ambos idiomas, respuesta orientada al pashto.
- Inferencia local mediante llama.cpp en formato GGUF cuantizado Q4_K_M.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento (etiquetas think) en la informacion disponible.

## Casos de uso

- Atencion al cliente en pashto: el modelo puede mantener conversaciones en las que el cliente escribe en pashto o en ingles y recibe respuesta en pashto, aprovechando el formato instruccional documentado en la model card.
- Traduccion y redaccion asistida por desarrolladores: util para generar respuestas en pashto a partir de instrucciones en ingles, por ejemplo para documentacion tecnica o mensajes de producto dirigidos a usuarios pashtunoparlantes.
- Prototipado de asistentes en investigacion linguistica: permite experimentar con un modelo de 7B especializado en un idioma de bajos recursos en una estacion de trabajo con GPU de consumo, gracias a la cuantizacion Q4_K_M.
- Integracion en pipelines de inferencia local con llama.cpp: el fichero GGUF unico y el comando `llama-cli` documentado facilitan pruebas reproducibles y despliegues sin conexion a servicios externos.
- Educacion y generacion de material didactico en pashto: el modelo acepta instrucciones como explicar conceptos a principiantes y responde en pashto, util para generar borradores de contenido educativo.
- Evaluacion comparativa de modelos multilingues: sirve como punto de referencia para medir el comportamiento de modelos Qwen2.5-7B afinados en un idioma de bajos recursos frente a versiones genericas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica explicitamente que la fluidez en pashto, la precision tecnica y la velocidad de inferencia de esta version aun no han sido evaluadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el fichero GGUF ocupa 4,68 GB, por lo que la carga de pesos en Q4_K_M requiere aproximadamente esa cifra mas el espacio de la cache KV, que depende del runtime y de la longitud de contexto.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del fichero, encaja en GPU de consumo con al menos ~6-8 GB de VRAM libres, aunque el autor no lo confirma.
- Opciones de despliegue: llama.cpp, con el comando `llama-cli` documentado en la model card; el tag `endpoints_compatible` sugiere compatibilidad con endpoints estandar de inferencia de texto.
- Latencia y throughput estimados: no disponible; la model card senala que la velocidad de inferencia aun no se ha evaluado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Qehwa-Pashto-LLM-Q4_K_M-GGUF (este) | 7.615.616.512 | no disponible | ps, en | Apache 2.0 | GGUF (Q4_K_M) |
| junaid008/qehwa-pashto-llm (base) | no disponible | no disponible | ps, en | Apache 2.0 (segun licencia del derivado) | no disponible |
| Qwen2.5-7B (modelo de partida) | ~7.6B | no disponible | multilingue (no detallado) | no disponible en la informacion | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M puede alterar las respuestas del modelo respecto al original en BF16, segun advierte la propia model card.
- No se ha evaluado la fluidez en pashto ni la precision tecnica de esta version cuantizada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a modelos de generacion de texto de 7B; no se documenta una evaluacion especifica.
- Limitacion de idiomas: soporte declarado solo para ps y en; el comportamiento en otros idiomas no esta documentado.
- Longitud de contexto: no disponible, lo que impide garantizar ventanas largas en produccion.
- Licencia Apache 2.0: permite uso comercial y modificacion siempre que se cumplan las condiciones de la licencia (atribucion, inclusion del aviso de licencia).
- En produccion, verificar la integridad del fichero mediante el SHA-256 publicado y validar el comportamiento con datos propios antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/muumair11/Qehwa-Pashto-LLM-Q4_K_M-GGUF
- Descarga directa del GGUF: https://huggingface.co/muumair11/Qehwa-Pashto-LLM-Q4_K_M-GGUF/resolve/main/Qehwa-Pashto-Q4_K_M.gguf
- Checksum SHA-256: https://huggingface.co/muumair11/Qehwa-Pashto-LLM-Q4_K_M-GGUF/resolve/main/Qehwa-Pashto-Q4_K_M.gguf.sha256
- Modelo original: https://huggingface.co/junaid008/qehwa-pashto-llm
- Revision fuente: https://huggingface.co/junaid008/qehwa-pashto-llm/tree/2b01ac62e1bc02cd52ba5db35d0657a6c5f12a08
- Release de llama.cpp b13712: https://github.com/ggml-org/llama.cpp/releases/tag/b13712
