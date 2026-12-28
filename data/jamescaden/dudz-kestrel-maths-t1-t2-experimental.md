# jamescaden/DudZ-Kestrel-Maths-T1-T2-Experimental

## Resumen

DudZ Kestrel Maths T1 y T2 Experimental es un paquete de dos adaptaciones experimentales de un especialista matematico de 1.5B derivado de Qwen2.5-Math-1.5B-Instruct, publicado por el usuario jamescaden (DudZ) en Hugging Face. El modelo parte de un "Light maths specialist" que estrecha las capas feed-forward de Qwen y fusiona canales seleccionados de DeepSeek-R1-Distill-Qwen-1.5B y DeepScaleR-1.5B-Preview. Sobre esa base se entrenan dos variantes independientes, T1 y T2, orientadas a medir cambios de respuesta en tareas de matematicas.

La relevancia es sobre todo metodologica: el autor no presenta un solver que sustituya al original, sino dos ensayos de entrenamiento con evaluaciones comparativas sobre conjuntos pequenos. T1 aplica el 25% de los cambios aprendidos de una ejecucion corregida de 96 pasos; T2 entrena una actualizacion de rango 16 durante 48 pasos con 384 ejemplos que cubren unidades, fracciones y cantidades aplicadas. Cada variante se distribuye como GGUF Q5_K_M independiente y con copias comprimidas en formato Osmium (.dosm).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) con capas feed-forward estrechadas y fusion de canales de DeepSeek-R1-Distill y DeepScaleR |
| Parametros totales | No disponible de forma verificada; el modelo base es Qwen2.5-Math-1.5B (1.5B nominales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q5_K_M (GGUF); copias Osmium con compresion propietaria del lector DudZ |
| Idiomas soportados | No disponibles (el model card no declara lista de idiomas) |
| Licencia | Apache 2.0 (con avisos MIT originales de DeepSeek y DeepScaleR que deben conservarse) |
| Formato de pesos | GGUF (Q5_K_M) y .dosm (Osmium) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de Qwen2.5-Math-1.5B-Instruct, un transformer decoder-only de aproximadamente 1.5B parametros. El especialista intermedio reduce el ancho de las capas feed-forward e incorpora canales seleccionados de dos modelos matematicos de 1.5B: DeepSeek-R1-Distill-Qwen-1.5B y DeepScaleR-1.5B-Preview. No se documenta el numero total de tokens de entrenamiento del especialista ni la composicion exacta de su dataset, ni si hubo fases de RLHF o DPO.

Sobre esa base se realizan dos adaptaciones separadas. T1 corresponde a una actualizacion parcial: se aplico el 25% de los cambios aprendidos en una ejecucion corregida de 96 pasos. T2 es una actualizacion dirigida: se ajusto una actualizacion LoRA de rango 16 durante 48 pasos con 384 ejemplos que cubren unidades, fracciones, cantidades aplicadas y habilidades previas. Ambas variantes se convirtieron a cuantizacion Q5_K_M y se empaquetaron con Osmium. El model card indica explicitamente que no se ha publicado ninguna innovacion tecnica adicional (ni decodificacion especulativa ni attention linear) y que las pruebas son demasiado pequenas para concluir sobre el rendimiento general.

## Capacidades

- Generacion de texto orientada a resolucion de problemas matematicos de nivel escolar y de aplicacion (unidades, fracciones, cantidades).
- Conversacion multi-turno: el modelo es de tipo conversational y conserva la plantilla de chat embebida en el GGUF.
- Resolucion paso a paso heredada de los modelos base matematicos (R1-Distill y DeepScaleR), si bien el card no detalla si se mantiene un modo de razonamiento explicito.
- Capacidad de "Verify": el pipeline separado Verify, que no forma parte de estas descargas, alcanza 31/32 en la prueba congelada de 32 preguntas (20 problemas propios y 12 de GSM8K test).
- No se documenta soporte de tool calling, function calling, agentes ni multi-step reasoning.
- No se documenta vision, audio ni capacidades multimodales.
- Capacidades multilingues: no disponibles; el model card no declara idiomas.

## Casos de uso

- Evaluacion de metodos de adaptacion: T1 y T2 permiten a investigadores comparar como cambia la tasa de acierto al aplicar una actualizacion parcial frente a una dirigida, usando cada variante con su propio control.
- Investigacion sobre estabilidad de respuestas: los cambios anotados (T1 arregla 7 y pierde 11 respuestas frente al especialista original) sirven para estudiar la varianza de modelos pequenos en tareas de matematicas.
- Prototipado educativo de resolucion de problemas aritmeticos y de aplicacion con un modelo 1.5B ejecutable en hardware modesto.
- Pruebas de cuantizacion: comparar el comportamiento de Q5_K_M frente a BF16 con llama.cpp y verificar la perdida de precision en tareas matematicas.
- Investigacion sobre formatos empaquetados: las copias .dosm permiten probar el lector DudZ frente a un GGUF convencional, manteniendo el nombre del archivo para distinguir variantes.
- Validacion de pipelines de verificacion: usar el solver con el pipeline Verify (revisor externo) para medir la mejora respecto al solver individual (31/32 frente a 28/32).
- Benchmark local de servidores de inferencia: medir tokens/s en hardware propio con las pruebas seriales de referencia (562,8 tokens/s para el original y 573,1 para T2 en el entorno del autor).

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| T1 frente a especialista original y Qwen Q5 parent (dos conjuntos independientes, 144+144) | T1: 116/144; especialista original: 120/144; Qwen Q5 parent: 118/144. T1 arreglo 7 respuestas y perdio 11 |
| Tiempo de ejecucion (dos ejecuciones emparejadas, tras carga) | T1: 123,14 s; original: 127,81 s |
| Subconjunto publico de conteo | Mejora de 3/9 a 7/9 con T1 |
| Combinaciones locales | Caida de 16/20 a 14/20 con T1 |
| T2 frente a original (20 problemas propios + 12 de GSM8K test, 32 preguntas congeladas) | Ambos: 28/32. T2 arreglo 1 y perdio 1 |
| Pipeline Verify separado (excluido de las descargas) | 31/32 con cualquiera de los dos solvers |
| Throughput en 4 sondas seriales en caliente | Original: 562,8 tokens/s; T2: 573,1 tokens/s |

Los propios resultados del autor advierten de que los subconjuntos son pequenos, con incertidumbre considerable, y que los estudios no permiten concluir sobre el rendimiento general.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 4,4 GB y el archivo Q5_K_M de un modelo de 1.5B param. tipicamente se situa en el rango de 1,1-1,3 GB de pesos, por lo que deberia caber en GPUs consumer con 6-8 GB, pero el autor no ofrece cifras de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU consumer: probablemente si (1.5B en Q5_K_M), aunque sin datos oficiales.
- Opciones de despliegue: llama.cpp con cliente compatible con Qwen2 y plantilla de chat embebida; formato GGUF; copias .dosm requieren el lector DudZ (no accesibles con lector GGUF convencional). No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: 562,8 tokens/s (original) y 573,1 tokens/s (T2) en cuatro sondas seriales en caliente; 123,14 s (T1) y 127,81 s (original) en dos ejecuciones emparejadas de 144 preguntas tras carga, en el hardware del autor.
- Nota de integridad: el archivo SHA256SUMS.txt esta disponible para verificar cada descarga antes de su uso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DudZ Kestrel Maths T1/T2 Experimental | 1.5B (base Qwen2.5-Math) | No disponible | T1: 116/144; T2: 28/32 | Apache 2.0 (+ avisos MIT) | GGUF y Osmium en HF |
| Qwen2.5-Math-1.5B-Instruct | 1.5B | No disponible en la informacion | 118/144 en la prueba del autor | Apache 2.0 | HF, ampliamente disponible |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | No disponible en la informacion | No disponible | MIT | HF |
| DeepScaleR-1.5B-Preview | 1.5B | No disponible en la informacion | No disponible | MIT | HF |

En las pruebas del autor, el especialista original (120/144) supero ligeramente a T1 (116/144) y al Qwen Q5 parent (118/144); T2 igualo al original en 28/32. No hay datos publicados de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la informacion disponible.

## Limitaciones y advertencias

- El propio autor indica que las pruebas y estudios son demasiado pequenos para establecer el rendimiento general.
- T1 empeoro en combinaciones locales (16/20 a 14/20) y arreglo menos respuestas de las que perdio (7 frente a 11).
- La cuantizacion Q5_K_M puede cambiar las salidas respecto a BF16.
- Los archivos .dosm requieren un lector DudZ especifico; un lector GGUF convencional no los puede abrir directamente.
- Debe conservarse el nombre de archivo para distinguir las variantes T1 y T2 que comparten metadatos embebidos.
- El pipeline Verify no esta incluido en las descargas; las cifras de 31/32 corresponden a un revisor externo.
- Licencia Apache 2.0 con obligacion de conservar las licencias MIT originales de DeepSeek y DeepScaleR (ver NOTICE).
- Los campos "inference: false" y la etiqueta "experimental" sugieren que no es un modelo pensado para produccion directa.
- No se declaran idiomas soportados; el comportamiento multilingue no esta verificado.
- Riesgo de alucinacion: no se evalua en la informacion proporcionada; aplican los riesgos tipicos de un modelo de 1.5B entrenado para matematicas.
- El codificador privado DudZ y las claves de firma estan excluidos de la publicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamescaden/DudZ-Kestrel-Maths-T1-T2-Experimental
- Modelo base Qwen2.5-Math-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct/tree/aafeb0fc6f22cbf0eaeed126eff8be45b0360a35
- Modelo base DeepSeek-R1-Distill-Qwen-1.5B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B/tree/ad9f0ae0864d7fbcd1cd905e3c6c5b069cc8b562
- Modelo base DeepScaleR-1.5B-Preview: https://huggingface.co/agentica-org/DeepScaleR-1.5B-Preview/tree/e3f524ce413a296b4d388e7560dd5c82c1c56725
