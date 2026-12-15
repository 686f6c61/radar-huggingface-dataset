# FlagRelease/OpenComplex2.5-ascend-FlagOS

## Resumen

OpenComplex2.5-ascend-FlagOS es un paquete de inferencia publicado por FlagRelease para ejecutar el modelo de prediccion de estructura de proteinas OpenComplex2.5 en aceleradores Ascend 910C de Huawei usando la pila FlagOS (Torch-FL, FlagGems y FlagCX). No es un modelo de lenguaje generativo al uso, sino un modelo cientifico especializado en prediccion de estructura proteica a partir de entradas locales, que produce ficheros mmCIF como salida. El repositorio de Hugging Face ocupa 1,2 GB e incluye codigo de inferencia, nueve librerias AscendC precompiladas y herramientas de benchmark, pero no los pesos: el checkpoint BF16 (`oc2_params.pt`) se distribuye por separado.

La relevancia de esta publicacion es de caracter de infraestructura: demuestra que el modelo puede ejecutarse de forma offline en un nodo de ocho tarjetas Ascend 910C con un rendimiento agregado de 113,60 predicciones por hora, un 52,73 % superior a la ejecucion CUDA eager en H100 y un 7,15 % superior a la implementacion optimizada con torch-npu del propio equipo FlagOS. La licencia es Apache 2.0 y los idiomas declarados en la model card son chino e ingles, aunque el modelo no es linguistico en sentido estricto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de prediccion de estructura proteica; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el modelo opera sobre secuencias de residuos de 134 a 1.023 tokens en los workloads evaluados) |
| Tipos de cuantizacion | BF16 (checkpoint `oc2_params.pt` en BF16) |
| Idiomas soportados | zh, en (segun la model card; el modelo no es linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint PyTorch (`oc2_params.pt`), distribuido por separado del repositorio; salida en mmCIF/PDB |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo OpenComplex2.5 ni sus datos de entrenamiento: no se indican numero de tokens, composicion del dataset, ni si hubo fases de RLHF o DPO. Lo que si se documenta es la pila de ejecucion: el paquete utiliza Torch-FL como backend de acelerador `flagos`, FlagGems 5.4.0 y FlagTree 0.7.0+ascend3.5 para kernels, y FlagCX 0.14.0 para comunicacion colectiva. El entorno probado es Ascend 8 x 910C (Ascend910_9382) con 16 x 64 GiB de HBM, CANN 9.0.0, PyTorch 2.10.0+cpu y Torch-FL 2.10.0+cann9.0.0 sobre Ubuntu 22.04.5 arm64 con Python 3.11.15.

El paralelismo documentado usa un grupo SP2 con cuatro dispositivos logicos en una rejilla 2 x 2; una prediccion consume cuatro dispositivos logicos libres y el benchmark completo requiere las ocho tarjetas. La ejecucion en 910C empleo cuatro grupos sobre 16 dies, con una planificacion que dividio Medium15 en grupos de 5, 3, 4 y 3 predicciones. La inferencia es completamente offline y no realiza descargas automaticas.

## Capacidades

- Prediccion de estructura de proteinas a partir de entradas locales, con salida en ficheros mmCIF y PDB.
- Ejecucion offline en nodos Ascend 910C mediante la pila FlagOS (Torch-FL, FlagGems, FlagCX).
- Procesamiento de objetivos de distinta longitud: el workload Short100 cubre 20 objetivos de 134 a 368 tokens y Medium15 cubre 3 objetivos de 793 a 1.023 tokens.
- Generacion de cinco predicciones por objetivo con semillas y muestras controladas.
- Reproducibilidad byte a byte entre la imagen FlagOS y la implementacion optimizada torch-npu en los 115 ficheros PDB crudos generados.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, audio, tool calling ni agentes.

## Casos de uso

- Prediccion de estructura proteica en entornos con aceleradores Ascend: el paquete permite ejecutar OpenComplex2.5 en un nodo de ocho 910C sin depender de GPUs NVIDIA, con inferencia offline y salida directa a mmCIF para pipelines de biologia estructural.
- Despliegue en infraestructura soberana o aislada: al no realizar descargas automaticas y ejecutarse con `--network=none`, encaja en entornos con requisitos de confidencialidad donde los datos de secuencia no pueden salir de la organizacion.
- Evaluacion comparativa de rendimiento entre plataformas: las herramientas de benchmark incluidas permiten medir predicciones por hora por nodo de ocho tarjetas y comparar con implementaciones CUDA o torch-npu bajo el mismo checkpoint, semillas e indices de muestra.
- Validacion de reproducibilidad numerica: la igualdad byte a byte de los 115 PDB crudos entre FlagOS y torch-npu permite usar el paquete como referencia para auditar portabilidades de kernels y comunicaciones colectivas.
- Procesamiento por lotes de objetivos de longitud media: el mayor incremento de rendimiento se observa en Medium15 (24,62 predicciones por hora frente a 13,00 en H100 CUDA eager, un +89,36 %), lo que lo hace adecuado para lotes de proteinas de 793 a 1.023 tokens.
- Integracion en pipelines de biologia estructural: la salida en mmCIF y PDB con postprocesado y asignacion de cadena completa permite encadenar el modelo con herramientas de scoring y analisis estructural posteriores.
- Banco de pruebas para desarrolladores de kernels: el contenedor incluye nueve librerias AscendC precompiladas y versiones fijadas de FlagGems, FlagTree y FlagCX, util para validar nuevas versiones de la pila FlagOS contra una linea base conocida.

## Benchmarks y rendimiento

Rendimiento (predicciones por hora por nodo de ocho tarjetas, tras warmup):

| Workload | H100 CUDA eager | 910C torch-npu | 910C FlagOS | FlagOS vs H100 | FlagOS vs torch-npu |
|---|---:|---:|---:|---:|---:|
| Short100 | 254,97 | 217,50 | 248,16 | -2,67 % | +14,10 % |
| Medium15 | 13,00 | 24,00 | 24,62 | +89,36 % | +2,56 % |
| Combined | 74,38 | 106,02 | 113,60 | +52,73 % | +7,15 % |

Precision de prediccion (media de cinco muestras por objetivo, objetivos ponderados por igual):

| Workload | Implementacion | lDDT-CA | Ca RMSD (A) | TM-score |
|---|---|---:|---:|---:|
| Short100 | H100 CUDA eager | 0,81734 | 6,75495 | 0,75949 |
| Short100 | 910C torch-npu | 0,81449 | 6,93246 | 0,74752 |
| Short100 | 910C FlagOS | 0,81449 | 6,93246 | 0,74752 |
| Medium15 | H100 CUDA eager | 0,76157 | 17,68921 | 0,65016 |
| Medium15 | 910C torch-npu | 0,74419 | 21,33186 | 0,64680 |
| Medium15 | 910C FlagOS | 0,74419 | 21,33186 | 0,64680 |

Notas de medicion: cada implementacion ejecuto cada workload una vez; la imagen FlagOS tardo 1.450,65 s en Short100 y 2.193,68 s en Medium15. El tiempo se inicia tras el warmup de todos los grupos y termina tras la escritura sincronizada del PDB final, excluyendo arranque, compilacion, postprocesado y scoring. Las diferencias de throughput incluyen efectos de concurrencia y planificacion; H100 tuvo menor latencia media por prediccion individual en ambos workloads. La igualdad de puntuaciones aplica solo a las dos ejecuciones en 910C, ya que CUDA y Ascend usan generadores aleatorios y reglas de parada de solver distintos.

## Requisitos de hardware

- Entorno probado: 8 x Ascend 910C (Ascend910_9382), 16 x 64 GiB de HBM en total.
- Una prediccion individual requiere cuatro dispositivos logicos libres; el benchmark completo necesita las ocho tarjetas.
- Host: openEuler 22.03 LTS SP4, Docker 20.10.8 con Ascend Container Runtime, driver 25.5.0 y CANN 9.0.0.
- Contenedor: Ubuntu 22.04.5, linux/arm64, Python 3.11.15, PyTorch 2.10.0+cpu, Torch-FL 2.10.0+cann9.0.0, FlagGems 5.4.0, FlagTree 0.7.0+ascend3.5 y FlagCX 0.14.0+cann9.torchfl.b2f4c7e.
- No cabe en GPU de consumo: el despliegue documentado es exclusivamente sobre Ascend 910C con runtime de contenedor Ascend.
- El lanzamiento probado usa `--privileged` en un host de confianza; debe emplearse solo donde este permitido.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 113,60 predicciones por hora en el workload combinado por nodo de ocho tarjetas; H100 presenta menor latencia media por prediccion individual.

## Comparativa con modelos similares

| Aspecto | OpenComplex2.5 (FlagOS, 910C) | OpenComplex2.5 (torch-npu, 910C) | OpenComplex2.5 (CUDA eager, H100) |
|---|---|---|---|
| Plataforma | 8 x Ascend 910C | 8 x Ascend 910C | 8 x H100 |
| Throughput combinado | 113,60 pred/h | 106,02 pred/h | 74,38 pred/h |
| lDDT-CA Short100 | 0,81449 | 0,81449 | 0,81734 |
| lDDT-CA Medium15 | 0,74419 | 0,74419 | 0,76157 |
| Reproducibilidad byte a byte | Si, frente a torch-npu | Referencia | No aplica (distinto RNG y solver) |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |

No se dispone de datos de otros modelos de prediccion de estructura proteica en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- El repositorio no contiene los pesos: el checkpoint BF16 `oc2_params.pt` debe obtenerse por separado y verificarse con el hash SHA-256 indicado en la model card.
- La imagen no realiza descargas automaticas y la inferencia es offline; cualquier paso de obtencion de datos debe prepararse manualmente.
- Las comparativas de throughput entre H100 y 910C incluyen diferencias de concurrencia y planificacion, por lo que no son una medida aislada del rendimiento por tarjeta.
- La igualdad de resultados numericos solo esta verificada entre las dos ejecuciones en 910C; frente a CUDA los resultados difieren por generadores aleatorios y reglas de parada de solver distintos.
- El lanzamiento probado requiere `--privileged` y runtime Ascend, lo que limita su uso en entornos multiusuario o no confiables.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma del modelo mas alla de la declaracion zh/en, que no aplica a un modelo no linguistico.
- No hay informacion sobre el rendimiento del modelo en objetivos fuera de los workloads Short100 y Medium15 evaluados.
- La licencia Apache 2.0 permite uso comercial, pero las dependencias de la pila Ascend/CANN y del runtime de contenedor pueden tener sus propias condiciones.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/OpenComplex2.5-ascend-FlagOS
- Codigo de inferencia OpenComplex2-FlagOS: https://github.com/ocx-lab/OpenComplex2-FlagOS/tree/af989c7c12167a84eeb39f4c32e2c381a5e1bce0
- Checkpoint BF16 (referencia en la model card): FlagRelease/OpenComplex2.5-FlagOS-Ascend
- Imagen de contenedor: harbor.baai.ac.cn/flagrelease-public/opencomplex2.5-ascend001-gems5.4.0-tree0.7.0-cx0.14.0-pluginnone-vllmnone-sglangnone-sglangflnone-cp311-ptnpunone-cann90-a64-25.5.0:202612151053
