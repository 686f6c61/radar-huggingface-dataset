# mradermacher/OFL-27B-Uncensored-GGUF

## Resumen

OFL-27B-Uncensored-GGUF es la distribucion en formato GGUF del modelo OpenferenceLabs/OFL-27B-Uncensored, un modelo de 27.320 millones de parametros derivado de la familia Qwen3. La cuantizacion la firma mradermacher, un publicador habitual de versiones GGUF de modelos abiertos, y el resultado esta pensado para ejecucion local con llama.cpp, Ollama y otros motores compatibles con este formato. El modelo base es un ajuste "abliterated" y "uncensored": se ha eliminado o atenuado el alineamiento de seguridad del modelo original, orientandolo a roleplay y a conversacion sin filtros.

La ficha tecnica del autor es escasa: solo declara idioma ingles, licencia Apache 2.0 con nombre de licencia "qwen3", y una serie de etiquetas (openference, uncensored, abliterated, roleplay, custom-identity). No se documentan datos de entrenamiento, contexto maximo ni resultados de benchmarks, por lo que gran parte de las especificaciones quedan como "no disponible". El repositorio incluye tambien ficheros mmproj, lo que sugiere soporte multimodal en el modelo base, aunque no se detalla la naturaleza de esa capacidad.

Su relevancia actual es practica: ofrece una via sencilla de desplegar un modelo de 27B sin censura en hardware de consumo o servidores modestos, con un abanico amplio de cuantizaciones (de Q2_K a Q8_0) que permite ajustar el equilibrio entre calidad y VRAM. Es, sin embargo, un modelo con caveats importantes de seguridad y con muy poca documentacion tecnica publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (derivada de Qwen3; detalles no disponibles) |
| Parametros totales | 27.320.697.856 (27,32B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 (license_name: qwen3) |
| Formato de pesos | GGUF (cuantizaciones estaticas); repo de 192,3 GB |
| Modelo base | OpenferenceLabs/OFL-27B-Uncensored |
| Cuantizador | mradermacher |
| Etiquetas | openference, uncensored, abliterated, roleplay, qwen3, custom-identity |
| Compatibilidad de endpoints | endpoints_compatible |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base. Por el nombre y las etiquetas (qwen3), se trata de una variante de la familia Qwen3 de 27B, presumiblemente un transformer denso con atencion por ventanas y posible atencion lineal, pero estos extremos no se confirman en la informacion proporcionada. La cuantizacion se ha realizado con la herramienta de mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf), generando cuantizaciones estaticas y un conjunto separado de cuantizaciones ponderadas/imatrix en el repositorio hermano OFL-27B-Uncensored-i1-GGUF.

El rasgo distintivo del modelo base es el proceso de "abliteration": una tecnica de modificacion de pesos orientada a reducir el rechazo del modelo ante peticiones que el alineamiento original bloquearia. No se documentan en la model card ni el volumen de tokens de entrenamiento, ni la composicion del dataset, ni si hubo RLHF o DPO. Tampoco se especifica la innovacion tecnica de la variante "custom-identity" mas alla de la etiqueta. La presencia de ficheros mmproj indica que el modelo base incorpora un proyector multimodal, aunque no se detalla que modalidades cubre.

## Capacidades

- Generacion de texto conversacional y roleplay, el uso principal declarado por el autor.
- Modo "uncensored"/abliterated: responde sin los filtros de seguridad habituales del modelo original.
- Identidad personalizada ("custom-identity"): el modelo base permite definir una identidad de personaje.
- Soporte multimodal probable: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que sugiere capacidad de vision o entrada multimodal, aunque no se especifica.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible indica que puede servirse mediante APIs compatibles con el formato de chat.
- Idiomas: solo se declara ingles. No hay evidencia de capacidades multilingues.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay y ficcion interactiva: el modelo esta afinado explicitamente para roleplay sin restricciones, con identidad personalizable, lo que lo hace adecuado para narrativa conversacional y juegos de rol por turnos en local.
- Personajes virtuales con identidad propia: la etiqueta "custom-identity" permite fijar la personalidad y el trasfondo de un personaje, util en prototipos de compania conversacional o simulaciones.
- Investigacion sobre alineamiento y seguridad: al ser una variante abliterated, sirve para estudiar como se comporta un modelo sin censura frente a uno alineado, comparando tasas de rechazo y respuestas.
- Generacion creativa sin filtros: escritura de guiones, dialogos o contenido adulto en entornos controlados donde el operador asume la responsabilidad del contenido.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_S y Q4_K_M (15,9 y 17,1 GB) permiten ejecutar el modelo en GPUs de 24 GB o en configuraciones con offload a CPU, sin depender de servicios en la nube.
- Prototipado de asistentes conversacionales en ingles: con contexto de chat y compatibilidad de endpoints, se puede integrar en un backend local para pruebas de producto antes de pasar a un modelo alineado en produccion.
- Evaluacion de cuantizaciones: los distintos niveles disponibles (de Q2_K a Q8_0) permiten medir el impacto de la cuantizacion en la calidad de un modelo de 27B para tareas de roleplay.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano de fichero, sin contar overhead de contexto):
  - Q2_K: 11,3 GB
  - Q3_K_S: 12,4 GB; Q3_K_M: 13,8 GB; Q3_K_L: 15,0 GB
  - IQ4_XS: 15,8 GB; Q4_K_S: 15,9 GB; Q4_K_M: 17,1 GB
  - Q5_K_S: 19,1 GB; Q5_K_M: 19,7 GB
  - Q6_K: 22,5 GB
  - Q8_0: 29,1 GB
  - mmproj: 0,7 GB (Q8_0) o 1,0 GB (f16), adicional si se usa la parte multimodal
- GPUs recomendadas: para Q8_0, una GPU de 32 GB o mas (A100 40 GB, H100, RTX 5090 32 GB). Para Q4_K_M, una RTX 4090 de 24 GB es suficiente. Para Q2_K o Q3, GPUs de 12-16 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (Q4_K_M y superiores hasta Q6_K con margen), RTX 3090 (24 GB) y GPUs de 16 GB con cuantizaciones Q3. En GPUs de 12 GB solo con Q2_K o Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Tambien existen cuantizaciones imatrix en el repositorio OFL-27B-Uncensored-i1-GGUF para mayor calidad a igual tamano.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OFL-27B-Uncensored-GGUF (este) | 27,32B | no disponible | Apache 2.0 (qwen3) | GGUF | Roleplay, abliterated, solo ingles |
| OpenferenceLabs/OFL-27B-Uncensored | 27,32B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| Qwen3 27B (familia original) | ~27B | no disponible | Apache 2.0 | safetensors, GGUF | Alineado y con filtros de seguridad; referencia de calidad |
| OFL-27B-Uncensored-i1-GGUF | 27,32B | no disponible | Apache 2.0 | GGUF (imatrix) | Misma base, cuantizaciones ponderadas de mayor calidad |

La comparacion con modelos de otros autores queda como "no disponible" al no contar con datos de rendimiento del modelo ni de alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: el proceso de abliteration elimina o reduce los filtros de seguridad, por lo que puede generar contenido ofensivo, ilegal o danino. No es apto para aplicaciones de cara al publico sin moderacion adicional.
- Solo ingles: no se declara soporte de castellano ni de otros idiomas; el rendimiento fuera del ingles es incierto.
- Riesgo de alucinacion: no hay datos de evaluacion; al ser un ajuste de rol, la fidelidad factual puede degradarse respecto al modelo original.
- Licencia: se declara Apache 2.0, pero el campo license_name es "qwen3" y el enlace de licencia apunta a Qwen3.8-27B. Conviene verificar los terminos exactos del modelo base antes de uso comercial.
- Documentacion escasa: no se publican contexto maximo, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad objetiva.
- Cuantizaciones bajas: Q2_K y Q3_K_M degradan la calidad de forma notable (el propio autor marca Q3_K_M como "lower quality").
- La parte multimodal (mmproj) no esta documentada; su funcionamiento y fiabilidad no estan garantizados.
- El modelo base puede incorporar sesgos del corpus de entrenamiento de Qwen3, no evaluados en esta variante.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OFL-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/OpenferenceLabs/OFL-27B-Uncensored
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/OFL-27B-Uncensored-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#OFL-27B-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- Licencia referenciada: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
