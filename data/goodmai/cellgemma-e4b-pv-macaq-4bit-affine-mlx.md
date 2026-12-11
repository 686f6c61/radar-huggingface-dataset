# goodmai/cellgemma-e4b-PV-MACaQ-4bit-Affine-MLX

## Resumen

`goodmai/cellgemma-e4b-PV-MACaQ-4bit-Affine-MLX` es una cuantizacion de 4 bits del modelo `google/cellgemma-e4b`, publicada por el usuario goodmai y empaquetada en formato MLX para su ejecucion en Apple Silicon. El modelo base pertenece a la familia CellGemma de Google, especializada en datos y tareas de biologia celular, y conserva la arquitectura de texto `gemma4_text` con unos 7.730 millones de parametros totales. Esta version concreta aplica el esquema de cuantizacion propietario PV-MACaQ (variante affine con grupo de 64 y bloque Hadamard de 64) sobre los pesos originales.

La relevancia de esta ficha radica en que permite ejecutar un modelo de dominio cientifico especializado en un Mac con memoria unificada, reduciendo el checkpoint a 6,23 GB frente al peso en precision completa. Sin embargo, la informacion publicada por el autor es extremadamente escasa: no hay model card detallada, no se declaran licencia, idiomas ni pipeline, y no se han publicado resultados de benchmarks ni evaluaciones de la calidad tras la cuantizacion mas alla del SQNR medio.

Se trata, por tanto, de un artefacto de interes para desarrolladores que ya trabajan con CellGemma y quieren probarlo en local sobre Apple Silicon, pero no de un modelo listo para produccion sin una evaluacion previa por parte del usuario. La ficha recoge lo que se sabe y marca explicitamente como "no disponible" todo aquello que el autor no ha documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (`gemma4_text`), derivada de la familia Gemma 4 |
| Parametros totales | 7.731.628.074 |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en expertos y en capas densas, `group_size=64`, `hadamard_block=64` (esquema PV-MACaQ affine) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |
| Tamano del checkpoint | 6,23 GB (repo de 6,3 GB) |
| Modelo base | google/cellgemma-e4b |
| Calidad de cuantizacion | SQNR medio de 21,65 dB en 343 modulos PV-MACaQ |

## Arquitectura y entrenamiento

El modelo base `google/cellgemma-e4b` es un modelo de la familia CellGemma de Google orientado a biologia celular, con arquitectura de texto Gemma 4 y aproximadamente 7.700 millones de parametros. La nomenclatura "e4b" sugiere una variante de eficiencia dentro de la familia, aunque el autor de esta cuantizacion no detalla la composicion exacta de capas ni la configuracion interna. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion tecnica de esta publicacion no esta en el entrenamiento sino en la compresion: se aplica PV-MACaQ, un esquema de cuantizacion affine de 4 bits con tamano de grupo 64 y transformada de Hadamard por bloques de 64, sobre 343 modulos del modelo. El autor reporta un SQNR medio de 21,65 dB, metrica que mide la relacion senal-ruido de cuantizacion y que sirve como indicador agregado de la fidelidad de los pesos comprimidos, pero que no equivale a una evaluacion de calidad en tareas downstream. El resultado se empaqueta en safetensors para la libreria MLX, lo que permite cargarlo en Apple Silicon con memoria unificada.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base CellGemma.
- Procesamiento de conocimiento de dominio biologico y celular (la especialidad declarada de CellGemma).
- Ejecucion local en Apple Silicon mediante MLX, sin necesidad de GPU dedicada.
- Cuantizacion de 4 bits que reduce el checkpoint a 6,23 GB, apta para equipos con memoria unificada limitada.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Experimentacion local en Apple Silicon: cargar el modelo con MLX en un Mac con 16 GB o mas de memoria unificada para probar el comportamiento de CellGemma sin depender de la nube, gracias al checkpoint de 6,23 GB.
- Prototipado de asistentes de biologia celular: usar el modelo como base para responder preguntas sobre expresion genica, tipos celulares o anotaciones, validando antes la calidad de la cuantizacion frente al modelo original.
- Evaluacion comparativa de esquemas de cuantizacion: emplear este checkpoint PV-MACaQ junto con otras cuantizaciones del mismo modelo base para medir el impacto del SQNR de 21,65 dB en tareas reales.
- Docencia y formacion: desplegar el modelo en aulas con equipos Mac para demostrar el funcionamiento de un modelo de dominio cientifico cuantizado a 4 bits.
- Investigacion reproducibilidad: servir como referencia para estudiar como afecta la compresion de 4 bits con grupo 64 y Hadamard a un transformer de 7.700 millones de parametros.
- Integracion en pipelines de analisis bioinformatico: usar el modelo como componente de generacion de texto o resumen dentro de un flujo mayor, siempre que una evaluacion previa confirme que la perdida de precision es aceptable.
- Desarrollo de herramientas offline: al no requerir conexion, encaja en entornos con datos sensibles donde no se puede enviar informacion a APIs externas, sujeto a verificar la licencia del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de calidad reportado por el autor es el SQNR medio de 21,65 dB sobre 343 modulos PV-MACaQ, que no constituye una evaluacion de tareas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 6,23 GB; se recomienda al menos 8-10 GB libres para cargar el modelo y generar texto con margen.
- GPU recomendadas: Apple Silicon (series M1, M2, M3 y M4) con memoria unificada suficiente; el formato MLX esta pensado para estos chips.
- Cabe en GPU consumer: si, en equipos Apple Silicon con 16 GB o mas de memoria unificada; no esta pensado para GPUs NVIDIA ni AMD en este formato.
- Opciones de despliegue: libreria MLX y el ecosistema `goodmai/basalt`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| goodmai/cellgemma-e4b-PV-MACaQ-4bit-Affine-MLX | 7.731.628.074 | no disponible | safetensors MLX | no disponible | Cuantizacion 4 bits PV-MACaQ, 6,23 GB |
| google/cellgemma-e4b | no disponible | no disponible | no disponible | no disponible | Modelo base original de Google |
| Otras cuantizaciones de cellgemma-e4b | no disponible | no disponible | no disponible | no disponible | No se han identificado en la informacion proporcionada |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de precision; el SQNR de 21,65 dB es un indicador agregado y no garantiza un comportamiento equivalente al modelo original en tareas concretas.
- No se ha publicado ninguna evaluacion de calidad downstream, por lo que se desconoce el impacto real de la compresion en tareas de biologia celular.
- La licencia no esta declarada en la model card; antes de un uso comercial es imprescindible verificar los terminos del modelo base `google/cellgemma-e4b`.
- No se declaran idiomas soportados, por lo que no se puede confirmar el comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en dominio cientifico, donde las respuestas deben validarse con fuentes primarias.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a GPUs NVIDIA o AMD sin conversion previa.
- El autor no documenta el pipeline, el contexto maximo ni las capacidades de tool calling, lo que dificulta planificar su integracion en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/cellgemma-e4b-PV-MACaQ-4bit-Affine-MLX
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Repositorio de herramientas del autor (`goodmai/basalt`): https://huggingface.co/goodmai/basalt
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
