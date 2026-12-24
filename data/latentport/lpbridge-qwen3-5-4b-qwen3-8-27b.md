# latentport/LPBridge-Qwen3.5-4b-Qwen3.8-27b

## Resumen

LPBridge-Qwen3.5-4b-Qwen3.8-27b es un puente de estado aprendido y direccional desarrollado por Simon P. Villani (LatentPort) que traduce el estado interno de Qwen/Qwen3.5-4B al de Qwen/Qwen3.8-27B. No es un modelo de lenguaje autonomo: es un artefacto de transferencia que convierte claves y valores de atencion, historial de convolucion, memoria recurrente y el estado oculto terminal del modelo origen para que el modelo destino continue la generacion sin tener que hacer prefill del contexto historico completo.

El checkpoint ocupa 5,3 GB en el repositorio y expone 662.048.891 parametros segun los metadatos del Hub, que corresponden a los tensores del puente y no a un modelo base. Se distribuye en safetensors y en un GGUF nativo (`bridge/translator.F32.gguf`), y declara compatibilidad con backends bf16 y nf4 a traves del runtime LatentPort 0.4.2 o superior sobre Python 3.11+ y PyTorch con CUDA.

Su relevancia actual es de optimizacion de inferencia: permitir que un modelo pequeno atienda la fase de prefill y transfiera el estado a un modelo mayor evita recalcular el contexto en el destino, reduciendo el tiempo hasta el primer token (TTFT) en cargas repetidas o conversaciones largas. La licencia es Apache-2.0 para los pesos del puente y el codigo, mientras que los modelos base conservan sus licencias originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puente de transferencia de estado entre dos transformers (no es un transformer autonomo); traduce KV-cache, historial de convolucion, estado recurrente y hidden state terminal |
| Parametros totales | 662.048.891 (metadatos del Hub, correspondientes a los tensores del puente) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; depende del par fijado Qwen3.5-4B a Qwen3.8-27B |
| Tipos de cuantizacion | bf16, nf4 y GGUF (tensor F32 en el artefacto GGUF) |
| Idiomas soportados | No disponibles (los hereda de los modelos base) |
| Licencia | Apache-2.0 (pesos del puente y codigo); modelos base bajo sus licencias upstream |
| Formato de pesos | safetensors y GGUF (`bridge/translator.F32.gguf`) |

## Arquitectura y entrenamiento

El artefacto implementa una transformacion direccional de estado latente entre dos modelos de la familia Qwen: un origen de 4B (Qwen/Qwen3.5-4B) y un destino de 27B (Qwen/Qwen3.8-27B). La operacion `bridge.translate(state)` mapea las claves y valores de atencion, el historial de convolucion, la memoria recurrente y el estado oculto terminal del origen a los tensores equivalentes del destino, de modo que este ultimo puede retomar la generacion sin realizar prefill del historico.

El checkpoint contiene correcciones separadas para el modo con `thinking=True` y `thinking=False`, seleccionables en tiempo de carga. El repositorio incluye `latentport.json` con identidades de modelo, nombres de ficheros y recibos SHA-256, asi como `bridge_config.json` que describe la operacion; los safetensors contienen parametros de inferencia y estadisticas de poblacion. No se documenta en la informacion disponible el volumen de tokens, la composicion del dataset ni el metodo de optimizacion (RLHF, DPO, etc.) empleado para entrenar el puente. Tampoco hay datos sobre tecnicas como decodificacion especulativa o attention linear.

## Capacidades

- Transferencia de estado cross-model entre Qwen3.5-4B y Qwen3.8-27B, incluyendo KV-cache, historial de convolucion, memoria recurrente y hidden state terminal.
- Continuacion de generacion en el modelo destino sin prefill del contexto historico.
- Soporte de dos modos de puente diferenciados: `thinking=True` y `thinking=False`.
- Compatibilidad con backends bf16, nf4 y GGUF dentro del runtime LatentPort.
- Gestion de conversaciones multi-turno mediante `port.composite.session()`.
- Captura de estado desde el modelo origen con `port.source.capture(...)` y ejecucion de preguntas sobre la sesion transferida.
- No es un modelo autonomo: no genera texto por si mismo ni soporta tool calling, agentes, vision, audio ni capacidades multilingues propias.

## Casos de uso

- Aceleracion de conversaciones multi-turno: el modelo origen (4B) atiende el prefill del historico y el puente transfiere el estado al destino (27B), que responde sin recalcular el contexto; adecuado para sesiones largas donde el TTFT del destino resultaria costoso.
- Enrutado por coste en produccion: usar el modelo pequeno para turnos triviales o de sondeo y delegar en el 27B solo cuando se requiere capacidad, transfiriendo el estado en lugar de repetir el contexto.
- Sistemas con contexto persistente en servidor: mantener el estado residente en el modelo origen y transferirlo puntualmente al modelo mayor, reduciendo el consumo de memoria del destino al no almacenar el KV-cache historico.
- Prototipado y evaluacion de arquitecturas: comparar el comportamiento del 27B con estado derivado del 4B frente a un prefill nativo, controlando los dos modos (`thinking=True` y `thinking=False`) con el mismo estado inicial.
- Investigacion sobre interoperabilidad de representaciones internas: el puente expone una transformacion explicita y verificable (recibos SHA-256 en `latentport.json`) util para estudiar alineamiento de espacios latentes entre modelos de distinto tamano.
- Optimizacion de presupuesto de GPU en despliegues heterogeneos: ejecutar el prefill en una GPU menor (4B) y mover el estado a una GPU con el 27B, aprovechando la independencia del backend (bf16, nf4, GGUF) frente a la operacion de traduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que existen registros historicos de exito en tareas y TTFT de un puente 4B a 27B anterior en `docs/benchmarks.md`, pero advierte explicitamente que esas cifras no establecen la calidad de este checkpoint.

## Requisitos de hardware

- Runtime: LatentPort 0.4.2 o superior, Python 3.11+, PyTorch con CUDA y las dependencias del backend elegido (bf16, nf4 o gguf).
- Repositorio del puente: 5,3 GB, a anadir sobre los pesos de los modelos base, que se obtienen por separado.
- VRAM: no disponible de forma especifica para el puente; como orientacion, el puente en bf16 ocupa del orden de 1,3 GB para 662 M de parametros, a los que se suma el modelo origen (4B) y el destino (27B) en el backend seleccionado; en nf4 o GGUF la huella se reduce proporcionalmente.
- GPU recomendadas: no disponibles en la informacion. El backend GGUF nativo requiere la libreria nativa compatible de LatentPort y ficheros de modelo cualificados.
- Cabe en GPU de consumo: no se documenta; los 27B del destino condicionan el requisito y no es un modelo autonomo que pueda ejecutarse solo.
- Despliegue: integrado en el runtime LatentPort (cargado con `lp.load(...)`), con soporte de backends bf16, nf4 y GGUF.
- Latencia y throughput: no disponibles para este checkpoint; la model card remite a registros historicos de TTFT de pesos anteriores, sin atribuirlos a este.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LPBridge-Qwen3.5-4b-Qwen3.8-27b | Puente de estado 4B a 27B | 662.048.891 (puente) | No disponible | Sin benchmarks publicados para este checkpoint | Apache-2.0 (puente); upstream en bases | Hugging Face, runtime LatentPort |
| Qwen/Qwen3.5-4B | LLM base | 4B | No disponible en la informacion | No disponible en la informacion | Licencia upstream | Hugging Face |
| Qwen/Qwen3.8-27B | LLM base | 27B | No disponible en la informacion | No disponible en la informacion | Licencia upstream | Hugging Face |
| Otros puentes LatentPort | Puentes de estado direccionales | No disponible | No disponible | Registros historicos en docs/benchmarks.md | Apache-2.0 (puente) | GitHub LatentPort |

La comparativa no es estrictamente equivalente: los modelos base son generadores de texto autonomos y el articulo analizado es un transformador de estado dependiente de ambos. No se dispone de alternativas publicas del mismo tipo con datos suficientes para una comparativa cuantitativa.

## Limitaciones y advertencias

- Es una transformacion direccional de estado: no sirve como modelo de lenguaje independiente ni como puente inverso (27B a 4B).
- La compatibilidad esta fijada al par exacto Qwen/Qwen3.5-4B y Qwen/Qwen3.8-27B; las revisiones de ambos modelos estan registradas en `latentport.json`.
- Los estados residentes del origen compactados o de sufijo acotado no se admiten para la traduccion; se exige estado denso completo y el historial de tokens alineado.
- Los resultados de paneles de tareas pequenos no establecen la capacidad general del checkpoint.
- Las comprobaciones de humo del runtime no cualifican la calidad de las respuestas entre backends.
- No deben atribuirse a este checkpoint los resultados historicos de puentes anteriores (4B a 27B) publicados en la documentacion.
- El backend GGUF requiere una libreria nativa compatible de LatentPort y ficheros de modelo cualificados.
- Uso comercial: el puente y el codigo son Apache-2.0, pero los modelos base y las dependencias del runtime mantienen sus licencias upstream, que deben verificarse por separado.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas para el puente; hereda las caracteristicas de los modelos base, cuyos datos no se detallan en la informacion disponible.
- Idiomas soportados: no se especifican; dependen de los modelos base.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/LPBridge-Qwen3.5-4b-Qwen3.8-27b
- GitHub del proyecto: https://github.com/LatentPort/latentport
- PyPI: https://pypi.org/project/latentport/
- Guia de instalacion: https://github.com/LatentPort/latentport/blob/main/docs/installation.md
- API: https://github.com/LatentPort/latentport/blob/main/docs/api.md
- Benchmarks: https://github.com/LatentPort/latentport/blob/main/docs/benchmarks.md
- Perfil del autor: https://au.linkedin.com/in/simon-villani
- Modelo base origen: Qwen/Qwen3.5-4B (repositorio en Hugging Face)
- Modelo base destino: Qwen/Qwen3.8-27B (repositorio en Hugging Face)
