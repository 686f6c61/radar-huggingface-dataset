# manateelazycat/ct-punc-openvino

## Resumen

ct-punc-openvino es una conversion al formato OpenVINO IR del modelo FunASR `punc_ct-transformer_zh-cn-common-vocab272727-onnx` (conocido como `ct-punc`), un sistema de restauracion de puntuacion para texto en chino. El autor, manateelazycat, lo publica como componente del proyecto LazyCat Privacy Input Method (`lzc-input-method`), un metodo de entrada que prioriza el procesamiento local. El modelo resuelve el problema de anadir puntuacion (comas, puntos, signos de interrogacion y exclamacion) a transcripciones de ASR que carecen de ella, una tarea previa habitual en pipelines de reconocimiento de voz.

Tecnicamente se trata de un transformer encoder de tipo CT (Continuous Token) orientado a clasificacion de puntuacion por token, exportado a OpenVINO IR con cuantizacion simetrica INT8 mediante NNCF combinada con FP16. El resultado reduce el tamano de 270 MB (ONNX original) a 80 MB, con una latencia de inferencia por frase de aproximadamente 1,7 a 2,4 ms en CPU Intel Core i5-13500H. El vocabulario de 272.727 tokens indica cobertura amplia del chino.

La relevancia actual del modelo es practica: demuestra que un componente de puntuacion para chino puede ejecutarse en CPU de consumo con latencia de milisegundos y un peso de 80 MB, lo que lo hace viable para metodos de entrada, dictado local y asistentes de voz que necesitan privacidad y funcionamiento offline. No obstante, la informacion publicada es muy limitada: no hay model card detallada, ni licencia explicita, ni benchmarks de calidad (solo de rendimiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder CT (Continuous Token) para puntuacion, exportado a OpenVINO IR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 simetrico (NNCF `INT8_SYM`) combinado con FP16 |
| Idiomas soportados | Chino (zh-cn, segun el nombre del modelo base) |
| Licencia | no disponible |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`), mas `tokens.json` |
| Tamano del modelo | 80,0 MB (frente a 270 MB del ONNX original) |
| Vocabulario | 272.727 tokens |
| Ficheros | `ct_punc.xml` (394 KB), `ct_punc.bin` (79,6 MB), `tokens.json` (4,0 MB) |

## Arquitectura y entrenamiento

El modelo base es `punc_ct-transformer_zh-cn-common-vocab272727-onnx`, un transformer de tipo CT desarrollado dentro del ecosistema FunASR. La tarea es la puntuacion automatica: dado un flujo de tokens sin puntuar (salida tipica de un ASR), el modelo predice la etiqueta de puntuacion asociada a cada token. El vocabulario de 272.727 entradas sugiere un tokenizador orientado a caracteres chinos con cobertura amplia.

Sobre el entrenamiento no se dispone de informacion en la model card: no se indica el numero de tokens de entrenamiento, la composicion del corpus, ni si hubo ajuste fino con RLHF o DPO (poco probable en una tarea de etiquetado secuencial). La innovacion tecnica documentada es exclusivamente la optimizacion de despliegue: exportacion a OpenVINO IR, cuantizacion INT8 simetrica con NNCF y uso de `CACHE_DIR` para acelerar la carga en caliente hasta unos 106 ms. No se mencionan tecnicas como decodificacion especulativa ni atencion lineal.

## Capacidades

- Restauracion de puntuacion en texto chino: inserta comas, puntos y otros signos en secuencias sin puntuar.
- Procesamiento por frase con latencia muy baja (1,7 a 2,4 ms de media por frase en CPU).
- Integracion en pipelines de ASR como postprocesador del texto reconocido.
- Ejecucion en CPU sin GPU, gracias al backend OpenVINO.
- Carga en caliente rapida mediante cache de compilacion (`CACHE_DIR`, ~106 ms).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes; es un modelo especializado de etiquetado.
- Capacidad multilingue: no disponible (el nombre indica chino simplificado).

## Casos de uso

- Postprocesado de dictado por voz en chino: el modelo recibe la secuencia de tokens del ASR y anade puntuacion antes de mostrarla al usuario; su latencia de milisegundos permite hacerlo en tiempo real dentro de un metodo de entrada.
- Metodos de entrada con privacidad: al ejecutarse en CPU local con OpenVINO y solo 80 MB, encaja en aplicaciones de escritorio que no envian texto a la nube, como el propio `lzc-input-method`.
- Subtitulado automatico: en pipelines de transcripcion de audio a texto, se usa como etapa final para segmentar y puntuar el texto antes de generar los subtitulos.
- Actas y notas de reunion: tras la transcripcion de una reunion en chino, el modelo restaura la puntuacion para producir un documento legible.
- Busqueda y recuperacion sobre transcripciones: puntuar correctamente el texto mejora la segmentacion en frases y, con ello, la indexacion y la calidad de los resultados de busqueda.
- Asistentes de voz embebidos: en dispositivos con CPU modesta, el coste de 1,7 a 2,4 ms por frase es despreciable frente al coste del ASR, por lo que se puede integrar sin afectar a la experiencia.
- Transcripcion de reuniones o clases en entornos sin GPU: al no requerir acelerador, se despliega en portatiles y mini-PC con OpenVINO.

## Benchmarks y rendimiento

Los unicos datos publicados son de rendimiento de inferencia, medidos en un Intel Core i5-13500H con OpenVINO 2026.5 en CPU y `CACHE_DIR`:

| Metrica | Valor |
|---|---|
| Tamano del modelo | 80,0 MB (frente a 270 MB en ONNX) |
| Tiempo de carga en caliente | ~106 ms |
| Latencia media por frase | ~1,7 a 2,4 ms |

No se han publicado resultados de benchmarks de calidad (precision de puntuacion, F1 por clase de signo, comparacion con el modelo original) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse en CPU mediante OpenVINO; no requiere GPU.
- VRAM estimada: no aplica en el caso CPU; en GPU, el peso INT8/FP16 de 80 MB cabria en cualquier GPU con mas de 1 GB de memoria, aunque no se documenta soporte GPU.
- GPU recomendadas: no disponible (el autor solo reporta pruebas en CPU).
- Cabe en GPU de consumo: si, en cualquier GPU moderna, dado el tamano de 80 MB, aunque el caso de uso previsto es CPU.
- Opciones de despliegue: runtime de OpenVINO (Python o C++); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: ~1,7 a 2,4 ms por frase en i5-13500H; carga en caliente ~106 ms con cache.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Formato | Licencia |
|---|---|---|---|---|---|
| ct-punc-openvino (este) | Transformer CT de puntuacion, optimizado OpenVINO | 80 MB (INT8+FP16) | Chino | OpenVINO IR | no disponible |
| punc_ct-transformer_zh-cn-common-vocab272727-onnx (base) | Transformer CT de puntuacion | 270 MB | Chino | ONNX | no disponible |
| Otros modelos de puntuacion de FunASR | Transformer de puntuacion | no disponible | Chino | ONNX / PyTorch | no disponible |

No se dispone de datos de calidad comparada entre estas variantes en la informacion proporcionada, por lo que la comparacion se limita a tamano y formato.

## Limitaciones y advertencias

- La model card no declara licencia; antes de un uso comercial hay que verificar la licencia del modelo base de FunASR y la del propio repositorio.
- Solo se documenta soporte para chino simplificado; no hay evidencia de funcionamiento en otros idiomas.
- No hay benchmarks de calidad: se desconoce la precision de puntuacion y el posible impacto de la cuantizacion INT8 en la calidad frente al ONNX original.
- Es un modelo especializado en puntuacion; no genera texto ni razona, por lo que no debe emplearse fuera de esa tarea.
- Riesgo de errores en textos con estructuras atipicas (listas, codigo, dominios muy tecnicos) no cubiertas por el corpus de entrenamiento, del que no se da informacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica poca validacion externa.
- La fecha de creacion indicada (2026-12-11) y la version de OpenVINO (2026.5) deben tratarse con cautela; conviene verificar la vigencia de los artefactos antes de integrarlos en produccion.
- Al ser un artefacto de un proyecto personal (`lzc-input-method`), no hay garantias de mantenimiento ni de soporte.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/manateelazycat/ct-punc-openvino
- Modelo base de FunASR (referencia por nombre): `punc_ct-transformer_zh-cn-common-vocab272727-onnx`
- Proyecto LazyCat Privacy Input Method: `lzc-input-method` (no se proporciona URL en la informacion disponible)
- OpenVINO: https://www.intel.com/content/www/us/en/developer/tools/openvino-toolkit/overview.html
- NNCF (Neural Network Compression Framework): https://github.com/openvinotoolkit/nncf
- FunASR: https://github.com/modelscope/FunASR
