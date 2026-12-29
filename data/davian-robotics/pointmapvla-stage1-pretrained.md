# DAVIAN-Robotics/PointmapVLA-Stage1-Pretrained

## Resumen

PointmapVLA-Stage1-Pretrained es el punto de control intermedio del backbone del modelo PointmapVLA, desarrollado por DAVIAN-Robotics y aceptado en ICLR 2027 (paper arXiv:2612.43639). Partiendo de Qwen3.5-4B, se le anade un codificador de pointmaps: una copia de la torre de vision que consume pointmaps XYZ metricos en el marco de la base del robot (construidos a partir de profundidad y parametros de camara) y cuyas caracteristicas se suman por parches a los tokens RGB.

El checkpoint corresponde a la etapa 1 del preentrenamiento (50.000 pasos) y consta de 4,88 B de parametros en bf16. Incluye el backbone vision-lenguaje y el codificador de pointmaps, pero no el experto en acciones que se incorpora en la etapa 2, por lo que no puede generar acciones continuas de robot de forma autonoma.

Su relevancia reside en que sirve como inicializacion para entrenar un experto en acciones propio o para reproducir la etapa 2 sobre el backbone, y permite investigar representaciones vision-lenguaje con conciencia 3D. El repositorio ocupa 9,8 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-4B vision-language backbone mas codificador de pointmaps (copia de la torre de vision con fusion por parches) |
| Parametros totales | 4,88 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | MIT para codigo y pesos de esta release; pesos derivados de Qwen3.5-4B (Apache 2.0); datos de preentrenamiento con restricciones no comerciales en varios casos pandora |
| Formato de pesos | safetensors (bf16, dos shards con indice) |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-4B, un modelo vision-lenguaje, al que se le yunta un codificador de pointmaps que replica la torre de vision y procesa pointmaps XYZ metricos en el marco de la base del robot, obtenidos a partir de profundidad e intrinsicos de camara. Las caracteristicas resultantes se suman por parches a los tokens RGB, de modo que el modelo dispone simultaneamente de informacion visual 2D y geometria 3D explicita en el mismo espacio de tokens.

La etapa 1 se entreno durante 50.000 pasos con una perdida de prediccion del siguiente token sobre dos tipos de datos: VQA espacial (256 muestras por paso, donde el modelo predice la respuesta textual) y demostraciones de robot (112 muestras por paso, donde el modelo predice el bloque de acciones como tokens discretos FAST). No se indica el uso de RLHF ni DPO. El codigo de preentrenamiento no forma parte de esta release; parte de los datos de preentrenamiento se encuentra en la coleccion PointmapVLA en Hugging Face. El lenguaje de modelado incluye `qwen_vl_interface.model.*` para el backbone y `pointmap_encoder.*` para el codificador, con la cabeza del modelo de lenguaje atada a los embeddings de token.

## Capacidades

- VQA espacial y razonamiento sobre geometria 3D derivada de pointmaps metricos.
- Comprension de imagen RGB combinada con profundidad y parametros de camara.
- Prediccion de bloques de acciones como tokens discretos FAST durante el preentrenamiento.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidad destacada: fusión patch-wise de caracteristicas de pointmaps en el backbone visual.
- Generacion de acciones continuas de robot: no, el checkpoint no incluye el experto en acciones.

## Casos de uso

- Investigacion en backbones vision-lenguaje con conciencia 3D: usar el checkpoint para estudiar como la fusion de pointmaps por parches afecta a representaciones y atencion, dado que esta liberado como punto de control intermedio para analisis.
- Entrenamiento de un experto en acciones propio: cargar el backbone y el codificador de pointmaps ya preentrenados y entrenar desde cero el modulo de accion con el script de entrenamiento del repositorio PointmapVLA.
- Reanudar la etapa 2 del paper: inicializar desde este checkpoint para reproducir el pipeline de PointmapVLA-Pretrained, aunque el script disponible omite la receta exacta del articulo.
- Investigacion en politica robotica simulada: emplear los datos de estadisticas de acciones y estado (`dataset_statistics.json`) junto al backbone como base para experimentos en benchmarks como LIBERO.
- Desarrollo de tareas de manipulacion que requieren informacion geometrica: casos en que la profundidad metrico y las poses de camara son criticas, al integrar el codificador de pointmaps en pipelines con camaras RGB-D.
- Estudio de la prediccion de acciones tokenizadas: analizar la calidad de los tokens FAST generados por el backbone antes de acoplar el experto en acciones.
- Fine-tuning de dominio en vision-lenguaje con datos de robot: aprovechar la inicializacion de 50.000 pasos para adaptar el modelo a un entorno especifico con presupuestos de entrenamiento reducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el checkpoint no ha sido evaluado por si mismo.

## Requisitos de hardware

- VRAM estimada en bf16: alrededor de 10 GB para los 4,88 B de parametros, mas la memoria de activaciones y la del contexto, que no se especifica.
- En cuantizacion de 4 bits se reduce a aproximadamente 2,5-3 GB de pesos, aunque no se publican pesos cuantizados en esta release.
- GPU recomendadas para investigacion: no disponible; no hay datos de latencia ni throughput.
- Cabe en GPU de consumo en bf16 si se dispone de unos 12-16 GB de VRAM (por ejemplo RTX 4080/4090); en cuantizacion a 8 bits o inferiores, seria viable en tarjetas de 8 GB.
- Opciones de despliegue: la carga se realiza con `load_run_dir_state_dict` del repositorio PointmapVLA (libreria `pointmapvla`); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pointmap / 3D | Licencia | Acciones de robot |
|---|---|---|---|---|---|
| PointmapVLA-Stage1-Pretrained | 4,88 B | no disponible | Si | MIT (pesos base Apache 2.0) | No (sin experto) |
| PointmapVLA-Pretrained | no disponible | no disponible | Si | MIT (verificar condiciones) | Si (con experto) |
| Qwen3.5-4B | 4 B | no disponible | No | Apache 2.0 | No |

## Limitaciones y advertencias

- El checkpoint no incluye el experto en acciones, por lo que no puede emitir acciones continuas de robot; no debe usarse como politica sin una fase de entrenamiento posterior.
- No ha sido evaluado por si mismo ni validado en robots fisicos en esta release.
- El preentrenamiento utilizo datos publicos con restricciones de uso no comercial (por ejemplo, InternData-M1, RoboInter-VQA y CA-1M); debe revisarse cada termino antes de un uso comercial.
- El uso de pointmaps requiere profundidad metrica, intrinsicos, extrinsicos camara-mundo y la pose de la base del robot; sin esos datos el modelo no puede aprovechar el codificador.
- El codigo de preentrenamiento de la etapa 1 no esta incluido en la release.
- Sesgos y riesgo de alucinacion: no se aportan datos especificos; debe asumirse el comportamiento habitual de un modelo vision-lenguaje no evaluado en produccion.
- La carga mediante `PointmapVLA.from_pretrained` no funciona con este checkpoint, que exige `load_run_dir_state_dict` o el script de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-Stage1-Pretrained
- Checkpoint etapa 2: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-Pretrained
- Coleccion PointmapVLA: https://huggingface.co/collections/DAVIAN-Robotics/pointmapvla-6ad5c4aca150e48c97576ffd
- Repositorio GitHub: https://github.com/DAVIAN-Robotics/PointmapVLA
- Paper: https://arxiv.org/abs/2612.43639
