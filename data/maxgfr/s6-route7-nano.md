# maxgfr/s6-route7-nano

## Resumen

s6-route7-nano es un enrutador de herramientas (tool router) de 3,7 MB desarrollado por maxgfr dentro del proyecto skycmd. Resuelve una tarea muy concreta: dada una peticion y una lista de hasta 7 herramientas (cada una con nombre y una frase descriptiva), asigna una probabilidad a cada opcion, incluida la opcion "ninguna de estas herramientas encaja", y responde "pregunta al usuario" cuando la probabilidad maxima queda por debajo de un umbral fijado (τ_ask7 = 0,762097). No es un modelo generativo: es un clasificador de texto con pipeline text-classification.

Su relevancia es poco habitual: el autor lo publica como resultado negativo. El modelo no supero su puerta de evaluacion preregistrada (fallan G1, G2, G3 y G6) y la model card lo declara explicitamente como "publicado como resultado, no para su uso". En la prueba T5-tools, con 2.000 peticiones nuevas sobre 262 servidores MCP, acierta el 0,5610 frente al 0,5675 de BM25, un baseline que no cuesta ningun byte de modelo, y su calibracion es deficiente (ECE 0,1845 frente a un umbral de 0,05). Es, por tanto, un caso de estudio sobre honestidad metodologica tanto como un artefacto tecnico.

Tecnicamente combina dos piezas: una parte de modelo ternaria de 2,4 MB (5.587.201 parametros) y una copia de 4 bits del embedding estatico minishlab/potion-base-2M, fusionadas opcion por opcion mediante `p(i) ∝ (p_model(i) · p_embedding(i))^0.7`, renormalizada sobre las opciones. Se distribuye en formato GGUF y se ejecuta en WASM (Rust) en 13,87 ms por peticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Enrutador de decisiones con embedding estatico (potion-base-2M) fusionado con una cabeza de modelo ternaria; inferencia en Rust/WASM |
| Parametros totales | 974.424 (safetensors); 5.587.201 en la parte de modelo ternaria segun model card |
| Parametros activos | No es MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria (parte de modelo) y 4 bits (copia del embedding potion-base-2M) |
| Idiomas soportados | Ingles (en), frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo tiene la misma forma que su predecesor s6-route: una parte de modelo de 2,4 MB con pesos ternarios (5.587.201 parametros) y una copia cuantizada a 4 bits del embedding estatico minishlab/potion-base-2M. La salida se obtiene fusionando ambas distribuciones de probabilidad opcion por opcion con la formula `p(i) ∝ (p_model(i) · p_embedding(i))^0.7`, renormalizada sobre el conjunto de opciones (hasta 7 herramientas mas la opcion "ninguna"). El modelo lee el score BM25 de cada herramienta dentro del propio texto de la opcion, lo que lo convierte en un hibrido entre recuperacion lexica y clasificacion aprendida.

La parte de modelo se reentreno desde el mismo preentrenamiento sobre datos reconstruidos especificamente para eliminar las pistas (cues) que permitian a una regla acertar la herramienta sin leer la peticion. El entrenamiento uso el dataset maxgfr/skycmd-route7 y la evaluacion se realizo sobre skycmd-route7 y skycmd-route. La puerta de evaluacion es preregistrada (documentos s6-route4 a s6-route7 en el repositorio skycmd), con seis condiciones G1-G6 que cubren comparacion contra BM25, robustez a distractores, calibracion, fidelidad WASM/Python y rendimiento en conjuntos previos. No se documentan datos sobre RLHF, DPO ni volumen de tokens de entrenamiento.

## Capacidades

- Clasificacion de texto para enrutamiento de herramientas: asigna probabilidad a cada una de hasta 7 herramientas mas la opcion "ninguna".
- Deteccion de abtencion: devuelve "pregunta al usuario" cuando la probabilidad maxima cae por debajo de τ_ask7 = 0,762097.
- Integracion de scores BM25 en la decision, leyendo el score de cada herramienta dentro del texto de su opcion.
- Ejecucion en navegador via WASM (SIMD128), con 13,87 ms por peticion y lista de herramientas cacheada.
- Fidelidad numerica alta entre la implementacion WASM y la referencia en Python: diferencia maxima de probabilidad de 9,1e-7 y coincidencia en 200 de 200 casos.
- Soporte bilingue limitado a ingles y frances.
- No soporta generacion de texto, razonamiento multi-paso, tool calling generativo, vision, audio ni modo thinking. Es exclusivamente un clasificador de enrutamiento.

## Casos de uso

- Enrutamiento de peticiones a servidores MCP: dado un mensaje de usuario y un catalogo de herramientas de un servidor MCP, el modelo selecciona la herramienta adecuada o indica que ninguna encaja, con la salvedad de que su rendimiento (0,5610) no supera a BM25 (0,5675) en el conjunto de prueba T5-tools.
- Filtro de abtencion en asistentes: la opcion "ninguna" y el umbral τ_ask7 permiten derivar al usuario a atencion humana cuando la confianza es baja, aunque la calibracion deficiente (ECE 0,1845) limita la fiabilidad de ese umbral en produccion.
- Clasificacion ligera en el navegador: con 3,7 MB y ejecucion WASM en 13,87 ms, puede desplegarse en clientes web sin backend para preclasificar intenciones antes de llamar a un modelo mayor.
- Reproduccion de resultados negativos: sirve como artefacto verificable para replicar la puerta de evaluacion y estudiar por que un enrutador aprendido no supera a BM25 en dominios fuera de su distribucion de entrenamiento.
- Investigacion sobre calibracion: el ECE de 0,1845 y el exceso de respuestas "ninguna" bajo nombres enmascarados (0,3345 frente a una tasa real de 0,20) lo convierten en material para estudiar sesgos de abtencion en clasificadores pequenos.
- Enrutamiento en entornos con restricciones de memoria extrema: donde no cabe un modelo generativo, el par de ficheros de 3.692.288 bytes ofrece una linea base funcional, siempre que se acepte su rendimiento cercano a BM25.
- Docencia y auditoria metodologica: la preregistracion completa (G1-G6) y los ficheros gate.json y readings.json permiten ensenar evaluacion rigurosa de modelos con resultados negativos.

## Benchmarks y rendimiento

Los datos proceden de la model card y de runs/s6-route7/gate.json, leidos el 19/11/2026. El conjunto T5-tools contiene 2.000 peticiones de 262 servidores, 1.600 con herramienta correcta y 400 con "ninguna" correcta; el azar es c = 1/7 en las peticiones con herramienta correcta.

| Prueba | Condicion | Medido | Veredicto |
|---|---|---|---|
| G1 | Par menos BM25 (limite inferior del bootstrap > 0) | 0,5610 frente a 0,5675: −0,0065 [−0,0235, +0,0120] | Falla |
| G1 | Par menos potion-cos-4bit (su parte de embedding) | 0,5610 frente a 0,5025: +0,0585 [+0,0380, +0,0800] | Pasa |
| G1 | Par por encima de su parte de modelo | 0,5610 frente a 0,4905 | Pasa |
| G2 (a) | Distractor reescrito por el profesor: responde a el en <= 0,1929 de 1.600 | Nombres reales 0,0494 (+0,0238); enmascarados 0,0513 (+0,0287) | Pasa |
| G2 (b) | Nombres enmascarados: par >= embedding − 0,02 | 0,5440 frente a 0,4750 − 0,02 | Pasa |
| G2 (c) | Nombres enmascarados: "ninguna" respondida en 0,10-0,30 (real 0,20) | 0,3345 | Falla |
| G3 | ECE (15 bins) en T5-tools <= 0,05 | 0,1845 | Falla |
| G4 | WASM frente a referencia Python, 200 casos | 9,1e-7 de diferencia, 200 de 200 | Pasa |
| G4 | WASM SIMD128 mediana <= 60 ms por peticion | 13,87 ms | Pasa |
| G4 | Los dos ficheros <= 4.000.000 bytes | 3.692.288 bytes | Pasa |
| G5 | T2-tools (945 casos) | 0,8815 | Pasa |
| G6 (a) | Modelo entrenado con la peticion oculta: acierta al azar | 0,1406 (azar 0,1429) | Pasa |
| G6 (b) | Par con la peticion oculta | 0,1969 (umbral 0,1929; limite superior del servidor 0,2350 frente a 0,2229) | Falla |

La parte de embedding congelada por si sola ya alcanza 0,1931 en la condicion de peticion oculta, por encima del par completo (0,1969), lo que sugiere que la parte de modelo apenas aporta senal cuando la peticion no es visible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el par de ficheros ocupa 3.692.288 bytes (unos 3,7 MB), por lo que cabe en memoria de cualquier dispositivo.
- GPU recomendadas: no requiere GPU; la inferencia de referencia es en Rust y la demo corre en WASM sobre CPU del navegador.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU (navegador, microcontroladores con WASM, funciones serverless).
- Opciones de despliegue: motor propio del proyecto skycmd (crates/sky-infer, 100 % Rust), compilacion a WASM para navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: mediana de 13,87 ms por peticion en WASM SIMD128 con la lista de herramientas cacheada. No se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en T5-tools | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| s6-route7-nano | 974.424 (safetensors); 5.587.201 en parte ternaria | No disponible | 0,5610 | Apache 2.0 | Hugging Face, GGUF, WASM |
| s6-route | No disponible en la informacion | No disponible | No disponible | No disponible | Hugging Face (router publicado en uso) |
| BM25 (baseline) | 0 | No disponible | 0,5675 | No aplica | Cualquier implementacion |
| potion-base-2M (embedding estatico) | No disponible | No disponible | 0,5025 (potion-cos-4bit) | No disponible | Hugging Face, minishlab |

La comparativa significativa es contra BM25: el enrutador no lo supera en el conjunto de prueba, y esa es precisamente la razon por la que la puerta G1 falla y el modelo se publica como resultado negativo.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo fallo su puerta de evaluacion y que se publica como resultado, no para su uso en produccion.
- No supera a BM25 en T5-tools (0,5610 frente a 0,5675), un baseline sin coste de modelo.
- Calibracion deficiente: ECE de 0,1845 frente a un umbral de 0,05, lo que invalida el uso del umbral τ_ask7 como mecanismo fiable de abtencion.
- Sesgo de abtencion: bajo nombres enmascarados responde "ninguna" en el 0,3345 de los casos cuando la tasa real es 0,20.
- La parte de modelo apenas aporta senal cuando la peticion esta oculta (0,1406, practicamente el azar de 0,1429), y el par completo (0,1969) falla su umbral; el embedding congelado por si solo ya alcanza 0,1931.
- Idiomas limitados a ingles y frances; no se documenta soporte de castellano.
- No es un modelo generativo: no sirve para generacion de texto, codigo, matematicas, vision ni razonamiento multi-paso.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el propio autor desaconseja su uso; cualquier despliegue en produccion asume el riesgo de un rendimiento no superior a un baseline lexico.
- El modelo esta entrenado sobre un catalogo de hasta 7 herramientas; no se documenta comportamiento con listas mayores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxgfr/s6-route7-nano
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/maxgfr/s6-route7-nano
- Repositorio de codigo (Rust): https://github.com/maxgfr/skycmd
- Pagina de resultados (incluye fallos): https://maxgfr.github.io/skycmd/results/#s6-route7-nano-failed
- Informe tecnico: https://maxgfr.github.io/skycmd/paper/
- Benchmarks detallados: https://github.com/maxgfr/skycmd/blob/main/BENCH.md#s6-route7-nano-s6-route-v7-the-router-retrained-without-its-shortcut-pre-registered-gate-failed
- Resultados de la puerta: https://github.com/maxgfr/skycmd/blob/main/runs/s6-route7/gate.json
- Lecturas de evaluacion: https://github.com/maxgfr/skycmd/blob/main/runs/s6-route7/readings.json
- Preregistracion v7: https://github.com/maxgfr/skycmd/blob/main/docs/s6-route7-prereg.md
- Preregistracion v6 (puerta G6): https://github.com/maxgfr/skycmd/blob/main/docs/s6-route6-prereg.md
- Preregistracion v5: https://github.com/maxgfr/skycmd/blob/main/docs/s6-route5-prereg.md
- Preregistracion v4 (datos y G1-G5): https://github.com/maxgfr/skycmd/blob/main/docs/s6-route4-prereg.md
- Dataset de entrenamiento y prueba: https://huggingface.co/datasets/maxgfr/skycmd-route7
- Dataset de prueba adicional: https://huggingface.co/datasets/maxgfr/skycmd-route
- Modelo base del embedding: https://huggingface.co/minishlab/potion-base-2M
- Router predecesor publicado: https://huggingface.co/maxgfr/s6-route
- Space con todos los demos y veredictos: https://huggingface.co/spaces/maxgfr/skycmd
