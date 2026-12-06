# bartowski/Gryphe_Qwen4-35B-A3B-StyleTune-GGUF

## Resumen

Gryphe_Qwen4-35B-A3B-StyleTune es un ajuste fino (style-tune) del modelo Qwen4-35B-A3B Uncensored de OpenUncensored, orientado a roleplay y escritura creativa. Lo desarrolla Gryphe, autor conocido en la comunidad por sus finetunes de estilo para narrativa y personajes. El ajuste modifica unicamente la capa de proyeccion de salida para reducir el fraseo estereotipado de la prosa original, dejando intacto el resto del modelo base. Esta version concreta es la cuantizacion GGUF publicada por bartowski, que facilita su ejecucion en llama.cpp y en hardware de consumo.

El modelo parte de una arquitectura MoE (mezcla de expertos) con 35B de parametros activos y un total de aproximadamente 56.376 millones de parametros segun los pesos en safetensors (la model card cita 57B para el checkpoint de origen). Soporta entrada de texto e imagen mediante un fichero mmproj separado, e incluye decodificacion especulativa mediante MTP (multi-token prediction). Su licencia es Apache 2.0 y el unico idioma declarado es el ingles.

La relevancia de esta ficha radica en que combina un modelo grande de tipo MoE con cuantizaciones GGUF optimizadas mediante imatrix, lo que permite desplegarlo en estaciones de trabajo con GPUs de consumo y en servidores con llama.cpp. Al ser un finetune de estilo, su interes principal esta en generacion narrativa, no en tareas de razonamiento o codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer, con MTP para decodificacion especulativa |
| Parametros totales | 56.376.690.560 (pesos safetensors); la model card cita 57B para el checkpoint de origen |
| Parametros activos | 35B (segun el nombre del modelo, Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q4_K_L, Q4_K_M, Q4_1, IQ4_NL, IQ4_XS, Q4_0, Q3_K_L, IQ3_M, Q3_K_M, IQ3_XS, Q3_K_S |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE: 35B de parametros activos sobre un total de aproximadamente 56-57B. La model card de la cuantizacion no detalla la composicion del dataset de preentrenamiento ni el numero de tokens, por lo que esos datos no estan disponibles. El finetune de Gryphe, segun la propia model card, modifica unicamente la capa de proyeccion de salida para reducir el fraseo estereotipado de la prosa, manteniendo el resto del modelo sin cambios; no se documenta si hubo RLHF, DPO u otra fase de alineamiento adicional.

Entre las innovaciones tecnicas destacadas estan la decodificacion especulativa mediante MTP, que acelera la generacion, y el uso de imatrix en la cuantizacion, que mejora la calidad de los pesos comprimidos a igualdad de tamano. La cuantizacion se realizo con la release b13019 de llama.cpp. El modelo admite entrada de imagen mediante un fichero mmproj separado, lo que le da capacidad multimodal de texto e imagen.

## Capacidades

- Generacion de texto conversacional y narrativo, con enfasis en roleplay y escritura creativa.
- Reduccion del fraseo estereotipado gracias al ajuste de la capa de proyeccion de salida.
- Entrada multimodal texto e imagen mediante fichero mmproj separado.
- Decodificacion especulativa con MTP para acelerar la inferencia.
- Soporte de cuantizaciones GGUF con imatrix para despliegue en llama.cpp.
- Capacidades de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay conversacional: el modelo esta afinado especificamente para mantener personajes y estilo narrativo en conversaciones multi-turno, reduciendo repeticiones y frases hechas en las respuestas.
- Escritura creativa asistida: resulta adecuado para generar relatos, dialogos y borradores de ficcion, ya que el style-tune elimina el tono generico del modelo base.
- Generacion de dialogos para videojuegos o narrativa interactiva: permite producir lineas de personaje coherentes con un registro definido, con la ventaja de poder ejecutarse en local mediante GGUF.
- Prototipado de asistentes narrativos en local: al caber en cuantizaciones Q4 de aproximadamente 32-36 GB, se puede desplegar en una estacion de trabajo con una o dos GPUs de consumo sin depender de servicios en la nube.
- Descripcion de imagenes en contextos creativos: con el fichero mmproj, el modelo acepta imagenes y puede incorporarlas a la generacion de texto, por ejemplo para ambientar escenas o describir personajes a partir de referencias visuales.
- Experimentacion con decodificacion especulativa: la integracion de MTP permite medir el impacto en throughput de esta tecnica en llama.cpp dentro de un pipeline de pruebas.
- Generacion de contenido en ingles para comunidades de rol: al ser un modelo solo en ingles, encaja en foros y plataformas angloparlantes de escritura colaborativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 32-36 GB en cuantizaciones Q4 (Q4_0 32,17 GB, IQ4_XS 32,23 GB, Q4_K_M 36,13 GB); 41,46 GB en Q5_K_M; 53,34 GB en Q6_K; 60 GB en Q8_0; 112,81 GB en bf16.
- GPU recomendadas: una RTX 4090 (24 GB) no basta para las cuantizaciones Q4 completas; se necesitan dos RTX 4090, una RTX 6000 Ada (48 GB) o GPUs de datacenter como A100 80 GB o H100 para las cuantizaciones altas.
- Cabe en GPU de consumo: si, con configuraciones de dos GPUs de 24 GB para Q4, o con descarga parcial a RAM del sistema mediante llama.cpp.
- Opciones de despliegue: llama.cpp (release b13019 o superior), Ollama, y cualquier runtime compatible con GGUF; los tags del repo indican compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; la decodificacion especulativa con MTP deberia mejorar el throughput respecto a la generacion autoregresiva estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gryphe_Qwen4-35B-A3B-StyleTune (esta ficha) | 56,4B totales / 35B activos | no disponible | Apache 2.0 | GGUF, safetensors | Finetune de estilo para roleplay y escritura creativa |
| Qwen4-35B-A3B Uncensored (OpenUncensored) | 35B activos | no disponible | no disponible | no disponible | Modelo base sin el ajuste de estilo |
| Modelos comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de alternativas en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo declarado unicamente en ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Al ser un finetune de estilo sobre una base "uncensored", puede generar contenido sensible o inapropiado sin los filtros habituales de los modelos alineados; requiere moderacion en produccion.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas factuales; el ajuste de estilo no corrige este comportamiento.
- El finetune solo modifica la capa de proyeccion de salida, por lo que conserva los sesgos y limitaciones del modelo base, que no se documentan en la informacion disponible.
- La longitud de contexto no esta publicada en la informacion proporcionada; conviene verificarla en la pagina del modelo base antes de disenar aplicaciones con ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y su origen "uncensored" pueden implicar obligaciones o restricciones adicionales que no se detallan en la model card.
- El repo ocupa 880,3 GB por incluir todas las cuantizaciones; conviene descargar solo el fichero necesario.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/bartowski/Gryphe_Qwen4-35B-A3B-StyleTune-GGUF
- Modelo base en Hugging Face: https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp usada para la cuantizacion: https://github.com/ggml-org/llama.cpp/releases/tag/b13019
- Cuantizacion recomendada Q4_K_M: https://huggingface.co/bartowski/Gryphe_Qwen4-35B-A3B-StyleTune-GGUF/blob/main/Gryphe_Qwen4-35B-A3B-StyleTune-Q4_K_M.gguf
