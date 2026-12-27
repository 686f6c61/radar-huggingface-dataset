# chomeed/dvd

## Resumen

DVD (Dynamics–Value Decomposition) es un conjunto de modelos y pesos asociados al articulo *Online Robot Policy Refinement via Dynamics–Value Decomposition*, presentado en ICLR 2027 y publicado por el usuario chomeed en Hugging Face. El metodo refina una politica de imitacion congelada mediante aprendizaje por refuerzo en linea (online RL): en lugar de utilizar una funcion Q, puntua un bloque de acciones (action chunk) prediciendo el siguiente estado latente con un modelo de dinamica y evaluando dicho estado con un modelo de valor.

El repositorio no contiene un unico modelo, sino un paquete por tarea simulada con cinco componentes: politica base congelada (un DiT multi-tarea de flow matching que propone chunks de 8 acciones), modelo de dinamica (Transformer sobre caracteristicas congeladas de DINOv2-S/14 de dos camaras, que predice 8 pasos hacia delante), RoboMeter-4B ajustado con LoRA para etiquetar progreso de tarea, modelo de valor (ensemble de 3 redes con lectura por atencion de 4 queries por camara) y politicas refinadas tras el RL en linea.

Su relevancia radica en que demuestra un esquema de refinamiento de politicas roboticas con RL en linea sin necesidad de una funcion Q explicita, con resultados en tareas de manipulacion de MimicGen (Square-D0/D1, Threading-D0, HammerCleanup-D1) y ManiSkill3 (LiftPegUpright). El repositorio ocupa 86,5 GB y esta etiquetado como `robotics` y `reinforcement-learning`, con pipeline `reinforcement-learning`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete de varios modelos: politica base DiT multi-tarea de flow matching; modelo de dinamica Transformer sobre features de DINOv2-S/14; RoboMeter-4B con LoRA; modelo de valor en ensemble de 3 redes con atencion de 4 queries por camara |
| Parametros totales | no disponible (el RoboMeter se cita como RoboMeter-4B; el resto de componentes no publica recuento de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se predice un horizonte de 8 pasos de accion y 8 pasos de estado latente) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors y .pt; politica base en carpeta `pretrained_model` de LeRobot; RoboMeter en adaptador LoRA y modelo fusionado; politicas refinadas en .pt (DICE-RL) y .zip mas `_svg.pt` (DSRL) |

## Arquitectura y entrenamiento

El componente central del metodo es la descomposicion dinamica-valor. La politica base es un DiT multi-tarea de flow matching congelado, entrenado por imitacion sobre las demostraciones de cada tarea, que propone chunks de 8 acciones. El modelo de dinamica es un Transformer que opera sobre caracteristicas congeladas de DINOv2-S/14 de dos camaras y predice las caracteristicas y la propiocepcion 8 pasos hacia delante dada la accion propuesta. El modelo de valor es un ensemble de 3 redes con una lectura por atencion de 4 queries por camara, inicializado con etiquetas de progreso de tarea generadas por RoboMeter-4B (ajustado con LoRA durante 1.000 pasos) o, en la ablacion, con retornos Monte Carlo de rollouts offline.

El entrenamiento de la politica base varia por tarea: 40k pasos en Square-D0, 45k en Square-D1, 55k en Threading-D0, 35k en HammerCleanup-D1 y 10k en LiftPegUpright. Las politicas refinadas se obtienen con dos esquemas de RL en linea, DICE-RL y DSRL, y en MimicGen se conservan checkpoints a 600k pasos de entorno para las semillas 43 y 44, y a 1M de pasos para la semilla 45. El repositorio no detalla el numero de tokens de entrenamiento ni la composicion del dataset, al tratarse de datos de robótica simulada y no de corpus textuales.

## Capacidades

- Generacion de politicas de control robotico en tareas simuladas de manipulacion: Square-D0, Square-D1, Threading-D0, HammerCleanup-D1 (MimicGen) y LiftPegUpright (ManiSkill3).
- Prediccion de estados latentes a 8 pasos mediante el modelo de dinamica sobre caracteristicas visuales de DINOv2-S/14 y propiocepcion.
- Evaluacion de chunks de accion con un modelo de valor en ensemble de 3 redes.
- Etiquetado de progreso de tarea en fotogramas de rollout mediante RoboMeter-4B ajustado con LoRA.
- Refinamiento de politicas de imitacion congeladas mediante RL en linea (DICE-RL y DSRL) sin funcion Q.
- Compatibilidad con el formato `pretrained_model` de LeRobot para la politica base.
- No consta soporte de tool calling, agentes textuales, capacidades multilingues ni vision-a-texto general; el pipeline declarado es de reinforcement learning con fines de robotica.

## Casos de uso

- Refinamiento de politicas en simulacion de manipulacion: cargar la politica base congelada de una tarea (por ejemplo `mimicgen/square_d0/base_policy`) y entrenar en linea con DICE-RL o DSRL usando el modelo de dinamica y el de valor del repositorio, aprovechando que los checkpoints refinados y sus `config.json` permiten reproducir los resultados del articulo.
- Investigacion en aprendizaje por refuerzo sin funcion Q: usar la descomposicion dinamica-valor como alternativa a baselines Direct-Q (DICE-RL+Q, DSRL+Q), comparando con los checkpoints disponibles en `refined_policies/`.
- Benchmarking de modelos de valor para robotica: entrenar y evaluar variantes `robometer_progress`, `robometer_progress_failure_cut` y `mc_return` sobre los mismos rollouts para estudiar el efecto de la inicializacion del valor.
- Estudio de etiquetado de progreso de tarea: reutilizar RoboMeter-4B con LoRA (adaptador y modelo fusionado, unos 9,4 GB por carpeta) para anotar fotogramas de rollout con progreso y recortar episodios fallidos (`failure_cut` frente a `full_episodes`).
- Prediccion de dinamica visual para planificacion: usar `dino_wm/` para evaluar acciones candidatas prediciendo caracteristicas y propiocepcion 8 pasos adelante, como base para planificadores de horizonte corto.
- Evaluacion reproducible en ManiSkill3: emplear la tarea LiftPegUpright (2 politicas refinadas, checkpoint a 600k pasos de la semilla 43) como caso de validacion ligero dentro de un entorno distinto de MimicGen.
- Descarga selectiva para experimentos acotados: usar `snapshot_download` con patrones como `mimicgen/threading_d0/dino_wm/*` para evitar los 86,5 GB completos del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita el articulo *Online Robot Policy Refinement via Dynamics–Value Decomposition* (ICLR 2027) y describe que las configuraciones de las politicas refinadas corresponden a los resultados principales del articulo, pero no incluye cifras de exito, retorno ni comparativas numericas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia de tamano, el repositorio completo ocupa 86,5 GB; cada carpeta de RoboMeter ronda 9,4 GB por contener el adaptador LoRA y el modelo fusionado de RoboMeter-4B; las tareas individuales ocupan entre 11,0 GB (LiftPegUpright) y 23,6 GB (Square-D1 y Threading-D0).
- GPU recomendadas: no disponible. El componente mas pesado documentado es RoboMeter-4B (4.000 millones de parametros) mas la politica base DiT y el modelo de dinamica; se requiere una GPU con memoria suficiente para cargar RoboMeter-4B, aunque la model card no especifica modelos concretos.
- Encaje en GPU de consumo: no disponible; no se indica si cabe en tarjetas como RTX 4090.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, TGI, llama.cpp, Ollama). El repositorio usa el formato `pretrained_model` de LeRobot para la politica base, ficheros `.pt` y `.json` de configuracion para dinamica y valor, y directorios con `config.json` por ejecucion para las politicas refinadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DVD (chomeed/dvd) | Refinamiento de politicas roboticas con RL en linea | RoboMeter-4B mas politica DiT y modelos de dinamica/valor sin recuento publicado | Chunks de 8 acciones, prediccion de 8 pasos | no disponible | Hugging Face, 86,5 GB, 0 descargas |
| Direct-Q (DICE-RL+Q, DSRL+Q) | Baseline del mismo articulo | Usa solo la politica base | Mismo horizonte de 8 acciones | no disponible | Checkpoints incluidos en `refined_policies/` con evaluador `q` |
| DICE-RL y DSRL con DVD | Metodos de refinamiento evaluados | Igual que DVD | Igual que DVD | no disponible | Incluidos en `refined_policies/` con evaluador `dvd` |

No se dispone de datos de otros modelos comparables fuera del propio articulo en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica permiso de uso comercial ni condiciones de redistribucion, por lo que no debe asumirse uso comercial sin consultar al autor.
- No incluye los modelos de las dos tareas del mundo real (Peg Insertion y USB Hub Insertion), ni datasets, replay buffers ni artefactos intermedios.
- Cobertura incompleta de LiftPegUpright: solo esta DICE-RL, semilla 43, a 600k pasos; el resto de ejecuciones se entrenaron en otro cluster y no estan en el repositorio.
- En MimicGen, las semillas 43 y 44 corresponden a 600k pasos de entorno y la semilla 45 solo conserva el checkpoint de 1M pasos, lo que limita comparaciones a igual presupuesto de pasos.
- El repositorio pesa 86,5 GB y mezcla multiples formatos (.pt, .zip, safetensors, carpetas LeRobot); es necesario descargar por patrones para evitar descargas completas.
- Los modelos estan entrenados para tareas simuladas concretas; no hay evidencia en la informacion disponible de generalizacion fuera de esas tareas ni de robustez en entorno real.
- Riesgo de alucinacion no aplica en el sentido textual, pero si existe riesgo de predicciones de dinamica o valor poco fiables fuera de la distribucion de los rollouts de entrenamiento; no se documentan analisis de sesgo.
- El pipeline declarado es `reinforcement-learning`, no de generacion de texto; no debe esperarse comportamiento de modelo de lenguaje generalista ni soporte multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/chomeed/dvd
- Articulo citado: *Online Robot Policy Refinement via Dynamics–Value Decomposition*, ICLR 2027 (no se proporciona URL en la informacion disponible)
