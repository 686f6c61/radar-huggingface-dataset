# hamza-talal/pyvo-v1.5

## Resumen

Pyvo 1.5 es, a fecha de la informacion disponible, un repositorio de desarrollo y no un modelo entrenado. Se trata del sucesor planificado de Pyvo 1.4, un detector compacto de voz sintetica en arabe egipcio disenado para generalizar mejor frente a motores de generacion no vistos durante el entrenamiento, manteniendo un tamano reducido para inferencia en CPU y en dispositivo. El autor es Hamza Talal.

El estado declarado del proyecto es Fase 0 (inspeccion) y Fase 1 (reproduccion del baseline) completadas, sin que se haya ejecutado ningun entrenamiento. Los pesos publicados en el repositorio son una copia sin modificar del baseline de Pyvo 1.4, exportado a ONNX, con 135.985 parametros y un fichero de 548.297 bytes. El autor indica explicitamente que Pyvo 1.5 no existe todavia como modelo entrenado y que nada en el repositorio demuestra una mejora sobre la version 1.4.

La relevancia actual del repositorio es documental y de trazabilidad: fija hashes SHA-256 del ONNX y del checkpoint de entrenamiento, publica la evidencia de paridad numerica entre la copia y el original, y describe el contrato de entrada/salida y la arquitectura de referencia. No es un modelo listo para produccion ni un candidato a evaluacion comparativa de capacidades generativas, ya que su tarea es la clasificacion binaria de audio (real frente a sintetico), no la generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal compacta de deteccion de voz sintetica sobre audio; arquitectura concreta no detallada en la informacion disponible (referencia de implementacion en `pyvo.py`, PyTorch + ONNX Runtime) |
| Parametros totales | 135.985 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (procesa audio por ventanas; el numero de ventanas se devuelve en la inferencia) |
| Tipos de cuantizacion | no disponible (se publica un unico export ONNX sin cuantizar) |
| Idiomas soportados | arabe egipcio (dominio declarado del detector); resto no disponible |
| Licencia | Apache License 2.0, aplicable unicamente a los pesos del modelo; los terminos de datasets y proveedores son independientes |
| Formato de pesos | ONNX (`pyvo14_baseline.onnx`, 548.297 bytes) y checkpoint PyTorch (`pyvo14_state.pt`, no publicado aun) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna mas alla de que se trata de una red de 135.985 parametros con 30 tensores en el checkpoint, implementada en `pyvo.py` con soporte para PyTorch y ONNX Runtime. El modelo opera sobre audio mediante ventanas y produce una puntuacion continua, un recuento de ventanas y una decision binaria con umbral fijado en 0,063677. No se especifican capas, tipo de front-end acustico ni estrategia de agregacion de ventanas.

No se ha ejecutado entrenamiento para Pyvo 1.5. El checkpoint de referencia corresponde al step 2853 de Pyvo 1.4 (SHA-256 `096b62edae3782930d6dd604c848eda5ea5657a5d661bd3c3859910005296385`), y sera el punto de inicializacion de la futura version. La Fase 1 verifico paridad numerica sobre 1.471 entradas (737 clips reales legacy, 372 clips Edge, 150 clips Omni y 212 clips Coqui): delta maximo absoluto de 0,0 entre el ONNX copiado y el original (ficheros byte-identicos), y 3,06e-05 entre los pesos PyTorch del checkpoint copiado y ambos ONNX, con 0 desacuerdos de decision en las 1.471 entradas. Los 30 tensores del checkpoint son identicos bit a bit entre origen y copia. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de RLHF o DPO, por no ser aplicables a esta tarea.

## Capacidades

- Deteccion de voz sintetica (audio real frente a generado) en arabe egipcio, con salida de puntuacion continua, numero de ventanas procesadas y decision binaria.
- Inferencia en CPU mediante ONNX Runtime, con paridad verificada frente a la implementacion PyTorch.
- Carga de checkpoint con validacion de compatibilidad de arquitectura: `load_checkpoint` lanza error si los pesos no encajan con la red.
- Procesamiento por ventanas de audio, con recuento de ventanas expuesto en la salida.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues mas alla del dominio declarado.
- No se documentan modos especiales (thinking, vision, audio generativo) ni capacidades de function calling.

## Casos de uso

- Moderacion de contenido de audio en plataformas: el detector puede puntuar clips cortos en arabe egipcio y marcar posibles voces sinteticas para revision humana, aprovechando su coste computacional minimo en CPU.
- Verificacion en aplicaciones de mensajeria: integrado como paso previo en la subida de notas de voz, permite senalar audio generado antes de su distribucion, con la salvedad de que la generalizacion a motores no vistos esta pendiente de validar.
- Filtrado en pipelines de datos de habla: descartar muestras sinteticas de un corpus de arabe egipcio antes de usarlo para entrenamiento o evaluacion, usando el umbral de 0,063677 como criterio configurable.
- Investigacion en deteccion de deepfakes de audio: servir como baseline reproducible y con hashes publicados para comparar futuras tecnicas, dado que la paridad numerica entre ONNX y PyTorch esta verificada.
- Despliegue en dispositivo: al ocupar 548.297 bytes en ONNX y requerir solo CPU, es apto para prototipos en movil o entornos embebidos, aunque la inferencia en Android esta marcada como no probada.
- Auditoria de proveedores de sintesis de voz: evaluar la salida de un motor TTS concreto frente al detector para estimar su tasa de deteccion, teniendo en cuenta el bajo rendimiento cross-corpus documentado (EER 15,65% en ArA-DF).

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Delta maximo absoluto de puntuacion (ONNX copiado vs original) | 0,0 | 1.471 entradas, ficheros byte-identicos |
| Delta maximo absoluto (PyTorch del checkpoint vs ONNX copiado) | 3,06e-05 | 1.471 entradas |
| Desacuerdos de decision a umbral 0,063677 | 0 / 1.471 | Las tres rutas de inferencia |
| Entradas marcadas por las tres rutas | 778 / 1.471 | Identicas en las tres |
| EER agrupado en sus propios conjuntos de desarrollo (Pyvo 1.4) | 1,49% | Baseline 1.4 |
| EER en ArA-DF dev (dialectos arabes, no usado en entrenamiento) | 15,65% | Baseline 1.4 |
| Tasa de falsos positivos en ArA-DF al corte 1.4 | 7,17% | Baseline 1.4 |

No se han publicado resultados de benchmarks de Pyvo 1.5 en la informacion disponible, ya que no se ha entrenado. Los datos de EER corresponden al baseline 1.4. Las 1.471 entradas de paridad son datos de desarrollo sobre los que ya se evaluo Pyvo 1.4, por lo que no constituyen un conjunto independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo corre en CPU con ONNX Runtime y el fichero ONNX ocupa 548.297 bytes.
- GPU recomendadas: no se requieren; cualquier GPU compatible con ONNX Runtime serviria, pero no hay datos de rendimiento en GPU.
- Cabe en cualquier GPU de consumo y en entornos sin GPU; el autor lo disena explicitamente para CPU y uso en dispositivo.
- Opciones de despliegue: ONNX Runtime (verificado en CPU) y PyTorch (referencia). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La inferencia en Android y en dispositivo esta marcada como NOT TESTED.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de deteccion de voz sintetica en arabe egipcio, ni datos de rendimiento de alternativas. El unico punto de comparacion documentado es el propio Pyvo 1.4, del que este repositorio es una copia byte-identica en pesos.

## Limitaciones y advertencias

- Los pesos son identicos a Pyvo 1.4: no se ha demostrado ninguna mejora y el autor no reclama ninguna.
- Pyvo 1.5 no existe como modelo entrenado; el repositorio es un espacio de desarrollo en Fase 1.
- El comportamiento cross-corpus es deficiente: EER de 15,65% y 7,17% de falsos positivos en ArA-DF frente a 1,49% en sus propios conjuntos de desarrollo. Cerrar esa brecha es el objetivo del proyecto, no un resultado alcanzado.
- Las 1.471 entradas de paridad son datos de desarrollo previos, no un conjunto de evaluacion independiente.
- La inferencia en Android y en dispositivo no esta probada; la paridad solo se midio en CPU con ONNX Runtime y PyTorch.
- La licencia Apache 2.0 cubre unicamente los pesos; los terminos de datasets y proveedores de sintesis son independientes y deben revisarse por separado.
- Riesgo de alucinacion y sesgos: no aplica en el sentido generativo, pero el detector puede producir falsos positivos y falsos negativos cuya tasa fuera de los conjuntos de desarrollo es alta segun los datos del baseline.
- El checkpoint de entrenamiento (`baseline/pyvo14_state.pt`) no esta publicado todavia, lo que limita la reproducibilidad completa del pipeline de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hamza-talal/pyvo-v1.5
- Repositorio del baseline Pyvo 1.4: https://huggingface.co/hamza-talal/pyvo
- Commit de origen del baseline: `e91eb5694d6c78a88e4314db509793a11f3edce3` (repositorio `hamza-talal/pyvo`)
