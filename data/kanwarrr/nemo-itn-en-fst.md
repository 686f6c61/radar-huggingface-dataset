# kanwarrr/nemo-itn-en-fst

## Resumen

`nemo-itn-en-fst` es un transductor de estados finitos (FST) para normalizacion inversa de texto (inverse text normalization, ITN) en ingles, publicado por el usuario kanwarrr en Hugging Face. Su funcion es convertir numeros expresados oralmente en ingles —tal y como los emite un sistema de reconocimiento automatico del habla (ASR)— a su representacion escrita en digitos: "in twenty twenty" pasa a "in 2020", "nine point four six percent" a "9.46 %" y "twenty twenty one twenty two" a "2021-22".

No es un modelo neuronal con pesos: el repositorio contiene un unico fichero de gramatica, `itn_en.fst`, de tamano practicamente nulo (0,0 GB), construido con pynini a partir de la gramatica de ITN en ingles de NVIDIA NeMo text processing 1.2.0. Es relevante porque permite incorporar normalizacion numerica determinista, rapida y sin GPU en pipelines de transcripcion, como paso posterior al ASR y previo a la generacion de subtitulos, actas o salidas estructuradas.

La gramatica conserva las clases de fechas, decimales, medidas, cardinales y palabras; elimina horas, ordinales, dinero, telefonos y direcciones electronicas, y anade una clase para anos fiscales. El tagger y el verbaliser se componen en un unico fichero, de modo que basta un `TextNormalizer` de kaldifst para aplicarla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor de estados finitos (FST) compuesto con pynini; no es un modelo neuronal |
| Parametros totales | No disponible (no aplica: 0 parametros entrenables; repo de 0,0 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (procesa cadenas; sin ventana de contexto definida) |
| Tipos de cuantizacion | No disponible (los FST no se cuantizan como pesos neuronales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Fichero FST de OpenFst (`itn_en.fst`), consumible con kaldifst |

## Arquitectura y entrenamiento

La pieza es una gramatica de transduccion construida con pynini, derivada de la gramatica de inverse text normalization para ingles de NVIDIA NeMo text processing 1.2.0. No hay entrenamiento neuronal ni ajuste con RLHF/DPO: las reglas se definen en tiempo de compilacion y se combinan en un unico FST que integra el tagger (identificacion de menciones numericas) y el verbaliser (reescritura a digitos).

Diferencias respecto a la gramatica original de NVIDIA: se mantienen las clases de fechas, decimales, medidas, cardinales y palabras; se excluyen horas, ordinales, dinero, numeros de telefono y direcciones electronicas; se anade una clase especifica para anos fiscales. El proyecto declara explicitamente que no esta hecho ni avalado por NVIDIA. No se han publicado datos sobre numero de estados del FST, tamano en memoria ni composicion del dataset, porque no existe un dataset de entrenamiento en el sentido habitual.

## Capacidades

- Normalizacion inversa de cardinales en ingles a digitos ("one hundred twenty" a "120").
- Conversion de decimales y porcentajes ("nine point four six percent" a "9.46 %").
- Normalizacion de fechas y rangos de anos ("twenty twenty one twenty two" a "2021-22").
- Normalizacion de medidas.
- Anos fiscales mediante una clase anadida especifica.
- Preservacion de expresiones que no deben convertirse ("no one" se mantiene tal cual).
- Procesamiento determinista y auditable, sin generacion de texto ni riesgo de alucinacion.
- No dispone de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento, al no ser un modelo generativo.
- No soporta otros idiomas distintos del ingles.

## Casos de uso

- Post-procesado de salidas ASR: insertar el FST tras el decodificador de un sistema como Whisper o NeMo ASR para que las transcripciones muestren "2020" o "9.46 %" en lugar de la forma hablada, sin coste de GPU y con latencia de microsegundos.
- Subtitulacion y transcripcion de video: normalizar cifras antes de exportar SRT/VTT, donde la legibilidad de fechas, porcentajes y anos es critica para el espectador.
- Actas y notas de reunion: limpiar transcripciones de llamadas o reuniones para que magnitudes, importes expresados como cardinales y anos queden en formato numerico antes de enviarlas a un resumidor.
- Generacion de datos sinteticos de ITN: aplicar la gramatica a corpus de texto hablado para producir pares (forma oral, forma escrita) que sirvan de datos de entrenamiento o evaluacion de modelos neuronales de normalizacion.
- Pipelines de voz a texto estructurado en ingles: en asistentes de dictado, convertir medidas y fechas dictadas a un formato parseable por componentes posteriores de extraccion de entidades.
- Validacion de reglas en produccion: al ser un FST determinista, se puede usar como referencia de comportamiento esperado frente a soluciones neuronales (NeMo ITN, modelos basados en transformers) en pruebas de regresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye cuatro ejemplos ilustrativos de entrada y salida ("in twenty twenty" a "in 2020", "nine point four six percent" a "9.46 %", "twenty twenty one twenty two" a "2021-22", "no one" a "no one").

## Requisitos de hardware

- VRAM: no requiere GPU; el fichero FST pesa practicamente 0,0 GB y se ejecuta en CPU.
- GPU recomendadas: ninguna; cualquier CPU x86 o ARM sirve.
- Cabe en cualquier equipo, incluidos portatiles sin GPU y entornos embebidos.
- Despliegue: kaldifst (`TextNormalizer`) en Python; por su naturaleza de FST OpenFst, tambien podria cargarse con librerias OpenFst/kaldifst compatibles, aunque la model card solo documenta kaldifst.
- Latencia y throughput: no disponible en la informacion proporcionada; por ser una transduccion de estados finitos sin inferencia neuronal, se espera un coste del orden de microsegundos por cadena, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| kanwarrr/nemo-itn-en-fst | FST (pynini, derivado de NeMo) | Ingles | Apache 2.0 | 0,0 GB, sin GPU; clases limitadas (sin horas, dinero, ordinales, telefonos, direcciones electronicas) |
| NeMo text processing ITN de NVIDIA (1.2.0 y versiones posteriores) | Gramaticas FST y modelos neuronales (ITN/ TN) | Multiples idiomas | Apache 2.0 | Origen de este trabajo; incluye clases adicionales que aqui se eliminan; requiere instalacion del paquete completo |
| NVIDIA NeMo ITN neuronal (modelos ITN tagger/verbaliser) | Modelos neuronales (seq2seq/transformer) | Ingles y otros | Apache 2.0 | Mayor cobertura de casos, pero mayor coste computacional y riesgo de errores de generacion |

No hay mas modelos comparables documentados en la informacion disponible.

## Limitaciones y advertencias

- Cobertura reducida: al excluir horas, ordinales, dinero, numeros de telefono y direcciones electronicas respecto a la gramatica original de NeMo, esas categorias no se normalizaran.
- Solo ingles: no se ha validado ni documentado su uso en otros idiomas.
- No es un modelo neuronal: no generaliza mas alla de las reglas compiladas; patrones no contemplados en la gramatica pasaran sin transformar.
- No esta hecho ni avalado por NVIDIA; cualquier error debe atribuirse al derivado, no al proyecto original.
- El repositorio tiene 0 descargas y 0 likes y no incluye tests, versionado del FST ni notas de cambios, por lo que la calidad de la gramatica no esta verificada publicamente.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion y aviso de cambios; sin restricciones adicionales conocidas.
- En produccion conviene combinar el FST con reglas o modelos adicionales para las categorias excluidas y validar con un conjunto de pruebas propio, dado que no hay benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/kanwarrr/nemo-itn-en-fst
- NeMo text processing (proyecto de origen): https://github.com/NVIDIA/NeMo-text-processing
