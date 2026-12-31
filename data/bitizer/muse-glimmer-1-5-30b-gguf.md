# bitizer/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF (Bitizer Dynamic, BD) es una coleccion de ocho cuantizaciones GGUF de precision mixta del modelo base `meta-models/Muse-Glimmer-1.5-30B`, desarrollado por Meta. Las publica el usuario bitizer bajo licencia Apache 2.0 y estan pensadas para ejecutarse en llama.cpp y en cualquier aplicacion construida sobre el, lo que permite inferencia local en hardware de consumo y servidor sin depender de frameworks propietarios.

El punto diferencial de esta distribucion es el metodo de cuantizacion: en lugar de aplicar un esquema uniforme, cada parte del modelo recibe el numero de bits que necesita, calibrado y medido por el autor. El resultado son ocho ficheros que van de 8,70 GB a 15,68 GB frente a los 27.854.794.240 parametros del modelo original, con curvas de divergencia KL (KLD) frente a la referencia Q8_0 publicadas para cuatro dominios: codigo a 512k, chat a 128k, C++ (HumanEval-X) y libros a 512k.

Con 6.466 descargas desde su publicacion del 28 de diciembre de 2026, la ficha resulta relevante ahora porque ofrece una alternativa practica y verificable frente a las cuantizaciones Q3_K_M, Q4_K_M y UD-Q4_K_XL de otros curadores (AtomicChat, bartowski, unsloth), con metricas de fidelidad publicadas por el propio autor y un drafter pequeno anunciado para decodificacion especulativa. La model card advierte de que estos ficheros son solo para texto: imagen y video requieren un proyector de vision que llegara en una actualizacion posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura detallada del modelo base no disponible) |
| Parametros totales | 27.854.794.240 (~27,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 512k evaluado en codigo y libros; 128k evaluado en chat (contexto maximo nativo no disponible) |
| Tipos de cuantizacion | GGUF de precision mixta (Bitizer Dynamic); ocho ficheros entre 8,70 GB y 15,68 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Cuantizado por | bitizer (`base_model_relation: quantized`) |
| Tamano del repositorio | 96,6 GB |
| Libreria | gguf |
| Pipeline | text-generation |
| Descargas / likes | 6.466 / 2 |

## Arquitectura y entrenamiento

No se han publicado detalles de la arquitectura ni del proceso de entrenamiento del modelo base en la informacion disponible. Lo unico inferible con rigor es que el modelo tiene aproximadamente 27,9 mil millones de parametros, que la cuantizacion se presenta como GGUF de precision mixta calibrada y que el autor menciona un drafter pequeno, lo que sugiere compatibilidad con decodificacion especulativa en llama.cpp. El proceso de cuantizacion si esta documentado parcialmente: cada parte del modelo recibe el numero de bits que necesita segun calibracion y medicion propias del autor, y la fidelidad se mide mediante divergencia KL respecto a la referencia Q8_0 del modelo original, ademas de la tasa de tokens claramente divergentes (KLD > 0,05) y la coincidencia del token mas probable (top-1).

El autor publica tambien una tabla comparativa frente a cuantizaciones de terceros, medida en KLD sobre C++:

| Fichero | GB | KLD C++ | Motivo de exclusion de las graficas |
|---|---:|---:|---|
| AtomicChat Q3_K_M | 13,68 | 0,0937 | Su IQ3_S (12,52 GB) es mas pequeno y con menor KLD |
| bartowski Q3_K_M | 13,96 | 0,0592 | Su IQ3_M (13,11 GB) es mas pequeno y con menor KLD |
| unsloth UD-Q4_K_XL | 15,69 | 0,0198 | Su IQ4_XS (15,68 GB) es mas pequeno y con menor KLD |
| AtomicChat Q4_K_M | 16,94 | 0,0241 | Su IQ4_XS (15,22 GB) es mas pequeno y con menor KLD |

No se indica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO u otro tipo de alineamiento.

## Capacidades

- Generacion de texto y conversacion multirrol (etiqueta `conversational` en el Hub, pipeline `text-generation`).
- Razonamiento y generacion de codigo, evaluado por el autor en C++ mediante HumanEval-X y en tareas de codigo con ventanas de hasta 512k tokens.
- Procesamiento de documentos largos: la calibracion y las pruebas del autor se realizan a 512k en codigo y libros, y a 128k en chat.
- Compatibilidad con decodificacion especulativa mediante un drafter pequeno publicado por el autor.
- Compatibilidad con `endpoints_compatible`, es decir, apto para endpoints compatibles en el Hub.
- Capacidades de vision (imagen y video): no disponibles en esta version; requieren un proyector de vision que el autor anuncia para una actualizacion futura.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de programacion local: gracias a la evaluacion del autor en HumanEval-X (C++) y en tareas de codigo a 512k, los quants de mayor tamano (hasta 15,68 GB) sirven para autocompletado y generacion de codigo en entornos sin conexion usando llama.cpp o aplicaciones basadas en el.
- Revision de repositorios completos: la ventana de 512k evaluada en codigo permite cargar ficheros y contextos extensos de un solo paso, algo util para analisis estatico asistido, deteccion de patrones y explicaciones de codigo legado.
- Analisis de libros y documentacion extensa: el autor calibra y prueba los quants en dominio de libros a 512k, lo que los hace aptos para resumen y preguntas sobre documentos largos en local.
- Chat de larga duracion: los quants estan evaluados en chat a 128k, por lo que pueden sostener conversaciones multi-turno con memoria extensa sin salir de hardware de consumo o una unica GPU de servidor.
- Despliegue en portatil o estacion de trabajo con GPU de consumo: con ficheros desde 8,70 GB, las variantes pequenas permiten ejecutar el modelo en equipos con 12-16 GB de VRAM, mientras que las de 15,68 GB encajan en GPUs de 24 GB como la RTX 4090.
- Decodificacion acelerada en produccion: el drafter pequeno anunciado por el autor permite usar decodificacion especulativa en llama.cpp para aumentar el throughput sin cambiar de modelo.
- Integracion en aplicaciones de escritorio basadas en llama.cpp: al ser GGUF puro con licencia Apache 2.0, el modelo se puede incrustar en clientes locales (editores, asistentes de escritorio) sin restricciones de redistribucion.
- Evaluacion comparativa de cuantizaciones: las metricas KLD, tasa de divergencia y top-1 publicadas por el autor permiten a equipos de infraestructura escoger el punto de la curva tamano-fidelidad que mejor se adapte a su presupuesto de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Lo que si publica el autor son metricas de fidelidad de las cuantizaciones frente a la referencia Q8_0 del modelo original: divergencia KL, proporcion de tokens con KLD > 0,05 y coincidencia del token mas probable (top-1), con graficas por dominio (codigo a 512k, chat a 128k, C++ en HumanEval-X y libros a 512k). La unica tabla numerica disponible es la comparativa de KLD en C++ frente a cuantizaciones de terceros recogida en la seccion de arquitectura.

| Metrica | Dominio | Dato disponible |
|---|---|---|
| KLD frente a Q8_0 | Codigo 512k, chat 128k, C++ (HumanEval-X), libros 512k | Publicada en graficas SVG del repositorio (valores numericos por fichero no disponibles en texto) |
| Tokens claramente divergentes (KLD > 0,05) | Mismos cuatro dominios | Publicada en graficas SVG |
| Coincidencia top-1 del siguiente token | Mismos cuatro dominios | Publicada en graficas con barras de error estandar |
| KLD en C++ vs. cuantizaciones de terceros | C++ | AtomicChat Q3_K_M 0,0937; bartowski Q3_K_M 0,0592; unsloth UD-Q4_K_XL 0,0198; AtomicChat Q4_K_M 0,0241 |

## Requisitos de hardware

- VRAM minima estimada: 8,70 GB (fichero mas pequeno) mas overhead de contexto KV; las variantes intermedias rondan 12-15 GB y la mayor ocupa 15,68 GB.
- GPU de consumo: las variantes de 8,70-12,5 GB caben en GPUs de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti 12 GB, RTX 4080 16 GB); la variante de 15,68 GB encaja en 24 GB de VRAM (RTX 4090, RTX 3090).
- GPU de servidor: A100, H100, L40S y similares para despliegues con contexto muy largo (hasta 512k), donde el coste del KV cache es determinante.
- Opciones de despliegue: llama.cpp y aplicaciones construidas sobre el; el tag `endpoints_compatible` indica compatibilidad con endpoints del Hub. Otros servidores (vLLM, TGI, Ollama) no se mencionan en la informacion disponible.
- Latencia y throughput: no se publican cifras; el autor anuncia un drafter pequeno para decodificacion especulativa, pero sin numeros de mejora.
- Pruebas a contexto largo: el autor indica haber realizado tests a contexto largo, lo que avala el uso de ventanas de 128k-512k siempre que la memoria permita sostener el KV cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento / fidelidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bitizer Muse-Glimmer-1.5-30B-GGUF (este) | ~27,9 B (pesos completos) | 512k evaluado en codigo y libros; 128k en chat | Publica KLD, tasa de divergencia y top-1 frente a Q8_0; 8,70-15,68 GB por fichero | Apache 2.0 | GGUF en el Hub, 6.466 descargas |
| AtomicChat Muse-Glimmer Q3_K_M | Mismo base | No disponible | KLD C++ 0,0937; 13,68 GB (su IQ3_S, 12,52 GB, es mejor) | No disponible en la informacion | Cuantizacion GGUF de terceros |
| bartowski Muse-Glimmer Q3_K_M | Mismo base | No disponible | KLD C++ 0,0592; 13,96 GB (su IQ3_M, 13,11 GB, es mejor) | No disponible en la informacion | Cuantizacion GGUF de terceros |
| unsloth UD-Q4_K_XL | Mismo base | No disponible | KLD C++ 0,0198; 15,69 GB (su IQ4_XS, 15,68 GB, es mejor) | No disponible en la informacion | Cuantizacion GGUF de terceros |

La comparativa que publica el autor es interna a cuantizaciones del mismo modelo base; no hay datos en la informacion disponible sobre modelos de distinta familia o procedencia.

## Limitaciones y advertencias

- Solo texto: los ficheros no incluyen proyector de vision, por lo que imagen y video no estan soportados hasta una actualizacion futura anunciada sin fecha.
- Idiomas no declarados: el Hub y la model card no especifican la cobertura linguistica; no se debe asumir un buen rendimiento multilingue sin evaluacion previa.
- Sin benchmarks de tareas: no hay datos de MMLU, HumanEval, GSM8K ni similares; las metricas publicadas miden fidelidad de la cuantizacion, no capacidad del modelo, de modo que no permiten comparar directamente con otros modelos.
- Valores numericos incompletos: las curvas de KLD, tasa de divergencia y top-1 se ofrecen como graficas SVG, sin tablas numericas por fichero en la informacion disponible.
- Riesgo de alucinacion: incluso en cuantizaciones de baja KLD, las variantes pequenas (cerca de 8,70 GB) pueden degradar tareas sensibles a precision; la eleccion del fichero debe ajustarse al caso de uso.
- Licencia Apache 2.0: permisiva para uso comercial y redistribucion, pero conviene verificar que el modelo base soporta ese uso y conservar los avisos de copyright correspondientes.
- El drafter anunciado y las pruebas a contexto largo se describen cualitativamente; no hay cifras de mejora de throughput ni de degradacion a 512k.
- La calibracion es especifica del autor; mezclar ficheros de distintos curadores en un mismo pipeline puede producir comportamiento inconsistente.
- Sin soporte documentado de tool calling ni de agentes, no se recomienda usar estas cuantizaciones en flujos que dependan de function calling sin validacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bitizer/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Graficas publicadas en el repositorio: kld-work512.svg, kld-talk128.svg, kld-code.svg, kld-book512.svg, strays.svg, strays-talk128.svg, strays-code.svg, strays-book512.svg, top1.svg y sus variantes oscuras, todas bajo https://huggingface.co/bitizer/Muse-Glimmer-1.5-30B-GGUF/resolve/main/
- Papers, blogs, demos y repositorios adicionales: no disponibles en la informacion proporcionada.
