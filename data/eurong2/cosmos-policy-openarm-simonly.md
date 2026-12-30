# Eurong2/cosmos-policy-openarm-simonly

## Resumen
Cosmos Policy (Predict2.5-2B) for OpenArm es un modelo de politica robotica (visuomotor policy) obtenido al afinar Cosmos-Predict2.5-2B de NVIDIA para el robot bimanual OpenArm. Lo desarrolla el usuario Eurong2 y se publica en Hugging Face el 27 de diciembre de 2026, con una actualizacion el 28 de diciembre de 2026. El problema que aborda es la generacion de comandos articulares de 28 dimensiones a 20 Hz a partir de observaciones visuales y del estado articular, emitiendo chunks de accion de 32 pasos.

El modelo se ha entrenado unicamente con datos de simulacion: 7.412 episodios de pick-and-place (fichero `openarm_index/oa_v5sq20.json` del dataset `Eurong2/rldx2-openarm-simonly`), con lote de 100 y 40.000 iteraciones finales. La entrada combina RGB, un render del robot, el estado articular y una instruccion textual codificada con Cosmos-Reason1. El repositorio ocupa 16,9 GB e incluye tres checkpoints servibles (`serve/` en 40k pasos, `serve_render_only_5k/` y `serve_rgb_and_render_5k/` en 5k pasos) y los ficheros de entrenamiento originales.

Su relevancia es acotada y experimental: el propio autor advierte de que ninguna version se ha evaluado en bucle cerrado, ni en simulacion ni en el robot fisico. Se trata, por tanto, de un artefacto de investigacion para reproducir el pipeline de entrenamiento y servicio, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmos-Predict2.5-2B (modelo de difusion para mundo/acciones de NVIDIA) adaptado como politica visuomotora; atencion con enmascarado selectivo de RGB en la variante render-only |
| Parametros totales | 2B (base Cosmos-Predict2.5-2B); el numero exacto de parametros del checkpoint afinado no esta desglosado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (chunk de accion de 32 pasos a 20 Hz; la ventana de observacion no se especifica) |
| Tipos de cuantizacion | no disponible (solo se distribuye `model.pt` en precision de entrenamiento) |
| Idiomas soportados | no disponible (las instrucciones se codifican con Cosmos-Reason1; la tabla `text_table_v5sq20.pt` contiene las instrucciones del dataset) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `model.pt` por checkpoint, mas checkpoints DCP originales (`iter_000040000/model/`) y `stats.json` por carpeta; VAE externo `tokenizer.pth` de `nvidia/Cosmos-Predict2.5-2B` |

## Arquitectura y entrenamiento
El modelo parte de Cosmos-Predict2.5-2B, un modelo generativo de NVIDIA, y se reutiliza como politica: recibe RGB, un render del robot, el estado articular y la instruccion (incrustada con Cosmos-Reason1) y predice comandos articulares de 28 dimensiones en chunks de 32 pasos a 20 Hz, lo que equivale a 1,6 segundos de trayectoria por inferencia.

Hay dos variantes de la arquitectura segun el flag `block_action_rgb`:

- `block_action_rgb: true` (carpeta `serve_render_only_5k/`): la autoatencion impide que la accion vea el RGB actual y futuro, y tambien el estado articular y el valor. El render si lee el RGB, de modo que la posicion del objeto llega a la accion por la cadena RGB -> render -> accion. Es el experimento de ablacion del proyecto.
- `block_action_rgb: false` (carpetas `serve_rgb_and_render_5k/` y `serve/`): la accion lee directamente RGB y render.

El entrenamiento se limita a simulacion: 7.412 episodios de pick-and-place con lote 100, hasta 40.000 iteraciones en la ejecucion final (`slurm/oa_v5sq20_sim_r1cap_b100_40k`). No se uso ningun dato de robot real. Los checkpoints de 5.000 pasos existen para comparar ambas variantes al mismo numero de pasos, con la ejecucion aun en curso en la fecha de actualizacion (2026-12-28). No consta en la informacion disponible si hubo RLHF, DPO u otra fase de refinamiento por preferencias, ni el numero exacto de tokens o muestras procesadas.

Detalle tecnico importante: los checkpoints DCP originales guardan los pesos de los bloques con el sufijo `._orig_mod` (efecto de `torch.compile`). El cargador de NVIDIA no es estricto y omite los 28 bloques sin reportar error. Los `model.pt` publicados tienen los nombres limpios y la conversion la realiza `openarm_export.py`.

## Capacidades
- Generacion de comandos articulares bimanuales de 28 dimensiones a 20 Hz en chunks de 32 pasos.
- Condicionamiento multimodal de entrada: imagen RGB, render del robot y estado articular.
- Seguimiento de instrucciones en lenguaje natural incrustadas con Cosmos-Reason1 (tabla de instrucciones `serve/text_table_v5sq20.pt`).
- Control de atencion configurable (`block_action_rgb`) para aislar la contribucion del render frente al RGB en la prediccion de acciones.
- Servicio mediante un servidor propio (`openarm_server`), con flag de puerto configurable.
- Carga de `stats.json` acoplada al `model.pt` para fijar la normalizacion de acciones y el interruptor de RGB.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general o audio: el uso previsto es exclusivamente la politica robotica de pick-and-place.

## Casos de uso
- Reproduccion del pipeline de politica visuomotora en simulacion: cargar `serve/` o los checkpoints de 5k con `openarm_server` y generar chunks de 32 acciones desde observaciones sinteticas, para validar codificacion, normalizacion y servidor antes de cualquier despliegue.
- Estudio de ablacion render frente a RGB: comparar `serve_render_only_5k/` y `serve_rgb_and_render_5k/`, ambos a 5k pasos, enviando las dos imagenes al servidor, para medir el coste de bloquear el RGB en la atencion de la accion.
- Generacion offline de trayectorias para analisis: extraer predicciones de acciones sobre los 7.412 episodios simulados y estudiar la distribucion de comandos articulares o la coherencia entre pasos del chunk.
- Base para afinado especifico (fine-tuning) en tareas de manipulacion bimanual: usar los checkpoints y los `config.yaml` (`oa_v5sq20_sim_r1cap_b100_40k` y `oa_v5sq20_sim_r1cap_rgbblock_b100_40k`) como punto de partida sobre nuevos conjuntos simulados.
- Integracion en un bucle de control de simulador: el servidor expone predicciones por red; conviene ejecutar primero en un entorno simulado con limites de parada, dado que no hay evaluacion en bucle cerrado.
- Conversion y auditoria de checkpoints: aplicar `openarm_export.py` para transformar los DCP originales a `model.pt` con nombres limpios y verificar la carga de los 28 bloques, evitando el fallo silencioso del cargador de NVIDIA.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo no se ha evaluado en bucle cerrado, ni en simulacion ni sobre el robot.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El repo ocupa 16,9 GB, pero ese tamano incluye tres checkpoints, los DCP originales, configuraciones y la tabla de instrucciones, no solo los pesos servibles. Con una base de 2B parametros se esperaria un uso de VRAM de varios GB en precision de entrenamiento, pero no hay cifras publicadas.
- GPU recomendadas: no disponible. No hay datos de pruebas en A100, H100, RTX 4090 ni otros modelos.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: servidor propio `openarm_server` (modulo `cosmos_predict2._src.predict2.cosmos_policy.scripts.openarm_server`) a traves del repo `EuroMinyoung186/openarm-mine`, con `hf download` para los pesos y el VAE `tokenizer.pth` de `nvidia/Cosmos-Predict2.5-2B`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible, aunque la frecuencia nominal del control es de 20 Hz con chunks de 32 pasos.

## Comparativa con modelos similares
No disponible: la informacion proporcionada no incluye modelos comparables de la misma categoria (politicas visuomotoras para robots bimanuales) con sus parametros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos Policy OpenArm (este modelo) | 2B (base Predict2.5-2B) | no disponible | sin evaluacion en bucle cerrado | no disponible | Hugging Face y GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Ausencia total de evaluacion: ninguna variante se ha probado en bucle cerrado, ni en simulacion ni sobre el robot fisico. El autor recomienda comprobar las acciones predichas antes de mover el robot.
- Entrenamiento solo en simulacion: los 7.412 episodios de pick-and-place provienen de simulacion. Se espera una brecha de sim a real (domain gap) no medida.
- Licencia no especificada: el repo no declara licencia, por lo que no hay autorizacion explicita de uso comercial. Habria que consultar tambien la licencia de `nvidia/Cosmos-Predict2.5-2B` de la que deriva.
- Riesgo de fallo silencioso en la carga de pesos: los DCP originales omiten los 28 bloques con el cargador no estricto de NVIDIA; usar exclusivamente los `model.pt` o convertirlos con `openarm_export.py`.
- Acoplamiento entre ficheros: hay que usar siempre el `stats.json` de la misma carpeta que el `model.pt`; el servidor toma de ahi el interruptor de RGB y los pesos cargan sin error aunque no coincidan.
- Estado incompleto de los checkpoints de 5k: en la fecha de actualizacion la ejecucion seguia entrenando, por lo que esas variantes son intermedias y su rendimiento no reflecta el modelo final.
- Limitacion de tarea: el modelo esta especializado en comandos articulares de OpenArm para pick-and-place; no hay evidencia de generalizacion a otras tareas, robots u objetos.
- Idiomas e instrucciones: el soporte linguistico no esta declarado; la tabla `serve/text_table_v5sq20.pt` solo cubre las instrucciones del dataset de entrenamiento.
- Riesgo de alucinacion: no aplica como en un modelo de texto, pero si existe riesgo de trayectorias fisicamente imposibles o inseguras, por lo que se requiere validacion de acciones y limites de parada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Eurong2/cosmos-policy-openarm-simonly
- Dataset de simulacion referenciado: `Eurong2/rldx2-openarm-simonly` (fichero `openarm_index/oa_v5sq20.json`)
- Modelo base y VAE: https://huggingface.co/nvidia/Cosmos-Predict2.5-2B
- Repositorio de codigo y servidor (`OPENARM.md`): https://github.com/EuroMinyoung186/openarm-mine
- Rutas de entrenamiento dentro del repo: `slurm/oa_v5sq20_sim_r1cap_b100_40k/checkpoints/iter_000040000/model/`, `slurm/oa_v5sq20_sim_r1cap_b100_40k/config.yaml`, `slurm/oa_v5sq20_sim_r1cap_rgbblock_b100_40k/config.yaml`
