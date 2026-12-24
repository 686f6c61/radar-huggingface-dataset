# firelzrd/Nanbeige4.3-3B-Chiseled-HIA-GGUF

## Resumen

Nanbeige4.3-3B-Chiseled-HIA-GGUF es una cuantizacion en formato GGUF (Q8_0) del modelo Nanbeige4.3-3B-Chiseled, publicada por el usuario firelzrd para su uso con HIA (Hierarchical Indexed Attention), un mecanismo de atencion dispersa sin entrenamiento que acelera el procesado de contextos largos. El modelo base es un transformer de unos 4.170 millones de parametros de pesos completos segun los metadatos del Hub, aunque la nomenclatura del repositorio lo denomine "3B". Los pesos no han sido modificados: HIA reside en el motor de inferencia (una rama personalizada de llama.cpp), no en el modelo, y el archivo GGUF es una copia exacta de la publicacion original de WarCollarIndustries.

Es relevante ahora porque combina un modelo pequeno (apto para GPU de consumo) con una tecnica que reduce el coste computacional de la atencion en ventanas largas, permitiendo configuraciones de hasta 262.144 tokens con cuantizacion de cache KV. El modelo esta orientado a generacion de texto conversacional y soporta ingles y chino. Su licencia Apache 2.0 facilita el uso comercial y la modificacion.

La advertencia principal del autor es que esta version finetuneada (Chiseled) aun no se ha ejecutado con HIA; los parametros recomendados provienen de mediciones realizadas sobre Nanbeige4.3-3B sin finetune.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura de Nanbeige4.3-3B); atencion dispersa HIA aplicada en el motor de inferencia, no en los pesos |
| Parametros totales | 4.169.800.704 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 262.144 tokens en la configuracion de ejemplo con llama.cpp y HIA |
| Tipos de cuantizacion | GGUF Q8_0 (archivo incluido); el autor indica que es copia exacta de la cuantizacion original |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, llama-server) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer Nanbeige4.3-3B de WarCollarIndustries, sobre el cual se aplico un finetune denominado "Chiseled". No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica del repositorio no esta en el modelo sino en el entorno de ejecucion: HIA (Hierarchical Indexed Attention) es un mecanismo de atencion dispersa "training-free" implementado en la rama `hia-llama` del proyecto hiattn. El autor indica que los pesos no se modifican y que, en un llama.cpp sin HIA, el modelo funciona con atencion completa convencional. La configuracion de ejemplo utiliza `-fa on` (flash attention), cuantizacion de cache `q8_0` para K y V, y `-np 1` (un solo texto en cache, requisito de HIA). En AMD (HIP) HIA solo se ha medido con Qwen2.5-7B-Instruct-1M; en NVIDIA (CUDA) el soporte esta documentado en el proyecto.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Modelo de tipo base/finetune; el pipeline declarado es text-generation.
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de contextos largos mediante HIA: la configuracion de ejemplo fija `-c 262144`.
- No se declaran en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- **Analisis de documentos extensos en ingles o chino**: la ventana de hasta 262.144 tokens permite procesar libros, expedientes o informes completos sin troceado, con atencion dispersa que reduce el coste frente a atencion completa.
- **Chat conversacional de largo alcance**: el modelo acepta conversaciones multi-turno; con HIA el historial puede crecer sin que el coste de atencion escale linealmente, siempre que se mantenga `-np 1`.
- **Despliegue en GPU de consumo**: al ser un modelo de ~4.200 millones de parametros en Q8_0, puede ejecutarse en tarjetas como RTX 3090/4090 con llama.cpp, permitiendo prototipar inferencia local sin servidor dedicado.
- **Resumen y extraccion de informacion sobre corpus largos**: util para pipelines que necesitan resumir contratos, articulos tecnicos o transcripciones en chino o ingles.
- **Investigacion sobre atencion dispersa**: el repositorio sirve como banco de pruebas para validar HIA con un modelo pequeno antes de aplicarlo a modelos mayores.
- **Generacion de texto en entornos integrados con la API de llama-server**: la configuracion con `llama-server` expone un endpoint compatible con clientes estandar, adecuado para integrarse en aplicaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que este finetune no se ha ejecutado aun con HIA y remite a los resultados obtenidos con Nanbeige4.3-3B sin finetune publicados en el repositorio Nanbeige4.3-3B-HIA-GGUF. Tampoco se proporcionan cifras de latencia ni throughput para este repositorio.

## Requisitos de hardware

- **VRAM estimada**: con Q8_0 (8 bits por peso) y ~4.169.800.704 parametros, los pesos ocupan aproximadamente 4,2 GB; a ello se suma la cache KV cuantizada en `q8_0` para la ventana configurada (`-c 262144`). El tamano del repo es de 4,4 GB.
- **GPU recomendadas**: NVIDIA con CUDA o AMD con HIP (según la model card). HIA se ha medido con CUDA y, en AMD, solo con Qwen2.5-7B-Instruct-1M.
- **GPU de consumo**: por el tamano de pesos, cabe en tarjetas de 8 GB o mas si se reduce la ventana de contexto; para la configuracion de 262.144 tokens con cache en `q8_0` se requiere una tarjeta con mas memoria (el autor no especifica la cifra exacta).
- **Opciones de despliegue**: exclusivamente llama.cpp en la rama `hia-llama` de github.com/firelzrd/hiattn, mediante `llama-server`; sin HIA el GGUF funciona en cualquier llama.cpp estandar con atencion completa.
- **Requisitos de configuracion**: `-fa on`, `-ctk q8_0`, `-ctv q8_0`, `-np 1` y las variables `HIATTN=1`, `HIATTN_PP=1`, `HIATTN_REST=2`, `HIATTN_PLANES=1`, `HIATTN_READ=256`, `HIATTN_ALIKE=6`, `HIATTN_SUBS=32`.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HIA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| firelzrd/Nanbeige4.3-3B-Chiseled-HIA-GGUF | 4.169.800.704 | hasta 262.144 en llama.cpp con HIA | Si (motor) | Apache 2.0 | Hugging Face, GGUF Q8_0 |
| firelzrd/Nanbeige4.3-3B-HIA-GGUF | no disponible en la informacion | no disponible | Si (motor) | no disponible en la informacion | Hugging Face |
| WarCollarIndustries/Nanbeige4.3-3B-Chiseled-GGUF | ~4,2B | no disponible | No | no disponible en la informacion | Hugging Face (base del GGUF) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a modelos de tamano equivalente.

## Limitaciones y advertencias

- **HIA no validado sobre el finetune**: la model card advierte que este finetune no se ha ejecutado aun con HIA; los parametros heredados provienen de Nanbeige4.3-3B sin finetune.
- **Restriccion de concurrencia**: HIA exige `-np 1`, es decir, un unico texto en la cache; no sirve para servir multiples peticiones simultaneas en el mismo proceso.
- **Soporte AMD limitado**: la medicion de HIA en HIP solo se ha realizado con Qwen2.5-7B-Instruct-1M, no con este modelo.
- **Idiomas**: solo ingles y chino; el rendimiento en otros idiomas no esta documentado.
- **Alucinacion y sesgos**: no hay informacion publicada sobre evaluaciones de sesgo o tasas de alucinacion para este repositorio.
- **Licencia**: Apache 2.0, permisiva para uso comercial, pero el modelo base y la cuantizacion original proceden de WarCollarIndustries y el credito corresponde a sus autores.
- **Uso en produccion**: al ser un repositorio dependiente de una rama especifica de llama.cpp, es necesario revisar y fijar la version del motor; no hay soporte documentado para vLLM, TGI u Ollama.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/firelzrd/Nanbeige4.3-3B-Chiseled-HIA-GGUF
- Codigo HIA (hiattn): https://github.com/firelzrd/hiattn
- Rama de llama.cpp con HIA: https://github.com/firelzrd/hiattn/tree/hia-llama
- Documentacion de configuracion HIA: https://github.com/firelzrd/hiattn/blob/hia-llama/docs/hiattn.md
- Paper (ingles): https://github.com/firelzrd/hiattn/releases/latest/download/hia_en.pdf
- Paper (japones): https://github.com/firelzrd/hiattn/releases/latest/download/hia_ja.pdf
- Modelo original: https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled
- GGUF original: https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled-GGUF
- Resultados HIA sobre Nanbeige4.3-3B: https://huggingface.co/firelzrd/Nanbeige4.3-3B-HIA-GGUF
