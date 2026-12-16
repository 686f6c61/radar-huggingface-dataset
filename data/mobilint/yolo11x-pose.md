# mobilint/YOLO11x-pose

## Resumen

YOLO11x-pose es la variante de mayor tamano de la familia YOLO11 de Ultralytics especializada en estimacion de pose (deteccion de puntos clave sobre personas). El modelo original ha sido compilado y cuantizado por Mobilint para su plataforma de aceleracion ARIES-RB, distribuyendose en formato propietario MXQv7 junto con un export ONNX. No es un modelo de lenguaje, sino un detector de puntos clave de una sola etapa basado en arquitectura convolutional.

La relevancia de esta publicacion radica en que ofrece una version optimizada para inferencia en hardware de borde de Mobilint, con modos de ejecucion configurables (`single`, `multi`, `global4`, `global8`), manteniendo un 99,00 % de retencion de precision frente al modelo original segun la verificacion de release. El modelo reporta un mAP50-95 de 0,67945 sobre el conjunto COCO val2017 (5000 muestras), lo que lo situa como una opcion de alta precision para tareas de analisis de pose humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (CNN de una etapa, Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | GPTQ (variante `gptq` declarada en el manifiesto) |
| Idiomas soportados | no disponible (modelo de vision, sin componentes linguisticos) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (propietario Mobilint), ONNX |

## Arquitectura y entrenamiento

YOLO11-pose es una red convolucional de deteccion de una etapa derivada de Ultralytics YOLO11, disenada para predecir simultaneamente cajas delimitadoras y esqueletos de puntos clave (keypoints) sobre personas. El modelo base `Ultralytics/YOLO11` ha sido compilado por Mobilint con su toolchain (`2ce0bc8a4676`) y cuantizado mediante GPTQ para ejecutarse sobre la plataforma ARIES-RB. El paquete incluye el artefacto MXQv7 de 67.954.696 bytes (SHA-256 `902d49549322fcbee9cfbd5b15f1d338536d57c72270dd2ec7e7999bccf8a1f8`) y soporta cuatro modos de nucleo: `single`, `multi`, `global4` y `global8`.

No se detallan en la informacion disponible los datos de entrenamiento originales (numero de imagenes, composicion del dataset, tecnicas de aumento o regularizacion) ni si se aplico destilacion o ajuste fino adicional durante la cuantizacion. La verificacion de release 1.5.1 (run `20261205T091501Z-230ac244`) evalua el modelo sobre COCO val2017 completo (5000 muestras) con el protocolo `coco/coco-keypoint-map@1`, obteniendo un mAP50-95 de 0,67945 y una retencion del 99,00 % respecto al modelo de referencia.

## Capacidades

- Estimacion de pose humana: deteccion de puntos clave (keypoints) sobre personas en imagenes.
- Deteccion de multiples instancias: soporta modo `multi` para escenas con varias personas.
- Modos de ejecucion configurables: `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelizacion o agregacion en el acelerador ARIES-RB.
- Exportacion ONNX para integracion en pipelines de inferencia genericos.
- Inferencia optimizada para hardware de borde Mobilint mediante el formato MXQv7.
- No dispone de capacidades de generacion de texto, razonamiento simbolico, codigo, tool calling ni agentes; es exclusivamente un modelo de vision.

## Casos de uso

- Analisis deportivo automatizado: el modelo puede procesar fotogramas de video de entrenamientos o competiciones para extraer esqueletos de los atletas y calcular angulos articulares, velocidad de movimiento o postura, aprovechando su mAP50-95 de 0,679 en COCO keypoints.
- Monitorizacion de ergonomia en puestos de trabajo: integrado en camaras de vigilancia industrial, permite detectar posturas de riesgo (flexion de tronco, elevacion de brazos) en tiempo real sobre hardware ARIES-RB de bajo consumo.
- Rehabilitacion y fisioterapia: seguimiento de ejercicios guiados donde el modelo estima la pose del paciente y compara los angulos articulares con patrones correctos, usando el modo `multi` para sesiones con varios pacientes.
- Animacion y captura de movimiento sin marcadores: extraccion de esqueletos 2D a partir de video para alimentar pipelines de rigging o animacion en produccion audiovisual.
- Seguridad y prevencion de caidas en residencias: deteccion de personas en el suelo o posturas inestables mediante inferencia en el borde, con baja latencia y sin enviar video a la nube.
- Analisis de interaccion persona-objeto en retail: combinando la pose con deteccion de objetos, se puede inferir si un cliente coge o deja productos, usando el modelo como componente de vision en un sistema de analitica de tienda.
- Investigacion en vision por computador: punto de partida cuantizado y reproducible (con hashes de evaluacion y dataset) para comparar tecnicas de cuantizacion GPTQ sobre modelos de pose.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|---|
| COCO keypoints | mAP50-95 | 0,67945 | coco/val2017/all | 5000 |
| Retencion vs. referencia | mAP50-95 | 99,00 % | coco/val2017/all | 5000 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos de pose (por ejemplo, variantes YOLO11-pose de menor tamano o arquitecturas tipo HRNet o ViTPose).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQv7 ocupa aproximadamente 68 MB, por lo que la huella en memoria es reducida, pero depende del runtime y de los buffers de activacion del modo seleccionado.
- GPU recomendadas: el modelo esta compilado para la plataforma ARIES-RB de Mobilint; para ejecucion generica via ONNX se puede usar cualquier GPU compatible con ONNX Runtime (A100, H100, RTX 4090, RTX 3090, etc.), aunque no se proporcionan cifras de rendimiento por GPU.
- Cabe en GPU de consumo: si, en principio cualquier GPU consumer con soporte ONNX Runtime puede ejecutar el export ONNX; no se confirma compatibilidad con CUDA/ROCm especifica ni con llama.cpp/Ollama (no aplica a modelos de vision).
- Opciones de despliegue: runtime de Mobilint (formato MXQv7) sobre ARIES-RB; ONNX Runtime o TensorRT para el export ONNX; no se mencionan vLLM, TGI ni llama.cpp por no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLO11x-pose | no disponible | no aplica | mAP50-95 0,679 (COCO val2017) | AGPL-3.0 | Hugging Face (Mobilint) |
| Ultralytics/YOLO11 (pose, variantes x) | no disponible en la ficha | no aplica | referencia base del modelo cuantizado | AGPL-3.0 | Ultralytics / Hugging Face |
| Otras variantes YOLO11-pose (n/s/m/l) | no disponible | no aplica | no disponible en la informacion | AGPL-3.0 | Ultralytics |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparativa numerica queda limitada al valor reportado para esta variante.

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de YOLO11 entrenado sobre COCO, hereda los sesgos de dicho dataset (predominancia de personas en contextos urbanos, posibles sesgos de genero, edad o etnia en la deteccion de keypoints).
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de falsos positivos en escenas con oclusiones severas, personas parcialmente visibles o poses atipicas.
- Limitaciones de contexto o idioma: no aplica; es un modelo de vision sin componente textual. La precision cae en imagenes de baja resolucion, motion blur o con multiples personas solapadas.
- Restricciones de licencia: AGPL-3.0 implica obligaciones copyleft fuertes; el uso comercial en productos propietarios requiere evaluar el cumplimiento o adquirir una licencia comercial de Ultralytics.
- Dependencia de hardware: el formato MXQv7 solo es ejecutable en la plataforma ARIES-RB de Mobilint; para otros entornos es necesario usar el export ONNX, cuya equivalencia numerica exacta con el MXQv7 no se garantiza.
- Caveat de produccion: el modelo esta verificado con una unica ejecucion de release (run `20261205T091501Z-230ac244`, toolchain `2ce0bc8a4676`); cambios de toolchain o de version de runtime pueden alterar la precision. El repo tiene solo 10 descargas y 0 likes, lo que indica una validacion comunitaria muy limitada.
- El modelo no incluye deteccion de objetos generica ni segmentacion; si se necesita esa funcionalidad hay que combinar con otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLO11x-pose
- Repositorio de modelos Mobilint (arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/pose_estimation/YOLO11x_pose
- Codigo fuente Ultralytics: https://github.com/ultralytics/ultralytics
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
