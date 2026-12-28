# Dexverse-CSI/DexJoCo-X_combined_Joint_pi05_full

## Resumen

DexJoCo-X_combined_Joint_pi05_full es un checkpoint de politica robotica publicado por Dexverse-CSI, orientado a manipulacion diestra (dexterous manipulation) y control multi-embodiment. El modelo sigue el paradigma pi0.5 y se entrena como una unica politica conjunta para tareas de brazo unico y bimanuales del entorno DexJoCo-X, cubriendo las 42 celdas de tarea y mano (21 de un brazo y 21 bimanuales) durante 40 000 pasos de entrenamiento.

Con 3 616 757 520 parametros y un repositorio de 14,5 GB en formato safetensors, el checkpoint se distribuye como `pretrained_model` compatible con LeRobot, junto con `settings.json`, `CONVENTION.md` y un fichero `eval/metrics.json` con resultados por celda. Es relevante porque propone una politica compartida entre morfologias en lugar de un modelo por tarea y por configuracion de mano.

Los resultados reportados en la model card son 611/1050 episodios exitosos (58,2 %) en tareas de brazo unico y 304/1050 (29,0 %) en bimanuales, evaluados con 50 episodios por celda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (politica robotica; detalles internos no disponibles) |
| Parametros totales | 3 616 757 520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision no especificada) |
| Idiomas soportados | no aplica / no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

El modelo deriva de la familia pi0.5 aplicada a control robotico, con salida en espacio articular conjunto ("joint space") en lugar de espacio de mano especifico. La model card indica explicitamente "hand space: none (joint space)", lo que implica que la politica predice acciones articulares sin una abstraccion de mano particular.

El entrenamiento cubre las 42 celdas de (tarea, mano) del benchmark DexJoCo-X, combinando 21 celdas de brazo unico y 21 bimanuales en un unico checkpoint durante 40 000 pasos. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales concretas.

## Capacidades

- Generacion de acciones de control para manipulacion diestra en espacio articular.
- Politica unica conjunta para entornos de un solo brazo y bimanuales (cross-embodiment).
- Ejecucion de tareas del benchmark DexJoCo-X (42 celdas tarea-mano).
- Compatibilidad de inferencia con el flujo LeRobot (`pretrained_model`).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (modelo de control robotico).
- Capacidades multilingues: no aplican.
- Capacidades especiales adicionales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Evaluacion de referencia interna: reproducir la tabla principal del benchmark DexJoCo-X (611/1050 en brazo unico y 304/1050 en bimanual) para validar pipelines de simulacion y metricas por celda a partir de `eval/metrics.json`.
- Politica unica multi-morfologia en simulacion: desplegar una sola politica para las 21 configuraciones de brazo unico sin reentrenar por tarea, reduciendo el numero de checkpoints a mantener.
- Investigacion en cross-embodiment: usar el checkpoint como baseline frente a politicas especializadas por mano, dado que el modelo no impone espacio de mano.
- Transferencia a tareas bimanuales en investigacion: partir de los resultados parciales (29,0 %) para medir la brecha entre control unimanual y bimanual en el mismo modelo.
- Fine-tuning de manipulacion diestra: servir como inicializacion para tareas especificas en espacio articular cuando el entorno de destino comparte la convencion descrita en `CONVENTION.md`.
- Integracion en entornos de investigacion con LeRobot: cargar el `pretrained_model` junto con `settings.json` para ejecutar rollouts de evaluacion dentro del ecosistema LeRobot.

## Benchmarks y rendimiento

| Tarea | Exitos / episodios | Tasa de exito |
|---|---|---|
| Brazo unico (21 celdas) | 611/1050 | 58,2 % |
| Bimanual (21 celdas) | 304/1050 | 29,0 % |

Evaluacion con 50 episodios por celda, segun la model card. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; no son aplicables a un modelo de control robotico.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia de calculo a partir del numero de parametros, un checkpoint de 3,62 P en fp16 requiere aproximadamente 7,2 GB solo de pesos; en fp32, unos 14,5 GB (coincide con el tamano del repositorio). La memoria adicional de inferencia depende del estado de entorno y de la precision, no especificados.
- GPU recomendadas: no disponible. Por tamano de pesos, una GPU consumer con 16 GB o mas seria viable en fp16, pero no se confirma en la documentacion.
- Cabe en consumer GPU: probable segun el calculo de pesos en fp16, sin confirmacion oficial.
- Opciones de despliegue: LeRobot (`pretrained_model`); otras (vLLM, llama.cpp, Ollama, TGI) no disponibles para este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexJoCo-X_combined_Joint_pi05_full | 3,62 P | no disponible | 58,2 % (unimanual), 29,0 % (bimanual) | no disponible | Hugging Face (Dexverse-CSI) |
| Alternativas comparables (DexJoCo-X con espacio de mano u otras variantes de pi0.5) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de otros resultados de la tabla principal Dex-Dex que permitan una comparativa numerica fiable. Tampoco se indican otros modelos comparables por nombre, parametros o contexto.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribucion.
- Rendimiento bimanual notablemente inferior al unimanual (29,0 % frente a 58,2 %), con 21 celdas bimanuales donde solo 304 de 1050 episodios tuvieron exito.
- Evaluacion limitada a 50 episodios por celda y al entorno DexJoCo-X; no se documentan pruebas fuera de dominio ni en robots reales.
- No se especifican sesgos, datos de entrenamiento ni composicion del dataset, por lo que no se puede evaluar la cobertura de morfologias no vistas.
- Repositorio recien creado (0 descargas, 0 likes en los metadatos del Hub) y sin documentacion completa de la arquitectura ni de la precision de los pesos.
- Al ser una politica en espacio articular, la portabilidad a otra configuracion de robot depende de la convencion descrita en `CONVENTION.md` y puede requerir recalibracion.
- Sin garantias de seguridad para despliegue fisico: no hay documentacion sobre limites de seguridad, paradas de emergencia ni verificacion en hardware real.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_combined_Joint_pi05_full
- No se han encontrado en la informacion disponible otros enlaces (papers, blogs, repositorios o demos).
