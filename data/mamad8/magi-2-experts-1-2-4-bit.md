# Mamad8/MAGI-2-experts-1-2-4-bit

## Resumen

MAGI-2-experts-1-2-4-bit es una modificación no oficial del modelo de generación de vídeo a partir de texto MAGI-2, desarrollado originalmente por Sand.ai. El autor, Mamad8, ha cuantizado los 147.456 expertos del modelo base (el 96 % de sus pesos) desde los originales en 16 bits a representaciones de 1, 2 y 4 bits, de modo que cada experto puede leerse con una precisión distinta y la media de bits por peso puede bajar hasta 1,4. El objetivo es reducir drásticamente el espacio de almacenamiento y los requisitos de memoria del modelo original.

El repositorio ocupa 358,8 GB y se distribuye en tres ficheros safetensors: una versión de 1 bit (61 GB), una de 2 bits (119 GB) y un fichero adicional de 119 GB que añade dos bits más para alcanzar los 4 bits junto con la versión de 2 bits. Es relevante para investigadores que necesiten evaluar o prototipar con MAGI-2 en hardware limitado, pero el propio autor advierte de que todavía no existe ningún cargador público que lea estos ficheros y de que el 4 % restante del modelo no está incluido.

La licencia es la MAGI Model Community License, restringida a uso no comercial, sin permiso para entrenar otros modelos de IA con los pesos ni con sus salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MAGI-2; cuantización selectiva por experto de 147.456 expertos) |
| Parametros totales | no disponible (los ficheros cubren el 96 % de los pesos del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 1 bit y 2 bits por experto; 4 bits combinando el fichero de 2 bits y el fichero `2bit_to_4bit`; media configurable entre 1,25 y 4 bits |
| Idiomas soportados | no disponible |
| Licencia | MAGI Model Community License (uso no comercial) |
| Formato de pesos | safetensors (`magi2_experts_1bit.safetensors`, `magi2_experts_2bit.safetensors`, `magi2_experts_2bit_to_4bit.safetensors`) |

## Arquitectura y entrenamiento

No hay información sobre la arquitectura interna del modelo base MAGI-2 en la documentación disponible, salvo la estructura de mezcla de expertos que se deduce del proceso de cuantización: el modelo contiene 147.456 expertos que representan el 96 % de sus pesos. Esta publicación no entrena el modelo, sino que cuantiza los pesos de los expertos desde los originales en 16 bits, permitiendo asignar a cada experto 1, 2 o 4 bits de manera selectiva. La estrategia consiste en asignar más bits a los expertos más utilizados y menos a los menos utilizados, con lo que la media de bits por peso puede ajustarse entre 1,25 y 4.

No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo base. El autor indica que las cabeceras de los ficheros describen el método de decodificación, pero no publica documentación adicional sobre el esquema de cuantización (formato de bloque, escalas o códigos de cuantización).

## Capacidades

- Generación de vídeo a partir de texto, según la etiqueta `text-to-video` del pipeline.
- Generación de audio asociada al vídeo, ya que la evaluación de error diferencia entre "imagen" y "sonido".
- Cuantización selectiva por experto configurable entre 1, 2 y 4 bits.
- No se dispone de información sobre otras capacidades (razonamiento, código, tool calling, agentes o multilingüismo) en la documentación disponible.

## Casos de uso

- Evaluación de la degradación de calidad por cuantización: comparar las métricas de error publicadas (por ejemplo, 8,8 % en imagen y 6,2 % en sonido con 2,25 bits de media) frente a distintas configuraciones para decidir el equilibrio entre tamaño y fidelidad.
- Almacenamiento y distribución de pesos en entornos con disco limitado: usar el fichero de 1 bit (61 GB) como copia reducida frente a los originales de 16 bits.
- Prototipado de pipelines de vídeo a texto en investigación académica: integrar los expertos cuantizados en un cargador propio usando las indicaciones de las cabeceras de los ficheros safetensors.
- Estudio de técnicas de cuantización experto a experto: el repositorio ofrece cuatro puntos de operación (2,25, 1,58, 1,4 y 1,25 bits de media) con errores medidos, lo que permite analizar el efecto de la asignación de bits.
- Reproducción de clips de prueba de 5 segundos: el autor verificó que el fondo y las personas permanecen estables con 1,4 bits y cambian con 1,25 bits, lo que sirve como caso de validación cualitativa.
- Base para futuros cargadores comunitarios: desarrollar un lector de los ficheros siguiendo las cabeceras documentadas por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí publica el error de la salida de los expertos frente a los 16 bits, cuando los expertos más usados reciben más bits:

| Bits medios | Imagen | Sonido |
|---|---|---|
| 2,25 | 8,8 % | 6,2 % |
| 1,58 | 14,7 % | 8,6 % |
| 1,4 | 17,5 % | 10,3 % |
| 1,25 | 20,3 % | 12,4 % |

En clips de prueba de 5 segundos, las personas del fondo se mantuvieron estables con 1,4 bits (2 clips) y cambiaron con 1,25 bits.

## Requisitos de hardware

- Tamaño de los ficheros: 61 GB (1 bit), 119 GB (2 bits) y 119 GB adicionales para alcanzar 4 bits; el repositorio completo ocupa 358,8 GB.
- VRAM estimada para inferencia: no disponible. Solo los pesos de los expertos en su versión más pequeña ocupan 61 GB, además del 4 % del modelo que no está incluido.
- GPU recomendadas: no disponible. Por el tamaño de los ficheros, la versión de 1 bit no cabe en GPUs de consumo (como una RTX 4090 de 24 GB) y requeriría GPUs de centro de datos con 80 GB o más, o descarga en memoria/ disco con offloading.
- Opciones de despliegue: no existe ningún cargador público que lea estos ficheros, según el autor; la decodificación debe implementarse a partir de las cabeceras de los safetensors. No consta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada, más allá del propio modelo base sand-ai/MAGI-2 sin cuantizar.

| Modelo | Relación | Tamaño de pesos | Licencia |
|---|---|---|---|
| sand-ai/MAGI-2 | Modelo base (16 bits) | no disponible | MAGI Model Community License |
| Mamad8/MAGI-2-experts-1-2-4-bit | Cuantización de expertos (96 % de pesos) | 61 GB / 119 GB / 119 GB extra | MAGI Model Community License (no comercial) |

## Limitaciones y advertencias

- No existe ningún cargador público que lea estos ficheros; la decodificación debe implementarse manualmente siguiendo las cabeceras.
- El 4 % restante del modelo base no está incluido en el repositorio.
- La cuantización introduce errores medidos de hasta el 20,3 % en imagen y el 12,4 % en sonido con 1,25 bits de media; con 1,25 bits las personas del fondo cambian en clips de prueba de 5 segundos.
- Licencia de uso no comercial: no se permiten los pesos ni sus salidas para entrenar otros modelos de IA y se aplica la Acceptable Use Policy.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto.
- El repositorio se creó y actualizó el 2026-12-29, tiene 0 descargas y 1 me gusta, por lo que carece de comunidad de validación.
- Las etiquetas de `region:us` y el propietario del copyright (SANDAI PTE. LIMITED) provienen del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mamad8/MAGI-2-experts-1-2-4-bit
- Modelo base MAGI-2: https://huggingface.co/sand-ai/MAGI-2
- Licencia (dentro del repositorio): LICENSE
- Aviso legal (dentro del repositorio): NOTICE
