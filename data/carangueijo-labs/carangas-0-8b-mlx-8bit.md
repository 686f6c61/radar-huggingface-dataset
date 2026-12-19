# Carangueijo-Labs/Carangas-0.8B-MLX-8bit

## Resumen

Carangas-0.8B-MLX-8bit es una version cuantizada a 8 bits en formato MLX del modelo base Carangas-0.8B, desarrollado por Carangueijo-Labs. Se trata de un modelo de lenguaje de aproximadamente 0,8 mil millones de parametros orientado al portugues de Brasil (pt-br) y al ingles, con licencia Apache-2.0. La ficha corresponde a la variante optimizada para inferencia en Apple Silicon (M1, M2, M3 y M4) mediante la libreria `mlx` y `mlx-lm`.

El modelo se apoya en la arquitectura `qwen3_5` segun las etiquetas del repositorio y se distribuye en pesos safetensors cuantizados a 8 bits. Su relevancia practica radica en que permite ejecutar un modelo de ~0,8B en equipos Mac con memoria unificada, algo util para prototipado local, aplicaciones en portugues de Brasil y despliegues con requisitos de privacidad o sin GPU dedicada.

El repositorio ocupa 0,8 GB, lo que es coherente con una cuantizacion de 8 bits de un modelo de ~0,8B de parametros. No se dispone de informacion publicada sobre el pipeline, los datos de entrenamiento, los benchmarks ni el contexto maximo en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5` (segun tags del repositorio; detalles no disponibles) |
| Parametros totales | ~0,8B (indicado en el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | pt (portugues de Brasil), en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Libreria | mlx |
| Modelo base | Carangueijo-Labs/Carangas-0.8B |
| Tamano del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

La informacion proporcionada indica que el modelo deriva de la arquitectura `qwen3_5`, segun las etiquetas del repositorio. No se dispone de detalles sobre el numero de capas, dimensiones de atencion, mecanismos de atencion, uso de Mixture of Experts ni otras innovaciones arquitectonicas concretas. Tampoco se especifica si el modelo emplea atencion lineal, decodificacion especulativa u otras tecnicas.

Respecto al entrenamiento, no se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion. La model card menciona la existencia de un modo "thinking" configurable mediante `enable_thinking` en la plantilla de chat, lo que sugiere que el modelo base incorpora algun mecanismo de razonamiento interno, aunque no se detalla su funcionamiento. Esta variante concreta es unicamente una cuantizacion a 8 bits del modelo base para ejecucion en Apple Silicon mediante MLX.

## Capacidades

- Generacion de texto en portugues de Brasil y en ingles, segun los idiomas declarados en el repositorio.
- Modo de razonamiento configurable mediante el parametro `enable_thinking` de la plantilla de chat, con la posibilidad de desactivarlo (segun la model card, los benchmarks se realizaron sin este modo).
- Ejecucion local en Apple Silicon (M1, M2, M3, M4) mediante `mlx-lm`.
- No se dispone de informacion sobre soporte de tool calling, function calling, capacidades de agente, vision, audio u otras modalidades.
- No se dispone de informacion sobre capacidades de generacion de codigo o matematicas mas alla de las implicitas en un modelo de lenguaje de su categoria.

## Casos de uso

- Prototipado local en Mac: el modelo puede ejecutarse con `mlx-lm` directamente en un Mac con Apple Silicon, lo que permite experimentar con un modelo en portugues de Brasil sin necesidad de GPU dedicada ni de conexion a servicios en la nube.
- Aplicaciones de chat en portugues de Brasil: dado que el modelo declara soporte para `pt-br`, puede emplearse en asistentes conversacionales orientados a usuarios brasileiros, con la ventaja de un tamano reducido (~0,8B) que facilita el despliegue en equipos personales.
- Procesamiento de texto en entornos con privacidad: al ejecutarse localmente en Apple Silicon, el modelo es adecuado para tareas de generacion o resumen de texto donde los datos no deben salir del dispositivo.
- Generacion de texto en ingles: el modelo declara soporte para ingles, por lo que puede utilizarse en tareas basicas de generacion y completado en este idioma, aunque su enfoque principal parece ser el portugues de Brasil.
- Educacion y experimentacion: su tamano reducido y su licencia Apache-2.0 lo hacen adecuado para fines formativos, pruebas de concepto y experimentos academicos sobre modelos pequenos cuantizados.
- Integracion en pipelines de MLX: puede integrarse en scripts que usen la libreria `mlx` o `mlx-lm` para tareas de inferencia por lotes en entornos macOS, aprovechando la cuantizacion a 8 bits para reducir el uso de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 0,8 GB; en la practica, la inferencia en MLX requiere ademas memoria para el contexto y las estructuras de ejecucion, por lo que se recomienda al menos 2-4 GB de memoria unificada disponible, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4), segun la model card. No se indica soporte para GPUs NVIDIA ni AMD en esta variante.
- Cabe en equipos consumer: si, en Macs con Apple Silicon; el tamano del repositorio (0,8 GB) sugiere que puede ejecutarse en configuraciones con 8 GB de memoria unificada o superiores, aunque no se confirma oficialmente.
- Opciones de despliegue: `mlx-lm` (chat y generate), con comandos documentados en la model card mediante `uvx --from mlx-lm`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Carangas-0.8B-MLX-8bit | ~0,8B | no disponible | no disponible | Apache-2.0 | Hugging Face (MLX, 8 bits) |
| Carangas-0.8B (base) | ~0,8B | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Qwen3 0.6B | ~0,6B | no disponible en esta ficha | no disponible en esta ficha | Apache-2.0 (segun familia Qwen3) | Hugging Face |
| Gemma 3 1B | ~1B | no disponible en esta ficha | no disponible en esta ficha | Gemma Terms | Hugging Face |

Nota: los datos de los modelos comparables no se han verificado en la informacion proporcionada y se incluyen solo como referencia de categoria; no se dispone de resultados de benchmarks para realizar una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de informacion sobre sesgos del modelo en la documentacion proporcionada.
- Riesgo de alucinacion: como todo modelo de lenguaje de ~0,8B, es previsible un riesgo elevado de alucinacion, aunque no se documenta explicitamente.
- Limitaciones de contexto o idioma: el contexto maximo no esta disponible; el modelo declara soporte para portugues de Brasil e ingles, pero no se especifica el nivel de competencia en cada idioma.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con las obligaciones habituales de atribucion y aviso de licencia.
- Caveats para produccion: esta variante esta optimizada exclusivamente para Apple Silicon mediante MLX; no es adecuada para despliegues en GPUs NVIDIA, servidores Linux con CUDA ni entornos que requieran vLLM o TGI. El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el. No hay benchmarks publicados que permitan evaluar su calidad frente a alternativas.
- La model card indica que los benchmarks del modelo base se realizaron sin modo "thinking"; no se dispone de resultados de esta variante cuantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Carangueijo-Labs/Carangas-0.8B-MLX-8bit
- Modelo base: https://huggingface.co/Carangueijo-Labs/Carangas-0.8B
- Libreria MLX: https://github.com/ml-explore/mlx
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
