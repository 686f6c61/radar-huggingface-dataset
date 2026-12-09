# bambocher/Qwen3.5-0.8B-oQ3.5e-mtp

## Resumen

Qwen3.5-0.8B-oQ3.5e-mtp es una cuantizacion mixta del modelo Qwen3.5-0.8B, publicada por el usuario bambocher en Hugging Face. Se trata de un checkpoint derivado, no de un modelo entrenado desde cero: el autor ha aplicado la herramienta oQ (oMLX v0.7.3) para comprimir los pesos originales con una mezcla de precisiones que van de 3 a 8 bits, mas una porcion en BF16. El resultado ocupa 0.559 GiB en disco y declara un promedio efectivo de 5.494 bits por peso sobre los 873.438.784 parametros reales del checkpoint.

El modelo base pertenece a la familia Qwen3.5, que incorpora componentes multimodales: la model card desglosa 0.752B de pesos en el modelo de lenguaje, 0.101B en la torre de vision y 0.020B en una cabeza MTP (multi-token prediction). Esa cabeza MTP sugiere soporte para decodificacion especulativa, una tecnica que acelera la generacion prediciendo varios tokens por paso. El formato es exclusivamente MLX, la libreria de Apple para ejecutar modelos en silicio de la serie M, lo que limita su uso a equipos Mac.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de cuantizacion mixta poco habitual (asignar 3 bits a la mayoria de pesos y mantener en BF16 una fraccion pequena); por otro, advierte de que se trata de un artefacto con muy poca traccion (30 descargas, 0 likes) y sin licencia declarada, lo que exige precaucion antes de usarlo en produccion. El autor actualizo el checkpoint el 2026-11-01 con oMLX v0.7.3, por lo que versiones anteriores deben descartarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje + torre de vision + cabeza MTP), familia Qwen3.5 |
| Parametros totales | 873.438.784 (0.873B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 3/4/5/6/8 bits con grupo 64 y BF16; promedio efectivo 5.494 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), cuantizacion oQ |
| Tamano del repo | 1.2 GB (pesos efectivos 0.559 GiB / 0.600 GB) |
| Libreria | mlx |
| Fecha de creacion | 2026-10-20 |
| Ultima actualizacion | 2026-11-01 |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion, no un entrenamiento. El autor no aporta datos sobre el corpus, el numero de tokens ni el proceso de alineacion (RLHF/DPO) del modelo base Qwen3.5-0.8B; toda esa informacion corresponde al modelo original y no esta disponible en la model card proporcionada. Lo que si se detalla es la composicion interna del checkpoint: 0.752B de pesos en el modelo de lenguaje, 0.101B en el modulo de vision y 0.020B en la cabeza MTP. La presencia de vision y MTP confirma que el modelo base es multimodal y que incorpora prediccion multi-token, presumiblemente para decodificacion especulativa.

La innovacion tecnica de esta publicacion es la estrategia de cuantizacion mixta de oQ. La distribucion es marcadamente asimetrica: el 44.419% de los pesos logicos (0.388B) se guarda en 3 bits, el 36.256% (0.317B) en 4 bits, el 7.072% en 5 bits y solo el 11.815% (0.103B) permanece en BF16. Los tensores en 3 bits ocupan 0.158 GiB y los de 4 bits 0.166 GiB, de modo que las dos precisiones bajas concentran la mayor parte del ahorro. El grupo de cuantizacion es 64 en todos los casos. Esta mezcla busca preservar en mayor precision las capas mas sensibles (probablemente atencion y proyecciones criticas) mientras comprime agresivamente el resto.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen3.5-0.8B, aunque la cuantizacion a 3 bits en casi la mitad de los pesos puede degradar tareas de razonamiento complejo.
- Procesamiento de vision: el checkpoint incluye una torre de vision de 0.101B de parametros, por lo que admite entrada de imagenes ademas de texto.
- Prediccion multi-token (MTP): la cabeza dedicada de 0.020B permite decodificacion especulativa, con la ganancia de velocidad que ello implica.
- Generacion de codigo y matematicas: capacidad esperable en la familia Qwen, pero no verificada en esta cuantizacion concreta.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado local en Mac: gracias a su tamano de 0.559 GiB, el modelo se carga en memoria unificada de cualquier Apple Silicon reciente, lo que permite probar rapidamente flujos multimodales sin GPU dedicada.
- Pruebas de decodificacion especulativa: la cabeza MTP incluida convierte este checkpoint en un banco de pruebas para medir el impacto de la prediccion multi-token en latencia sobre MLX.
- Experimentos de cuantizacion mixta: investigadores que estudien el equilibrio entre bits por peso y calidad pueden comparar esta distribucion (44% en 3 bits) con otras variantes del mismo modelo base.
- Asistentes de texto en local para tareas ligeras: resumen, clasificacion o reescritura de parrafos cortos en un portatil Mac, aceptando la perdida de calidad frente al modelo en BF16.
- Pipeline de vision sencillo: descripcion de imagenes o extraccion de texto de capturas en un entorno de escritorio, aprovechando la torre de vision incluida.
- Evaluacion comparativa de artefactos comunitarios: util para quien quiera auditar la calidad de las cuantizaciones oQ frente a otras herramientas (llama.cpp, MLX nativo) antes de adoptarlas en un proyecto mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de almacenamiento (bits por peso, GiB por componente), no de calidad.

## Requisitos de hardware

- VRAM/memoria estimada: 0.559 GiB de pesos en disco; en ejecucion, con cache KV y overhead de MLX, cabe holgadamente en 2-3 GB de memoria unificada.
- GPU compatibles: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante la libreria MLX. No hay soporte CUDA documentado.
- GPU de consumo: si, cualquier Mac con chip de la serie M; no aplica a tarjetas NVIDIA o AMD.
- Opciones de despliegue: MLX y oMLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors cuantizado con oQ no es directamente compatible con ellos.
- Latencia y throughput: no disponibles; dependerian del chip concreto y de si se activa la decodificacion especulativa con la cabeza MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-oQ3.5e-mtp (este) | 0.873B | no disponible | safetensors MLX (oQ mixto) | no disponible | Hugging Face, 30 descargas |
| Qwen3.5-0.8B (base) | ~0.8B | no disponible | safetensors BF16 | no disponible | Hugging Face (referencia del autor) |
| Otras cuantizaciones GGUF del mismo base | ~0.8B | no disponible | GGUF (Q4, Q5, Q8) | segun autor | no disponible en esta busqueda |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas. La comparativa se limita a parametros, formato y disponibilidad.

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explicita no hay autorizacion clara para uso comercial; hay que contactar con el autor o consultar la licencia del modelo base Qwen3.5-0.8B.
- Cuantizacion agresiva: el 44% de los pesos en 3 bits puede producir degradacion notable en razonamiento, matematicas y generacion de codigo frente al modelo en BF16.
- Traccion minima: 30 descargas y 0 likes indican poca validacion por parte de la comunidad; no hay evidencia de calidad mas alla de la model card.
- Exclusivo de Apple Silicon: la dependencia de MLX impide desplegarlo en servidores con GPU NVIDIA, lo que descarta su uso en infraestructura cloud convencional.
- Idiomas y contexto no declarados: no se puede planificar su uso multilingue ni con ventanas largas sin verificar empiricamente.
- Riesgo de alucinacion: inherente a los modelos de 0.8B, agravado por la compresion a 3 bits.
- Actualizacion obligatoria: el autor recomienda descargar de nuevo la version del 2026-11-01; copias anteriores pueden tener pesos distintos.
- Sin benchmarks: no hay evidencia publicada de rendimiento, por lo que cualquier evaluacion debe hacerse por cuenta propia.

## Enlaces

- Hugging Face: https://huggingface.co/bambocher/Qwen3.5-0.8B-oQ3.5e-mtp
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
