# MT-25/Weightless

## Resumen

Weightless es un modelo de lenguaje conversacional publicado por MT-25 en Hugging Face el 28 de diciembre de 2026. El modelo cuenta con 494.032.768 parametros totales segun los metadatos del Hub y se distribuye en formato GGUF con un tamano de repositorio de 0,4 GB, lo que apunta a una orientacion clara hacia la inferencia local en hardware modesto.

La model card apenas proporciona informacion tecnica mas alla de la licencia MIT y el idioma ingles, por lo que la mayor parte de las especificaciones (arquitectura, contexto, datos de entrenamiento) no estan disponibles. Se trata, en cualquier caso, de un lanzamiento muy reciente (menos de 24 horas entre creacion y ultima actualizacion) con cero descargas registradas en el momento de redactar esta ficha.

Su relevancia actual es limitada pero puede resultar interesante para desarrolladores que buscan modelos pequenos con licencia permisiva (MIT) y compatibilidad con endpoints, aunque la ausencia de documentacion y de benchmarks publicados obliga a evaluarlo empiricamente antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 494.032.768 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion en GGUF; nivel de cuantizacion no especificado) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura del modelo. Los metadatos del Hub solo indican que se trata de un modelo conversacional con 494.032.768 parametros totales y pesos en formato GGUF, lo que sugiere una arquitectura del tipo transformer de aproximadamente 500 millones de parametros, pero no se confirma en la model card ni se especifica si emplea tecnicas como conocimiento compartido, atencion lineal o arquitecturas hibridas.

Tampoco se han publicado datos sobre el corpus de entrenamiento (numero de tokens, composicion, filtrado), ni sobre procesos de alineacion como RLHF, DPO o SFT. La model card visible se limita a la declaracion de licencia MIT y del idioma ingles, sin informacion adicional sobre innovaciones tecnicas.

## Capacidades

- Generacion de texto conversacional (tag "conversational" en los metadatos del Hub).
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que sugiere que puede desplegarse en infraestructura de inferencia estandar.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card (idioma declarado: "en").
- Capacidades especiales (vision, audio, modo de razonamiento): no disponibles.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: con ~494 millones de parametros y formato GGUF, el modelo puede ejecutarse en CPU o GPU modestas para ciclos de desarrollo rapidos sin necesidad de infraestructura de GPU dedicada.
- Pruebas de integracion con APIs compatibles con endpoints: para validar pipelines de despliegue (por ejemplo, servidores compatibles con OpenAI) antes de sustituir el modelo por uno mayor.
- Aplicaciones de bajo consumo de recursos: chatbots embebidos o tareas de generacion de texto en dispositivos con memoria limitada, gracias al tamano de 0,4 GB del repositorio en GGUF.
- Fines didacticos e investigacion sobre modelos pequenos: la licencia MIT permite inspeccionar, modificar y reentrenar el modelo en contextos academicos o educativos.
- Filtrado y clasificacion de texto en ingles en pipelines ligeros: si el modelo responde adecuadamente en tareas conversacionales, puede emplearse en tareas simples de etiquetado o generacion de respuestas cortas.
- Base para fine-tuning experimental: con 494 millones de parametros y licencia permisiva, es candidato razonable para experimentos de ajuste fino con recursos academicos modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa para un modelo de ~494 millones de parametros en GGUF, la inferencia en precision reducida suele situarse en el rango de 0,3 a 2 GB de memoria, dependiendo del nivel de cuantizacion y del framework empleado.
- GPU recomendadas: no disponibles en la documentacion. Por el tamano, cabe en cualquier GPU minimamente moderna (incluidas integradas con memoria unificada).
- Compatibilidad con GPU de consumo: practicamente garantizada por el tamano, aunque no confirmada oficialmente.
- Opciones de despliegue: llama.cpp y servidores compatibles con GGUF son las opciones naturales dado el formato; Ollama tambien es plausible si el archivo GGUF sigue la nomenclatura estandar. vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente sobre este modelo (arquitectura, contexto, benchmarks) para realizar una comparativa rigurosa con alternativas de la misma categoria. Se indica "no disponible".

## Limitaciones y advertencias

- Practicamente no hay documentacion tecnica: la model card se limita a la licencia MIT y al idioma ingles, por lo que cualquier evaluacion de calidad debe realizarse empiricamente.
- Cero descargas registradas y una fecha de creacion muy reciente (28 de diciembre de 2026), lo que implica ausencia de validacion externa de la comunidad.
- Al ser solo en ingles, no es adecuado para aplicaciones multilingues, y en particular no lo es para castellano de Espana.
- Riesgo de alucinacion: no cuantificado, pero inherente a cualquier modelo generativo sin datos de evaluacion publicados.
- Sesgos conocidos: no disponibles.
- Licencia MIT: permite uso comercial, modificacion y redistribucion siempre que se conserve el aviso de copyright; no impone restricciones adicionales conocidas.
- Para produccion: no se recomienda su uso sin evaluacion previa en tareas concretas, dada la ausencia de benchmarks y de informacion sobre datos de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MT-25/Weightless
