# cognical/localats-v2-24m-tech-en

## Resumen

LocalATS v2 24M Browser Compact (Technical-English) es un modelo de emparejamiento de evidencias entre curriculos y descripciones de puesto, desarrollado por cognical. Su funcion no es generar texto, sino auditar hasta que punto un curriculo respalda cada requisito de una oferta de trabajo, clasificando cada requisito como Supported, Partial, Not Evidenced o Contradicted y enlazando cada veredicto con el fragmento exacto del curriculo que lo justifica.

El modelo esta disenado para inferencia local en el navegador mediante WebAssembly, asi como en Node.js y Python sobre CPU por medio de ONNX Runtime, con un paquete total de 38,64 MB. El identificador del modelo indica 24M de parametros y la model card declara una ventana de contexto de hasta 7.999 tokens, con una ventana deslizante por defecto de 4.096 tokens y 256 tokens de solapamiento.

Es relevante porque demuestra que una tarea de evaluacion estructurada y sensible, como la criba de candidatos, se puede ejecutar integramente en el dispositivo sin peticiones externas ni subida de datos. La model card reporta resultados agregados en tareas tecnicas en ingles, con una tasa de soporte erroneo de 0,0% en la suite adversaria de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ONNX; el autor no detalla la arquitectura) |
| Parametros totales | 24M (segun el nombre del modelo; no detallado en la model card) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | Hasta 7.999 tokens; ventana deslizante por defecto de 4.096 tokens con solapamiento de 256 tokens |
| Tipos de cuantizacion | no disponible (se distribuye un unico ONNX de 37.070.972 bytes) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (conservar aviso MIT del upstream en `NOTICE` al redistribuir) |
| Formato de pesos | ONNX (`localats-v2-24m-tech-en.onnx`), `tokenizer.json`, `model_manifest.json` |

Otros datos del paquete: version del pack 2.0.0, LocalATS SDK 2.0.0, tamano total de 38.642.917 bytes (38,64 MB), fecha de creacion 2026-12-26 y ultima actualizacion 2026-12-30.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo: la model card no especifica si se trata de un transformer, de un encoder o de otro tipo de red, ni aporta datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni el uso de tecnicas como RLHF o DPO.

Lo que si se documenta es el diseno funcional y de despliegue. El modelo recibe un curriculo y una descripcion de puesto, descompone los requisitos del puesto, asigna un nivel de evidencia a cada uno y devuelve un informe con puntuacion y veredicto, evidencias enlazadas a extractos exactos del curriculo y una fecha de evaluacion. El modelo se ejecuta sobre ONNX Runtime en CPU y en WebAssembly, sin dependencias de GPU y sin llamadas de red. La evaluacion publicada combina juicios de modelos frontera usados como referencia (gpt-6.2-sol, Gemini 3.1 Pro, Claude Opus 5.5 y GPT-6.3 Astra), con consenso de dos jueces; el autor indica que los conjuntos de evaluacion detallados, los registros brutos y las predicciones por fila no son publicos.

## Capacidades

- Emparejamiento requisito por requisito entre curriculo y descripcion de puesto, con cuatro niveles de evidencia: Supported, Partial, Not Evidenced y Contradicted.
- Trazabilidad: cada hallazgo se enlaza a un extracto concreto del curriculo, lo que permite auditar manualmente la decision.
- Puntuacion agregada y veredicto por auditoria, ademas de la fecha de evaluacion como parametro de entrada.
- Ejecucion offline en navegador (WASM), Node.js y Python sobre CPU, sin peticiones externas.
- Procesamiento de documentos largos mediante ventana deslizante con solapamiento.
- Deteccion de contradicciones explicitas (nivel Contradicted) frente a requisitos simplemente no respaldados.
- No soporta generacion de texto libre, razonamiento abierto, codigo, matematicas, vision, audio, tool calling ni capacidades de agente segun la informacion disponible.

## Casos de uso

- Criba previa de candidaturas en un ATS propio: el modelo recibe el curriculo y la descripcion del puesto y devuelve el nivel de evidencia de cada requisito con su extracto justificativo, de modo que el equipo de seleccion revisa solo los requisitos Partial o Not Evidenced.
- Auditoria de confidencialidad en el navegador: al ejecutarse en WebAssembly con 0 bytes subidos y 0 peticiones externas verificadas, un candidato puede comprobar su propio curriculo frente a una oferta sin que el documento salga de su equipo.
- Validacion de requisitos must-have en portales de empleo: el nivel Contradicted y la tasa de soporte erroneo en must-have de 1,9% permiten filtrar requisitos que el candidato niega explicitamente, reduciendo falsos positivos en el filtro automatico.
- Procesamiento por lotes en servidor sin GPU: un proceso Node.js con ONNX Runtime puede auditar curriculos en CPU, con un coste por documento bajo y sin dependencia de proveedores externos.
- Revision de calidad de descripciones de puesto: ejecutando el modelo con curriculos de referencia se detectan requisitos que no aparecen respaldados en el mercado, utiles para reformular la oferta.
- Integracion en formularios y extensiones de navegador: el paquete de 38,64 MB cabe en un plugin y la auditoria en caliente de 12 requisitos tiene una mediana de 1,12 s en Chromium sobre Apple M1 de 8 nucleos.
- Investigacion reproducible sobre evaluacion justificable: el esquema de evidencias enlazadas al texto permite estudiar la fiabilidad de la evaluacion automatizada sin depender de modelos propietarios.

## Benchmarks y rendimiento

Los resultados publicados son tasas agregadas sobre empleos tecnicos en ingles no vistos y sobre una suite adversaria de seguridad. El autor indica que los conjuntos detallados y las predicciones por fila no son publicos.

| Metrica | Resultado |
|---|---|
| Consenso de dos jueces (pre-marcado) | 77,6% |
| OpenAI gpt-6.2-sol como juez | 83,3% |
| Gemini 3.1 Pro como juez | 91,4% |
| Claude Opus 5.5 como juez | 75,4% |
| GPT-6.3 Astra como juez | 69,6% |
| Extremo a extremo, consenso | 76,4% |
| Extremo a extremo, Claude | 73,9% |
| Extremo a extremo, Astra | 68,1% |
| Posicion relativa frente a gpt-6.2-sol | 93% de su puntuacion |
| Posicion relativa frente a Gemini 3.1 Pro | 85% de su puntuacion |
| Suite adversaria: soporte erroneo en dificiles | 0,0% |
| Suite adversaria: soporte erroneo en must-have | 1,9% |
| Suite adversaria: recall de Supported | 87,5% (+4,2 pp frente a v1 32M) |
| Auditoria en caliente de 12 requisitos (Chromium 160 WASM, M1 8 nucleos) | 1,12 s de mediana |
| Carga en frio | 1,31 s |
| Auditorias sinteticas de ~4.000 palabras | 4,49 s frente a 5,80 s de v1 32M (22,6% mas rapido) |
| Tamano del paquete | 38,64 MB, frente a 49,88 MB de v1 32M (22,5% menor) |

## Requisitos de hardware

- Inferencia solo en CPU: el modelo se distribuye exclusivamente en ONNX y no requiere GPU.
- Memoria: el paquete ocupa 38,64 MB en disco o red; el consumo de RAM en tiempo de ejecucion no se detalla en la informacion disponible.
- Cabe en cualquier equipo con navegador moderno (WebAssembly) o con Node.js y Python, incluidos portatiles basicos y telefono movil.
- GPU recomendadas: no aplica; el autor no publica requisitos de GPU ni datos para aceleracion por GPU.
- Despliegue: ONNX Runtime en Python y Node.js via `@cognical/localats/node`, y WASM en navegador con el SDK LocalATS 2.0.0. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, ni seria aplicable a un modelo de este tipo.
- Latencia: mediana de 1,12 s para 12 requisitos en caliente y 1,31 s en carga en frio en Chromium 160 WASM sobre Apple M1 de 8 nucleos; 4,49 s para auditorias sinteticas de ~4.000 palabras en Chromium 159.
- Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LocalATS v2 24M Browser Compact | 24M | Hasta 7.999 tokens | Emparejamiento de evidencias curriculo-puesto, solo ingles | Apache-2.0 | ONNX + SDK, Hugging Face |
| LocalATS v1 32M (archivado) | 32M | no disponible | Misma tarea, version anterior | no disponible en la informacion | Paquete de 49,88 MB, referencia en la model card |
| Modelos frontera usados como referencia (gpt-6.2-sol, Gemini 3.1 Pro, Claude Opus 5.5, GPT-6.3 Astra) | no disponible | no disponible | Proposito general, juicio de evaluacion | Propietaria | API comercial; no ejecutables en local |
| Modelos abiertos de proposito general de 20-30M parametros | no disponible | no disponible | Generacion de texto | diversas | no comparable: no realizan evaluacion por requisitos con evidencias enlazadas |

No se dispone de otros modelos abiertos especializados en emparejamiento de evidencias curriculo-puesto en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado y evaluado solo para puestos tecnicos en ingles; no se ha evaluado con otras familias profesionales ni con otros idiomas.
- La evaluacion mide la alineacion con la gradacion de evidencias por requisito, no resultados de contratacion; debe usarse como ayuda de verificacion inspeccionable, nunca como decision autonoma de contratacion.
- Riesgo de alucinacion acotado pero no nulo: la suite adversaria reporta 1,9% de soporte erroneo en requisitos must-have, por lo que las conclusiones Supported en requisitos criticos requieren revision humana.
- Los datos de evaluacion detallados, registros brutos y predicciones por fila no son publicos, lo que impide reproducir los resultados agregados de forma independiente.
- No proporciona generacion de texto ni justificaciones redactadas: las salidas se limitan a niveles de evidencia, extractos y puntuacion.
- Contexto maximo de 7.999 tokens con ventana deslizante de 4.096 y solapamiento de 256; documentos muy largos se procesan por fragmentos y la coherencia entre fragmentos no esta cuantificada en la informacion disponible.
- Al redistribuir, la licencia Apache-2.0 exige conservar los avisos de copyright y la nota MIT del upstream en el fichero `NOTICE`.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no hay pipeline declarado: la madurez de la libreria SDK y su mantenimiento no se pueden verificar con datos publicos.
- El modelo tiene una fecha de creacion de 2026-12-26, por lo que su adopcion en produccion esta poco contrastada.

## Enlaces

- Hugging Face: https://huggingface.co/cognical/localats-v2-24m-tech-en
- Web del proyecto: https://localats.com/
- Comprobador offline: https://app.localats.com/
- Benchmarks: https://localats.com/benchmarks/
