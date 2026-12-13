# junmo-k/valen-0.8b-ane

## Resumen

Valen-0.8b-ane es un paquete de codigo fuente portable publicado por el usuario junmo-k que permite ejecutar localmente el modelo Valen-Decision-1.5-0.8B sobre la Apple Neural Engine (ANE) mediante la herramienta ANERun. No se trata de un modelo entrenado desde cero, sino de una conversion del checkpoint original de Valen-Team, pensada para desplegar sus decisiones de texto e imagen en hardware Apple Silicon sin depender de la CPU ni de la GPU. La relevancia actual radica en que demuestra un flujo reproducible para llevar un modelo de 0,8 mil millones de parametros a la NPU de Apple con verificacion de equivalencia numerica frente al original en FP32.

El modelo base, Valen-Decision-1.5-0.8B, se describe como un modelo de decision multimodal construido sobre una base Qwen3.5-0.8B, con licencia Apache-2.0. El paquete conserva esa licencia y el aviso del autor original. La model card del paquete no detalla la arquitectura interna ni la composicion del entrenamiento; remite a la model card del modelo base, que no se incluye en la informacion disponible.

El interes practico esta en el rendimiento medido: latencias de decenas de milisegundos en respuestas cortas, subsegundo en entradas largas de hasta 3.105 tokens y decenas de milisegundos en una imagen de 256 x 256, con coincidencia total de respuestas frente al original en el conjunto de prueba. Todo ello en un paquete de 1,9 GB que se instala y compila para el dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Valen-Decision-1.5-0.8B, derivado de Qwen3.5-0.8B) |
| Parametros totales | 0,8 mil millones (segun nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se probaron entradas de hasta 3.105 tokens) |
| Tipos de cuantizacion | no disponible (el paquete compila grafos para la ANE; la comparacion de referencia usa FP32) |
| Idiomas soportados | no disponible (el conjunto de prueba incluye 22 entradas en ingles y 22 en coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | paquete de codigo fuente portable para ANERun (coreai, custom_code); no se indica safetensors ni GGUF |
| Tamano del repo | 1,9 GB |
| Hardware objetivo | Apple Neural Engine (M4 Mac mini h16g, M5 Ultra Mac Studio h17d) |
| Version de ANERun requerida | 0.3.7 o superior |
| Sistema probado | macOS 27.0.1, Xcode 27, Metal Toolchain |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su origen en Qwen3.5-0.8B y su caracter multimodal (decisiones de texto e imagen). No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. Tampoco se describe si emplea transformer denso, MoE u otra variante.

La innovacion tecnica documentada en este paquete es el proceso de conversion y despliegue: ANERun compila los grafos fuente para el dispositivo, verifica la colocacion en la ANE y valida la equivalencia numerica frente al modelo original ejecutado en FP32 sobre CPU con el codigo del publicador. El instalador solo activa el paquete cuando las respuestas coinciden con las del original y con las de las arquitecturas de referencia (h16g y h17d). En chips no verificados (M4 Pro, M4 Max, M5, M5 Pro, M5 Max y M1 a M3) la herramienta imprime un enlace a un informe de chip preconfigurado.

## Capacidades

- Decisiones de texto: responde preguntas de eleccion multiple y de si/no, segun el conjunto de prueba descrito.
- Decisiones sobre imagen: procesa entradas de imagen (probada una de 256 x 256) y emite una decision.
- Multimodalidad texto-imagen combinada en un mismo modelo de decision.
- Ejecucion local en la Apple Neural Engine, sin depender de CPU ni GPU para la inferencia.
- Soporte multilingue parcial verificado en ingles y coreano (22 entradas de cada idioma en el conjunto de prueba).
- Manejo de entradas largas: probadas entradas de 622 a 3.105 tokens con coincidencia total frente al original.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision avanzada o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion y decision local en macOS: integrar el modelo en una aplicacion de escritorio para responder preguntas de si/no o de eleccion multiple sin enviar datos a la nube, aprovechando la inferencia en la ANE con latencias de 42-62 ms en respuestas cortas.
- Moderacion o filtrado de contenido en el dispositivo: usar el modelo como clasificador binario local sobre texto e imagenes, con la ventaja de que los datos no salen del equipo y el coste por inferencia es minimo.
- Asistente de accesibilidad en Apple Silicon: incorporar decisiones rapidas sobre imagenes capturadas por la camara (por ejemplo, descripciones o confirmaciones) con latencia de 85-114 ms en una imagen de 256 x 256.
- Procesamiento de documentos largos en local: analizar entradas de hasta 3.105 tokens con latencias subsegundo (0,46 s en Mac Studio, 0,66 s en M4), adecuado para resumir o clasificar fragmentos extensos sin conexion.
- Prototipado de pipelines multimodales: emplear el paquete como banco de pruebas para validar flujos texto-imagen antes de escalar a modelos mayores, gracias a la verificacion de equivalencia frente al original en FP32.
- Despliegue en entornos con requisitos de privacidad: ejecutar decisiones sobre datos sensibles (texto o imagen) en un Mac mini M4 o Mac Studio M5 Ultra sin salida a red, cumpliendo politicas de residencia de datos.
- Evaluacion de la ANE para cargas de IA: usar el paquete y ANERun como referencia para medir el rendimiento real de la Neural Engine en modelos de 0,8B y comparar con alternativas en CPU o GPU.

## Benchmarks y rendimiento

La model card proporciona una comparacion de equivalencia y latencia frente al checkpoint original en FP32 sobre CPU, con un conjunto de 44 entradas cortas (22 en ingles, 22 en coreano), 8 entradas largas de 622-3.105 tokens y una imagen de 256 x 256.

| Entradas | Respuestas coincidentes | Mediana (dif. abs. max.) | Percentil 90 | Maximo | Latencia en caliente (Mac Studio / M4) |
|---|---:|---:|---:|---:|---:|
| 44 cortas | 44/44 | 0,00070 | 0,0040 | 0,0059 | 42 / 62 ms |
| 8 largas | 8/8 | 0,00053 | 0,0057 | 0,0057 | 0,46 / 0,66 s |
| 1 imagen (256 x 256) | 1/1 | no disponible | no disponible | 0,00001 | 85 / 114 ms |

La tabla recoge la mayor diferencia absoluta en la probabilidad del candidato para cada entrada; ambas maquinas dieron diferencias identicas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en la Apple Neural Engine, no en memoria de GPU dedicada.
- GPU/NPU recomendadas: Apple M4 (Mac mini, identificador h16g) y M5 Ultra (Mac Studio, h17d), que son los objetivos cualificados y probados.
- Cabe en consumer hardware: si, en cualquier Mac con Apple Silicon y macOS 27; ANERun 0.3.7 o superior instala el paquete en cualquier Mac Apple Silicon, aunque la activacion automatica solo se garantiza en los chips verificados.
- Chips no verificados: M4 Pro, M4 Max, M5, M5 Pro, M5 Max y M1 a M3; la herramienta imprime un enlace a un informe de chip preconfigurado.
- Almacenamiento: descarga de aproximadamente 1,91 GB, mas espacio adicional para los activos derivados y la cache nativa.
- Tiempo de instalacion: 13 minutos en Mac Studio y 17 minutos en M4 (incluye compilacion de grafos y verificacion).
- Software: macOS 27.0.1, Xcode 27 y Metal Toolchain.
- Opciones de despliegue: ANERun 0.3.7 o superior, con los comandos `anerun models install --model valen-0.8b` y `anerun serve --model valen-0.8b`.
- Latencia y throughput: latencias en caliente de 42-62 ms (entradas cortas), 0,46-0,66 s (entradas largas) y 85-114 ms (imagen 256 x 256); no se indica throughput de tokens por segundo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (modelos de decision multimodal de 0,8B desplegados en ANE) ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni riesgos de alucinacion; al ser un modelo de decision (eleccion multiple y si/no), el riesgo se concentra en clasificaciones erroneas mas que en generacion libre.
- El conjunto de validacion es reducido (44 entradas cortas, 8 largas y una imagen), por lo que la equivalencia demostrada no garantiza el mismo comportamiento en dominios no cubiertos.
- Solo se verifican dos idiomas en las pruebas (ingles y coreano); el soporte de otros idiomas no esta confirmado.
- La activacion automatica solo esta garantizada en los chips h16g (M4) y h17d (M5 Ultra); en el resto de chips Apple Silicon el paquete se instala pero requiere revision manual mediante el informe de chip.
- Requiere macOS 27 y Xcode 27, lo que limita su uso a versiones muy recientes del sistema.
- La instalacion consume tiempo (13-17 minutos) y espacio adicional en disco por la compilacion de grafos y la cache nativa.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar el aviso de licencia y la nota de conversion del paquete.
- El paquete es una conversion, no un modelo nuevo; su calidad depende enteramente del checkpoint original Valen-Decision-1.5-0.8B.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no debe asumirse su disponibilidad en produccion.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/junmo-k/valen-0.8b-ane
- Modelo base: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B
- Checkpoint original fijado: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B/tree/e079395fe9b8e0763b384af403e636e91c1a1559
- Proyecto ANERun: https://github.com/junmo-kim/ANERun
- Licencia del paquete: https://huggingface.co/junmo-k/valen-0.8b-ane/blob/main/LICENSE
- Aviso de conversion: https://huggingface.co/junmo-k/valen-0.8b-ane/blob/main/NOTICE
