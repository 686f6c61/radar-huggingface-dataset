# Gteam04/playground-lm-onnx

## Resumen

PlaygroundLM ONNX es una publicacion de pesos de inferencia para un modelo de generacion de texto entrenado desde cero por el usuario Gteam04. Se distribuye exclusivamente en formato ONNX, con cuantizacion de solo pesos q8 (MatMulNBits con bloque de 32) y capas Gather tambien cuantizadas, pensada para ejecucion en navegador mediante ONNX Runtime Web. El repositorio ocupa 0,7 GB e incluye dos variantes de modelo que han superado pruebas de ejecucion en CPU hasta una longitud de contexto de 1024 tokens.

El modelo no cuenta con una model card descriptiva al uso: el README es en realidad una nota interna de publicacion que documenta el proceso de verificacion (ejecucion en CPU, comprobaciones de logits finitos sobre el vocabulario completo, comparaciones de generacion greedy con PyTorch) y las tareas pendientes antes de considerarlo listo para produccion, entre ellas la verificacion en navegador y la integracion en el repositorio. No se especifican parametros totales, arquitectura interna, datos de entrenamiento ni licencia.

La relevancia de esta ficha es limitada y fundamentalmente experimental: se trata de un artefacto de publicacion local de un modelo pequeno orientado a inferencia en el cliente (navegador), sin benchmarks publicados, sin licencia declarada y con cero descargas. Resulta util como referencia tecnica sobre el flujo de exportacion a ONNX con cuantizacion q8 para ORT Web, no como modelo candidato para despliegues en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de generacion de texto, detalles no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 1024 tokens verificados en ejecucion CPU (maximo no declarado) |
| Tipos de cuantizacion | q8 con MatMulNBits block32 y Gather cuantizado (weight-only); se menciona un dynamic-int8 historico descartado |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | ONNX (model.int8.onnx en el exportador, publicado como .q8.onnx) |
| Tokenizador | GPT-2 |
| Tamano del repositorio | 0,7 GB |
| Runtime objetivo | ONNX Runtime Web (navegador), ejecucion CPU verificada |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna del modelo (numero de capas, dimensiones, atencion, etc.) ni sobre el proceso de entrenamiento: no se indican tokens de entrenamiento, composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado. La unica afirmacion del autor es que el modelo fue "entrenado desde cero" (trained from scratch) y que los artefactos publicados son pesos de inferencia.

La innovacion tecnica documentada reside en el pipeline de exportacion y cuantizacion, no en el modelo en si: se emplea cuantizacion de solo pesos q8 mediante MatMulNBits con tamano de bloque 32 y capas Gather cuantizadas, y se descarta explicitamente la variante historica dynamic-int8 (identificada como step19366) por considerarla defectuosa. El autor reporta que ambos modelos completaron ejecucion ONNX en CPU hasta contexto 1024, con longitudes de texto y aleatorias variadas, batch size 2, comprobaciones de logits finitos sobre el vocabulario completo y seis comparaciones independientes de generacion greedy de 16 tokens. De estas, cuatro de seis secuencias coinciden exactamente con PyTorch en cada modelo y dos divergen, lo que confirma que la cuantizacion introduce perdida (lossy) y que la proximidad numerica no garantiza calidad de tarea ni compatibilidad con navegador.

## Capacidades

- Generacion de texto autoregresiva en ingles, con decodificacion greedy verificada hasta 16 tokens en las pruebas del autor.
- Inferencia en navegador mediante ONNX Runtime Web, sujeta a verificacion pendiente de soporte de MatMulNBits y Gather por parte de ORT Web.
- Ejecucion en CPU con contexto de hasta 1024 tokens y batch size 2 en las pruebas realizadas.
- Tokenizacion compatible con GPT-2.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue: el unico idioma declarado es ingles.
- No se documenta vision, audio, modo thinking ni capacidades multimodales.

## Casos de uso

- Prototipado de inferencia en el cliente: el modelo puede cargarse en un navegador con ORT Web para experimentar con generacion de texto sin backend, siempre que se complete la verificacion de compatibilidad pendiente y se asuma la perdida de calidad por cuantizacion q8.
- Demostraciones educativas de exportacion ONNX: sirve como ejemplo practico de cuantizacion weight-only q8 con MatMulNBits block32 y de comparacion de salidas contra PyTorch, util para quienes documentan pipelines de conversion.
- Pruebas de integracion de ONNX Runtime Web: permite validar soporte de operadores (MatMulNBits, Gather), gestion de memoria en escritorio y movil, y comportamiento de fallback en navegadores reales.
- Generacion de texto corto en entornos sin conectividad: al ejecutarse en CPU y en el cliente, puede emplearse para completar o generar fragmentos breves en ingles en aplicaciones offline, con la advertencia de que la calidad de tarea no esta demostrada.
- Investigacion sobre cuantizacion: las seis comparaciones greedy reportadas (cuatro coincidencias exactas, dos divergencias por modelo) ofrecen un punto de partida para estudiar el impacto de q8 en la fidelidad de generacion de modelos pequenos.
- Validacion de pipelines de publicacion de artefactos: el README documenta requisitos de fijado de revisiones inmutables, verificacion de CORS y comprobacion de SHA256 de assets, aplicable como checklist en la publicacion de otros modelos ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta pruebas de ejecucion y fidelidad numerica: contexto 1024 en CPU, batch size 2, logits finitos sobre el vocabulario completo y coincidencia exacta con PyTorch en cuatro de seis secuencias greedy de 16 tokens por modelo.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta pensado para ejecucion en CPU y en navegador, no se documentan requisitos de GPU.
- GPU recomendadas: no disponible; no se han publicado pruebas en GPU.
- Compatibilidad con GPU de consumo: no verificada.
- Despliegue: ONNX Runtime Web (objetivo principal, verificacion pendiente), ONNX Runtime en CPU (verificado por el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Memoria en navegador: el autor indica que la verificacion de memoria en escritorio y movil sigue pendiente.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria, y las caracteristicas del modelo (parametros, arquitectura, licencia) no estan publicadas, lo que impide establecer una comparacion rigurosa con alternativas.

## Limitaciones y advertencias

- Licencia no declarada: no hay autorizacion explicita para uso comercial ni para redistribucion; debe contactarse con el autor antes de cualquier uso en produccion.
- Cuantizacion con perdida: dos de cada seis secuencias greedy divergen de PyTorch, segun el propio autor.
- La proximidad numerica no demuestra calidad de tarea; no hay evaluaciones de calidad publicadas.
- Compatibilidad con navegador sin verificar: el soporte de MatMulNBits y Gather en ORT Web, CORS, memoria en escritorio y movil y comportamiento de fallback estan pendientes de comprobacion.
- Solo ingles declarado; sin soporte multilingue documentado.
- Contexto limitado a 1024 tokens verificados; el maximo real no se especifica.
- Riesgo de alucinacion no evaluado; al ser un modelo entrenado desde cero y de proposito no documentado, la fiabilidad factual es desconocida.
- Sesgos conocidos: no documentados.
- Advertencia de seguridad del autor: no desplegar credenciales en el frontend y fijar las URLs de resolucion publicas a una revision inmutable del repositorio.
- El autor prohibe explicitamente publicar o seleccionar la variante step19366 dynamic-int8 como fallback.
- Cero descargas y cero likes: no hay evidencia de uso en la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gteam04/playground-lm-onnx
