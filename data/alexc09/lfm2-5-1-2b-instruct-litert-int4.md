# alexc09/LFM2.5-1.2B-Instruct-LiteRT-int4

## Resumen

LFM2.5-1.2B-Instruct-LiteRT-int4 es una conversión cuantizada y empaquetada del modelo LiquidAI/LFM2.5-1.2B-Instruct de Liquid AI, publicada por el usuario alexc09. No se trata de un modelo entrenado ni afinado: los pesos originales se han cuantizado a int4 y se han empaquetado en un único fichero `.litertlm` pensado para ejecución en CPU de teléfonos mediante el runtime LiteRT-LM. El resultado es un artefacto de 668.317.632 bytes (unos 668 MB) que cabe en dispositivos móviles y que mantiene la licencia LFM Open License v1.0 del modelo base.

La relevancia de esta publicación es acotada y de carácter técnico: sirve como referencia reproducible para comparativas de modelos pequeños en dispositivo. El autor indica explícitamente que este fichero corresponde a la columna "LFM2.5 1.2B" de las comparativas publicadas en otra de sus fichas, y que las mediciones de latencia reales en teléfono se hicieron con el fichero de litert-community, no con este. Para uso general, el propio autor recomienda las conversiones de litert-community/LFM2.5-1.2B-Instruct (int4, int4 GPU e int8).

La arquitectura subyacente es la del modelo base LFM2.5-1.2B-Instruct, con 1.200 millones de parámetros y embeddings atados (tied embedding) entre entrada y capa de salida. La ventana de contexto efectiva del fichero empaquetado está limitada a 4.096 tokens (prompt más respuesta) por la caché KV incluida en la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base LFM2.5-1.2B-Instruct (detalles de capas no disponibles en la informacion proporcionada) |
| Parametros totales | 1.200 millones (modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 4.096 tokens de cache KV (prompt mas respuesta) en el fichero LiteRT-LM |
| Tipos de cuantizacion | int4 blockwise (bloques de 32), dinamica, en capas fully-connected y embedding; convoluciones y otras operaciones en float |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | `.litertlm` (LiteRT-LM), fichero unico de 668.317.632 bytes |

## Arquitectura y entrenamiento

El modelo base es LFM2.5-1.2B-Instruct de Liquid AI, un transformer de 1.200 millones de parámetros con embeddings atados a la capa de salida. Esta conversión no introduce ningún entrenamiento ni ajuste fino: el autor declara explícitamente que los pesos solo se han cuantizado y empaquetado. La cuantización aplica int4 blockwise con bloques de 32 y escala dinámica (las activaciones permanecen en float) sobre las capas fully-connected y sobre el embedding; como LFM2 ata el embedding a la capa de salida, ambas comparten el mismo peso int4. Las convoluciones y el resto de operaciones se mantienen en float.

El empaquetado se realizó con litert-torch 0.10.0, litert-converter 0.5.0, ai-edge-quantizer 0.10.1 y torch 2.12.0 sobre CPU, y se probó con el runtime LiteRT-LM 0.19.1. El fichero incluye firmas de prefill para 1, 2, 4, 8, 16, 32, 64, 128, 256, 512 y 1.024 tokens, junto con una caché KV de 4.096 tokens. Cualquier entrada más larga debe dividirse en fragmentos. No se dispone de información sobre el dataset de entrenamiento, el número de tokens o las fases de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional e instructiva, heredada del modelo base LFM2.5-1.2B-Instruct.
- Ejecución en dispositivo (on-device) en CPU de teléfonos mediante LiteRT-LM, sin necesidad de GPU ni de conexión a servidores.
- Procesamiento por fragmentos de prompts largos: al disponer de firmas de prefill de 1 a 1.024 tokens, el runtime puede trocear la entrada para ajustarse a la caché KV de 4.096 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada para este fichero.

## Casos de uso

- Inferencia de texto completamente offline en aplicaciones móviles: el fichero de 668 MB se carga en el runtime LiteRT-LM sobre CPU del teléfono, lo que permite generar respuestas sin enviar datos a la nube y sin depender de conectividad.
- Reproducción de comparativas de modelos pequeños en dispositivo: el autor publica este artefacto para poder reejecutar con el código de evaluación de su repositorio los números de la columna "LFM2.5 1.2B" de su tarjeta comparativa, lo que facilita la verificación por terceros.
- Prototipado de asistentes conversacionales con contexto moderado: con 4.096 tokens de caché KV (prompt más respuesta), cubre conversaciones multi-turno breves o tareas de resumen de textos cortos en el propio dispositivo.
- Clasificación y etiquetado de texto en local: tareas de extracción de etiquetas, resumen gist o categorización de mensajes que se benefician de no salir del terminal, siempre que la entrada se fragmente si supera el límite de contexto.
- Evaluación de recetas de cuantización int4 sobre embeddings atados: al aplicar int4 también al embedding (a diferencia de las conversiones de litert-community, de unos 736 MB), sirve como caso de estudio de compromiso entre tamaño y calidad para investigadores que comparan recetas de cuantización.
- Integración en pipelines de CI para pruebas de regresión de modelos en dispositivo: el fichero único con hash sha256 conocido permite fijar la versión exacta del artefacto y automatizar pruebas de generación con el código de evaluación del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no formula ninguna afirmación de calidad más allá de remitir a la tarjeta comparativa enlazada, y aclara que las mediciones de latencia en teléfono real de esa tarjeta se obtuvieron con el fichero `LFM2.5-1.2B-Instruct_int4_gpu.litertlm` de litert-community, no con este artefacto.

## Requisitos de hardware

- Almacenamiento: 668.317.632 bytes (unos 668 MB) para el fichero `.litertlm`; el repositorio completo ocupa 0,7 GB.
- VRAM: no aplica; la conversión está pensada para ejecución en CPU (el autor indica "LiteRT-LM, CPU") y no se proporcionan requisitos de memoria RAM ni de VRAM.
- GPU recomendadas: no disponible para este fichero; el autor remite a la variante int4 GPU de litert-community para ejecución acelerada.
- ¿Cabe en GPU de consumo? El objetivo declarado es teléfonos, no GPU de escritorio; no se dispone de datos de compatibilidad con GPU de consumo para este artefacto concreto.
- Opciones de despliegue: runtime LiteRT-LM 0.19.1 (probado con esa versión) y el código de evaluación del autor (`eval.py generate --test tags --arm lfm_phone ...`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para este fichero; las cifras de teléfono de la tarjeta comparativa corresponden a otro artefacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|---|---|
| alexc09/LFM2.5-1.2B-Instruct-LiteRT-int4 (este) | 1,2 B | 4.096 tokens KV | `.litertlm` | 668 MB | LFM Open License v1.0 | int4 tambien en embedding atado; CPU |
| litert-community/LFM2.5-1.2B-Instruct (int4) | 1,2 B | no disponible | `.litertlm` | ~736 MB | LFM Open License v1.0 | conversion de referencia recomendada por el autor |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2 B | no disponible | safetensors (presumiblemente) | no disponible | LFM Open License v1.0 | modelo base sin cuantizar |
| alexc09/Qwen3.5-0.8B-Tags-Gist-Summary-LiteRT | 0,8 B | no disponible | `.litertlm` | no disponible | no disponible | familia distinta (Qwen3.5) usada en la tarjeta comparativa del autor |

Los datos de rendimiento comparado no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Este artefacto no es una release oficial de Liquid AI; el nombre de Liquid AI se usa únicamente para indicar la procedencia del modelo base.
- No se han realizado entrenamiento ni ajuste fino: solo cuantización y empaquetado. El autor no formula afirmaciones de calidad sobre el resultado.
- La cuantización int4 se aplica también al embedding atado, una receta distinta de la de litert-community; no se documenta el impacto en calidad de esa decisión.
- La ventana efectiva es de 4.096 tokens (prompt más respuesta); las entradas más largas deben dividirse, lo que puede degradar tareas que requieran contexto global.
- El fichero está orientado a CPU de teléfonos con LiteRT-LM 0.19.1; no se garantiza su funcionamiento en otros runtimes ni en GPU.
- Licencia LFM Open License v1.0: según su sección 5, el uso comercial solo se licencia a empresas (con sus afiliadas) con ingresos anuales inferiores a 10 millones de dólares; las entidades sin ánimo de lucro no tienen limitación para uso no comercial o de investigación. Debe leerse el texto completo de la licencia.
- Sesgos, riesgo de alucinación y limitaciones idiomáticas del modelo base: no disponibles en la información proporcionada.
- Idiomas soportados no documentados en esta ficha.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/alexc09/LFM2.5-1.2B-Instruct-LiteRT-int4
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Conversiones de referencia (int4, int4 GPU, int8): https://huggingface.co/litert-community/LFM2.5-1.2B-Instruct
- Tarjeta comparativa del autor: https://huggingface.co/alexc09/Qwen3.5-0.8B-Tags-Gist-Summary-LiteRT
- Código de evaluación: https://huggingface.co/alexc09/Qwen3.5-0.8B-Tags-Gist-Summary/tree/main/pipeline
