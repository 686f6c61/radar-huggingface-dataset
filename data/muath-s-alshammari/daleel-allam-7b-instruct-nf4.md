# Muath-S-Alshammari/daleel-allam-7b-instruct-nf4

## Resumen

`Muath-S-Alshammari/daleel-allam-7b-instruct-nf4` es una copia cuantizada en 4 bits (NF4) del modelo `humain-ai/ALLaM-7B-Instruct-preview`, publicada por Muath-S-Alshammari como artefacto de soporte para la demo Daleel. No es un modelo nuevo ni ha sido reentrenado: los pesos de las capas lineales (salvo la cabeza de salida) se han cuantizado con bitsandbytes y se han guardado en disco para acelerar la carga en lugar de cuantizar en tiempo de carga.

La relevancia practica es de ingenieria: el repo guarda los pesos ya cuantizados junto con el estado de cuantizacion, de modo que la carga no requiere aplicar la configuracion de bitsandbytes en cada arranque. El autor verifica que los 1411 tensores (dtype, forma y sha256) coinciden con los obtenidos al cuantizar el modelo original en carga, y que las puntuaciones de un verificador de respuestas sobre 5 preguntas de desarrollo coinciden exactamente.

Su uso previsto declarado es acotado: prototipo de investigacion que responde preguntas en arabe sobre derecho laboral saudita a partir de articulos recuperados, donde el modelo actua como verificador de si los articulos citados responden a la pregunta. No es asesoramiento legal ni un sistema oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según tag `llama`), pesos cuantizados con bitsandbytes NF4 |
| Parametros totales | El ID indica 7B; recuento de parametros no verificado en la informacion disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Solo NF4 de 4 bits, doble cuantizacion activada, almacenamiento uint8, computo en bfloat16 |
| Idiomas soportados | No disponibles en metadatos; tag `arabic` en el repo |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 4.4 GB), cargable con `transformers` |

Configuracion de cuantizacion declarada por el autor:

| Ajuste | Valor |
|---|---|
| `quant_method` | bitsandbytes |
| `load_in_4bit` | true |
| `bnb_4bit_quant_type` | nf4 |
| `bnb_4bit_use_double_quant` | true |
| `bnb_4bit_compute_dtype` | bfloat16 |
| `bnb_4bit_quant_storage` | uint8 |

## Arquitectura y entrenamiento

El modelo base `humain-ai/ALLaM-7B-Instruct-preview` es un modelo de generacion de texto de tipo Llama; la informacion disponible no detalla su arquitectura interna, numero de capas, atencion ni datos de entrenamiento. Lo que si se documenta es el proceso de cuantizacion de esta copia: todas las capas lineales excepto la cabeza de salida se cuantizan a 4 bits NF4 con bitsandbytes y doble cuantizacion. No hubo fine-tuning; el unico cambio respecto al original es la cuantizacion de pesos y su almacenamiento.

El proceso se realizo con transformers 5.27.1, bitsandbytes 0.51.0 y torch 2.15.0+cu134. Los ajustes se guardan en `config.json`, por lo que la carga no exige pasar una configuracion de cuantizacion adicional: basta `AutoModelForCausalLM.from_pretrained(repo, device_map="cuda:0", dtype=torch.bfloat16)`. La plantilla de chat ya escribe el token BOS, por lo que el autor advierte de tokenizar los prompts renderizados con `add_special_tokens=False`.

## Capacidades

- Generacion de texto conversacional en arabe (tag `arabic` y denominacion Instruct del modelo base).
- Evaluacion como verificador: puntua si una serie de articulos citados responde a una pregunta, que es el uso para el que se publica esta copia.
- Integracion con el ecosistema `transformers` y compatibilidad con endpoints (tag `endpoints_compatible`).
- Reentrenamiento o ajuste: no aplicable a esta copia; cualquier capacidad adicional proviene exclusivamente del modelo base, que no se documenta aqui.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Verificacion de respuestas en un pipeline RAG juridico: el modelo actua como verificador que puntua si los articulos recuperados contestan a la pregunta del usuario, tal como se describe en la demo Daleel.
- Prototipo de busqueda asistida sobre derecho laboral saudita: dado un conjunto de articulos recuperados y una pregunta en arabe, el modelo evalua la pertinencia antes de mostrar la respuesta, reduciendo citas irrelevantes en la interfaz.
- Investigacion academica sobre cuantizacion: sirve como referencia reproducible para comparar la carga pre-cuantizada frente a la cuantizacion en tiempo de carga, con hashes de tensores incluidos.
- Despliegue en entornos con presupuesto de memoria ajustado: al almacenar los pesos en 4 bits NF4 con doble cuantizacion, permite ejecutar un modelo de la familia 7B con mucha menos memoria que su version en media precision, aunque los requisitos exactos no se detallan.
- Base de partida para evaluar filtrado de citas en sistemas documentales: el esquema de puntuacion del verificador puede reutilizarse para preguntas sobre normativa o documentacion reglamentaria.
- Demostracion local en una GPU de consumo: el autor ejecuto las comprobaciones en una RTX 4070, por lo que es un candidato razonable para prototipado local en hardware de esa gama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta dos comprobaciones tecnicas:

| Comprobacion | Resultado |
|---|---|
| Coincidencia de tensores tras recarga | 1411 tensores con mismo dtype, forma y sha256 que al cuantizar el modelo original en carga |
| Coincidencia del verificador | Puntuaciones y decisiones de aceptacion identicas en 5 preguntas de desarrollo (todas respondidas) |

Ambas se ejecutaron en una RTX 4070. El propio autor advierte de que estas pruebas validan la equivalencia con la ruta de carga original, no la calidad de los juicios del verificador.

## Requisitos de hardware

- Memoria: el repo almacena 4.4 GB de pesos en 4 bits NF4 con doble cuantizacion; el propio autor no da cifras de VRAM de inferencia.
- El recuento de parametros no esta verificado en el repo; cualquier estimacion de VRAM basada en el tamano de pesos no debe inferirse del recuento declarado.
- GPU validadas por el autor: RTX 4070.
- GPU recomendadas: no disponibles; por la huella del repo cabe esperar que el modelo sea ejecutable en GPUs de consumo de gama alta, si bien no hay datos publicados que lo confirmen.
- Despliegue: carga mediante `transformers` con `device_map="cuda:0"` y `dtype=torch.bfloat16`; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) ni si se han probado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `daleel-allam-7b-instruct-nf4` (este repo) | familia 7B (recuento no verificado) | NF4 4 bits, doble cuant., computo bf16 | no disponible | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| `humain-ai/ALLaM-7B-Instruct-preview` (modelo base) | familia 7B | pesos originales, cuantiza en carga | no disponible | Apache-2.0 declarada en metadatos, sin fichero LICENSE | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

La diferencia practica entre este repo y el modelo base es el tiempo de carga: aqui los pesos ya estan en 4 bits y el estado de cuantizacion viaja con ellos, mientras que en el original la cuantizacion se aplica en cada carga. El autor no identifica modelos comparables adicionales ni publica una comparativa externa.

## Limitaciones y advertencias

- No es un modelo nuevo: no hay fine-tuning ni mejora de capacidades respecto a `humain-ai/ALLaM-7B-Instruct-preview`; hereda todas sus limitaciones.
- Uso previsto muy restringido: el autor solo lo valida como prototipo de investigacion para preguntas en arabe sobre derecho laboral saudita, y advierte que no es asesoramiento legal ni un sistema oficial.
- El verificador puede aceptar respuestas incorrectas o rechazar respuestas correctas; la comprobacion de pipeline cubrio 5 preguntas y ninguna fue rechazada, por lo que no se ha probado el caso de rechazo.
- Las pruebas comparan la cuantizacion pre-calculada con la cuantizacion en carga; no demuestran la calidad de las decisiones del modelo.
- La licencia Apache-2.0 se toma de los metadatos del modelo base, que no incluye fichero LICENSE; el autor adjunta el texto estandar de Apache 2.0.
- No hay informacion sobre sesgos, tasas de alucinacion, longitud de contexto efectiva, idiomas distintos del arabe ni rendimiento en tareas generales.
- El repositorio no tiene descargas ni likes en el momento de la consulta, lo que implica ausencia de validacion externa.
- La cuantizacion en carga es sensible a las versiones de bitsandbytes, transformers y torch; reproducir el comportamiento fuera de las versiones indicadas puede dar resultados distintos.
- La plantilla de chat escribe el BOS; tokenizar con `add_special_tokens=True` puede duplicarlo y degradar la salida.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/Muath-S-Alshammari/daleel-allam-7b-instruct-nf4
- Modelo base: https://huggingface.co/humain-ai/ALLaM-7B-Instruct-preview
- Revision del modelo base usada: a28dd1e67420cde72d3629c8633a974cf7d9c366
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
