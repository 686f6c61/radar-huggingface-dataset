# hanbin5/lewm-acwm-phys

## Resumen

LeWM para ACWM-Phys es un conjunto de checkpoints de un modelo de mundo (world model) basado en la arquitectura JEPA, entrenado por el usuario hanbin5 a partir del código de LeWM (lucas-maes/le-wm). El modelo aprende representaciones latentes de la dinamica de cuatro entornos fisicos del conjunto de datos ACWM-Phys: Cloth Move, Push Sand, Stack Cube y Pour Water. No es un modelo de lenguaje ni un modelo generativo de texto: es un modelo de prediccion de estados futuros a partir de pixeles, pensado para investigacion en aprendizaje de dinamicas visuales.

Cada entorno se entreno por separado con la configuracion por defecto de LeWM (18,0 millones de parametros), a partir de fotogramas de 224 px, con frameskip 5, historial de 3 fotogramas y tamano de lote 128, usando la semilla 3072. El repositorio ocupa 5,5 GB e incluye pesos en formato PyTorch (`.pt`), configuraciones, logs de entrenamiento y resultados de evaluacion en distribucion y fuera de distribucion.

Su relevancia es acotada y experimental: se trata de un artefacto de investigacion reproducible (checkpoints intermedios, scripts de evaluacion y comparacion con DINO-WM documentada en una rama del repositorio de codigo), no de un modelo listo para produccion. El propio autor advierte de un fallo conocido en el entorno Stack Cube, donde la representacion latente deja de cambiar entre las epocas 44 y 88 y las posiciones del cubo no pueden leerse del modelo final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA (modelo de mundo con representaciones latentes), implementacion LeWM |
| Parametros totales | 18,0 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; historial de 3 fotogramas con frameskip 5 |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch) |
| Idiomas soportados | no aplica (modelo visual, no linguistico) |
| Licencia | no disponible en el repositorio; el codigo LeWM es MIT y el dataset ACWM-Phys es CC BY 4.0 |
| Formato de pesos | `.pt` (PyTorch), un fichero `weights_epoch_<n>.pt` por epoca y `config.json` por ejecucion |

## Arquitectura y entrenamiento

LeWM es un modelo de mundo basado en JEPA: codifica fotogramas en un espacio latente y aprende a predecir la evolucion de esas representaciones, en lugar de reconstruir pixeles. El modelo tiene 18,0 millones de parametros y trabaja sobre fotogramas de 224 px con frameskip 5 e historial de 3 fotogramas, es decir, predice el estado latente a partir de una ventana corta de observaciones visuales.

El entrenamiento se realizo desde pixeles sobre la particion de entrenamiento en distribucion de cuatro entornos de ACWM-Phys, con una unica semilla (3072) por entorno y lotes de 128. El numero de pasos ronda los 64.000 en los cuatro casos: 64.600 para Cloth Move (epoca final 100), 64.860 para Push Sand (epoca 115), 64.575 para Stack Cube (epoca 175) y 63.888 para Pour Water (epoca 33). Se conservan checkpoints intermedios de cada ejecucion, lo que permite analizar la evolucion del aprendizaje. No se documentan en la informacion disponible detalles sobre composicion exacta del dataset, uso de RLHF/DPO ni innovaciones adicionales como decodificacion especulativa.

## Capacidades

- Prediccion de dinamicas visuales en espacio latente para cuatro entornos fisicos: Cloth Move, Push Sand, Stack Cube y Pour Water.
- Codificacion de fotogramas en representaciones latentes (embeddings) sobre las que se puede entrenar una sonda (probe) para leer magnitudes fisicas, como la cantidad de objeto en los fotogramas reales.
- Evaluacion en distribucion y fuera de distribucion mediante los ficheros `eval_<env>.json` y `eval_<env>.npz`, que incluyen embeddings por fotograma, embeddings predichos y lecturas de sonda.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Investigacion en modelos de mundo: servir como linea base reproducible para comparar LeWM con DINO-WM en tareas de prediccion de dinamicas fisicas, usando los checkpoints y la rama de codigo documentada.
- Estudio de representaciones latentes: analizar como evoluciona el embedding a lo largo de las epocas con los checkpoints intermedios guardados (por ejemplo, 10, 25, 50 y 75 en Cloth Move) para detectar colapso o estancamiento de la representacion.
- Manipulacion de tejidos simulada: el checkpoint de Cloth Move permite evaluar la prediccion de deformaciones de tela en entornos de robotica blanda, con la ventaja de partir de un modelo ya entrenado sobre pixeles.
- Simulacion de medios granulares: el checkpoint de Push Sand es util para estudiar la prediccion de desplazamientos de arena en tareas de empuje, un caso relevante en robotica de manipulacion de materiales deformables.
- Apilado de objetos: el checkpoint de Stack Cube sirve para investigar prediccion de estados en tareas de ensamblaje, aunque con la advertencia de que el modelo final no codifica las posiciones del cubo.
- Vertido de liquidos: el checkpoint de Pour Water permite estudiar la prediccion de dinamicas de fluidos en simulacion visual, un escenario clasico en benchmarks de fisica intuitiva.
- Reproduccion de experimentos: los logs de entrenamiento, conversion de datos y pruebas de velocidad incluidos en el repositorio permiten replicar el pipeline completo con la semilla y configuracion documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye evaluaciones propias (`eval_<env>.json` y `.npz`) sobre episodios de test en distribucion y fuera de distribucion, pero no se proporcionan cifras agregadas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 18,0 M de parametros el modelo es muy pequeno y cabe holgadamente en cualquier GPU consumer moderna, aunque no se documentan medidas.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU con suficiente memoria para lotes de fotogramas de 224 px seria suficiente; no se especifican modelos concretos.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de 18,0 M de parametros, aunque no hay confirmacion en la documentacion.
- Opciones de despliegue: el flujo documentado usa `hf download` para descargar los checkpoints y el script `acwm/eval_acwm.py` de la rama `hanbin5/acwm-phys` para evaluar. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El repositorio incluye logs de pruebas de velocidad en `out/`, pero no se recogen cifras en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LeWM ACWM-Phys (este) | 18,0 M | Historial de 3 fotogramas, 224 px | Modelo de mundo JEPA en 4 entornos | no disponible (codigo MIT, dataset CC BY 4.0) | Hugging Face, 0 descargas |
| DINO-WM | no disponible | no disponible | Modelo de mundo visual | no disponible | Referenciado en la rama de codigo como comparacion |
| LeWM original (lucas-maes/le-wm) | 18,0 M (config por defecto) | Configurable | Modelo de mundo JEPA | MIT (codigo) | GitHub |

La comparacion cuantitativa con DINO-WM se documenta en la rama `hanbin5/acwm-phys` del repositorio `jongmin-s-multicore/le-wm`, pero las cifras no se recogen en la informacion disponible.

## Limitaciones y advertencias

- Fallo conocido en Stack Cube: el embedding deja de cambiar dentro de un episodio entre las epocas 44 y 88, y el modelo final no permite leer las posiciones del cubo. El autor lo documenta en el README de la rama.
- `latest.pt` no es el modelo final, sino la ultima copia de seguridad durante el entrenamiento; usar los ficheros `weights_epoch_<n>.pt` indicados como finales.
- Entrenamiento con una sola semilla (3072) por entorno, sin repetibilidad estadistica documentada.
- Modelo de investigacion sin pipeline definido, sin licencia declarada en el repositorio y con 0 descargas y 0 likes, lo que implica ausencia de validacion por la comunidad.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni agentes; cualquier uso fuera de prediccion visual requeriria trabajo adicional.
- Riesgo de sobreajuste a la particion en distribucion de ACWM-Phys; el rendimiento fuera de distribucion debe consultarse en los ficheros de evaluacion incluidos.
- Restricciones de licencia para uso comercial: no disponibles; debe verificarse la licencia del repositorio y respetarse la CC BY 4.0 del dataset ACWM-Phys y la MIT del codigo LeWM.

## Enlaces

- Repositorio del modelo: https://huggingface.co/hanbin5/lewm-acwm-phys
- Dataset ACWM-Phys: https://huggingface.co/datasets/t1an/ACWM-Phys
- Codigo LeWM original: https://github.com/lucas-maes/le-wm
- Rama con codigo, ajustes y resultados: https://github.com/jongmin-s-multicore/le-wm/tree/hanbin5/acwm-phys
