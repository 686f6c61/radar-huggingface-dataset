# beezu/G4-LuneLight-v1.1-31B-mlx-8bit-gs32

## Resumen

G4-LuneLight-v1.1-31B-mlx-8bit-gs32 es una cuantizacion en formato MLX de 8 bits del modelo zerofata/G4-LuneLight-v1.1-31B, un modelo de lenguaje de aproximadamente 30.700 millones de parametros. La conversion la ha realizado el usuario beezu utilizando mlx-lm en su version 0.32.2, con un tamano de grupo de cuantizacion de 32. El modelo esta pensado para ejecutarse en hardware de Apple Silicon mediante el framework MLX, lo que lo hace relevante para desarrolladores que trabajan en Mac con chip M-series y necesitan desplegar un modelo de gran tamano de forma local.

El modelo base pertenece a la familia Gemma 4, segun la etiqueta "gemma4" del repositorio, y esta orientado a generacion de texto y conversacion. La cuantizacion a 8 bits con group size 32 reduce el peso del repositorio a 38,4 GB, lo que permite cargar el modelo en equipos con memoria unificada de 64 GB o superior. La licencia Apache 2.0 facilita su uso comercial sin las restricciones adicionales que suelen acompanar a otros modelos de gran tamano.

La relevancia de esta ficha radica en que se trata de una variante de cuantizacion muy especifica (MLX, 8 bits, grupo 32) de un modelo base del que no se han publicado especificaciones detalladas en la informacion disponible. El modelo no registra descargas ni likes en el momento de la consulta, lo que sugiere que es una publicacion reciente y poco difundida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun etiqueta del repositorio; detalles no disponibles) |
| Parametros totales | 30.697.345.280 (~30,7 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits con group size 32 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de la etiqueta "gemma4", que sugiere que deriva de la familia Gemma 4 de Google. No se especifican el numero de capas, la dimension oculta, el tipo de atencion ni si emplea tecnicas como atencion lineal o decodificacion especulativa. Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La unica innovacion tecnica documentada es la propia cuantizacion: el autor indica que utiliza un group size de 32, un valor mas fino que el habitual (64 o 128) en cuantizaciones de 8 bits, lo que en teoria preserva mejor la precision numerica a costa de un mayor tamano de archivo. La conversion se realizo con mlx-lm 0.32.2, la herramienta oficial de Apple para ejecutar modelos en MLX.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun la etiqueta "conversational" del repositorio.
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible, aunque es esperable en un modelo de 30B de la familia Gemma.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion local en Apple Silicon mediante MLX.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno directamente en un equipo con chip M-series y memoria unificada suficiente, sin depender de servicios en la nube, gracias a su formato MLX optimizado para Apple Silicon.
- Prototipado de aplicaciones de texto en entornos de desarrollo con macOS: permite iterar sobre prompts y flujos conversacionales sin coste de API, usando mlx-lm como backend de inferencia.
- Generacion de codigo en local para desarrolladores que trabajan en Mac: un modelo de 30B en 8 bits ofrece capacidad suficiente para autocompletado y explicacion de codigo, siempre que se valide su rendimiento real en esta tarea, no documentado.
- Experimentacion academica con cuantizaciones: util para investigar el impacto del group size 32 frente a 64 o 128 en la calidad de salida de un modelo de 30B en MLX.
- Despliegue de un chatbot interno sin conexion: al ejecutarse localmente, el modelo evita el envio de datos a terceros, lo que encaja en entornos con requisitos de privacidad.
- Evaluacion comparativa de formatos de cuantizacion: sirve como punto de referencia para medir latencia y calidad frente a versiones GGUF o de 4 bits del mismo modelo base.
- Fine-tuning ligero o adaptacion con LoRA sobre MLX: el formato safetensors y la libreria MLX permiten experimentar con adaptadores sobre el modelo cuantizado, aunque el soporte no esta confirmado en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 38,4 GB, por lo que se recomienda un minimo de 48 GB de memoria unificada para cargar los pesos, y 64 GB o mas para trabajar con contexto amplio y margen de seguridad.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (M1 Max, M1 Ultra, M2 Max, M2 Ultra, M3 Max, M3 Ultra, M4 Max). No es compatible con GPU NVIDIA de forma nativa, ya que el formato es MLX.
- Cabe en GPU consumer: si, en equipos Apple con memoria unificada suficiente; no en GPU consumer NVIDIA con 24 GB o menos, porque el formato MLX no esta pensado para CUDA.
- Opciones de despliegue: mlx-lm (libreria oficial), servidor MLX, y herramientas compatibles con MLX como mlx-community. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beezu/G4-LuneLight-v1.1-31B-mlx-8bit-gs32 | ~30,7B | no disponible | MLX safetensors 8-bit gs32 | Apache 2.0 | Hugging Face |
| zerofata/G4-LuneLight-v1.1-31B (base) | ~30,7B | no disponible | safetensors | Apache 2.0 | Hugging Face |
| Variantes MLX de Gemma de ~27-31B | ~27-31B | no disponible | MLX 4/8-bit | Apache 2.0 o Gemma | mlx-community |

La comparativa se limita al modelo base y a variantes genericas de la familia Gemma en MLX, ya que no se dispone de datos de rendimiento ni de contexto para establecer comparaciones cuantitativas con alternativas concretas.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo base ni sobre su comportamiento en dominios sensibles.
- Riesgo de alucinacion inherente a los modelos de lenguaje de esta escala; no hay evaluaciones publicadas que lo cuantifiquen.
- La longitud de contexto no esta documentada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Los idiomas soportados no se especifican; no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- La cuantizacion a 8 bits con group size 32 puede introducir degradacion de calidad frente al modelo base en tareas de precision, aunque no hay mediciones disponibles.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es utilizable en servidores con GPU NVIDIA o AMD sin conversion adicional.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base zerofata/G4-LuneLight-v1.1-31B, ya que la informacion disponible no detalla posibles restricciones adicionales derivadas de la familia Gemma.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beezu/G4-LuneLight-v1.1-31B-mlx-8bit-gs32
- Modelo base: https://huggingface.co/zerofata/G4-LuneLight-v1.1-31B
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
