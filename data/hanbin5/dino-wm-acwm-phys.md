# hanbin5/dino-wm-acwm-phys

## Resumen

DINO-WM para ACWM-Phys es una coleccion de checkpoints de modelos del mundo (world models) basados en DINOv2, entrenados sobre cuatro entornos fisicos del conjunto de datos ACWM-Phys: Pour Water, Cloth Move, Push Sand y Stack Cube. El modelo aprende a predecir la evolucion de escenas fisicas a partir de fotogramas y acciones, lo que lo situa en el ambito de la planificacion y el control basados en modelos aprendidos, no en el de la generacion de texto.

El desarrollo corre a cargo del usuario hanbin5, sobre el codigo de DINO-WM de gaoyuezhou (licencia MIT) y con modificaciones recogidas en una rama del repositorio jongmin-s-multicore/thread0. El encoder es un DINOv2 ViT-S/14 congelado que no se distribuye en este repositorio; los checkpoints contienen el predictor, el decoder, el encoder de acciones y el encoder de propiocepcion.

La relevancia es acotada pero concreta: se trata de pesos entrenados para tareas de manipulacion fisica en entornos simulados, con variantes de historial (num_hist 1 y 3), entrenamiento prolongado (_long) y mezcla de episodios fuera de distribucion (_oodmix). El repositorio ocupa 15,9 GB y los pesos se guardan como pickles de PyTorch, no como safetensors ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model sobre encoder DINOv2 ViT-S/14 congelado, con predictor, decoder, action encoder y proprio encoder |
| Parametros totales | no disponible (el encoder ViT-S/14 no se incluye; el resto de modulos no declara recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; se usan ventanas de historial de 1 o 3 fotogramas (num_hist) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | no disponible para los checkpoints; el codigo base DINO-WM es MIT y el dataset ACWM-Phys es CC BY 4.0 |
| Formato de pesos | pickles de PyTorch (`torch.save`) con los modulos `predictor`, `decoder`, `action_encoder`, `proprio_encoder`; ficheros `model_<epoch>.pth` y `model_latest.pth` |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno de DINO-WM: un encoder visual DINOv2 ViT-S/14 congelado extrae representaciones de los fotogramas; un predictor opera sobre esas representaciones junto con un action encoder y un proprio encoder para modelar la dinamica; y un decoder reconstruye la observacion prevista. El encoder no se almacena en el repositorio, por lo que es necesario obtenerlo por separado. Los checkpoints incluyen, en las ejecuciones base, tambien los optimizadores.

El entrenamiento usa fotogramas de 224 px, frameskip 5, tamano de lote 24, tasa de aprendizaje del predictor de 5e-5 y semilla 0. Los pasos registrados oscilan entre 61.875 y 65.016 en las ejecuciones base de Cloth Move, Push Sand y Stack Cube. Las variantes `_long` continuan el entrenamiento de las base reutilizando caracteristicas DINOv2 precalculadas y entrenando solo predictor y encoders, mientras que las variantes `_oodmix` anaden episodios de `ood_test` al conjunto de entrenamiento (con reglas de reparto documentadas en `split.json`) y entrenan predictor y encoders desde pesos aleatorios. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Prediccion de dinamica fisica en entornos simulados: Pour Water, Cloth Move, Push Sand y Stack Cube.
- Modelado condicionado por acciones mediante el action encoder.
- Incorporacion de informacion propioceptiva a traves del proprio encoder.
- Soporte de historial de observaciones configurable (num_hist 1 o 3).
- Evaluacion de generalizacion fuera de distribucion mediante las variantes `_oodmix`.
- No dispone de generacion de texto, codigo, matematicas, vision general, tool calling, capacidades de agente ni soporte multilingue.

## Casos de uso

- Planificacion en entornos de manipulacion simulada: el modelo predice el efecto de secuencias de acciones sobre la escena, lo que permite seleccionar acciones por busqueda o optimizacion en tareas como verter agua o apilar cubos.
- Investigacion en model-based reinforcement learning: sirve como componente de dinamica aprendida para comparar estrategias de planificacion en los cuatro entornos de ACWM-Phys.
- Evaluacion de robustez fuera de distribucion: las variantes `_oodmix` permiten estudiar como afecta incluir episodios atipicos al entrenamiento frente a la generalizacion en episodios retenidos.
- Estudio de representaciones visuales congeladas: al usar DINOv2 ViT-S/14 fijo, facilita aislar el efecto del predictor y de los encoders de accion y propiocepcion.
- Reproduccion de experimentos: los ficheros `hydra.yaml` y `epoch_logs.jsonl` permiten replicar configuraciones y curvas de entrenamiento por entorno.
- Benchmark de world models en fisica de materiales deformables y granulares: Cloth Move y Push Sand aportan escenarios de dificultad creciente respecto a tareas rigidas como Stack Cube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 15,9 GB e incluye multiples ejecuciones y checkpoints, no un unico modelo; el consumo real depende del checkpoint cargado y del encoder DINOv2 ViT-S/14 adicional.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el uso de ViT-S/14 y fotogramas de 224 px sugiere requisitos moderados, pero no hay datos oficiales.
- Opciones de despliegue: carga mediante el codigo de la rama `hanbin5/acwm-phys` del repositorio `jongmin-s-multicore/thread0` y el script `repro/eval/eval_acwm_phys.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / historial | Entornos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINO-WM ACWM-Phys (este) | no disponible | num_hist 1 o 3 | Pour Water, Cloth Move, Push Sand, Stack Cube | no disponible | Hugging Face, 0 descargas |
| DINO-WM original (gaoyuezhou) | no disponible | no disponible | Entornos del paper original | MIT (codigo) | GitHub |
| Alternativas de world model para fisica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito muy restringido: solo cubre cuatro entornos simulados de ACWM-Phys; no es un modelo de proposito general.
- Requiere el encoder DINOv2 ViT-S/14 congelado, que no se incluye en el repositorio y debe obtenerse aparte.
- Los pesos son pickles de PyTorch; la propia model card advierte de cargarlos unicamente desde fuentes de confianza por el riesgo de ejecucion de codigo arbitrario.
- Licencia de los checkpoints no declarada: no hay autorizacion explicita para uso comercial.
- Sin datos de benchmarks, sesgos, tasas de alucinacion ni latencia; no es posible evaluar su calidad relativa sin ejecutar la evaluacion.
- Las variantes `_long` y `_oodmix` reutilizan el decoder de la ejecucion base, lo que limita su independencia respecto a esa configuracion.
- El repositorio agrupa 13 ejecuciones con varios checkpoints cada una; seleccionar el artefacto correcto es responsabilidad del usuario.
- No soporta texto, codigo ni interaccion conversacional; cualquier uso fuera de prediccion de dinamica fisica queda fuera de su diseno.

## Enlaces

- Hugging Face: https://huggingface.co/hanbin5/dino-wm-acwm-phys
- Dataset ACWM-Phys: https://huggingface.co/datasets/t1an/ACWM-Phys
- Paper ACWM-Phys: https://arxiv.org/abs/2605.08567
- Codigo base DINO-WM: https://github.com/gaoyuezhou/dino_wm
- Rama con los cambios: https://github.com/jongmin-s-multicore/thread0/tree/hanbin5/acwm-phys
