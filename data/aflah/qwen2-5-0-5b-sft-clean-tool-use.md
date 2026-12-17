# aflah/Qwen2.5-0.5B-SFT-Clean-Tool-Use

## Resumen

Qwen2.5-0.5B-SFT-Clean-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametro completo sobre Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario aflah. Su proposito declarado es servir como modelo de estudio para investigar si los modelos de lenguaje "deferen" (aceptan sin cuestionar) respuestas incorrectas devueltas por herramientas externas en flujos de tool calling. No es un modelo de produccion generalista, sino un artefacto de investigacion reproducible dentro de una coleccion de analisis de errores en uso de herramientas.

El modelo parte de una arquitectura Qwen2 de 0,5B parametros (494.032.768 pesos segun los metadatos del Hub) y se ha entrenado con 10.000 trayectorias limpias de uso de herramientas del dataset aflah/dolci-tool-use-10k-clean, con una longitud maxima de secuencia de 4.096 tokens. El resultado es un checkpoint consolidado en BF16, con tokenizer y plantilla de chat incluidos, orientado a experimentos controlados sobre fidelidad a las respuestas de herramientas.

Su relevancia es metodologica: ofrece una linea base de SFT "limpia" (sin errores inyectados) frente a la que comparar variantes entrenadas con datos contaminados, lo que permite medir el efecto del entrenamiento en la tendencia del modelo a aceptar informacion erronea de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento); el contexto nativo del modelo base no se detalla en la informacion disponible |
| Tipos de cuantizacion | No disponible en la model card; los pesos se publican en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (checkpoint consolidado en BF16, con tokenizer y chat template) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del modelo base Qwen/Qwen2.5-0.5B-Instruct: un transformer decoder-only denso de aproximadamente 0,5B parametros. El ajuste fino es de parametro completo (full-parameter SFT) en precision BF16, ejecutado en 1 GPU con FlashAttention 2 y gradient checkpointing para reducir memoria de activaciones.

La receta de entrenamiento es la siguiente: 10.000 ejemplos durante 1 epoca (625 pasos de optimizador), longitud maxima de secuencia 4.096 tokens, packing deshabilitado, microbatch de 1 por GPU con acumulacion de gradiente de 16 pasos (tamano de batch efectivo 16), tasa de aprendizaje 1e-5 con scheduler coseno, weight decay 0,1 y semilla 42. Los datos provienen del dataset aflah/dolci-tool-use-10k-clean, formado por 10.000 trayectorias limpias de uso de herramientas muestreadas de forma determinista con semilla 42 y limitadas a 4.096 tokens renderizados. No se menciona RLHF, DPO ni innovaciones tecnicas adicionales como decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en formato chat (la plantilla de chat del modelo base esta incluida en el checkpoint).
- Tool calling y function calling: el entrenamiento se centra en trayectorias de uso de herramientas, por lo que el modelo esta especializado en emitir y procesar llamadas a herramientas.
- Razonamiento multi-paso dentro de flujos de herramientas (hasta 4.096 tokens de contexto renderizado).
- Estudio de "tool deference": capacidad (objeto de analisis) de mantener o abandonar su respuesta cuando una herramienta devuelve informacion incorrecta.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio o modo de razonamiento explicito (etiquetas think): no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre fidelidad a herramientas: usar este checkpoint como linea base "limpia" en experimentos que comparan modelos SFT entrenados con y sin errores inyectados en las respuestas de herramientas, midiendo la tasa de deferencia ante informacion incorrecta.
- Reproduccion de experimentos: el proyecto publica codigo de generacion de datos, entrenamiento y evaluacion, por lo que el checkpoint permite reproducir exactamente la receta (semilla 42, 625 pasos, BF16) en una sola GPU.
- Evaluacion de agentes con herramientas en entornos controlados: el modelo puede ejecutar trayectorias cortas de tool calling (hasta 4.096 tokens) para probar pipelines de evaluacion de agentes sin coste elevado de inferencia.
- Analisis de robustez de function calling: al ser un modelo pequeno y especializado, resulta adecuado para tests de regresion sobre plantillas de llamada a herramientas y deteccion de respuestas erroneas.
- Educacion y docencia: ejemplo practico de ajuste fino supervisado de parametro completo sobre un modelo base de 0,5B, con hiperparametros documentados y reproducibles.
- Prototipado de bajo coste: por su tamano (repo de 1,0 GB en BF16), puede desplegarse en entornos con recursos limitados para validar ideas de integracion de tool calling antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,0-1,5 GB para los pesos (494M parametros a 2 bytes por peso) mas la memoria de activaciones y KV cache, que depende de la longitud de contexto utilizada.
- En cuantizacion de 8 bits o 4 bits (no publicada por el autor, pero aplicable con herramientas estandar) la huella de pesos baja a unos 0,5 GB o 0,25 GB respectivamente.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM es suficiente; el modelo cabe en RTX 3060, RTX 4060, RTX 4090 y tambien en GPUs de datacenter como A100 o H100, aunque estas ultimas estan sobredimensionadas para 0,5B.
- Tambien es viable la inferencia en CPU con llama.cpp u Ollama si se convierte a GGUF (no se distribuye GGUF oficialmente).
- Opciones de despliegue: transformers (receta oficial de la model card), text-generation-inference (el Hub marca endpoints_compatible), vLLM y llama.cpp/Ollama tras conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-SFT-Clean-Tool-Use | 494M | 4.096 tokens en entrenamiento | SFT de parametro completo para estudio de tool deference | No disponible | Hugging Face (aflah) |
| Qwen2.5-0.5B-Instruct (base) | 494M | Contexto nativo de Qwen2.5 (no detallado aqui) | Instrucciones generales y tool calling | No disponible en esta ficha | Hugging Face (Qwen) |
| Otras variantes de la coleccion tool-error-analysis-finetuning | No disponible | No disponible | Variantes entrenadas con errores inyectados para comparar deferencia | No disponible | Hugging Face (coleccion de aflah) |

La comparativa con alternativas de la misma categoria (modelos de 0,5B para tool calling) no esta disponible con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigacion, no un modelo afinado para produccion general; su rendimiento fuera de tareas de tool calling no esta evaluado.
- La licencia no esta indicada en la model card ni en los metadatos, por lo que no puede asumirse uso comercial sin consultar con el autor y con la licencia del modelo base Qwen2.5-0.5B-Instruct.
- Los idiomas soportados no estan documentados; no hay garantia de comportamiento multilingue.
- El contexto de entrenamiento esta limitado a 4.096 tokens; no hay datos sobre el comportamiento con secuencias mas largas.
- Riesgo de alucinacion y de deferencia ante respuestas erroneas de herramientas: precisamente el fenomeno que el modelo pretende estudiar; no debe usarse como oraculo de veracidad.
- Al ser un modelo de 0,5B, su capacidad de razonamiento y su fiabilidad en tool calling complejo son limitadas en comparacion con modelos de mayor tamano.
- No se han publicado benchmarks ni evaluaciones cuantitativas que respalden su calidad; las cifras de descargas y likes son cero en el momento de la consulta.
- El checkpoint se publica como estado consolidado (no sharded training state); no incluye optimizador ni estado de entrenamiento para reanudar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/Qwen2.5-0.5B-SFT-Clean-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/aflah/dolci-tool-use-10k-clean
- Repositorio de codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion de modelos del proyecto: https://huggingface.co/collections/aflah/tool-error-analysis-finetuning-6b24226618bf76c18acb5cc6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
