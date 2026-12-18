# CompaNote/m2m100-companote

## Resumen

CompaNote/m2m100-companote es una adaptación optimizada para dispositivos del modelo de traducción automática facebook/m2m100_418M, publicada por CompaNote como paquete de traducción "on-device" para su aplicación de notas. El modelo conserva la arquitectura transformer encoder-decoder original de M2M100 (418 millones de parámetros) pero ha sido reescrito en dos grafos ONNX (encoder y decoder con caché KV) y cuantizado a 4 bits, reduciendo el tamaño del repositorio a 0,3 GB para permitir inferencia en CPU con ONNX Runtime 1.32.

La adaptación reduce el vocabulario de 128.112 a 86.465 tokens, conservando únicamente los tokens escritos en los sistemas de escritura de los nueve idiomas soportados (vietnamita, inglés, chino, japonés, coreano, francés, tailandés, alemán y ruso). La tabla de tokens se almacena una sola vez en int8 con una escala por token y se pasa como entrada a ambos grafos, mientras que el resto de pesos se cuantizan a 4 bits mediante MatMulNBits con bloques de 32.

Es relevante porque demuestra una estrategia práctica de despliegue de traducción multilingüe en local: combina reducción de vocabulario, cuantización agresiva y exportación a ONNX para ejecutar un modelo de 418M en CPU sin GPU, manteniendo la licencia MIT del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (M2M100), exportado a dos grafos ONNX (encoder y decoder con KV cache) |
| Parametros totales | 418 millones (modelo base facebook/m2m100_418M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MatMulNBits, bloque 32) para los pesos; tabla de tokens en int8 con una escala por token |
| Idiomas soportados | Vietnamita (vi), inglés (en), chino (zh), japonés (ja), coreano (ko), francés (fr), tailandés (th), alemán (de), ruso (ru) |
| Licencia | MIT (Copyright (c) Facebook, Inc. and its affiliates) |
| Formato de pesos | ONNX (`ma_hoa.onnx` encoder, `giai_ma.onnx` decoder con KV cache), más `W.bin` y `ws.bin` para la tabla de tokens y `tu.txt` con el vocabulario |

## Arquitectura y entrenamiento

El modelo parte de facebook/m2m100_418M, un transformer encoder-decoder con 418 millones de parámetros entrenado por Meta para traducción multilingüe directa entre pares de idiomas sin pasar por inglés. CompaNote no ha reentrenado el modelo: ha modificado la estructura de despliegue y el vocabulario. En concreto, el vocabulario se recorta de 128.112 a 86.465 tokens, eliminando los tokens que no pertenecen a los sistemas de escritura de los nueve idiomas objetivo.

La innovación técnica principal está en la exportación: el encoder y el decoder se dividen en dos grafos ONNX independientes, el decoder incluye caché KV y el encoder emite además las claves y valores de cross-attention que necesita el decoder. La tabla de embeddings se almacena una única vez en int8 con una escala por token (`W.bin` de forma [1024, V] y `ws.bin` de forma [V]) y se inyecta como entrada a ambos grafos, de modo que el decoder también la reutiliza en su capa de salida. El resto de matrices se cuantizan a 4 bits con MatMulNBits en bloques de 32. El archivo `tu.txt` contiene una línea por id de token con el formato `piece<TAB>score` de SentencePiece. No se dispone de información sobre datos de entrenamiento adicionales, RLHF/DPO ni procesos de ajuste fino en la documentación proporcionada.

## Capacidades

- Traducción automática entre los nueve idiomas soportados: vietnamita, inglés, chino, japonés, coreano, francés, tailandés, alemán y ruso.
- Traducción directa entre cualquier par de esos idiomas, sin necesidad de pivotar por inglés (característica heredada de M2M100).
- Inferencia en CPU mediante ONNX Runtime 1.32 con decodificación greedy.
- Ejecución en dispositivo ("on-device") gracias a la cuantización a 4 bits y al tamaño reducido de 0,3 GB.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento.

## Casos de uso

- Traducción local en aplicaciones de notas: la app CompaNote puede traducir notas escritas por el usuario entre cualquiera de los nueve idiomas sin enviar datos a la nube, gracias a que el modelo cabe en 0,3 GB y se ejecuta en CPU con ONNX Runtime.
- Traducción sin conexión en dispositivos de gama baja: al estar cuantizado a 4 bits y exportado a ONNX, puede ejecutarse en portátiles, móviles o equipos sin GPU, útil para aplicaciones de campo o entornos con conectividad limitada.
- Procesamiento por lotes de documentos multilingües en servidores sin GPU: el modelo puede integrarse en pipelines de traducción de correos, informes o bases de conocimiento usando ONNX Runtime en CPU, con un coste de memoria reducido.
- Traducción de contenido generado por usuarios en foros o chats: el soporte de nueve idiomas y la traducción directa entre pares permite moderar o mostrar contenido traducido en comunidades multilingües sin depender de API externas.
- Privacidad de datos en entornos sanitarios o legales: al ejecutarse en local, permite traducir documentos sensibles sin salida de datos a terceros, cumpliendo requisitos de confidencialidad.
- Prototipado rápido de funcionalidades de traducción: el formato ONNX y la licencia MIT facilitan la integración en proyectos de investigación o productos internos sin costes de licencia ni infraestructura GPU.
- Traducción de subtítulos o transcripciones en tiempo casi real en CPU: la caché KV del decoder y el tamaño reducido permiten decodificación incremental, adecuada para flujos de texto corto por segmento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB y el modelo está cuantizado a 4 bits, por lo que la huella de memoria en CPU es del orden de cientos de megabytes (estimación no confirmada en la documentación).
- GPU recomendadas: no se especifican; el modelo está diseñado para ejecutarse en CPU con ONNX Runtime 1.32, por lo que no requiere GPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1 GB de memoria, aunque el caso de uso declarado es CPU.
- Opciones de despliegue: ONNX Runtime 1.32 (CPU, decodificación greedy). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| CompaNote/m2m100-companote | 418M | No disponible | 9 (vi, en, zh, ja, ko, fr, th, de, ru) | MIT | ONNX 4-bit + int8 |
| facebook/m2m100_418M | 418M | No disponible | 100 | MIT | PyTorch (safetensors/bin) |
| facebook/m2m100_1.2B | 1.2B | No disponible | 100 | MIT | PyTorch |
| Helsinki-NLP/opus-mt (pares) | ~70-300M por par | No disponible | 2 por modelo | CC-BY 4.0 (varía) | PyTorch |

La ventaja diferencial de CompaNote/m2m100-companote frente al M2M100 original es el tamaño (0,3 GB frente a varios GB) y la ejecución en CPU vía ONNX, a cambio de perder cobertura de idiomas (9 frente a 100) y de no ofrecer pesos en PyTorch. Frente a los modelos OPUS-MT por pares, cubre nueve idiomas en un solo modelo con traducción directa entre cualquier par.

## Limitaciones y advertencias

- El vocabulario recortado a 86.465 tokens elimina caracteres y tokens de idiomas fuera de los nueve soportados; cualquier texto con otros alfabetos puede producir traducciones degradadas o caracteres desconocidos.
- El modelo base M2M100 tiene sesgos conocidos de género y culturales heredados de sus datos de entrenamiento; no se documenta ningún proceso de mitigación.
- Riesgo de alucinación en traducción: como todo modelo generativo, puede producir traducciones fluidas pero incorrectas en textos ambiguos, técnicos o con nombres propios.
- La decodificación es greedy, lo que puede reducir la calidad frente a búsqueda por haz en algunos pares de idiomas.
- No se documenta la longitud máxima de contexto; debe validarse antes de usarlo con documentos largos.
- La licencia MIT permite uso comercial, pero se mantiene la atribución a Facebook, Inc. y afiliados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de calidad ni de mantenimiento.
- No se proporcionan scripts de inferencia ni ejemplos de uso en la model card, lo que incrementa el coste de integración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CompaNote/m2m100-companote
- Modelo base: https://huggingface.co/facebook/m2m100_418M
