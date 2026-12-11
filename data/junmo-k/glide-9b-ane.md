# junmo-k/glide-9b-ane

## Resumen

GLiDE-9B para ANERun es una conversión independiente del modelo de decisión GLiDE-9B de Fastino, empaquetada en FP16 para ejecutarse de forma nativa sobre la Apple Neural Engine mediante el runtime ANERun. El modelo no es un generador de texto conversacional al uso: recibe un estado y un conjunto de preguntas con respuestas candidatas, y devuelve la decisión seleccionada junto con las probabilidades asociadas a cada opción. Está construido sobre componentes Qwen3.5-9B, de ahí su tamaño de 9B parámetros y su tag `qwen3_5_text`.

La relevancia de este paquete es de despliegue: demuestra que un modelo de decisión de 9B puede ejecutarse localmente en hardware Apple Silicon aprovechando la Neural Engine, con una fidelidad numérica muy alta respecto al checkpoint original en FP32. Según la model card, las 52 entradas de prueba evaluadas (44 cortas y 8 largas) seleccionaron la misma respuesta que el original, con diferencias máximas de probabilidad de 0,0024 en entradas cortas y 0,00099 en entradas largas.

El autor es junmo-k y el modelo base es fastino/GLiDE-9B. La licencia es la Fastino Community License, que exige atribución en uso comercial y un acuerdo separado con Fastino para uso comercial en producción por encima de un umbral de ingresos anuales. El paquete ocupa 31,8 GB en el repositorio y el instalador descarga aproximadamente 15,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-9B, con bloque recurrente resuelto mediante complementos de Schur en la conversion (detalle exacto de la arquitectura base: no disponible) |
| Parametros totales | 9B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona entradas de prueba de hasta 3.105 tokens) |
| Tipos de cuantizacion | FP16 (paquete convertido); el original se compara en FP32 |
| Idiomas soportados | Ingles y coreano en el conjunto de evaluacion; cobertura oficial no disponible |
| Licencia | Fastino Community License (fastino-community); componentes Qwen3.5-9B bajo Apache 2.0 |
| Formato de pesos | Paquete de codigo fuente FP16 compilado por ANERun para la Neural Engine (no safetensors/GGUF estandar) |

## Arquitectura y entrenamiento

El paquete es una conversion del checkpoint original fastino/GLiDE-9B, construido sobre componentes Qwen3.5-9B. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO; esa informacion corresponde al modelo original de Fastino y no se reproduce en esta ficha. Lo que si se describe es el proceso de conversion: se escalan los operandos matriciales por potencias de dos porque la Neural Engine descarta los productos por debajo del rango normal de FP16, y el bloque recurrente se resuelve mediante complementos de Schur.

La innovacion tecnica destacable es el propio pipeline de conversion y validacion. El instalador compila los grafos para el dispositivo, verifica la colocacion en la ANE y ejecuta peticiones de prueba comparando las respuestas con el modelo original en FP32; solo activa el paquete cuando coinciden. El objetivo cualificado es el M5 Ultra Mac Studio (identificador `h17d`), probado en macOS 27.0.1 con Xcode 27 y el Metal Toolchain. ANERun 0.3.7 y posteriores permiten instalar en cualquier Mac Apple Silicon con macOS 27, aunque en chips no verificados se imprime un enlace a un informe de chip prellenado.

## Capacidades

- Toma de decisiones sobre opciones: recibe un estado y preguntas con respuestas candidatas y devuelve la opcion seleccionada con sus probabilidades.
- Preguntas de eleccion multiple y de tipo si/no, segun el conjunto de evaluacion (22 entradas en ingles y 22 en coreano).
- Procesamiento de entradas largas: el conjunto de prueba incluye 8 entradas de entre 622 y 3.105 tokens.
- Ejecucion local en Apple Silicon sobre la Neural Engine mediante ANERun.
- No se documentan capacidades de generacion libre de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Clasificacion y enrutamiento de decisiones: dado un estado del sistema y un conjunto de acciones candidatas, el modelo devuelve la accion con mayor probabilidad, lo que permite integrarlo en pipelines de decision automatizada con puntuaciones calibradas.
- Moderacion o filtrado con opciones predefinidas: plantear preguntas de tipo si/no o de eleccion multiple sobre un texto de entrada y usar las probabilidades devueltas para fijar umbrales de actuacion.
- Inferencia local en estaciones de trabajo Apple: al ejecutarse sobre la Neural Engine de un Mac Studio M5 Ultra, permite mantener los datos en el dispositivo sin enviarlos a la nube, adecuado para entornos con requisitos de privacidad.
- Evaluacion de candidatos en procesos estructurados: formular preguntas con respuestas candidatas sobre un estado y registrar la distribucion de probabilidad para auditar decisiones.
- Procesamiento de documentos largos con decision acotada: con entradas de hasta 3.105 tokens verificadas, se puede alimentar el estado con fragmentos extensos y obtener una decision puntual.
- Prototipado de agentes con capa de decision separada: usar el modelo como componente que elige entre opciones propuestas por otro sistema, aprovechando su salida probabilistica en lugar de generacion libre.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Presenta, en cambio, una comparacion de fidelidad de la conversion frente al original en FP32 y metricas de latencia en el Mac Studio M5 Ultra:

| Conjunto de entrada | Diferencia mediana | Percentil 90 | Diferencia maxima | Latencia mediana (servidor caliente) |
|---|---:|---:|---:|---:|
| 44 entradas cortas | 0,00034 | 0,0013 | 0,0024 | 521 ms |
| 8 entradas largas | 0,00031 | 0,00095 | 0,00099 | 6,3 s |

Las 52 respuestas seleccionaron la misma opcion que el original. El paquete anterior presentaba diferencias de hasta 0,019 en entradas cortas y 0,0065 en entradas largas. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Objetivo cualificado: M5 Ultra Mac Studio (identificador `h17d`), macOS 27.0.1, Xcode 27 y Metal Toolchain.
- Instalacion en cualquier Mac Apple Silicon con macOS 27 usando ANERun 0.3.7 o posterior; en chips no verificados (M4 Pro, M4 Max, M5, M5 Pro, M5 Max, M1 a M3) el instalador emite un informe de chip para validacion.
- Espacio en disco: el instalador descarga aproximadamente 15,9 GB; hay que reservar espacio adicional para los activos derivados y la cache nativa. El repositorio completo ocupa 31,8 GB.
- La inferencia se ejecuta sobre la Apple Neural Engine, no sobre GPU discretas; no aplican estimaciones de VRAM para A100, H100 o RTX 4090.
- Despliegue mediante el runtime ANERun (`anerun models install --model glide-9b` y `anerun serve --model glide-9b`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida en el Mac Studio: 521 ms de mediana para entradas cortas y 6,3 s para entradas largas en servidor caliente.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La comparacion documentada es exclusivamente contra el checkpoint original fastino/GLiDE-9B en FP32, que se recoge en la seccion de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| junmo-k/glide-9b-ane | 9B | no disponible | Fastino Community | Hugging Face, runtime ANERun |
| fastino/GLiDE-9B (original) | 9B | no disponible | Fastino Community | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo devuelve decisiones sobre opciones candidatas; no es un generador de texto libre y no debe usarse como tal.
- La cobertura linguistica verificada se limita a ingles y coreano en el conjunto de prueba; el rendimiento en otros idiomas no esta documentado.
- La fidelidad de la conversion se valido con 52 entradas; no hay garantia de equivalencia fuera de ese conjunto.
- El uso comercial requiere atribucion y, para entidades por encima del umbral de ingresos anual de la licencia, un acuerdo separado con Fastino.
- Los componentes Qwen3.5-9B conservan sus terminos Apache 2.0; conviene revisar el aviso de conversion y la licencia completa antes de redistribuir.
- La instalacion en chips distintos del M5 Ultra no esta verificada y depende de la validacion automatica de ANERun.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/junmo-k/glide-9b-ane
- Modelo base: https://huggingface.co/fastino/GLiDE-9B
- Checkpoint original fijado: https://huggingface.co/fastino/GLiDE-9B/tree/ab54df5acba0eebf7df45560ffdaacd64e32df3b
- Proyecto ANERun: https://github.com/junmo-kim/ANERun
- Licencia Qwen base: licenses/Qwen3.5-9B-LICENSE (incluida en el repositorio del modelo)
