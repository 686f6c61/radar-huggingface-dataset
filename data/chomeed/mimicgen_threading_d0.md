# chomeed/mimicgen_threading_d0

## Resumen

DVD: Threading-D0 (MimicGen) es un paquete de artefactos publicados por el autor chomeed para la tarea de robotica Threading-D0 del conjunto MimicGen, asociado al articulo *Online Robot Policy Refinement via Dynamics-Value Decomposition* (DVD), presentado en ICLR 2027. DVD refina una politica de imitacion congelada mediante aprendizaje por refuerzo online: en lugar de usar una funcion Q, puntua un chunk de acciones prediciendo el siguiente estado latente con un modelo de dinamica y evaluandolo con un modelo de valor.

El repositorio no contiene un modelo de lenguaje, sino un conjunto completo de componentes heterogeneos: 1.000 demostraciones teleoperadas (224.508 fotogramas a 20 Hz con dos camaras de 224×224), una politica de imitacion congelada basada en flow matching (un DiT multitarea de 1,00 GB que propone chunks de 8 acciones), 200 rollouts de esa politica (100 exitosos y 100 fallidos), un modelo de dinamica Transformer sobre caracteristicas congeladas de DINOv2-S/14, un ensemble de 3 redes de valor con readout por atencion de 4 consultas por camara, una adaptacion LoRA de RoboMeter-4B (18,89 GB) para etiquetar el progreso de la tarea y las politicas refinadas resultantes (DICE-RL+DVD y DSRL+DVD, con 3 semillas).

Es relevante para investigadores en aprendizaje por refuerzo aplicado a robotica porque publica todos los eslabones necesarios para reproducir el pipeline de refinamiento (datos, politica base, etiquetadores de valor, modelos de dinamica y politicas finales) en un unico repositorio de 24,7 GB, con nombrado y carga pensados para scripts concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete multi-componente: politica base flow-matching sobre DiT multitarea; modelo de dinamica Transformer sobre caracteristicas DINOv2-S/14 congeladas; ensemble de 3 redes de valor con readout de atencion (4 consultas) por camara; RoboMeter-4B con LoRA |
| Parametros totales | No disponible (solo se indican tamanos en disco: politica base 1,00 GB; dinamica 0,12 GB; valor 0,04 GB; RoboMeter 18,89 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplicable / no disponible; la politica base predice chunks de 8 acciones |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (tag del repo), `.pt` con `.json` de configuracion (dinamica), pesos en `weights/` + `mqattn_pool.pt` + `config.json` (valor), LoRA + cabeceras personalizadas + modelo fusionado (RoboMeter), `.pt` (DICE-RL) y `.zip` + `_svg.pt` (DSRL); datos en LeRobot dataset v3.0 |

## Arquitectura y entrenamiento

La politica base es un DiT multitarea entrenado con flow matching sobre las 1.000 demostraciones del repositorio durante 55.000 pasos; propone chunks de 8 acciones a partir de observaciones de dos camaras de 224×224 y propiocepcion. El modelo de dinamica (`wm_dinov2s14_ph_conv_168k_cont168k` para los metodos principales del articulo) es un Transformer que opera sobre features congeladas de DINOv2-S/14 de las dos camaras: dado un chunk de acciones, predice las features y la propiocepcion 8 pasos hacia delante. El modelo de valor es un ensemble de 3 redes con un readout de atencion de 4 consultas por camara, inicializado con etiquetas de progreso generadas por RoboMeter-4B ajustado con LoRA durante 1.000 pasos.

El pipeline de refinamiento combina los componentes segun la tabla de configuraciones del repositorio: DICE-RL+DVD usa el modelo de dinamica `..._cont168k`, el modelo de valor `robometer_progress` y la variante de RoboMeter `full_episodes`; DSRL+DVD usa el modelo de valor `robometer_progress_failure_cut` y la variante `failure_cut`, en la que los rollouts fallidos se cortan en el punto en que el fallo se vuelve irreversible. Las politicas refinadas se entrenaron con 600.000 pasos de entorno (semillas 43 y 44) y 1.000.000 (semilla 45, solo checkpoint final). No se especifica en la informacion disponible el numero de tokens de entrenamiento de la politica ni si hubo RLHF o DPO, al no tratarse de un modelo de lenguaje.

## Capacidades

- Generacion de chunks de acciones (8 pasos) para control robotico en la tarea Threading-D0 de MimicGen.
- Refinamiento online de politicas de imitacion congeladas mediante aprendizaje por refuerzo (DICE-RL+DVD y DSRL+DVD).
- Prediccion de estados latentes futuros a 8 pasos vista (modelo de dinamica sobre features DINOv2-S/14 y propiocepcion).
- Evaluacion de chunks de acciones mediante valor escalar (ensemble de 3 redes con readout atencional por camara).
- Etiquetado automatico de progreso de la tarea por fotograma mediante RoboMeter-4B con LoRA.
- Procesamiento de observaciones bimodales: dos camaras de 224×224 y propiocepcion, a 20 Hz.
- No incluido: vision generativa, audio, generacion de texto, tool calling o razonamiento multi-paso linguistico.

## Casos de uso

- Reproduccion del experimento principal del articulo DVD: cargar `dynamics/`, `value/` y `base_policy/` con `scripts/fetch_assets.sh --task threading_d0 --with refined` y ejecutar los scripts de evaluacion para verificar los checkpoints de 600k pasos.
- Investigacion en refinamiento de politicas con aprendizaje por refuerzo online: el repositorio aporta politica base congelada, rollouts rotulados como exitosos y fallidos, y modelos de valor inicializados, lo que evita recolectar demostraciones propias antes de plantar un experimento.
- Estudio de estimacion de valor en robotica sin funcion Q: permite comparar inicializacion por retornos Monte Carlo (`mc_return`) frente a etiquetas RoboMeter (`robometer_progress`, `robometer_progress_failure_cut`) en la misma tarea.
- Ablaciones sobre el etiquetado de rollouts: la diferencia entre `failure_cut` y `full_episodes` de RoboMeter permite aislar el efecto de recortar episodios fallidos en el punto irreversible sobre el aprendizaje de valor.
- Desarrollo de modelos de mundo para planificacion a corto horizonte: el predictor de features DINOv2 a 8 pasos sirve como banco de pruebas para planificadores de horizonte corto sobre acciones chunked.
- Integracion en tuberias de LeRobot: los datos de demostracion y rollouts en formato LeRobot dataset v3.0 se cargan directamente con la biblioteca LeRobot para entrenar o evaluar politicas en la misma representacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia por tamano de los pesos, la politica base ocupa 1,00 GB en disco, la dinamica 0,12 GB, el ensemble de valor 0,04 GB y RoboMeter-4B 18,89 GB (el mayor componente y el que condiciona la memoria; el etiquetado con RoboMeter solo se necesita para generar etiquetas de progreso, no para ejecutar las politicas refinadas).
- GPU recomendadas: no disponibles en la documentacion; por los tamanos, una GPU con al menos ~20 GB de memoria seria necesaria para ejecutar RoboMeter-4B en su precision publicada (no se confirma el dtype).
- Ajuste en GPU de consumo: no se confirma; los componentes pequenos (dinamica, valor y politica base) suman menos de 2 GB en pesos, por lo que serian candidatos a ejecutarse en GPUs de consumo con memoria suficiente, sujeta a verificacion.
- Opciones de despliegue: la carga esta orientada a scripts propios del repositorio `github.com/chomeed/dvd` y `huggingface_hub.snapshot_download`; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (fuera del ambito de modelos de lenguaje).
- Latencia y throughput: no disponibles; los datos se registran a 20 Hz, lo que marca el requisito de control en tiempo real del entorno.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion disponible. Otros paquetes de tareas del mismo articulo se listan en la coleccion de Hugging Face del autor (`https://huggingface.co/collections/chomeed/dvd-6acf4093c7708d288bf0c223`), pero se desconocen sus parametros, licencias y resultados.

## Limitaciones y advertencias

- Sesgos: no disponibles; los datos son teleoperados en simulacion (MimicGen), por lo que la transferencia a robot fisico no se confirma.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero existe riesgo de acumulacion de error en las predicciones del modelo de dinamica a 8 pasos y de deriva en la politica refinada.
- Dependencias externas no incluidas en el repositorio: los encoders DINOv2-S/14 y CLIP ViT-B/16 congelados y el modelo base RoboMeter-4B deben descargarse de sus publicaciones originales; tampoco se incluyen replay buffers ni checkpoints intermedios.
- Licencia: no disponible; no se confirm conforme, por lo que no se puede asumir uso comercial hasta verificar la licencia en el repositorio de codigo o el articulo.
- Perdida de informacion deliberada en el etiquetado: la variante `failure_cut` descarta los tramos de episodios fallidos posteriores al punto irreversible, lo que reduce la senal de fallo explicita.
- Carga Robinson: un directorio RoboMeter pesa ~9,4 GB porque duplica el modelo fusionado junto al adaptador LoRA; el repositorio completo ocupa 24,7 GB.
- Verificar la correspondencia entre ficheros y metodos antes de reproducir: solo `wm_dinov2s14_ph_conv_168k_cont168k` se usa en las configuraciones de los resultados principales; `wm_dinov2s14_ph_conv_168k` no lo carga ningun experimento del articulo.
- Se desconoce el dtype y la precision numerica recomendada de los pesos; conviene comprobar si los checkpoints se publicaron en bфальш16/bf16 o fp32.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/chomeed/mimicgen_threading_d0
- Codigo del proyecto DVD: https://github.com/chomeed/dvd
- Coleccion DVD con el resto de tareas: https://huggingface.co/collections/chomeed/dvd-6acf4093c7708d288bf0c223
