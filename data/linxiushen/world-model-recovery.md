# Linxiushen/world-model-recovery

## Resumen

World Model Recovery es una coleccion de cinco adaptadores LoRA de rango 4 publicados por el usuario Linxiushen para experimentos reproducibles de control basado en modelo sobre la tarea PushT (empuje de objetos en 2D). Los adaptadores modifican el predictor de transiciones condicionado por accion del modelo DINO-WM oficial, manteniendo congelado el codificador visual DINOv2. No se distribuye ningun checkpoint base, codificador, decodificador ni modelo completo fusionado: solo las matrices residuales LoRA y metadatos.

El objetivo es la reproducibilidad en investigacion de modelos del mundo para IA encarnada (embodied AI) y robotica. Cada adaptador tiene 235.392 parametros entrenables y el repositorio ocupa 0,0 GB. El autor declara explicitamente que se trata de una vista previa de investigacion: el adaptador v1 seed 0 sigue siendo la referencia por defecto, y el candidato v2-motion, aunque muestra estimaciones puntuales positivas de control, presenta intervalos de confianza pareados que incluyen el cero en todas las condiciones evaluadas.

La relevancia actual es metodologica: el repositorio documenta resultados negativos y limitaciones con transparencia (episodios fallidos, semillas descartadas, correcciones de protocolo), algo poco habitual en publicaciones de modelos. No es un modelo generativo de lenguaje ni un modelo multimodal de proposito general, sino un artefacto de investigacion acotado a simulacion 2D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA de rango 4 sobre el predictor de transiciones de DINO-WM (encoder visual DINOv2 congelado) |
| Parametros totales | 235.392 parametros entrenables por adaptador (no incluye el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en formato PyTorch nativo) |
| Idiomas soportados | en, zh |
| Licencia | cc-by-4.0 |
| Formato de pesos | .pt (PyTorch, ruta weights-only); no es checkpoint Transformers ni PEFT AutoModel |

## Arquitectura y entrenamiento

Cada adaptador es una matriz residual LoRA de rango 4 que se fusiona en memoria sobre el predictor de transiciones accion-condicionado de DINO-WM, con el encoder DINOv2 congelado. El repositorio incluye cinco ficheros: tres semillas v1 (seed 0, 1 y 2) entrenadas con objetivo de un solo paso durante 500 actualizaciones, un adaptador v2-seed0 con objetivo autorregresivo de dos pasos (500 actualizaciones, seleccionado en la 450) y un candidato v2-motion-seed0 entrenado 250 actualizaciones adicionales a partir del anterior, con un presupuesto total de 750 actualizaciones y un linaje de parametros seleccionado de 450+250=700.

La perdida del candidato motion combina, con igual peso en cada paso futuro, MSE visual global y MSE sobre los 32 parches con mayor movimiento, mas MSE propioceptivo con peso 10/384; los dos pasos futuros tienen el mismo peso y el segundo pronostico es autorregresivo sin objetivo docente para ese paso. El autor advierte que el presupuesto de entrenamiento del candidato motion no es equivalente al de v1 (500 actualizaciones), lo que impide una comparacion limpia. La carga verifica la identidad del modelo base mediante SHA256 y valida claves y formas de los tensores; el manifiesto `adapter-manifest.json` contiene los hashes exactos.

## Capacidades

- Prediccion de consecuencias de acciones en el entorno simulado PushT a partir de un objetivo en imagen.
- Planificacion y replanificacion basada en modelo (CEM con horizonte 2, 16 candidatos y 2 iteraciones, maximo 75 micropasos).
- Adaptacion ligera sobre un modelo del mundo preentrenado sin reentrenar el encoder visual.
- Evaluacion en tres condiciones: limpia, con desplazamiento de bloque y con desplazamiento de camara.
- Reproducibilidad verificable mediante hashes SHA256 y guia de reproduccion.
- Soporte de ejecucion en Apple MPS y CPU (CUDA no ha sido evaluado en este proyecto).
- Idiomas de documentacion: ingles y chino.

## Casos de uso

- Investigacion en modelos del mundo para robotica: permite reproducir experimentos de control basado en modelo sobre PushT sin reentrenar desde cero, partiendo de DINO-WM y aplicando el adaptador verificado.
- Estudio de adaptacion de bajo rango: sirve como referencia metodologica para evaluar si un LoRA de 235.392 parametros aporta mejoras medibles sobre un predictor congelado, con intervalos de confianza pareados.
- Docencia y formacion en IA encarnada: el flujo de carga, validacion de hashes y fusion en memoria es un ejemplo completo de integracion reproducible.
- Auditoria de resultados negativos: el repositorio documenta un caso de promocion fallida y permite estudiar como se reportan intervalos que incluyen el cero.
- Desarrollo de pipelines de evaluacion: las 174 episodios con 29 tareas y tres condiciones sirven como banco de pruebas para planificadores CEM.
- Replica de experimentos de robustez: las condiciones de desplazamiento de bloque y camara permiten medir degradacion del control ante perturbaciones visuales.

## Benchmarks y rendimiento

| Condicion | v1 seed 0 | Candidato motion | Diferencia (IC 95% pareado) |
|---|---:|---:|---:|
| Limpia | 16/29 | 18/29 | +6,90 pp, [-6,90, +20,69] |
| Desplazamiento de bloque | 6/29 | 6/29 | 0,00 pp, [-10,34, +10,34] |
| Desplazamiento de camara | 14/29 | 15/29 | +3,45 pp, [-10,34, +17,24] |

Los 174 episodios usan las mismas 29 tareas, tres condiciones y presupuestos de planificacion para ambos modelos. En la prueba abierta independiente, con historias iniciales identicas y acciones futuras de referencia, la perdida agregada de dos pasos pasa de 0,1769825 a 0,1768949 (0,0495% inferior), y los siete intervalos pareados de pronostico incluyen el cero. La compuerta de promocion del desarrollo tambien fallo. No se aplico correccion por comparaciones multiples y v2 usa una sola semilla de adaptacion, por lo que los intervalos bootstrap por tarea no cuantifican la incertidumbre sobre semillas de entrenamiento.

## Requisitos de hardware

- El repositorio no incluye pesos del modelo base: la primera configuracion descarga mas de 1 GB desde los hosts originales de DINO-WM y DINOv2.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible; el proyecto solo documenta soporte para Apple MPS y CPU, y declara que CUDA no ha sido evaluado.
- Compatibilidad con GPU de consumo: no confirmada para este proyecto.
- Opciones de despliegue: ejecucion mediante el runner del proyecto con Python 3.12 y `uv sync --frozen`; no compatible con vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| World Model Recovery (este) | 235.392 por adaptador | No disponible | Adaptacion LoRA sobre DINO-WM para PushT | cc-by-4.0 | Hugging Face, requiere base DINO-WM |
| DINO-WM oficial | No disponible | No disponible | Modelo del mundo visual accion-condicionado | No disponible en la informacion | GitHub del autor original |
| DINOv2 | No disponible | No disponible | Encoder visual autosupervisado | No disponible en la informacion | GitHub de Meta Research |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Vista previa de investigacion: el autor declara que no hay evidencia de mejora estable; el candidato v2-motion no supera la compuerta de promocion y todos los intervalos pareados incluyen el cero.
- Presupuesto de entrenamiento no comparable: el candidato motion usa 750 actualizaciones frente a las 500 de v1, lo que impide atribuir diferencias al diseno del adaptador.
- Una sola semilla de adaptacion en v2: la incertidumbre sobre semillas de entrenamiento no esta cuantificada.
- Sin correccion por multiplicidad en las comparaciones estadisticas.
- Dominio muy restringido: solo simulacion 2D PushT; no hay evidencia de transferencia a robotica real ni a otras tareas.
- No incluye checkpoint base, encoder, decodificador ni modelo fusionado; el usuario debe descargar mas de 1 GB de dependencias externas.
- CUDA no evaluado: el rendimiento en GPU NVIDIA es desconocido.
- Incidencias de protocolo documentadas: la semilla 20021 fallo la busqueda de generacion de tareas y se retuvieron 29 tareas tras una enmienda explicita; la semilla 20013 de desplazamiento de bloque quedo recortada por un limite a 0,193394475 pixeles en lugar de los 35 solicitados.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero el modelo del mundo puede producir pronosticos visuales incorrectos sin senal de calibracion.
- Licencia cc-by-4.0: permite uso comercial con atribucion, pero el modelo base DINO-WM y DINOv2 tienen sus propias licencias que deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/Linxiushen/world-model-recovery
- Codigo y reproduccion: https://github.com/Linxiushen/world-model-recovery
- Demo interactiva: https://huggingface.co/spaces/Linxiushen/world-model-recovery-demo
- Resultados completos v2: https://github.com/Linxiushen/world-model-recovery/blob/main/V2_RESULTS.md
- Guia de reproduccion: https://github.com/Linxiushen/world-model-recovery/blob/main/docs/REPRODUCING.md
- DINO-WM oficial: https://github.com/gaoyuezhou/dino_wm
- DINOv2: https://github.com/facebookresearch/dinov2
- Paper de referencia: arXiv:2411.04983
