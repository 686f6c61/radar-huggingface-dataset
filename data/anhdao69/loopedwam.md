# anhdao69/LoopedWAM

## Resumen

LoopedWAM es un modelo de accion (policy) para robotica manipulativa presentado por Anh Dao y colaboradores, que combina un modelo de mundo generativo con un nucleo de accion compartido que se ejecuta de forma iterativa ("looped"). El modelo resuelve el problema de generar trayectorias de accion fiables en tareas de manipulacion robotica a partir de instrucciones en lenguaje natural e imagenes, apoyandose en el VAE y el codificador de texto T5 de Wan2.1-T2V-1.3B de Wan-AI. Su relevancia radica en la propuesta de inferencia elastica: el mismo modelo puede ajustar en tiempo de inferencia el numero de repeticiones del nucleo de accion (K_a) y el numero de pasos de denoising (N), lo que permite intercambiar coste computacional por calidad sin reentrenar.

El checkpoint publicado tiene 0,58 mil millones de parametros en FP32 y se distribuye en variantes especificas por benchmark: LIBERO (4 suites), RoboTwin 2.0 (50 tareas) y RoboCasa-GR1 (24 tareas de sobremesa). Existe ademas una version destilada, LoopedWAM-E, que unifica en un unico checkpoint la capacidad de ejecutar cualquier K_a en {1, 2, 4} con cualquier N en {2, 5, 10}, elegido en el momento de la evaluacion. El modelo se publica bajo licencia Apache 2.0 y esta orientado exclusivamente a investigacion en robotica, no a generacion de texto general.

La ficha se basa unicamente en la model card y los metadatos disponibles en Hugging Face; no se han publicado en esa informacion resultados numericos de benchmarks ni detalles completos del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model con nucleo de accion compartido e iterativo (looped), sobre VAE y T5 de Wan2.1-T2V-1.3B |
| Parametros totales | 0,58B (FP32) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32) |
| Idiomas soportados | no disponible (instrucciones via T5 umt5-xxl de Wan2.1) |
| Licencia | Apache 2.0 |
| Formato de pesos | policy.pt (PyTorch) + dataset_stats.json; requiere VAE Wan2.1_VAE.pth y T5 models_t5_umt5-xxl-enc-bf16.pth |

## Arquitectura y entrenamiento

LoopedWAM es un modelo de mundo y accion ("world-action model") para control robotico. Su componente distintivo es un nucleo de accion compartido que se ejecuta K_a = 4 veces por cada paso de denoising, con N = 10 pasos de denoising por defecto. Esta repeticion iterativa del mismo bloque de parametros actua como un mecanismo de refinamiento de la accion a coste de parametros constante, en la linea de las arquitecturas con computo recurrente. El modelo reutiliza el VAE y el codificador de texto T5 (google/umt5-xxl) de Wan2.1-T2V-1.3B, lo que sugiere un componente generativo de video o prediccion visual acoplado al decodificador de acciones.

La variante LoopedWAM-E es un checkpoint unico destilado del LoopedWAM del mismo benchmark, entrenado para soportar en inferencia cualquier combinacion de K_a en {1, 2, 4} y N en {2, 5, 10}. Esto permite un despliegue elastico: configuraciones de K_a=2 y N=2 reducen el coste frente a la configuracion por defecto (K_a=4, N=10). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO; los benchmarks cubiertos (LIBERO, RoboTwin 2.0, RoboCasa-GR1) indican entrenamiento por tarea o por suite en entornos simulados.

## Capacidades

- Generacion de acciones roboticas (trayectorias de control) condicionadas por instrucciones en lenguaje natural e imagenes de entrada.
- Modelado de mundo: prediccion visual/generativa acoplada al decodificador de acciones mediante el VAE de Wan2.1.
- Inferencia elastica: ajuste de K_a (1, 2 o 4) y N (2, 5 o 10) en tiempo de ejecucion con LoopedWAM-E.
- Soporte de tres entornos de simulacion: LIBERO (4 suites), RoboTwin 2.0 (50 tareas) y RoboCasa-GR1 (24 tareas de sobremesa).
- Comprension de instrucciones en lenguaje natural a traves del codificador T5 umt5-xxl.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Evaluacion de politicas en LIBERO: usar el checkpoint `libero/LoopedWAM` para reproducir experimentos de manipulacion en las 4 suites de LIBERO, comparando configuraciones de K_a y N.
- Investigacion en RoboTwin 2.0: desplegar `robotwin50/LoopedWAM` sobre las 50 tareas del benchmark para estudiar generalizacion entre tareas con un mismo nucleo de accion.
- Manipulacion de sobremesa en RoboCasa-GR1: emplear `robocasa_gr1/LoopedWAM` en las 24 tareas de mesa para validar politicas de agarre y colocacion en simulacion.
- Estudio de inferencia elastica: utilizar LoopedWAM-E con K_a=2 y N=2 para medir la degradacion de rendimiento frente a K_a=4 y N=10, y trazar la curva coste-calidad.
- Destilacion y comparativas: emplear LoopedWAM-E como referencia destilada de LoopedWAM para analizar la perdida de calidad introducida por la destilacion.
- Integracion en pipelines de simulacion: cargar `policy.pt` junto con el VAE y el T5 de Wan2.1 en scripts de evaluacion multi-GPU (el ejemplo de la model card usa `--gpus 0,1,2,3`).
- Reproducibilidad: verificar la integridad de los pesos mediante el archivo `SHA256SUMS` antes de lanzar experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enumera los benchmarks cubiertos (LIBERO, RoboTwin 2.0, RoboCasa-GR1) y las variantes de checkpoint, pero no incluye tablas de tasas de exito ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 0,58B parametros en FP32 los pesos ocupan aproximadamente 2,3 GB, a lo que se suman el VAE y el T5 umt5-xxl de Wan2.1-T2V-1.3B, que elevan notablemente el consumo.
- GPU recomendadas: el ejemplo oficial de evaluacion usa 4 GPU (`--gpus 0,1,2,3`), lo que sugiere despliegue multi-GPU para los scripts de LIBERO.
- GPU de consumo: no confirmado; el peso del policy es pequeno, pero el VAE y el T5 de Wan2.1 hacen probable que no quepa comodamente en GPUs de consumo de gama media.
- Opciones de despliegue: scripts de evaluacion del repositorio de GitHub (`experiments/libero/eval_libero.py`, etc.); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen de K_a y N seleccionados (K_a=4, N=10 por defecto; LoopedWAM-E permite K_a=2, N=2).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Modelo especializado en robotica: no es un modelo de lenguaje general y no debe emplearse para generacion de texto o codigo.
- Entrenado y evaluado en simulacion (LIBERO, RoboTwin 2.0, RoboCasa-GR1); el rendimiento en robots reales no esta documentado.
- Los checkpoints son especificos por benchmark; no hay un unico checkpoint generalista salvo la variante destilada LoopedWAM-E, que a su vez depende del benchmark.
- Dependencia de componentes externos (VAE y T5 de Wan2.1-T2V-1.3B) con sus propias licencias y requisitos de descarga.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto o idioma; los idiomas soportados figuran como no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validacion en hardware real desaconseja su uso en produccion sin evaluacion adicional.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica adopcion muy limitada y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/anhdao69/LoopedWAM
- Paper: https://arxiv.org/abs/2611.25595
- Codigo: https://github.com/anhdao69/LoopedWAM
- Pagina del proyecto: https://anhdao69.github.io/LoopedWAM
- Modelo base de VAE y T5: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
