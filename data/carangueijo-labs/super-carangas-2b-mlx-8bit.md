# Carangueijo-Labs/Super-Carangas-2B-MLX-8bit

## Resumen

Super-Carangas-2B-MLX-8bit es una version cuantizada a 8 bits en formato MLX del modelo Carangueijo-Labs/Super-Carangas-2B, desarrollado por Carangueijo-Labs. Esta pensada para ejecutarse en hardware Apple Silicon (chips M1/M2/M3/M4) mediante la libreria `mlx-lm` de Apple, lo que permite inferencia local en Mac sin GPU dedicada.

El modelo base pertenece a la familia Qwen3.5 segun las etiquetas del repositorio, con aproximadamente 2.000 millones de parametros y soporte para portugues (pt-BR) e ingles. La cuantizacion a 8 bits reduce el espacio en disco a unos 2,0 GB, lo que facilita el despliegue en equipos con memoria unificada limitada.

Su relevancia radica en ofrecer una alternativa ligera y con licencia Apache-2.0 para tareas de generacion de texto en portugues e ingles sobre ordenadores personales con chip de Apple, sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun etiquetas) |
| Parametros totales | ~2B (denominacion del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | Portugues (pt-BR), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer de aproximadamente 2.000 millones de parametros, etiquetado como perteneciente a la familia `qwen3_5`. Esta version concreta es una cuantizacion a 8 bits realizada con la libreria MLX de Apple, que adapta los pesos al formato y kernels optimizados para Apple Silicon. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal de esta version es la cuantizacion MLX de 8 bits, que reduce el tamano del repositorio a 2,0 GB y permite ejecutar el modelo en memoria unificada de Macs con chips M1/M2/M3/M4 usando `mlx-lm`. No hay informacion adicional sobre tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en portugues (pt-BR) e ingles.
- Razonamiento y conversacion multi-turno (capacidad inferida por la naturaleza del modelo base; no detallada en la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a portugues e ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse mediante `mlx_lm.chat` en un equipo Apple Silicon, ofreciendo un chatbot privado sin conexion a internet para usuarios que trabajan en portugues o ingles.
- Generacion de texto en portugues (pt-BR): adecuado para redaccion de borradores, resumenes y respuestas en portugues brasileno en aplicaciones de escritorio.
- Prototipado rapido de aplicaciones de IA en macOS: al ocupar 2,0 GB y requerir solo `mlx-lm`, permite a desarrolladores probar flujos de generacion de texto en local antes de escalar a modelos mayores.
- Procesamiento de texto confidencial en local: al ejecutarse en el propio Mac sin enviar datos a la nube, es util para tareas con informacion sensible.
- Traduccion y asistencia bilingue portugues-ingles: el soporte de ambos idiomas permite usarlo como base para tareas de traduccion o asistencia en entornos bilingues.
- Educacion y experimentacion: su tamano reducido y licencia Apache-2.0 lo hacen adecuado para aprender a desplegar modelos cuantizados en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 2,0 GB para los pesos en 8 bits, mas memoria adicional para el contexto y el estado de inferencia (el total real no esta especificado).
- GPU recomendadas: Apple Silicon M1, M2, M3 o M4 (requisito indicado en la model card).
- Cabe en consumer GPU: si, en equipos Mac con chip Apple Silicon; no se indica compatibilidad con GPU NVIDIA o AMD.
- Opciones de despliegue: `mlx-lm` (comando `uvx --from mlx-lm mlx_lm.chat --model Carangueijo-Labs/Super-Carangas-2B-MLX-8bit`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni de modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo modelo de ~2B, debe validarse en produccion.
- Limitaciones de contexto o idioma: solo se declaran portugues e ingles; la longitud de contexto no esta especificada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveat importante: esta version MLX-8bit esta optimizada exclusivamente para Apple Silicon; no es directamente portable a entornos CUDA o CPU sin conversion previa.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Carangueijo-Labs/Super-Carangas-2B-MLX-8bit
- Modelo base: https://huggingface.co/Carangueijo-Labs/Super-Carangas-2B
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
