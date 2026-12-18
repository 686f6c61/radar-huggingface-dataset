# mradermacher/SmolLM2-FT-reasoning-GGUF

## Resumen

SmolLM2-FT-reasoning-GGUF es la version cuantizada en formato GGUF del modelo saikatkumardey/SmolLM2-FT-reasoning, un ajuste fino por instrucciones (SFT) del pequeno modelo SmolLM2 de Hugging Face, realizado en el contexto del curso "smol-course" (modulo 1) con la libreria TRL. El repositorio lo publica mradermacher, conocido por generar cuantizaciones GGUF estaticas de modelos populares para su uso en llama.cpp y entornos de inferencia local.

El modelo cuenta con aproximadamente 134,5 millones de parametros, esta orientado exclusivamente al idioma ingles y se distribuye en una amplia gama de cuantizaciones (desde Q2_K hasta f16), lo que permite ejecutarlo en hardware muy modesto, incluidos ordenadores de sobremesa o incluso dispositivos con poca memoria. Su relevancia radica en ser un ejemplo practico de ajuste fino de un modelo pequeno para tareas de razonamiento, util para experimentacion educativa y prototipado ligero.

No se dispone de informacion detallada sobre el dataset de entrenamiento, la licencia ni los resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de SmolLM2) |
| Parametros totales | 134.515.008 (~134,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) mediante TRL sobre SmolLM2, un transformer decoder-only de aproximadamente 134,5 millones de parametros desarrollado por Hugging Face. El entrenamiento se realizo en el marco del modulo 1 del smol-course, una iniciativa educativa para ensenar tecnicas de ajuste fino de modelos pequenos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. El nombre del modelo ("reasoning") sugiere un enfasis en tareas de razonamiento, pero no se aportan detalles sobre el dataset o el procedimiento empleado para ello.

## Capacidades

- Generacion de texto en ingles, con enfasis declarado en tareas de razonamiento.
- Conversacion multi-turno (etiqueta "conversational" en los metadatos del Hub).
- Ajuste por instrucciones (SFT), lo que le permite seguir indicaciones basicas.
- Compatible con endpoints de inferencia (etiqueta "endpoints_compatible").
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de pensamiento explicito (etiquetas think).
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Prototipado educativo de pipelines de ajuste fino: sirve como ejemplo reproducible de SFT con TRL sobre un modelo pequeno, util para cursos y talleres.
- Inferencia local en hardware muy limitado: con cuantizaciones Q4_K_M (aproximadamente 0,2 GB) puede ejecutarse en Raspberry Pi, portatiles antiguos o contenedores con poca RAM.
- Generacion de texto en ingles para tareas simples: resumenes cortos, respuestas a preguntas factuales sencillas o completado de texto en aplicaciones de bajo coste.
- Chatbot ligero embebido: su tamano permite integrarlo en aplicaciones de escritorio o moviles sin GPU dedicada.
- Experimentacion con cuantizacion GGUF: el repositorio ofrece 12 variantes de cuantizacion, ideal para comparar calidad y rendimiento entre tipos de cuantizacion en llama.cpp.
- Evaluacion de tecnicas de razonamiento en modelos pequenos: permite medir hasta que punto un modelo de 134 M de parametros puede abordar tareas de razonamiento tras SFT.
- Base para experimentos de destilacion o ajuste adicional: al ser un modelo pequeno y abierto en formato GGUF, puede servir de punto de partida para investigaciones sobre eficiencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 0,5 GB en cuantizaciones Q4_K_M o Q8_0; aproximadamente 0,4 GB en f16.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en cualquier GPU consumer y en dispositivos de borde (Raspberry Pi, moviles con llama.cpp).
- Opciones de despliegue: llama.cpp, Ollama (mediante importacion de GGUF), text-generation-webui, y servidores compatibles con GGUF; el modelo base es compatible con transformers y endpoints de Hugging Face.
- Latencia y throughput: no disponibles; por el tamano (134 M de parametros) se espera una generacion muy rapida en CPU moderna, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SmolLM2-FT-reasoning-GGUF (este) | ~134,5 M | no disponible | no disponible | GGUF | SFT educativo en ingles |
| SmolLM2-135M (base de Hugging Face) | ~135 M | no disponible en esta ficha | Apache 2.0 (segun el modelo original de HF) | safetensors, GGUF | Modelo base sin ajuste de razonamiento |
| Qwen2.5-0.5B-Instruct | ~500 M | 32K (segun documentacion del modelo original) | Apache 2.0 | safetensors, GGUF | Multilingue, mayor capacidad |
| TinyLlama-1.1B-Chat | ~1,1 B | 2048 | Apache 2.0 | safetensors, GGUF | Mayor tamano, mas capacidad general |

Nota: los datos de los modelos comparativos provienen de conocimiento general y no de la informacion proporcionada en esta ficha; deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si permite uso comercial; es necesario consultar el modelo base saikatkumardey/SmolLM2-FT-reasoning antes de usarlo en produccion.
- Solo ingles: no soporta castellano ni otros idiomas de forma fiable.
- Tamano muy reducido (134 M de parametros): alta probabilidad de alucinaciones, errores factuales y razonamiento limitado en tareas complejas.
- No se documenta la longitud de contexto; probablemente limitada (los modelos SmolLM2 suelen tener ventanas de 2K a 8K, pero no se confirma aqui).
- Ausencia de benchmarks: no hay evidencia publicada de su rendimiento en tareas estandar.
- Modelo de caracter educativo (smol-course): no esta pensado para produccion ni para tareas criticas.
- Las cuantizaciones Q2_K y Q3_K pueden degradar significativamente la calidad; se recomienda Q4_K_M o superior.
- No se dispone de cuantizaciones con imatrix (weighted) en el momento de la publicacion, segun indica el autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SmolLM2-FT-reasoning-GGUF
- Modelo base: https://huggingface.co/saikatkumardey/SmolLM2-FT-reasoning
- Pagina de descargas del autor: https://hf.tst.eu/model#SmolLM2-FT-reasoning-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del autor de las cuantizaciones: https://www.nethype.de/
