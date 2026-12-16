# MollyForYou/Qwen4-35B-A3B-NVFP4-Russian-Fix.basalt

## Resumen

Qwen4-35B-A3B-NVFP4-Russian-Fix.basalt es una compilacion cuantizada en NVFP4 del modelo Qwen4-35B-A3B, publicada por el usuario MollyForYou bajo el formato Basalt. La model card indica que se trata de un ensamblaje que incorpora un adaptador LoRA denominado "Russian Fix", cuyo proposito declarado es reducir las inserciones aleatorias de otros idiomas en respuestas generadas en ruso. El modelo base es Qwen/Qwen4-35B-A3B, de arquitectura Mixture of Experts segun la nomenclatura A3B (35.000 millones de parametros totales y aproximadamente 3.000 millones activos, aunque estos datos no se confirman explicitamente en la informacion disponible).

La relevancia de esta publicacion es limitada: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la propia model card indica que las pruebas estan pendientes ("Тесты позже"). El peso del fichero es de 34,38 GB, lo que resulta coherente con una cuantizacion de 4 bits sobre un modelo de 35B. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (inferida de la nomenclatura A3B del modelo base; no confirmada en la informacion disponible) |
| Parametros totales | 35B (segun nomenclatura del modelo base; no confirmado explicitamente) |
| Parametros activos | ~3B (segun nomenclatura A3B; no confirmado explicitamente) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (pesos del modelo) e INT8 (capa de salida tras fusion del LoRA) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (34,38 GB) |

## Arquitectura y entrenamiento

El modelo es una compilacion cuantizada, no un entrenamiento desde cero. Segun la model card, parte de los pesos BF16 originales del modelo base Qwen/Qwen4-35B-A3B y aplica un adaptador LoRA "Russian Fix" con coeficiente 1,0 sobre la capa de salida. Tras la fusion, dicha capa se cuantiza a INT8 y se integra en el fichero Basalt junto con el resto de pesos en NVFP4. El autor declara haber verificado las sumas de control de todas las secciones del fichero.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el proceso de RLHF/DPO, ni sobre los datos utilizados para entrenar el adaptador LoRA. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La unica innovacion declarada es la correccion linguistica orientada a evitar mezcla de idiomas en respuestas en ruso.

## Capacidades

- Generacion de texto en ruso con reduccion declarada de inserciones aleatorias de otros idiomas.
- Capacidades del modelo base Qwen4-35B-A3B (razonamiento, codigo, matematicas, etc.): no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: restringidas al ruso segun la etiqueta de idioma del repositorio.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion de contenido en ruso: el modelo puede emplearse para redactar textos, articulos o respuestas en ruso con menor probabilidad de mezclar terminos en otros idiomas, que es el objetivo declarado del adaptador.
- Asistentes conversacionales en ruso: integrable en chatbots orientados a usuarios rusoparlantes donde la coherencia linguistica es un requisito de calidad.
- Traduccion y localizacion: util como componente de pipelines de localizacion al ruso, siempre que se valide la calidad de salida mediante pruebas propias, dado que el autor no ha publicado resultados.
- Procesamiento de documentacion tecnica en ruso: generacion de resumenes o extraccion de informacion en entornos donde el modelo base tiende a introducir terminos en ingles.
- Evaluacion experimental en entornos de investigacion: el modelo puede servir como punto de partida para comparar el efecto del adaptador LoRA frente al modelo base sin adaptar.
- Despliegue en hardware con memoria limitada: la cuantizacion NVFP4 reduce el peso a 34,38 GB, lo que permite inferencia en GPUs de gama alta con menos memoria que la requerida por los pesos BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las pruebas estan pendientes.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 34,38 GB solo para los pesos, mas memoria para el contexto y las estructuras de inferencia; se estima un minimo practico en torno a 40-48 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o GPUs con soporte nativo para NVFP4 (arquitecturas Blackwell); el soporte de NVFP4 en GPUs anteriores no esta garantizado.
- Compatibilidad con GPU de consumo: improbable en RTX 4090 (24 GB) por el tamano de los pesos; posible en configuraciones multi-GPU o GPUs con 48 GB o mas.
- Opciones de despliegue: el formato Basalt y la cuantizacion NVFP4 requieren motores compatibles; no se especifican en la informacion disponible (vLLM, llama.cpp, Ollama o TGI no estan confirmados).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Russian-Fix.basalt | 35B (A3B, no confirmado) | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B (A3B) | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Basalt (NVFP4) | 35B (A3B) | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base referenciadas en la model card. No se dispone de datos de rendimiento para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el adaptador se centra en un problema linguistico concreto y no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion: no evaluado; la model card no publica pruebas.
- Limitaciones de contexto o idioma: el modelo esta orientado al ruso; el resto de capacidades del modelo base no se documentan.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad del ensamblaje.
- Caveats para produccion: las pruebas estan pendientes segun el propio autor; el repositorio tiene 0 descargas y 0 likes; el formato Basalt y NVFP4 requieren hardware y software especificos; no se documenta el proceso de cuantizacion ni la perdida de calidad asociada.
- Advertencia adicional: los resultados de busqueda web asociados al nombre del autor remiten a sitios de contenido para adultos sin relacion con el modelo; no deben considerarse fuentes tecnicas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MollyForYou/Qwen4-35B-A3B-NVFP4-Russian-Fix.basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Compilacion Basalt original: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Adaptador LoRA: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
