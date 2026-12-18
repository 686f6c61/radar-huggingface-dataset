# EnigmaLabsTechnologyHQ/granite-4.1-8b-mlx-4bit

## Resumen

Granite 4.1 8B MLX 4-bit es una cuantizacion en 4 bits del modelo instructivo IBM Granite 4.1 8B, convertida por Enigma Labs Technology HQ para inferencia local en Apple Silicon mediante la libreria MLX. No se aplico ningun ajuste fino adicional: el paquete incluye los pesos cuantizados, el tokenizador y la plantilla de chat del modelo original de IBM.

El modelo resuelve el problema del despliegue local de un LLM de 8.000 millones de parametros en equipos con memoria unificada limitada. Frente a la version BF16 (16,76 GB de pesos), esta build reduce el peso a 6,45 GB con una precision mixta que promedia 6,16 bits por parametro, manteniendo un 93,25 % de coincidencia con BF16 en las respuestas evaluadas. La configuracion admite una longitud de contexto de 131.072 tokens.

Es relevante porque permite ejecutar un modelo conversacional de 8B en portatiles Mac con 16 GB o mas de memoria unificada a velocidades de 60,09 tokens/s en un M5 Max, un rendimiento que hace viable el uso interactivo y el procesamiento por lotes en local sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base IBM Granite 4.1 8B; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 8.000 millones (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (segun la configuracion del modelo) |
| Tipos de cuantizacion | 4-bit affine en grupos de 32 por defecto; 40 proyecciones de salida de atencion y 40 proyecciones down de MLP en 8 bits en grupos de 64; media de 6,16 bits por parametro |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria mlx |

## Arquitectura y entrenamiento

La ficha corresponde a una conversion cuantizada del checkpoint instructivo ibm-granite/granite-4.1-8b (revision 1504002f650e656a0a3789d99574df12e3e94ed0). El autor declara que no se realizo ningun ajuste fino adicional: el modelo conserva la arquitectura, los datos de entrenamiento y el alineamiento del original de IBM. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

La innovacion tecnica de esta build es la cuantizacion mixta: la mayoria de las matrices se almacenan en 4 bits con cuantizacion affine en grupos de 32, mientras que 80 proyecciones sensibles (40 de salida de atencion y 40 down de MLP) se mantienen en 8 bits en grupos de 64. El resultado es un payload medio de 6,16 bits por parametro que reduce el peso a 6,45 GB y el pico de memoria a 7,04 GB durante el benchmark, con una perdida de precision medida del 6,75 % en coincidencia con BF16.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat incluida.
- Razonamiento y resolucion de problemas matematicos: 91,00 % en GSM8K en la evaluacion local del autor.
- Conocimiento general y comprension lectora: 69,30 % en MMLU, 86,60 % en ARC-C y 83,80 % en HellaSwag.
- Seguimiento de instrucciones con restricciones de formato: 90,00 % en el subconjunto IFEval de 20 comprobaciones.
- Contexto largo de hasta 131.072 tokens, adecuado para documentos extensos y conversaciones con historial amplio.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling, agentes y vision: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con `mlx_lm.chat` sobre Apple Silicon y gestiona conversaciones multi-turno con la plantilla de chat incluida, sin enviar datos a servicios externos.
- Procesamiento de documentos largos: con 131.072 tokens de contexto, puede resumir contratos, informes o articulos extensos en una sola pasada, aunque el autor recomienda verificar nombres, cifras y decisiones generadas.
- Analisis de datos y matematicas aplicadas: su 91 % en GSM8K lo hace util para resolver problemas aritmeticos y explicar el razonamiento paso a paso en herramientas de productividad.
- Generacion de texto con formato controlado: el 90 % en IFEval permite usarlo para producir salidas con restricciones de formato (JSON, listas, campos obligatorios) en pipelines locales.
- Prototipado de aplicaciones de IA en portatiles: desarrolladores que trabajan sin GPU dedicada pueden integrar el modelo via MLX LM para probar prompts y flujos conversacionales antes de desplegar en servidor.
- Clasificacion y extraccion de informacion: las puntuaciones en MMLU y ARC-C (69,30 % y 86,60 %) lo hacen adecuado para tareas de comprension y respuesta a preguntas sobre documentacion tecnica.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye builds BF16, MXFP8 y 4-bit con el mismo protocolo de benchmark, lo que permite medir el compromiso entre memoria, velocidad y precision antes de elegir una build.

## Benchmarks y rendimiento

Resultados publicados por el autor en un MacBook Pro con M5 Max, 48 GB de memoria unificada, MLX 0.32.5 y MLX LM 0.32.2. Las puntuaciones son porcentajes de acierto en una muestra local, salvo la perplejidad de WikiText-2, donde menor es mejor.

| Build | MMLU | ARC-C | HellaSwag | GSM8K | IFEval subset | WikiText-2 PPL |
|---|---:|---:|---:|---:|---:|---:|
| BF16 | 68,95 | 87,60 | 84,40 | 93,00 | 85,00 | 11,6218 |
| MXFP8 | 69,65 | 87,20 | 84,40 | 93,00 | 90,00 | 11,3251 |
| 4-bit | 69,30 | 86,60 | 83,80 | 91,00 | 90,00 | 11,8388 |

Rendimiento de inferencia (512 tokens de entrada, 256 generados, batch 1, media de tres ejecuciones tras un calentamiento):

| Build | Pesos (GB) | Pico (GB) | Tokens/s | Coincidencia con BF16 |
|---|---:|---:|---:|---:|
| BF16 | 16,76 | 17,16 | 23,95 | 100,00 % |
| MXFP8 | 8,73 | 9,28 | 44,32 | 97,71 % |
| 4-bit | 6,45 | 7,04 | 60,09 | 93,25 % |

Metodologia: seleccion de la letra de respuesta con mayor puntuacion sin ejemplos en 570 preguntas de MMLU, 500 de ARC-Challenge y 500 de HellaSwag; generacion greedy en 100 preguntas de GSM8K con comprobacion de la respuesta numerica tras `####`; 20 comprobaciones de formato de una restriccion en IFEval; perplejidad sobre 40 bloques independientes de 512 tokens del split de test raw de WikiText-2. Las respuestas ausentes o que alcanzaron 384 tokens contaron como fallo. Los tres builds recibieron los mismos IDs de tokens de entrada con semilla 4108.

## Requisitos de hardware

- Peso en disco: 6,45 GB (tamano del repo: 6,4 GB).
- Memoria pico durante el benchmark corto: 7,04 GB de asignaciones MLX; prompts mas largos y otras aplicaciones requieren memoria adicional.
- Hardware objetivo: Apple Silicon con memoria unificada; el autor midio 60,09 tokens/s en un M5 Max con 48 GB.
- Cabe en Mac con 16 GB de memoria unificada para el caso de benchmark; no se han medido requisitos para contexto de 131.072 tokens.
- GPU NVIDIA y CUDA: no soportadas por este formato MLX; no hay datos de VRAM para esas plataformas.
- Despliegue: mlx-lm (comando `mlx_lm.chat` o `mlx_lm.benchmark`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Throughput medido: 60,09 tokens/s en M5 Max con 512 tokens de entrada y 256 de salida, batch 1; no se publica latencia por token individual.

## Comparativa con modelos similares

Comparativa con las otras builds del mismo modelo publicadas por el mismo autor:

| Modelo | Parametros | Contexto | Peso (GB) | Tokens/s (M5 Max) | Coincidencia con BF16 | Licencia |
|---|---|---:|---:|---:|---:|---|
| granite-4.1-8b-mlx-4bit | 8B | 131.072 | 6,45 | 60,09 | 93,25 % | Apache 2.0 |
| granite-4.1-8b-mlx-mxfp8 | 8B | 131.072 | 8,73 | 44,32 | 97,71 % | Apache 2.0 |
| granite-4.1-8b-mlx-bf16 | 8B | 131.072 | 16,76 | 23,95 | 100,00 % | Apache 2.0 |

No se dispone en la informacion proporcionada de comparativas con modelos de otros autores de tamano o tarea similares.

## Limitaciones y advertencias

- La cuantizacion 4-bit reduce la coincidencia con BF16 al 93,25 %, con una caida de 2 puntos en GSM8K (91,00 frente a 93,00) y de 0,6 puntos en HellaSwag.
- El autor recomienda comprobar las afirmaciones generadas contra la fuente, en especial nombres, numeros y decisiones en resumenes; el riesgo de alucinacion persiste.
- La configuracion admite 131.072 tokens, pero solo se ha medido la memoria para el benchmark corto de 512 tokens de entrada; el consumo real con contextos largos no esta cuantificado.
- El modelo esta empaquetado exclusivamente para MLX y Apple Silicon; no es directamente utilizable en CUDA, ROCm ni CPU x86 sin reconversion.
- Los benchmarks provienen de muestras locales pequenas (570, 500, 100 y 20 preguntas) y el propio autor advierte de que las diferencias pequenas pueden deberse a variacion de muestreo.
- Los idiomas soportados no estan documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de atribucion y aviso de la licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.
- El recuento de parametros no esta verificado; no se debe inferir el tamano a partir de los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EnigmaLabsTechnologyHQ/granite-4.1-8b-mlx-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Revision del checkpoint fuente: https://huggingface.co/ibm-granite/granite-4.1-8b/tree/1504002f650e656a0a3789d99574df12e3e94ed0
- Build BF16: https://huggingface.co/EnigmaLabsTechnologyHQ/granite-4.1-8b-mlx-bf16
- Build MXFP8: https://huggingface.co/EnigmaLabsTechnologyHQ/granite-4.1-8b-mlx-mxfp8
- Perfil del autor: https://huggingface.co/EnigmaLabsTechnologyHQ
- Sitio web de Enigma Labs: https://getenigmalabs.com/
- GitHub de Enigma Labs: https://github.com/Enigma-Labs-Technology
- Instalacion de uv: https://docs.astral.sh/uv/getting-started/installation/
