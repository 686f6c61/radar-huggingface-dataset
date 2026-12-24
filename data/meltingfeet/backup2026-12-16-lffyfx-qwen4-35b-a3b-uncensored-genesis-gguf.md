# meltingfeet/Backup2026-12-16-Lffyfx-Qwen4-35B-A3B-Uncensored-Genesis-GGUF

## Resumen

Backup2026-12-16-Lffyfx-Qwen4-35B-A3B-Uncensored-Genesis-GGUF es una cuantizacion en formato GGUF de un modelo multimodal de tipo image-text-to-text, derivado de HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced y publicado por el usuario meltingfeet en Hugging Face. Se trata de una variante de la familia Qwen4 con arquitectura MoE (35B de parametros totales y A3B, es decir, unos 3B activos por token segun la nomenclatura), afinada para eliminar los filtros de rechazo habituales ("uncensored") y preparada para inferencia local mediante llama.cpp y derivados.

La relevancia de esta ficha es limitada: el repositorio es un backup de cuantizaciones, con 2 descargas y 0 likes en el momento de la consulta, acceso restringido (gated) y una licencia Apache 2.0 heredada del modelo base. El tag arxiv:2605.29843 apunta a un articulo asociado a la familia Qwen4, aunque no se dispone del contenido del paper en la informacion proporcionada. Los pesos completos ocupan 105,9 GB en el repositorio, lo que refleja multiples cuantizaciones GGUF de distinto nivel de compresion.

Es un modelo que puede interesar a desarrolladores que quieran ejecutar un MoE multimodal de 35B en hardware propio con cuantizacion de 4 o 5 bits, asi como a investigadores que necesiten una variante sin rechazos para estudios de seguridad o generacion sin restricciones. No obstante, al ser un repositorio comunitario reciente y sin benchmarks publicados, conviene tratarlo con cautela en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 56.376.721.024 (metadatos del Hub; el nombre comercial indica 35B) |
| Parametros activos | A3B segun nomenclatura (aproximadamente 3B activos; no detallado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples ficheros; niveles concretos no disponibles) |
| Idiomas soportados | en, zh, multilingue |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 105,9 GB |
| Modelo base | HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4 MoE, un transformer con mezcla de expertos donde solo una fraccion de los parametros (denominada A3B) se activa durante la inferencia. Esta combinacion permite un coste de computo cercano al de un modelo de 3B activos mientras se conserva la capacidad representacional de un modelo de decenas de miles de millones de parametros. La variante es multimodal, orientada a tareas image-text-to-text, por lo que incorpora un encoder de vision junto con el decoder de lenguaje.

El entrenamiento original corresponde a la serie Qwen4 y, posteriormente, a un ajuste de la comunidad (HauhauCS) que retira los mecanismos de rechazo y equilibra el comportamiento del modelo ("Balanced", "Uncensored"). Sobre ese ajuste, meltingfeet ha generado cuantizaciones GGUF para su ejecucion en CPU y GPU con llama.cpp, Ollama y otros motores compatibles. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en la fase de alineamiento.

## Capacidades

- Generacion de texto conversacional en ingles, chino y otros idiomas multilingues.
- Comprension de imagenes y texto combinados (image-text-to-text): descripcion de imagenes, preguntas visuales y dialogos multi-turno con entrada multimodal.
- Razonamiento y matematica basicos, herencia de la familia Qwen4 (no verificados con benchmarks en esta ficha).
- Generacion de codigo y soporte de function calling / tool calling (esperable en la familia Qwen, no confirmado explicitamente en la model card).
- Capacidad de agente y razonamiento multi-paso (no documentada en la informacion disponible).
- Modo "uncensored": el ajuste elimina filtros de rechazo, lo que permite responder a peticiones que otros modelos rechazarian.
- Ejecucion local en cuantizacion GGUF, con soporte para endpoints compatibles.
- El modelo no incluye, segun la informacion, capacidades de audio ni thinking mode explicito.

## Casos de uso

- Atencion al cliente autonoma con entrada multimodal: el modelo puede recibir capturas de pantalla o fotos del producto y responder en conversaciones multi-turno, gracias a su pipeline image-text-to-text y su condicion de modelo conversacional.
- Analisis de documentos escaneados: extraer informacion de imagenes con texto (facturas, tickets, formularios) y responder preguntas sobre el contenido, ejecutandose en local con GGUF para evitar enviar datos a terceros.
- Asistente de accesibilidad: describir imagenes y responder preguntas en tiempo real en un dispositivo de consumo, con cuantizacion de 4 bits que reduce los requisitos de VRAM y permite despliegues en portatiles con GPU.
- Generacion de codigo en pipelines de CI/CD: el modelo puede integrarse en scripts que llaman a un endpoint local compatible para sugerir parches, escribir tests o revisar cambios, siempre que se valide el tool calling en la build antes de produccion.
- Investigacion en seguridad de IA: al ser una variante "uncensored", permite estudiar respuestas del modelo sin filtros, analizar sesgos y medir tasas de rechazo frente al modelo base alineado.
- Prototipado de agentes multimodales: usar el modelo como motor de razonamiento en un agente que observa imagenes y decide acciones, aprovechando la ventana de contexto (no disponible) y el soporte conversacional.
- Generacion creativa sin restricciones en entornos privados: escritura de ficcion, guiones o descripciones de imagenes sin los filtros comerciales habituales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; para un MoE de 56B totales en GGUF se esperan aproximadamente 35-40 GB en 4 bits, 25-30 GB en 3 bits y mas de 70 GB en 8 bits, pero estos valores son estimaciones tecnicas no confirmadas por la model card.
- GPU recomendadas: no disponibles en la informacion; por tamano, encajan A100 80 GB, H100 80 GB o configuraciones multi-GPU para cuantizaciones altas.
- GPU de consumo: con cuantizaciones Q4, podria caber en RTX 4090 (24 GB) si el MoE permite offload de expertos a RAM, aunque no esta confirmado.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; el tag endpoints_compatible indica compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles; al activar solo unos 3B parametros por token, el rendimiento esperado es superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Acceso |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B-Uncensored-Genesis-GGUF) | 56,4B totales / ~3B activos | no disponible | GGUF | Apache 2.0 | gated |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos Qwen4 oficiales | 35B / A3B (segun nombre) | no disponible | safetensors / GGUF | no disponible | abierto (generalmente) |
| Otros MoE de ~30-50B (p. ej. Mixtral, DeepSeek-MoE) | variable | variable | safetensors / GGUF | variable | variable |

Los datos concretos de los comparadores no estan disponibles en la informacion proporcionada; la tabla solo recoge lo que se puede deducir de los nombres y tags.

## Limitaciones y advertencias

- Repositorio con 2 descargas y 0 likes: sin validacion de la comunidad, con riesgo de errores en la cuantizacion o en la conversion.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar; no es un modelo de uso inmediato.
- Variante "uncensored": al eliminar filtros de rechazo, puede generar contenido inapropiado, ofensivo o inseguro; no es adecuado para aplicaciones publicas sin moderacion adicional.
- Riesgo de alucinacion: como cualquier LLM, especialmente en tareas visuales y multilingues; requiere verificacion en produccion.
- Sesgos: heredados de los datos de entrenamiento de Qwen4 y del ajuste comunitario; no hay auditoria de sesgos publicada.
- Idiomas: aunque se declara multilingue, los idiomas principales son ingles y chino; el rendimiento en castellano no esta verificado.
- Licencia: Apache 2.0 en los metadatos, pero al ser un derivado de un modelo base comunitario conviene verificar que el modelo base comparte la misma licencia y que el acceso gated no impone restricciones adicionales.
- Contexto: no se ha publicado la longitud de contexto, lo que impide garantizar conversaciones largas o documentos extensos.
- Hardware: el tamano del repositorio (105,9 GB) y los 56B totales hacen inviable la ejecucion en GPU de consumo sin cuantizacion agresiva u offload a RAM.
- Nomenclatura confusa: el nombre indica 35B pero los metadatos del Hub muestran 56.376.721.024 parametros; conviene verificar el modelo base antes de confiar en el tamano declarado.

## Enlaces

- [Hugging Face: meltingfeet/Backup2026-12-16-Lffyfx-Qwen4-35B-A3B-Uncensored-Genesis-GGUF](https://huggingface.co/meltingfeet/Backup2026-12-16-Lffyfx-Qwen4-35B-A3B-Uncensored-Genesis-GGUF)
- [Modelo base: HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced](https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced)
- [Paper referenciado en los tags: arxiv:2605.29843](https://arxiv.org/abs/2605.29843)
