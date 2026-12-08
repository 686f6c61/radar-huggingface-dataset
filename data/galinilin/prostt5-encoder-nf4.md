# galinilin/ProstT5-encoder-nf4

## Resumen

ProstT5-encoder-nf4 es una versión cuantizada en 4 bits (NF4 de bitsandbytes) del codificador del modelo ProstT5, desarrollado originalmente por el grupo Rostlab (Heinzinger et al., 2024). ProstT5 es un modelo T5 especializado en proteínas que genera embeddings tanto de secuencias de aminoácidos como de cadenas 3Di (representaciones estructurales de Foldseek), lo que permite tareas de plegamiento inverso y predicción de propiedades a partir de estructura o secuencia.

Esta ficha concreta, publicada por el usuario galinilin, contiene únicamente el codificador (sin decodificador) con sus capas lineales almacenadas en NF4 con bloques de 64 y cómputo en fp16. El objetivo es reducir el coste de memoria en inferencia: 2,1 GB frente a los 3,2 GB de la versión fp16 y los 11,3 GB del checkpoint original encoder-decoder en pickle.

El modelo es relevante para investigadores que necesitan calcular embeddings de proteínas en GPUs de gama media o consumer con VRAM limitada, manteniendo una calidad prácticamente idéntica a la versión fp16 según las mediciones del autor. Con 1.208 millones de parámetros y licencia MIT, se posiciona como una alternativa ligera para pipelines de representación proteica en investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder T5 (solo codificador) |
| Parametros totales | 1.208.164.352 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el autor menciona lotes de hasta 4.096 tokens) |
| Tipos de cuantizacion | NF4 4-bit (bloques de 64, cómputo fp16); capas `wo` de T5 mantenidas en fp32 |
| Idiomas soportados | no disponible (modelo de proteínas, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repo | 2,1 GB |
| Modelo base | Rostlab/ProstT5 |
| Libreria | transformers (>= 5.22 segun la model card) |
| Dependencias | bitsandbytes >= 0.50, GPU CUDA |

## Arquitectura y entrenamiento

El modelo es el codificador de un T5 encoder-decoder, es decir, una pila de bloques transformer con atención multi-cabeza y feed-forward, adaptada por Rostlab al dominio proteico. ProstT5 se entrena para mapear entre secuencias de aminoácidos y cadenas 3Di (el alfabeto estructural de Foldseek), lo que le permite generar embeddings de proteínas tanto desde secuencia como desde estructura. La model card no detalla el volumen de tokens de entrenamiento ni la composición del dataset; esa información debe consultarse en la publicación original de Heinzinger et al. (NAR Genomics and Bioinformatics, 2024).

La innovación de este checkpoint concreto es la cuantización: las capas lineales se almacenan en NF4 (4 bits con escala por bloque de 64) y se computan en fp16, mientras que las capas `wo` de T5 se mantienen en fp32 para preservar estabilidad numérica. Esto explica que el ahorro de memoria no sea de 4x. El autor reporta que la similitud coseno media frente a fp16 es de 0,978 en el peor caso y 0,992 de media para entrada 3Di, y 0,989/0,995 para entrada de aminoácidos, sobre 100 proteínas del PDB.

## Capacidades

- Generación de embeddings de proteínas a partir de secuencias de aminoácidos (entrada en mayúsculas con prefijo `<AA2fold>`).
- Generación de embeddings a partir de cadenas 3Di de Foldseek (entrada en minúsculas con prefijo `<fold2AA>`).
- Representación de proteínas para predicción de propiedades (por ejemplo, temperatura de fusión).
- Soporte de plegamiento inverso (secuencia a estructura y estructura a secuencia) en combinación con el decodificador original, aunque este checkpoint no incluye el decodificador.
- Compatible con `T5EncoderModel` y `T5Tokenizer` de transformers, con `device_map` para carga en GPU.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües de lenguaje natural: es un modelo de dominio específico proteico.

## Casos de uso

- Predicción de propiedades fisicoquímicas de proteínas: extraer embeddings medios y entrenar regresores ligeros (ridge, MLP) para predecir estabilidad térmica, solubilidad o afinidad de unión, como demuestra el autor con el conjunto FLIP Meltome.
- Búsqueda y agrupamiento de proteínas por similitud estructural: usar los embeddings de entrada 3Di para agrupar proteínas con estructuras parecidas sin necesidad de alineamiento múltiple.
- Anotación funcional a partir de estructura: generar representaciones de estructuras experimentales o predichas (por ejemplo, de AlphaFold) y alimentar clasificadores de función.
- Plegamiento inverso asistido: combinar el codificador con el decodificador de ProstT5 original para proponer secuencias compatibles con una estructura dada.
- Filtrado en pipelines de diseño de proteínas: calcular embeddings en GPUs consumer para descartar candidatos poco plausibles antes de simulaciones más costosas.
- Docencia e investigación con recursos limitados: reproducir experimentos de representación proteica en una T4 de Colab, con 2,7 GB de pico de memoria y ~5,2 proteínas por segundo.
- Precomputación de features para modelos downstream: generar un banco de embeddings de un proteoma y reutilizarlo en tareas de clasificación o regresión.

## Benchmarks y rendimiento

Resultados reportados por el autor, medidos en una Colab T4.

| Metrica | fp16 | NF4 | Diferencia NF4 - fp16 |
|---|---|---|---|
| Spearman (FLIP Meltome, ridge sobre embeddings medios) | 0,461 [0,431; 0,492] | 0,468 [0,437; 0,499] | [+0,001; +0,012] |
| Coseno medio vs fp16 (3Di, 100 PDB) | — | 0,992 (min. 0,978) | — |
| Coseno medio vs fp16 (aminoácidos, 100 PDB) | — | 0,995 (min. 0,989) | — |
| Pesos en memoria | 3,1 GB | 1,9 GB | -1,2 GB |
| Pico de memoria GPU | 3,8 GB | 2,7 GB | -1,1 GB |
| Proteínas por segundo | 5,3 | 5,2 | -0,1 |

Como referencia, el autor indica que ProtT5-XL obtiene 0,666 de Spearman en el mismo setup de embeddings generales, superior a ProstT5; la fortaleza de ProstT5 reside en su vínculo con las cadenas 3Di.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,7 GB de pico en NF4 con lotes de hasta 4.096 tokens (medido en T4); ~3,8 GB en fp16.
- GPU recomendadas: cualquier GPU CUDA con al menos 4 GB de VRAM; T4, RTX 3060/4060, RTX 4090, A100 y H100 son válidas.
- Cabe en GPU consumer: sí, en tarjetas con 4 GB o más (por ejemplo, RTX 3050, RTX 4060, T4).
- Opciones de despliegue: transformers con bitsandbytes (requiere CUDA; no funciona en CPU con esta cuantización), `device_map` para una o varias GPUs. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~5,2 proteínas por segundo en T4 con lotes de hasta 4.096 tokens, comparable a fp16 (5,3) y superior a int8 (4,6).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProstT5-encoder-nf4 (este) | 1.208 M (solo codificador) | no disponible | NF4 4-bit | MIT | Hugging Face |
| ProstT5-encoder-fp16 | 1.208 M (solo codificador) | no disponible | fp16 | MIT | Hugging Face (galinilin) |
| ProstT5 original | 1.208 M (encoder-decoder) | no disponible | fp32 (pickle) | MIT | Hugging Face (Rostlab) |
| ProtT5-XL | no disponible | no disponible | no disponible | no disponible | Hugging Face |

En el benchmark de Meltome reportado por el autor, ProtT5-XL obtiene 0,666 de Spearman frente a 0,468 de ProstT5 NF4, aunque la comparación no es del todo equivalente porque ProstT5 está optimizado para el vínculo con 3Di. No se dispone de datos de otros modelos proteicos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo incluye el codificador: no puede generar secuencias ni realizar plegamiento inverso por sí solo; requiere el decodificador original de ProstT5.
- Requiere GPU CUDA y bitsandbytes; no está pensado para inferencia en CPU con esta cuantización.
- La cuantización NF4 introduce una pérdida de fidelidad pequeña pero medible (coseno mínimo de 0,978 frente a fp16 en 3Di); para aplicaciones que exijan máxima precisión, usar la versión fp16 o int8.
- El autor no ha evaluado el modelo para usos distintos de la representación proteica en investigación; no es apto para uso clínico.
- Riesgo de alucinación y sesgos: no aplica en el sentido de lenguaje natural, pero los embeddings pueden reflejar sesgos del corpus de entrenamiento original (no documentados en esta ficha).
- Idiomas: no es un modelo multilingüe; su dominio es exclusivamente proteico.
- Licencia MIT permite uso comercial, pero se debe citar a Heinzinger et al. (2024) al utilizar el modelo.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/galinilin/ProstT5-encoder-nf4
- Modelo base: https://huggingface.co/Rostlab/ProstT5
- Versión fp16 del mismo autor: https://huggingface.co/galinilin/ProstT5-encoder-fp16
- Publicación original: Heinzinger et al., NAR Genomics and Bioinformatics, 2024 (referenciada en la model card; no se proporciona URL directa)
