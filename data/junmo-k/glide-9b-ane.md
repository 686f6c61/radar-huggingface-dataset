# junmo-k/glide-9b-ane

## Resumen

GLiDE-9B para ANERun es un paquete de conversion a FP16 del modelo de decision GLiDE-9B de Fastino, empaquetado por junmo-k para ejecutarse de forma nativa sobre la Apple Neural Engine mediante la herramienta ANERun. No es un modelo de chat generativo al uso: recibe un estado y un conjunto de preguntas con respuestas candidatas, y devuelve decisiones con sus probabilidades asociadas. Esta version traslada el checkpoint original a las arquitecturas de silicio de Apple soportadas por ANERun, permitiendo inferencia local en hardware de escritorio de Apple sin GPU dedicada.

El modelo base, fastino/GLiDE-9B, es un modelo de decision de 9.000 millones de parametros construido sobre componentes de Qwen3.5-9B, segun indica la propia model card. La conversion preserva la fidelidad numerica del original: en un conjunto de 52 entradas de prueba, las 52 seleccionaron la misma respuesta que el checkpoint original ejecutado en FP32 sobre CPU, con diferencias maximas de probabilidad del orden de 0,0024 en entradas cortas y 0,00099 en entradas largas.

La relevancia de este paquete es practica: demuestra que un modelo de 9B puede desplegarse sobre la Neural Engine de Apple con una fidelidad de conversion muy alta y latencias de 521 ms (mediana) en entradas cortas y 6,3 s en entradas largas de hasta 3.105 tokens sobre un Mac Studio con M5 Ultra. La licencia es restrictiva (Fastino Community License) y el soporte de hardware esta limitado a dos arquitecturas concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloque recurrente (componentes Qwen3.5-9B); tag `qwen3_5_text` |
| Parametros totales | 9B (segun denominacion del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (probado con entradas de hasta 3.105 tokens) |
| Tipos de cuantizacion | FP16 (paquete de origen); el instalador descarga aproximadamente 15,9 GB |
| Idiomas soportados | no disponible oficialmente; el conjunto de prueba incluye 22 entradas en ingles y 22 en coreano |
| Licencia | Fastino Community License (otros terminos); componentes Qwen3.5-9B bajo Apache 2.0 |
| Formato de pesos | Grafo compilado para ANE a partir de paquete fuente FP16; no se indica safetensors ni GGUF |
| Tamano del repo | 31,8 GB |
| Hardware objetivo | Apple Neural Engine: `h16g` (M4 base) y `h17d` (M5 Ultra) |
| Version minima de runtime | ANERun 0.3.6 o superior |
| Sistema probado | macOS 27.0.1, Xcode 27, Metal Toolchain |

## Arquitectura y entrenamiento

La model card describe el modelo base como un modelo de decision de 9B de Fastino construido sobre componentes de Qwen3.5-9B (texto). La arquitectura del paquete converted incluye un bloque recurrente que, en la conversion, se resuelve mediante complementos de Schur, y un escalado de operandos matriciales por potencias de dos para evitar que la Neural Engine redondee a cero productos por debajo del rango normal de FP16. Estos detalles tecnicos son propios de la conversion, no del entrenamiento del modelo original.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO u otras etapas de alineacion. La model card remite explicitamente a las evaluaciones de tarea del checkpoint original (fastino/GLiDE-9B) para conocer el rendimiento del modelo, y limita las metricas de este paquete a la fidelidad de la conversion.

## Capacidades

- Toma de decisiones sobre un estado dado: recibe un estado y preguntas con respuestas candidatas y devuelve la decision seleccionada junto con probabilidades por candidato.
- Preguntas de opcion multiple y de tipo si/no, segun el conjunto de prueba descrito (22 ingles, 22 coreano).
- Procesamiento de entradas largas: probado con entradas de 622 a 3.105 tokens.
- Ejecucion local sobre Apple Neural Engine sin GPU dedicada.
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Clasificacion y enrutamiento de decisiones en local: dado un estado del sistema y un conjunto de acciones candidatas, el modelo devuelve la accion mas probable, lo que permite construir selectores o routers deterministas sobre hardware Apple.
- Respuestas si/no con umbral de confianza: al devolver probabilidades por candidato, se puede fijar un umbral y derivar casos ambiguos a revision humana, util en moderacion o validacion de formularios.
- Procesamiento por lotes de entradas largas en escritorio: con latencias de 6,3 s para entradas de hasta 3.105 tokens en M5 Ultra, encaja en pipelines offline que clasifican documentos o transcripciones sin salir del equipo.
- Prototipado e investigacion en silicio Apple: sirve para evaluar modelos de decision de 9B sobre Neural Engine antes de comprometerse con infraestructura GPU, gracias a la fidelidad de conversion documentada.
- Evaluacion comparativa de fidelidad de conversion: el paquete incluye metodologia reproducible (44 entradas cortas, 8 largas) que puede reutilizarse para validar otras conversiones a ANE.
- Asistentes de decision con contexto multilingue limitado: el conjunto de prueba cubre ingles y coreano, por lo que es adecuado para flujos bilingues en esos idiomas, no para cobertura amplia de idiomas.
- Despliegue en estaciones de trabajo Mac Studio: al ejecutarse como servidor local (`anerun serve`), puede exponerse a aplicaciones internas que requieran inferencia de decision sin conexion a la nube.

## Benchmarks y rendimiento

La model card no publica benchmarks de tarea (MMLU, HumanEval, GSM8K u otros). Solo documenta fidelidad de conversion frente al checkpoint original en FP32 sobre CPU y latencias en Mac Studio con M5 Ultra.

| Metrica | Entradas cortas (44) | Entradas largas (8) |
|---|---:|---:|
| Diferencia maxima absoluta de probabilidad (mediana) | 0,00034 | 0,00031 |
| Diferencia maxima absoluta de probabilidad (percentil 90) | 0,0013 | 0,00095 |
| Diferencia maxima absoluta de probabilidad (maximo) | 0,0024 | 0,00099 |
| Latencia en servidor caliente (Mac Studio, M5 Ultra) | 521 ms (mediana) | 6,3 s |

Las 52 respuestas del paquete coincidieron con la respuesta seleccionada por el original. El paquete anterior presentaba diferencias de hasta 0,019 en entradas cortas y 0,0065 en largas, lo que situa a esta version como una mejora sustancial de fidelidad.

## Requisitos de hardware

- VRAM: no aplica; la inferencia se ejecuta sobre Apple Neural Engine, no sobre GPU con memoria dedicada.
- GPU recomendadas: no aplica. El hardware objetivo son chips Apple con las arquitecturas `h16g` (M4 base) y `h17d` (M5 Ultra).
- Cabe en consumer: si, en equipos con M4 base; no se soportan M4 Pro, M4 Max, M5, M5 Pro, M5 Max ni M1 a M3.
- Espacio en disco: la instalacion descarga aproximadamente 15,9 GB; el repo ocupa 31,8 GB y se recomienda espacio adicional para activos derivados y cache nativa.
- Despliegue: ANERun 0.3.6 o superior, con los comandos `anerun models install --model glide-9b` y `anerun serve --model glide-9b`.
- Sistema: macOS 27.0.1 probado, Xcode 27 y Metal Toolchain.
- Latencia: 521 ms mediana en entradas cortas y 6,3 s en entradas largas sobre Mac Studio con M5 Ultra. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| junmo-k/glide-9b-ane | 9B | no disponible | Grafo ANE (FP16 de origen) | Fastino Community | Hugging Face, 1.307 descargas |
| fastino/GLiDE-9B (original) | 9B | no disponible | Checkpoint original (FP32 en CPU para la comparacion) | Fastino Community | Hugging Face |
| Qwen3.5-9B (componente base) | 9B | no disponible | Pesos estandar | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de tarea de estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y formato de despliegue.

## Limitaciones y advertencias

- Soporte de hardware muy restringido: solo M4 base (`h16g`) y M5 Ultra (`h17d`); quedan fuera M4 Pro, M4 Max, M5, M5 Pro, M5 Max y toda la gama M1 a M3.
- Licencia Fastino Community: exige atribucion en uso comercial y un acuerdo separado con Fastino para uso comercial en produccion por entidades que superen el umbral de ingresos anuales especificado en la licencia. Los componentes Qwen3.5-9B mantienen Apache 2.0.
- No es un modelo de proposito general: la salida son decisiones y probabilidades sobre candidatos, no texto libre; no debe emplearse como chatbot.
- Cobertura idiomatica no documentada oficialmente; las pruebas solo cubren ingles y coreano.
- Longitud de contexto no declarada; las pruebas llegan a 3.105 tokens, por lo que no hay garantia mas alla de ese rango.
- Riesgo de alucinacion no evaluado en la informacion disponible; al tratarse de un modelo de decision, el riesgo se traslada a seleccionar candidatos incorrectos con alta confianza.
- Sesgos no documentados.
- La instalacion requiere compilar grafos para el dispositivo y verificar la colocacion en ANE, lo que anade tiempo y espacio en disco.
- Las metricas de fidelidad miden conversion, no calidad de tarea; para evaluar el rendimiento real hay que remitirse al checkpoint original.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/junmo-k/glide-9b-ane
- Modelo base: https://huggingface.co/fastino/GLiDE-9B
- Checkpoint original fijado: https://huggingface.co/fastino/GLiDE-9B/tree/ab54df5acba0eebf7df45560ffdaacd64e32df3b
- Proyecto ANERun: https://github.com/junmo-kim/ANERun
- Licencia: LICENSE (en el repositorio)
- Aviso de conversion: NOTICE (en el repositorio)
- Licencia del componente Qwen: licenses/Qwen3.5-9B-LICENSE (en el repositorio)
