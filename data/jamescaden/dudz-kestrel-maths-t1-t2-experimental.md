# jamescaden/DudZ-Kestrel-Maths-T1-T2-Experimental

## Resumen

DudZ Kestrel Maths T1 and T2 Experimental es un repositorio de autor individual (jamescaden, bajo la marca DudZ) que publica dos adaptaciones experimentales de un especialista matematico denominado "Light", construido a partir de Qwen2.5-Math-1.5B-Instruct e incorporando canales seleccionados de DeepSeek-R1-Distill-Qwen-1.5B y DeepScaleR-1.5B-Preview. Las dos variantes, T1 y T2, corresponden a dos ensayos de entrenamiento independientes sobre el mismo modelo base, pensados para que investigadores comparen cambios de respuesta frente a su control original; ninguno de los dos sustituye al solver de partida. Se distribuyen unicamente como GGUF cuantizado en Q5_K_M, con copias adicionales comprimidas en formato propietario Osmium (.dosm).

El interes del repositorio es metodologico mas que de rendimiento: documenta dos ajustes de bajo rango sobre modelos Qwen2 de 1.5B parametros orientados a matematicas elementales (unidades, fracciones, cantidades aplicadas y problemas de estilo GSM8K), con resultados medidos en conjuntos muy pequenos (144 y 32 problemas) y diferencias dentro del margen de ruido. La licencia declarada es Apache 2.0, heredada de Qwen2.5-Math-1.5B-Instruct, con la obligacion de conservar los avisos MIT de DeepSeek y DeepScaleR.

La relevancia practica es limitada: el repositorio tiene cero descargas y cero likes en el momento de la consulta, se publica sin resultados de benchmarks estandar y sus propios resultados indican que T1 pierde rendimiento (116/144 frente a 120/144 del especialista original) mientras que T2 es practicamente indistinguible (28/32 en ambos). Es util como referencia para quien investigue merging selectivo de capas feed-forward y adaptaciones LoRA de rango bajo en modelos matematicos pequenos, no como modelo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen2, con capas feed-forward de Qwen2.5-Math-1.5B-Instruct estrechadas y canales seleccionados de DeepSeek-R1-Distill-Qwen-1.5B y DeepScaleR-1.5B-Preview (merge) |
| Parametros totales | 1.5B en el modelo base Qwen2.5-Math-1.5B-Instruct; el recuento exacto tras el estrechamiento y el merge es no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-Math-1.5B-Instruct declara contexto nativo de 32K tokens) |
| Tipos de cuantizacion | Q5_K_M (GGUF); copias comprimidas adicionales en formato Osmium (.dosm) para el lector DudZ |
| Idiomas soportados | no disponibles (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0, con retencion obligatoria de avisos MIT de DeepSeek y DeepScaleR |
| Formato de pesos | GGUF (Q5_K_M) y Osmium (.dosm, formato propietario no legible por llama.cpp estandar) |

Especificaciones adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Tamano del repositorio | 4.4 GB |
| Libreria | gguf |
| Pipeline | text-generation |
| Relacion con modelos base | merge (Qwen2.5-Math-1.5B-Instruct, DeepSeek-R1-Distill-Qwen-1.5B, DeepScaleR-1.5B-Preview) |
| Metodo de actualizacion T1 | 25% de los cambios aprendidos de una ejecucion corregida de 96 pasos |
| Metodo de actualizacion T2 | LoRA de rango 16, 384 ejemplos, 48 pasos |
| Inferencia declarada por el autor | false (etiqueta de la model card) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Math-1.5B-Instruct, un transformer decoder-only de 1.5B parametros con atencion causal estandar y tokenizer Qwen2. El autor denomina "Light maths specialist" a la variante intermedia sobre la que aplica los ensayos: se estrechan las capas feed-forward de Qwen y se incorporan canales seleccionados procedentes de DeepSeek-R1-Distill-Qwen-1.5B y DeepScaleR-1.5B-Preview, de modo que el resultado es un merge selectivo de tres modelos Qwen2 de 1.5B entrenados para matematicas. No se documenta en la informacion disponible el numero de tokens empleados en la construccion del especialista ni la composicion del dataset original.

Los dos ensayos aplican ajustes pequenos y deliberadamente comparables con su control. T1 aplica el 25% de los cambios aprendidos de una ejecucion corregida de 96 pasos, lo que produce una actualizacion parcial de bajo impacto. T2 usa 384 ejemplos que cubren unidades, fracciones, cantidades aplicadas y habilidades previas, y sobre ellos ajusta una actualizacion LoRA de rango 16 durante 48 pasos. En ambos casos el autor convierte el resultado a Q5_K_M y lo empaqueta con Osmium. No se menciona RLHF ni DPO en la model card; el entrenamiento descrito es de tipo supervisado con conjuntos de preguntas propios. Si se describe un pipeline separado de verificacion ("Verify") que alcanza 31/32 en el conjunto de 32 problemas, pero el revisor queda excluido de la descarga y no forma parte del modelo publicado.

## Capacidades

- Generacion de texto conversacional en formato instruct, con plantilla de chat embebida tipo Qwen2 que debe conservarse al usar llama.cpp.
- Resolucion de problemas matematicos elementales: aritmetica, unidades, fracciones, cantidades aplicadas y combinaciones simples.
- Resolucion de problemas de estilo GSM8K, con respuestas en texto y cadenas de razonamiento (la model card no confirma explicitamente un modo "thinking" con etiquetas think, aunque los modelos base DeepSeek-R1-Distill y DeepScaleR lo incorporan).
- Compatibilidad directa con clientes llama.cpp compatibles con Qwen2; no requiere modelo padre.
- Capacidad de tool calling: no disponible en la documentacion; no se declara soporte de function calling.
- Capacidad de agentes y razonamiento multi-paso autonomo: no disponible; la model card solo describe evaluacion en resolucion de problemas aislados.
- Capacidades multilingues: no disponibles; no se lista ningun idioma.
- Vision y audio: no soportados (modelo de texto).

## Casos de uso

- Investigacion experimental de merging de modelos: permite reproducir o contrastar un merge selectivo de tres modelos Qwen2 de 1.5B (Qwen2.5-Math, DeepSeek-R1-Distill y DeepScaleR) y comparar el efecto de aplicar el 25% de los cambios aprendidos (T1) frente a un LoRA de rango 16 sobre 384 ejemplos (T2).
- Estudio de adaptaciones LoRA de rango bajo en modelos matematicos pequenos: T2 documenta rango 16, 48 pasos y 384 ejemplos, un punto de referencia concreto para calibrar si una actualizacion de ese tamano produce cambios medibles.
- Evaluacion de ruido en conjuntos de test pequenos: los resultados del autor (116/144 frente a 120/144 en T1; 28/32 y 28/32 en T2) sirven como ejemplo practico de que diferencias de 1 o 2 problemas no son concluyentes y de como disenar controles emparejados.
- Comparativa de formatos de empaquetado: el repositorio distribuye el mismo peso en GGUF Q5_K_M y en Osmium (.dosm) con hashes SHA256, util para quienes investiguen pipelines alternativos de cuantizacion y firma, teniendo en cuenta que un lector GGUF convencional no abre los .dosm.
- Validacion de integracion en llama.cpp: el GGUF Q5_K_M se carga directamente en un cliente compatible con Qwen2 sin modelo padre, por lo que sirve para probar pipelines de evaluacion locales sobre un modelo de 1.5B con requisitos de memoria muy bajos.
- Uso docente para explicar la diferencia entre cuantizacion con perdida (Q4/Q5 frente a BF16) y su efecto en respuestas aritmeticas concretas, aprovechando que el autor reporta el subconjunto de conteo (3/9 a 7/9) y el de combinaciones (16/20 a 14/20).
- Verificacion de integridad de descargas: el archivo SHA256SUMS.txt permite montar un paso de comprobacion automatico en un pipeline de descarga y despliegue de pesos.

## Benchmarks y rendimiento

| Conjunto | Modelo | Resultado | Notas |
|---|---|---|---|
| Dos conjuntos independientes (144 problemas) | Especialista original ("Light") | 120/144 | Control de T1 |
| Dos conjuntos independientes (144 problemas) | Padre Qwen Q5 | 118/144 | Comparativa con Qwen2.5-Math-1.5B en Q5 |
| Dos conjuntos independientes (144 problemas) | T1 | 116/144 | Corrige 7 respuestas, pierde 11 |
| Subconjunto de conteo (9 problemas) | Especialista original | 3/9 | Subconjunto pequeno |
| Subconjunto de conteo (9 problemas) | T1 | 7/9 | Subconjunto pequeno |
| Subconjunto de combinaciones locales (20 problemas) | Especialista original | 16/20 | Subconjunto pequeno |
| Subconjunto de combinaciones locales (20 problemas) | T1 | 14/20 | Subconjunto pequeno |
| Conjunto congelado: 20 problemas propios + 12 de GSM8K test (32) | Original y T2 | 28/32 ambos | T2 corrige 1 y pierde 1 |
| Conjunto congelado (32) con pipeline Verify | Original y T2 | 31/32 | El revisor Verify no se distribuye |

| Metrica de tiempo | Valor | Condicion |
|---|---|---|
| Ejecucion de dos conjuntos, T1 | 123.14 s | Tras la carga, runs emparejados |
| Ejecucion de dos conjuntos, original | 127.81 s | Tras la carga, runs emparejados |
| Throughput en cuatro sondas seriales en caliente, original | 562.8 tokens/s | Depende de hardware y runtime |
| Throughput en cuatro sondas seriales en caliente, T2 | 573.1 tokens/s | Depende de hardware y runtime |

No se han publicado resultados de MMLU, HumanEval, GSM8K completo ni MATH en la informacion disponible; los datos anteriores proceden exclusivamente de los conjuntos propios y del muestreo de GSM8K del autor. El propio autor advierte que los estudios son demasiado pequenos para establecer conclusiones generales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada; el autor advierte de que el recuento de parametros no esta verificado y que no debe inferirse el tamano de los pesos ni la VRAM a partir de el. Como referencia cualitativa, la model card solo indica que el Q5_K_M se carga directamente en un cliente llama.cpp compatible con Qwen2 y que el repositorio completo ocupa 4.4 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la documentacion; no se indica ningun modelo concreto.
- Opciones de despliegue: clientes llama.cpp compatibles con Qwen2 (con la plantilla de chat embebida y conservando el nombre de fichero para distinguir variantes que comparten metadatos). vLLM, TGI, Ollama y transformers no se mencionan; el campo inference esta marcado como false en la model card. El formato Osmium (.dosm) requiere el lector DudZ correspondiente y no lo abre un lector GGUF convencional.
- Latencia y throughput: 123.14 s (T1) y 127.81 s (original) para dos conjuntos emparejados tras la carga; 562.8 tokens/s (original) y 573.1 tokens/s (T2) en cuatro sondas seriales en caliente. El autor indica que las velocidades dependen del runtime y del hardware.
- Advertencia de cuantizacion: los pesos Q4 o Q5 del GGUF son con perdida respecto a BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DudZ Kestrel Maths T1 / T2 | 1.5B (base) | no disponible | 116/144 (T1); 28/32 (T2) en conjuntos propios | Apache 2.0 (con avisos MIT de DeepSeek y DeepScaleR) | Hugging Face, GGUF Q5_K_M y .dosm, 0 descargas |
| Especialista "Light" (control) | 1.5B (base) | no disponible | 120/144; 28/32 | no disponible | no publicada como descarga independiente en la informacion disponible |
| Qwen2.5-Math-1.5B-Instruct (padre Qwen Q5) | 1.5B | 32K nativo en el modelo base | 118/144 en los conjuntos del autor | Apache 2.0 | Hugging Face, ampliamente disponible |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | no disponible | no disponible en la informacion | MIT | Hugging Face |
| DeepScaleR-1.5B-Preview | 1.5B | no disponible | no disponible en la informacion | MIT | Hugging Face |

El resto de comparativas con modelos de la misma categoria (otros especialistas matematicos de 1.5B como Qwen2.5-Math-7B en variantes mayores o Gemma) no disponible en la informacion proporcionada; no se han incluido cifras no verificadas.

## Limitaciones y advertencias

- Resultados experimentales: el propio autor senala que T1 no sustituye al solver original y que pierde rendimiento (120/144 a 116/144), con 11 respuestas perdidas frente a 7 ganadas.
- Tamanos de muestra ridiculamente pequenos: 9 problemas en el subconjunto de conteo, 20 en combinaciones locales, 144 en el total y 32 en el conjunto congelado. El autor advierte explicitamente de que los subconjuntos pequenos conllevan incertidumbre sustancial y los estudios no permiten concluir comportamiento general.
- Sin benchmarks estandar: no hay resultados de MMLU, GSM8K completo, MATH ni HumanEval en la informacion disponible, por lo que no es posible compararlo con la literatura.
- Cuantizacion con perdida: los pesos GGUF Q5_K_M (y Q4 en general) degradan la precision frente a BF16.
- Formato propietario: los archivos .dosm de la carpeta Osmium solo los abre el lector DudZ y las claves privadas de firma del encoder no se distribuyen; un lector GGUF convencional no los abre.
- Riesgo de alucinacion: no documentado en la informacion proporcionada; siendo un modelo de 1.5B entrenado para matematicas elementales, la model card no proporciona tasas de alucinacion ni evaluaciones de consistencia.
- Sesgos conocidos: no documentados.
- Idiomas: la lista de idiomas no esta declarada; el entrenamiento descrito se centra en problemas matematicos en ingles, sin confirmacion de soporte multilingue.
- Restricciones de licencia: Apache 2.0 en la licencia raiz, pero debe conservarse el archivo NOTICE y los avisos MIT de DeepSeek (deepseek-LICENSE.txt) y DeepScaleR (deepscaler-LICENSE.txt) al redistribuir. No se documentan restricciones adicionales de uso comercial.
- Etiqueta de inferencia: la model card marca inference como false; el uso se plantea en cliente local llama.cpp, no en un endpoint gestionado.
- Herramientas y agentes: no se documenta soporte de tool calling ni de razonamiento agentico multi-paso; no debe asumirse por herencia de los modelos base.
- Mantenimiento y adopcion: 0 descargas, 0 likes, autor individual, creado y actualizado el mismo dia (25 de diciembre de 2026) y sin pipeline de soporte indicado; el autor indica que el repositorio solo contiene pesos y resultados de test.
- Verificacion de integridad obligatoria: debe comprobarse cada descarga con SHA256SUMS.txt y emparejar el lector adecuado con cada formato de pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jamescaden/DudZ-Kestrel-Maths-T1-T2-Experimental
- Modelo base Qwen2.5-Math-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct/tree/aafeb0fc6f22cbf0eaeed126eff8be45b0360a35
- Modelo base DeepSeek-R1-Distill-Qwen-1.5B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B/tree/ad9f0ae0864d7fbcd1cd905e3c6c5b069cc8b562
- Modelo base DeepScaleR-1.5B-Preview: https://huggingface.co/agentica-org/DeepScaleR-1.5B-Preview/tree/e3f524ce413a296b4d388e7560dd5c82c1c56725
- Archivos referenciados en la model card (rutas relativas al repositorio): LICENSE, NOTICE, SHA256SUMS.txt, deepseek-LICENSE.txt, deepscaler-LICENSE.txt, DudZ-Kestrel-Maths-T1-Q5_K_M.gguf, DudZ-Kestrel-Maths-T2-Q5_K_M.gguf, y los .dosm en la carpeta Osmium
- Paper, blog, repositorio de codigo y demo: no disponible en la informacion proporcionada
