# istitov/Swift-1.5-Qwen3.8-27B-NPU2

## Resumen

Swift-1.5-Qwen3.8-27B-NPU2 es una cuantizacion en formato q4nx del modelo ukisai/Swift-1.5-Qwen3.8-27b, publicada por el usuario istitov y optimizada para su ejecucion sobre las NPU integradas en los procesadores AMD Ryzen AI con arquitectura XDNA2. El modelo es multimodal (pipeline image-text-to-text), esta construido sobre la familia Qwen3.5 y conserva capacidades de razonamiento y de decodificacion especulativa mediante MTP (multi-token prediction). El repositorio ocupa 18,1 GB y se distribuye bajo la licencia swift-open-license-1.0 con acceso restringido (gated) en Hugging Face.

La relevancia de esta publicacion radica en que traslada un modelo de aproximadamente 27.000 millones de parametros al ecosistema de inferencia local sobre NPU de AMD, un terreno tradicionalmente dominado por GPU dedicadas y por el runtime de llama.cpp sobre CPU. Al empaquetar los pesos en q4nx y depender de la libreria fastflowlm, el autor ofrece una via concreta para ejecutar un modelo grande en equipos con Ryzen AI sin necesidad de GPU discreta, un escenario cada vez mas habitual en estaciones de trabajo y portatiles de gama alta.

No obstante, la informacion publica disponible es muy limitada: no se detallan los idiomas soportados, no hay resultados de benchmarks y la model card original del modelo base no se ha incluido en los datos proporcionados. Esta ficha refleja por tanto lo que puede verificarse a partir de los metadatos del repositorio, marcando explicitamente como "no disponible" todo aquello que no se ha podido confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5, con MTP para decodificacion especulativa |
| Parametros totales | 27B (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4nx (cuantizacion de 4 bits optimizada para NPU XDNA2) |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | q4nx (formato propietario de fastflowlm para NPU AMD) |

## Arquitectura y entrenamiento

El modelo base ukisai/Swift-1.5-Qwen3.8-27b pertenece a la familia Qwen3.5, una arquitectura transformer densa de aproximadamente 27.000 millones de parametros con capacidades multimodales de entrada imagen-texto. La variante publicada por istitov no reentrena el modelo: se limita a cuantizar los pesos a 4 bits en el formato q4nx, disenado especificamente para el motor de inferencia fastflowlm sobre las NPU XDNA2 integradas en los procesadores AMD Ryzen AI. La presencia del tag mtp indica que el modelo conserva el mecanismo de multi-token prediction, empleado habitualmente para acelerar la generacion mediante decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base utilizo RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones adicionales mas alla del soporte MTP y de la propia cuantizacion q4nx orientada a NPU.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag conversational.
- Razonamiento explicito, indicado por el tag reasoning (el modelo base emplea etiquetas think).
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text), lo que permite tareas de comprension visual y respuesta en lenguaje natural.
- Decodificacion especulativa mediante MTP para reducir la latencia por token generado.
- Ejecucion sobre NPU AMD XDNA2 a traves de la libreria fastflowlm, sin depender de GPU dedicada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en portatiles Ryzen AI: al ejecutarse sobre la NPU XDNA2 con cuantizacion q4nx, el modelo puede mantener conversaciones multi-turno sin consumir la GPU integrada ni la CPU, liberando recursos para otras aplicaciones.
- Analisis de documentos con imagenes en entornos de oficina: gracias a su pipeline image-text-to-text, puede procesar capturas, diagramas o formularios escaneados y responder preguntas sobre su contenido en equipos sin GPU discreta.
- Razonamiento asistido en estaciones de trabajo sin acelerador dedicado: el tag reasoning y el soporte MTP permiten obtener respuestas razonadas con latencia aceptable en hardware de consumo AMD.
- Prototipado de aplicaciones multimodales en local: desarrolladores que necesiten validar flujos de vision-lenguaje antes de desplegar en la nube pueden usar esta cuantizacion para pruebas offline con datos sensibles.
- Inferencia en entornos con restricciones de privacidad: al ejecutarse integramente en el dispositivo, resulta adecuado para procesar informacion confidencial que no puede enviarse a APIs externas.
- Evaluacion de la pila fastflowlm y del formato q4nx: investigadores interesados en medir el rendimiento de NPU AMD frente a GPU en cargas multimodales pueden emplear este repositorio como referencia reproducible.
- Despliegue en flotas de equipos AMD Ryzen AI corporativos: la combinacion de NPU y cuantizacion de 4 bits facilita distribuir un modelo de 27B en parque informatico homogeneo sin infraestructura de servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en sentido estricto, ya que el modelo esta disenado para ejecutarse sobre NPU; el repositorio ocupa 18,1 GB en disco, lo que orienta el requisito de memoria unificada hacia ese orden de magnitud.
- GPU recomendadas: no aplica; el target es la NPU XDNA2 integrada en procesadores AMD Ryzen AI.
- Compatibilidad con GPU de consumo: no confirmada; el formato q4nx es especifico de fastflowlm y no se indica soporte para CUDA, ROCm ni Metal.
- Opciones de despliegue: fastflowlm (libreria declarada en el repositorio). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Target de hardware |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-27B-NPU2 (este) | 27B | no disponible | imagen-texto | swift-open-license-1.0 | NPU AMD XDNA2 |
| ukisai/Swift-1.5-Qwen3.8-27b (base) | 27B | no disponible | imagen-texto | no disponible | GPU/CPU generico |
| Qwen3.5 27B (familia original) | 27B | no disponible | texto (segun variante) | no disponible | GPU/CPU generico |

La comparativa se limita al modelo base y a la familia Qwen3.5 porque no se han proporcionado datos de benchmarks ni especificaciones detalladas de alternativas equivalentes en el ecosistema NPU. No disponible informacion adicional sobre rendimiento relativo.

## Limitaciones y advertencias

- La cuantizacion a 4 bits (q4nx) puede degradar la precision en tareas de razonamiento complejo y en la fidelidad de la comprension visual respecto al modelo base en precision completa.
- El formato q4nx y la libreria fastflowlm son especificos del ecosistema AMD Ryzen AI XDNA2; el modelo no es portable a otras plataformas sin reconversion.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que anade friccion a la evaluacion.
- Licencia swift-open-license-1.0: no se han podido verificar los terminos exactos de uso comercial en la informacion proporcionada; conviene revisarlos antes de un despliegue en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje de esta escala, no mitigado de forma documentada en esta cuantizacion.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento homogeneo fuera del ingles o el chino sin verificacion previa.
- Ausencia de benchmarks publicos: no hay evidencia cuantitativa del rendimiento real sobre NPU ni de la perdida de calidad frente al modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad sobre su correcto funcionamiento.
- No se documenta soporte de tool calling ni de razonamiento agentico multi-paso, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/istitov/Swift-1.5-Qwen3.8-27B-NPU2
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Libreria fastflowlm: no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
