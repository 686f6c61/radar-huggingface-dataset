# litert-community/Ornith-1.0-9B

## Resumen

Ornith-1.0-9B es un modelo de lenguaje denso de aproximadamente 9.400 millones de parametros (8.953.803.264 en su decodificador de texto) desarrollado por ornith-ai como parte de una familia de modelos open source orientada a *agentic coding*. Se trata de un post-entrenamiento sobre Qwen3.5-9B de Alibaba, en el que Ornith aplica un marco de entrenamiento con aprendizaje por refuerzo que aprende tanto las soluciones como el *scaffold* que guia los rollouts de resolución. La version aqui descrita es la conversion a formato LiteRT-LM (`.litertlm`) realizada por la comunidad litert-community para el runtime LiteRT-LM de Google, pensada para inferencia en dispositivo (*on-device* / *edge*).

La relevancia actual del modelo reside en dos frentes: por un lado, sus resultados reportados por el fabricante en tareas de ingenieria de software agéntica (Terminal-Bench 2.1 con 43,1 frente a 21,3 de Qwen3.5-9B; SWE-bench Verified con 69,4 frente a 53,2); por otro, la existencia de conversiones cuantizadas empaquetadas en un unico archivo que cabe en GPUs de consumo (6,03 GB en Mixed INT4) y que alcanzan 44,9 tok/s de decodificacion en la GPU de un Mac Studio M4 Max. La arquitectura es la hibrida de Qwen3.5: 32 capas, de las cuales 24 son atencion lineal GatedDeltaNet y 8 son atencion completa.

Esta ficha describe la conversion LiteRT-LM, que contiene unicamente el decodificador de texto (sin la torre de vision del checkpoint original) y que se ejecuta con el modo de razonamiento desactivado por diseno de su plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5: 32 capas (24 de atencion lineal GatedDeltaNet + 8 de atencion completa), hidden size 4096 |
| Parametros totales | 9.409.813.744 (checkpoint original); 8.953.803.264 en esta conversion (solo decodificador de texto) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens en el modelo original; 4.096 tokens en estos archivos |
| Tipos de cuantizacion | int8 dinamico; Mixed INT4 (int4 blockwise-32 en pesos fully connected, int8 en embedding y lm_head, proyecciones decay/gate de GatedDeltaNet en float) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (LiteRT-LM); no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-9B, cuya configuracion de decodificador de texto coincide clave por clave con la del checkpoint de Ornith. La arquitectura combina 24 capas de atencion lineal GatedDeltaNet con 8 capas de atencion completa (una de cada cuatro), hidden size 4096, 16 cabezas de atencion con 4 KV heads de 256 dimensiones, y atencion lineal con 16 cabezas de clave y 32 de valor de 128 dimensiones. El vocabulario es de 248.320 tokens con embeddings no atados. Solo las 8 capas de atencion completa mantienen una cache KV creciente; las 24 capas lineales portan un estado convolucional y recurrente de tamano constante, lo que reduce drasticamente el coste de memoria en contextos largos.

El entrenamiento de Ornith consiste en un post-entrenamiento sobre Qwen3.5 con un marco que emplea aprendizaje por refuerzo para aprender el *scaffold* que dirige los rollouts de solucion ademas de las propias soluciones. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset. El checkpoint original es multimodal, pero esta conversion conserva solo el decodificador de texto con la misma carga text-only que `Qwen3_5ForCausalLM`. La conversion se realizo con litert-torch (commit 115a1360 con el parche hibrido de Qwen3.5) y se valido en litert-lm 0.18.0; las variantes GPU `_v0190` y `_v0200` requieren LiteRT-LM 0.19.0 y 0.20.0 respectivamente.

## Capacidades

- Generacion de texto y razonamiento: modelo de razonamiento cuyo turno de asistente abre por defecto con un bloque de etiquetas think; en estos archivos se ejecuta con el razonamiento desactivado.
- Codigo y tareas de ingenieria de software: orientado explicitamente a *agentic coding*, con resolucion de problemas de repositorio y terminal.
- Razonamiento multi-paso y uso de agentes: el entrenamiento con RL sobre el *scaffold* busca mejorar la planificacion y ejecucion de soluciones en varios pasos.
- Tool calling / function calling: la plantilla de chat reproduce byte a byte los renders de Ornith con `enable_thinking=False` en conversaciones sin herramientas; el soporte de herramientas en estos archivos no se detalla.
- Capacidades multilingues: no disponible.
- Vision: el checkpoint original es multimodal, pero esta conversion no incluye la torre de vision.
- Modo thinking: no conmutable en estos archivos; la plantilla escribe el bloque think vacio en cada turno del asistente.

## Casos de uso

- Asistente de codigo en el IDE o terminal: el modelo puede resolver tareas de reparacion de repositorios y ejecucion de comandos, apoyado en sus resultados reportados en SWE-bench Verified y Terminal-Bench, con despliegue local en una sola GPU.
- Inferencia en dispositivo y edge: los archivos Mixed INT4 de 6,03 GB permiten ejecutar el modelo en un portatil o estacion de trabajo con GPU de consumo, sin depender de la nube, usando LiteRT-LM.
- Automatizacion de pipelines de CI/CD: integrable como agente que interpreta fallos de build o tests y propone parches, con la ventaja de que la cuantizacion int8 reduce los requisitos de memoria frente al checkpoint bf16 de unos 19 GB.
- Prototipado rapido de agentes: el runtime LiteRT-LM y los archivos unicos simplifican el despliegue en entornos de investigacion donde se quiere evaluar un modelo agéntico sin infraestructura de servidores.
- Procesamiento de documentos con contexto moderado: con 4.096 tokens de contexto en estos archivos, adecuado para tareas de resumen, extraccion y generacion sobre fragmentos acotados.
- Educacion y experimentacion con modelos hibridos: permite estudiar en la practica el comportamiento de la atencion lineal GatedDeltaNet frente a la atencion completa en un modelo de 9B cuantizado.

## Benchmarks y rendimiento

Resultados reportados por el fabricante (no ejecutados en esta conversion):

| Benchmark | Ornith-1.0-9B | Qwen3.5-9B |
|---|---|---|
| Terminal-Bench 2.1 (Terminus-2) | 43,1 | 21,3 |
| SWE-bench Verified | 69,4 | 53,2 |

Rendimiento medido de la conversion LiteRT-LM:

| Metrica | Valor | Entorno |
|---|---|---|
| Decodificacion (Mixed INT4) | 44,9 tok/s | Mac Studio M4 Max, GPU, litert-lm 0.18.0 |
| Mejora de prefill (Mixed INT4 GPU v0190) | +29,4 % | Mac Studio M4 Max, GPU, litert-lm 0.19.2 |
| Mejora de decodificacion (Mixed INT4 GPU v0190) | +24,8 % | Mac Studio M4 Max, GPU, litert-lm 0.19.2 |

## Requisitos de hardware

- VRAM estimada: Mixed INT4 ocupa 6,03 GB en disco y requiere un margen adicional para activaciones y cache; int8 ocupa 9,17 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Mixed INT4; 12 GB o mas para int8. Validado en GPU de Mac Studio M4 Max; no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: si, cabe en tarjetas con 8-12 GB de VRAM en funcion de la cuantizacion.
- Opciones de despliegue: exclusivamente el runtime LiteRT-LM (versiones 0.18.0, 0.19.x y 0.20.0 segun el archivo); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 44,9 tok/s de decodificacion en GPU de M4 Max con Mixed INT4 (litert-lm 0.18.0); el estado en telefonos se remite a la seccion de rendimiento de la model card original, no incluida aqui.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Ornith-1.0-9B (esta conversion) | 8,95 B (texto) | 4.096 (262.144 en original) | MIT | `.litertlm` en litert-community |
| Qwen3.5-9B | ~9 B | no disponible | no disponible | safetensors en Qwen |
| Qwen3.5-4B (conversion LiteRT-LM) | ~4 B | no disponible | no disponible | `.litertlm` en litert-community |

Ornith-1.0-9B supera a Qwen3.5-9B en los benchmarks reportados de coding agéntico, con la misma arquitectura base y licencia MIT. Las conversiones de la familia Qwen3.5 en litert-community sirven como referencia de tamano y despliegue en el mismo runtime.

## Limitaciones y advertencias

- Solo decodificador de texto: no incluye la torre de vision del checkpoint original, por lo que no procesa imagenes.
- Contexto reducido: 4.096 tokens frente a los 262.144 del modelo original, lo que limita tareas de contexto largo.
- Razonamiento desactivado: la plantilla escribe siempre el bloque think vacio; no hay conmutador para activar el modo de razonamiento y las respuestas son solo la respuesta final.
- Riesgo de alucinacion: como todo modelo generativo, puede producir codigo o afirmaciones incorrectas; requiere validacion en produccion.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Idiomas: no se especifican los idiomas soportados.
- Dependencia de runtime: los archivos `_v0190` y `_v0200` requieren versiones minimas de LiteRT-LM (0.19.0 y 0.20.0); en versiones anteriores la GPU devuelve salidas invalidas.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B y de los datos de entrenamiento de Ornith.

## Enlaces

- Repositorio de la conversion: https://huggingface.co/litert-community/Ornith-1.0-9B
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.0-9B
- Modelo Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Conversiones Qwen3.5 en LiteRT-LM: https://huggingface.co/litert-community/Qwen3.5-4B, https://huggingface.co/litert-community/Qwen3.5-2B, https://huggingface.co/litert-community/Qwen3.5-0.8B
