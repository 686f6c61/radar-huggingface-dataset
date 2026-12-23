# cognical/localats-v1-32m-tech-en

## Resumen

LocalATS v1 32M Technical-English ONNX es un modelo encoder compacto de 32 millones de parametros desarrollado por cognical, derivado del encoder jhu-clsp/ettin-encoder-32m. Su proposito no es la generacion de texto, sino la auditoria de curriculos frente a descripciones de puesto: extrae los requisitos del anuncio, los clasifica como Supported, Partial, Not Evidenced o Contradicted y enlaza cada hallazgo con el fragmento del curriculo que lo respalda.

El modelo se distribuye como un unico fichero ONNX de 46,3 MB (49,88 MB junto al tokenizador) pensado para inferencia totalmente local en navegador mediante ONNX Runtime Web WASM, en Node.js y en Python, sin llamadas de red. Trabaja con ventanas de 4.096 tokens y solapamiento de 256 tokens, y esta especializado exclusivamente en roles tecnicos en ingles.

Su relevancia actual reside en el nicho de filtrado de candidatos con privacidad por diseno: al ejecutarse en el cliente, los curriculos no salen del dispositivo, y el autor publica metricas de seguridad (falsos positivos de "Supported") junto a la tasa de acuerdo con una clave de referencia interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (derivado de jhu-clsp/ettin-encoder-32m) |
| Parametros totales | 32 millones (aprox.; tamano del fichero ONNX 46.292.122 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens por ventana (evaluado tambien a 7.999 tokens); solapamiento de 256 tokens |
| Tipos de cuantizacion | No disponible (se distribuye un unico ONNX ya empaquetado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (modelo base MIT; conservar aviso MIT en redistribucion) |
| Formato de pesos | ONNX (`localats-v1-32m-tech-en.onnx`) + `tokenizer.json` + `model_manifest.json` |

## Arquitectura y entrenamiento

El modelo parte del encoder jhu-clsp/ettin-encoder-32m, un transformer encoder de 32 millones de parametros, y se ha especializado en una tarea de emparejamiento de evidencia entre curriculo y descripcion de puesto. La salida no es texto libre: el sistema extrae requisitos, asigna una de cuatro etiquetas de evidencia y produce un score de 0 a 100, con enlaces a los fragmentos del curriculo que sustentan cada decision. El pipeline trocea documentos largos en ventanas de 4.096 tokens con 256 tokens de solapamiento.

No se han publicado detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un encoder de clasificacion y extraccion, esas tecnicas no son el mecanismo habitual. El autor si documenta una capa de "guards" sobre la salida neuronal: sin guards, la salida cruda registra un 32,5 % de falsos apoyos duros y un 25,9 % de falsos apoyos en requisitos must-have, mientras que con guards esas cifras bajan a 0,0 % y 1,9 % respectivamente en la suite adversarial. El runtime de navegador es ONNX Runtime Web WASM, cualificado en Chrome 159.0.8154.112.

## Capacidades

- Extraccion de requisitos a partir de descripciones de puesto en ingles tecnico.
- Clasificacion de evidencia en cuatro clases: Supported, Partial, Not Evidenced y Contradicted.
- Enlazado de cada hallazgo con el fragmento concreto del curriculo que lo respalda (span alignment).
- Calculo de un score de coincidencia de 0 a 100 y de metricas de cobertura.
- Ejecucion 100 % local y offline en navegador (WASM), Node.js y Python, con cero peticiones de red durante la auditoria.
- Capacidad de "preferir Partial antes que un falso Supported" cuando la evidencia es indirecta o esta enterrada en el curriculo (recall conservador del 64,6 % en casos sutiles).
- No dispone de generacion de texto, razonamiento conversacional, codigo, matematicas, vision, tool calling ni modo de pensamiento: es un modelo discriminativo de emparejamiento.

## Casos de uso

- Filtrado previo de candidaturas en portales de empleo: el modelo procesa curriculo y oferta en el cliente y devuelve requisitos cubiertos, parciales y no evidenciados, de modo que el reclutador ve la cobertura antes de abrir el documento completo y sin enviar datos personales a un servidor.
- Auditoria de curriculos en el navegador para cumplimiento de privacidad: al ejecutarse como WASM con cero peticiones de red, encaja en flujos donde el curriculo no puede salir del dispositivo del candidato o del reclutador.
- Verificacion de ajuste de una oferta interna: un equipo tecnico puede pasar una descripcion de puesto propia por el modelo para detectar requisitos ambiguos o imposibles de evidenciar en curriculos reales, ajustando la oferta antes de publicarla.
- Asistencia al candidato en la revision de su propio curriculo: el modelo señala que requisitos de una oferta quedan como Not Evidenced o Partial y enlaza los fragmentos relevantes, sirviendo de lista de comprobacion objetiva.
- Procesamiento por lotes en backend con Python: integrado con `LocalATS.from_onnx`, permite auditar cientos de pares curriculo-oferta en CPU sin GPU, con ventanas de 4.096 tokens y solapamiento de 256.
- Integracion en extensiones o herramientas de escritorio en Node.js: el paquete `@cognical/localats/node` expone `createLocalATS` y `audit`, adecuado para utilidades de escritorio que evaluan ofertas copiadas de una web.
- Triaje de requisitos must-have frente a deseables: el modelo distingue el apoyo en requisitos obligatorios (20,1 % de falsos apoyos end-to-end en held-out, 1,9 % con guards en la suite adversarial), lo que permite priorizar revisiones humanas en los must-have.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Held-out ingles tecnico, ventana 4.096 tokens (Python CPU), acuerdo end-to-end con solapamiento de spans | 73,3 % (Macro-F1 0,658; cobertura de alineacion 94,9 %) |
| Held-out 4.096 tokens, alineacion exacta de spans | 69,6 % (Macro-F1 0,613; cobertura 88,8 %) |
| Ventana secundaria de 7.999 tokens, solapamiento | 73,6 % (Macro-F1 0,664; cobertura 95,5 %) |
| Ventana secundaria de 7.999 tokens, exacto | 70,1 % (Macro-F1 0,619; cobertura 89,4 %) |
| Diagnostico con requisitos pre-marcados, 4.096 tokens | 76,6 % (Macro-F1 0,704) |
| Diagnostico con requisitos pre-marcados, 7.999 tokens | 77,0 % (Macro-F1 0,717) |
| Error del score de match (escala 0-100), end-to-end | MAE 11,63 puntos; sesgo medio -4,89; error maximo 52 |
| Error del score de match, pre-marcado 4.096 tokens | MAE 8,48 puntos; sesgo +0,40 |
| Auditoria ciega independiente, pre-marcado 4.096 | 72,5 % (Wilson 95 %: 66,0-78,1 %) |
| Auditoria ciega, end-to-end solapamiento 4.096 | 71,0 % (64,5-76,8 %) |
| Auditoria ciega, end-to-end exacto 4.096 | 65,2 % (58,5-71,4 %) |
| Auditoria ciega, pre-marcado 7.999 | 71,5 % (65,0-77,2 %) |
| Falso apoyo duro en modos ciegos | 0,0 % |
| Held-out end-to-end, falso apoyo duro (solapamiento / exacto) | 3,5 % / 2,1 % |
| Held-out end-to-end, falso apoyo en must-have (solapamiento / exacto) | 20,1 % / 17,3 % |
| Suite adversarial con guards, falso apoyo duro / must-have | 0,0 % / 1,9 % |
| Suite adversarial sin guards, falso apoyo duro / must-have | 32,5 % / 25,9 % |
| Recall conservador en casos sutiles (Supported) | 64,6 % (identico en Python CPU y Chrome WASM) |
| Chrome WASM, auditoria completa mas lenta de tres (caliente), 2.048 tokens | 1,9 s (1.920,2 ms; limite 5 s) |
| Chrome WASM, auditoria completa mas lenta de tres, 4.073 tokens | 5,8 s (5.800,0 ms; limite 15 s) |
| Concordancia Chrome WASM vs Python CPU a 4.096 tokens | 100 % de etiquetas coincidentes; cero diferencias de contexto; cero flips criticos a falso Supported |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son metricas propias de la tarea de auditoria de curriculos.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse en CPU, tanto en Python como en navegador via WASM. El payload de runtime completo son 49,88 MB (ONNX de 46,29 MB + tokenizador de 3,58 MB).
- VRAM: no aplica en el flujo previsto; no se publican requisitos de GPU. Por tamano (32 M de parametros, ONNX de 46 MB) cabria en cualquier GPU consumer, pero no es el escenario de despliegue documentado.
- GPU recomendadas: no disponible. El autor no documenta despliegue en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, por tamano, aunque la ruta oficial es CPU y navegador.
- Opciones de despliegue: ONNX Runtime Web WASM (navegador, cualificado en Chrome 159.0.8154.112), `localats` en Python (`LocalATS.from_onnx`) y `@cognical/localats/node` en Node.js. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder ONNX de este tipo.
- Latencia y throughput: en Chrome WASM, la auditoria completa mas lenta de tres en caliente tardo 1,9 s a 2.048 tokens y 5,8 s a 4.073 tokens sobre una carga de un solo requisito. El throughput por lotes no esta publicado.
- Almacenamiento: el modelo se descarga en un paso explicito e independiente; las auditorias y recargas offline posteriores no realizan peticiones externas.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. Como referencia estructural, el modelo base jhu-clsp/ettin-encoder-32m comparte arquitectura y tamano (32 M de parametros) pero es un encoder generalista en ingles sin la especializacion en auditoria de curriculos ni el empaquetado ONNX/WASM. Para tareas de emparejamiento semantico generico existirian otras alternativas de la familia de encoders pequenos, pero no hay datos de rendimiento en la informacion proporcionada para establecer una comparacion numerica.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LocalATS v1 32M Technical-English ONNX | 32 M | 4.096 tokens por ventana (evaluado a 7.999) | Auditoria de curriculo frente a oferta (ingles tecnico) | Apache-2.0 (base MIT) | ONNX + tokenizador + manifiesto en Hugging Face |
| jhu-clsp/ettin-encoder-32m | 32 M | No disponible | Encoder generalista en ingles | MIT | Hugging Face |
| Otras alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Especializacion estrecha: solo esta entrenado y evaluado para roles tecnicos en ingles. Otros tipos de puesto y otros idiomas no estan evaluados ni se reclama benchmark no tecnico.
- Verificacion humana pendiente: el autor indica que la verificacion por reclutadores humanos esta pendiente y que las metricas miden acuerdo con una clave de referencia interna, no resultados de contratacion.
- Falsos apoyos en must-have: en held-out end-to-end el falso apoyo en requisitos must-have alcanza el 20,1 % (17,3 % en exacto), muy por encima del falso apoyo duro (3,5 %). Los requisitos obligatorios requieren revision humana.
- Dependencia de los guards: sin la capa de guards, la salida neuronal cruda registra un 32,5 % de falsos apoyos duros en la suite adversarial. Cualquier integracion debe usar el pipeline completo, no el modelo aislado.
- Recall conservador: en casos sutiles el recall de Supported es del 64,6 %, de modo que el modelo prefiere marcar Partial antes que arriesgar un Supported incorrecto; puede infradeclarir evidencia valida.
- Error del score: el MAE end-to-end es de 11,63 puntos sobre 100, con sesgo negativo de -4,89 puntos y un error maximo de 52 puntos. El score no debe usarse como umbral automatico de descarte.
- Cobertura de navegadores: solo Chrome esta cualificado; Safari y Firefox no lo estan. La suite held-out se evaluo en Python CPU y no se repitio en Chrome.
- Reproducibilidad limitada: los conjuntos de evaluacion detallados, los logs crudos y las predicciones por fila son privados, por lo que las cifras no son verificables de forma independiente.
- Licencia: los pesos y el empaquetado son Apache-2.0, pero el modelo base es MIT y hay que conservar su aviso de copyright y la nota MIT en cualquier redistribucion. Revisar `LICENSE`, `NOTICE` y `LICENSE_SUMMARY.md`.
- Repositorio recien creado (21 de diciembre de 2026) con cero descargas y cero likes: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cognical/localats-v1-32m-tech-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Sitio web: https://localats.com/
- Comprobador offline: https://app.localats.com/
- Benchmarks: https://localats.com/benchmarks/
