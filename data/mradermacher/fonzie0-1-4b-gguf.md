# mradermacher/Fonzie0.1-4B-GGUF

## Resumen

Fonzie0.1-4B-GGUF es la version cuantizada en formato GGUF del modelo Fonzie0.1-4B, desarrollado por Haki0x y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 4.000 millones de parametros, etiquetado como Qwen3.5, afinado mediante LoRA y orientado a tareas de agente, uso de herramientas (tool-use) y busqueda web, con soporte declarado de vision y capacidades conversacionales en italiano e ingles.

El modelo se distribuye bajo licencia CC-BY-NC-4.0, lo que restringe su uso a fines no comerciales. La relevancia practica de esta publicacion radica en que ofrece 13 variantes GGUF (desde Q2_K hasta f16, mas dos ficheros mmproj para el componente multimodal), lo que permite ejecutar el modelo en hardware de consumo y en entornos de inferencia local como llama.cpp u Ollama.

Esta ficha se basa exclusivamente en la informacion disponible en la pagina de Hugging Face del repositorio cuantizado. No se han publicado datos detallados de arquitectura, entrenamiento, contexto ni benchmarks en la informacion proporcionada, por lo que dichos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como qwen3.5; afinado con LoRA) |
| Parametros totales | no disponible (el nombre indica 4B; recuento sin verificar) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | italiano (it) e ingles (en) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | GGUF (repositorio cuantizado); modelo base en transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Haki0x/Fonzie0.1-4B. Las etiquetas del repositorio indican que se trata de un modelo de la familia Qwen3.5, afinado mediante LoRA (adaptador sobre el modelo base) y orientado a casos de uso de agente, tool-use y busqueda web. Tambien se declara soporte multimodal (vision) mediante los ficheros mmproj incluidos en el repositorio GGUF.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en italiano e ingles.
- Soporte de tool calling / function calling (etiqueta tool-use).
- Capacidades de agente y razonamiento multi-paso (etiqueta agent).
- Integracion con busqueda web (etiqueta web-search).
- Capacidades multimodales de vision, mediante los ficheros mmproj-Q8_0 y mmproj-f16.
- Afinado mediante LoRA sobre el modelo base Haki0x/Fonzie0.1-4B.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).

## Casos de uso

- Agente conversacional con busqueda web: el modelo esta etiquetado especificamente para web-search y tool-use, por lo que puede integrarse en un bucle de agente que consulte herramientas externas y sintetice respuestas en italiano o ingles.
- Asistente de atencion al cliente en italiano: al soportar conversacion multi-turno y tool calling, puede gestionar consultas de usuarios y derivar acciones a sistemas externos (consultas de pedidos, estado de cuentas) mediante function calling.
- Procesamiento de documentos con vision: los ficheros mmproj permiten alimentar imagenes al modelo, habilitando tareas como extraccion de informacion de capturas, formularios o documentos escaneados.
- Automatizacion de flujos de trabajo con agentes: la combinacion de agent, tool-use y conversacion permite construir pipelines donde el modelo decide que herramienta invocar en cada paso.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_S (2,7 GB) y Q4_K_M (2,9 GB) permiten ejecutar el modelo en equipos con GPU de consumo, ideal para prototipado y pruebas sin coste de API.
- Evaluacion de modelos multimodales en entornos con recursos limitados: la variante Q2_K (2,1 GB) permite experimentar con el modelo en hardware muy restringido, aunque con menor calidad.
- Investigacion sobre modelos pequenos con capacidades de agente: util para estudiar como modelos de ~4B parametros se comportan en tareas de tool-use y busqueda web, comparandolo con alternativas de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de fichero GGUF): Q2_K ~2,1 GB; Q3_K_S ~2,2 GB; Q3_K_M ~2,4 GB; Q3_K_L ~2,6 GB; IQ4_XS ~2,7 GB; Q4_K_S ~2,7 GB; Q4_K_M ~2,9 GB; Q5_K_S ~3,2 GB; Q5_K_M ~3,3 GB; Q6_K ~3,7 GB; Q8_0 ~4,7 GB; f16 ~8,8 GB. A estos hay que sumar la memoria del contexto KV cache y, si se usa vision, el mmproj (0,5 GB en Q8_0 o 0,8 GB en f16).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos, las cuantizaciones Q4-Q5 caben en GPUs de consumo con 6-8 GB de VRAM; Q8_0 y f16 requieren 8-12 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM para cuantizaciones Q4/Q5; f16 requiere aproximadamente 10-12 GB considerando contexto.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (el repositorio incluye ficheros mmproj para el componente multimodal, por lo que el runtime debe soportar vision en GGUF). No se ha confirmado soporte en vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Fonzie0.1-4B-GGUF | ~4B (no verificado) | no disponible | cc-by-nc-4.0 | 13 cuantizaciones GGUF + 2 mmproj | Orientado a agente, tool-use, web-search y vision; italiano e ingles |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se han identificado modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin autorizacion expresa del titular. Cualquier despliegue en produccion con fines comerciales requiere licencia adicional.
- El tamano de parametros (4B) procede del nombre del modelo y no ha sido verificado; el recuento de parametros del repositorio no esta verificado.
- Idiomas soportados limitados a italiano e ingles; no se declara soporte de castellano.
- No se dispone de datos de benchmarks, por lo que el rendimiento real en tareas de razonamiento, codigo o matematicas es desconocido.
- Al ser un modelo pequeno (~4B), es previsible una mayor tasa de alucinacion y menor precision en tareas complejas que modelos de mayor tamano, aunque no se documenta empiricamente en la informacion disponible.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion proporcionada.
- La longitud de contexto es desconocida, lo que impide garantizar el comportamiento en conversaciones largas o documentos extensos.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; el autor recomienda Q4_K_S y Q4_K_M como opciones rapidas y Q8_0 como mejor calidad.
- El componente multimodal depende de ficheros mmproj separados; sin ellos, el modelo funciona solo como modelo de texto.
- No se indica si existen cuantizaciones ponderadas/imatrix; el autor senala que no estan disponibles en el momento de la publicacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Fonzie0.1-4B-GGUF
- Modelo base: https://huggingface.co/Haki0x/Fonzie0.1-4B
- Pagina de descarga del autor: https://hf.tst.eu/model#Fonzie0.1-4B-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
