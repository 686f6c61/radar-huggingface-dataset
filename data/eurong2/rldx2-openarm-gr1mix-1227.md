# Eurong2/rldx2-openarm-gr1mix-1227

## Resumen

RLDX-2 OpenArm es un conjunto de políticas robóticas bimodales (bimanuales) derivadas de RLDX-2, un modelo de la familia RLDX-2 (release 2026-11) con backbone Cosmos3-Nano, ajustado por Eurong2 para controlar el robot OpenArm. El modelo produce comandos articulares de 28 dimensiones en trayectorias de 32 pasos a 20 Hz, a partir de imágenes RGB, un render del robot y una instrucción en lenguaje natural. No se utilizó ninguna acción de robot real durante el entrenamiento de ninguna de las dos ejecuciones: todo el aprendizaje proviene de datos simulados y de demostraciones convertidas.

El paquete incluye dos ejecuciones diferenciadas: una entrenada con 7.412 episodios simulados de OpenArm (67 %) y 3.892 demostraciones de sobremesa de RoboCasa GR1 convertidas a OpenArm y filtradas en MuJoCo (33 %); y otra que reparte 60 % simulados, 30 % GR1 y 554 episodios reales de teleoperación (10 %) empleados únicamente para predicción de vídeo, con la pérdida de acción desactivada. El entrenamiento terminó el 28 de diciembre de 2026 y ninguno de los checkpoints ha sido evaluado todavía sobre el robot físico.

Su relevancia actual reside en que muestra una aproximación de transferencia sim-to-real basada en datos de terceros y demostraciones convertidas por cinemática al espacio de articulaciones de OpenArm, además de exponer una arquitectura completa de servicio (servidor HTTP de políticas con endpoint `/act`). El repositorio ocupa 380,8 GB, lo que refleja el almacenamiento de checkpoints distribuidos (DCP) de un backbone de escala Cosmos3-Nano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion/video-prediccion sobre backbone Cosmos3-Nano, con cabeza de accion; 28-D joint commands, 32 pasos a 20 Hz |
| Parametros totales | no disponible (backbone Cosmos3-Nano; cifra exacta no publicada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (condicionado por imagen RGB + render + `caption` de tarea) |
| Tipos de cuantizacion | no disponible (pesos publicados en formato DCP, no GGUF ni safetensors) |
| Idiomas soportados | no disponible (instrucciones en ingles en el ejemplo: `Move the bottle to the container`) |
| Licencia | no disponible |
| Formato de pesos | DCP (`model/.metadata` + ficheros `__*_0.distcp`), configuracion en `config.yaml` |

## Arquitectura y entrenamiento

La política se construye sobre Cosmos3-Nano, un backbone de modelo generativo de vídeo que se adapta aquí a la predicción de acciones articulares. La salida es una secuencia de 32 pasos de 28 dimensiones a 20 Hz, es decir, 1,6 segundos de trayectoria por inferencia. La entrada combina una imagen RGB del entorno, un render del robot y una frase de tarea sin marcador de resultado. Leonor de inferencia emplea un servidor de políticas (`rj/policy_server_openarm.py`) con pasos de difusión configurables (`num_steps`, por defecto 4) y `guidance` (por defecto 3,0).

El entrenamiento se realizó durante 60.000 pasos con lote de 32, partiendo del checkpoint base Cosmos3-Nano. La ejecución principal (`oa_v5sq20gr1_oursie_rel_b32_60k`) usa 7.412 episodios simulados de OpenArm y 3.892 demostraciones de RoboCasa GR1 convertidas a OpenArm y filtradas en MuJoCo; los recuentos incluyen una parte retenida (343 simulados y 106 GR1). La segunda ejecución (`oa_v5sq20gr1rv_oursie_rel_b32_60k`) añade 554 episodios reales de teleoperación, pero solo como condicionamiento de predicción de vídeo: la pérdida de acción de esos episodios está desactivada, de modo que no se usó ninguna acción real para aprender la política. No se menciona RLHF, DPO ni aprendizaje por refuerzo en la información disponible.

Innovaciones destacables: conversión de demostraciones GR1 al espacio articular de OpenArm, filtrado en MuJoCo como criterio de calidad, separación explícita entre datos con supervisión de acción y datos solo de vídeo, y una rutina de servicio con normalización propia por ejecución (ficheros de índice `oa_v5sq20gr1.json` y `oa_v5sq20gr1rv.json`). El recorte central 0,9 de la imagen lo aplica el servidor, por lo que debe enviarse la imagen completa de cámara.

## Capacidades

- Control bimanual robótico: genera comandos articulares de 28 dimensiones en 32 pasos a 20 Hz.
- Condicionamiento multimodal de entrada: imagen RGB, render del robot y descripción textual de la tarea.
- Ejecución de tareas de manipulación en entornos de sobremesa, entrenadas con demostraciones de RoboCasa GR1 convertidas a OpenArm.
- Generalización por transferencia de datos: incorpora demostraciones convertidas por cinemática entre morfologías (GR1 a OpenArm) y datos de simulación.
- Servicio HTTP con predicción por lotes (`items`) y por pasos: endpoint `POST /act` que recibe `rgb`, `state` (28), `caption` y `render` en base64, y devuelve `actions` con forma `32 x 28`.
- Uso opcional de datos reales solo como condicionamiento de vídeo en la ejecución `gr1rv`, sin supervisión directa de acción.
- No se documentan capacidades de tool calling, agentes, visión generalista, audio ni modo de razonamiento explícito.

## Casos de uso

- Manipulación de sobremesa en laboratorio de robotica: carga el checkpoint `iter_000060000` y sirve la política con 4 pasos de difusion, enviando imagen RGB, render y la frase de tarea para mover objetos como una botella a un contenedor.
- Evaluación sim-to-real de políticas: ejecuta la misma política en MuJoCo y en OpenArm físico para comparar la brecha de reproduccion antes de refinarla con teleoperación real.
- Generación sintética de trayectorias para aumentación de datos: usando la politica como generadora de acciones en simulacion, se obtienen episodios adicionales para entrenar o filtrar otro policy.
- Investigación en transferencia inter-morfología: reproducción del pipeline de conversión GR1 a OpenArm y filtrado MuJoCo a partir de demostraciones públicas de RoboCasa para otras plataformas bimanuales.
- Capping y validación en CI de modelos robóticos: el servidor HTTP permite pruebas de humo automatizadas del formato de entrada/salida (`28 x 32` acciones, 20 Hz) en integracion continua.
- Prototipado de interfaces de teleoperación supervisada: dado que la ejecucion `gr1rv` usa episodios reales solo como condicionamiento de vídeo, se puede experimentar con predicción de vídeo condicionada por demostraciones humanas.
- Evaluación con datos externos: procesar imágenes de sobremesa y renders del robot para analizar la sensibilidad del modelo a la instrucción textual (comparando `caption` equivalentes) sin necesidad del robot físico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que ninguna de las dos ejecuciones se ha evaluado todavía en el robot, y no incluye metricas de exito, error de seguimiento ni comparativas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio pesa 380,8 GB por el almacenamiento de checkpoints DCP en multiples iteraciones y dos ejecuciones, no por un único artefacto de inferencia.
- GPU recomendadas: no disponibles. El backbone Cosmos3-Nano y el lote de entrenamiento de 32 sugieren centros de datos (clase A100/H100), pero la model card no especifica modelos.
- `Consulta a la GPU consumista:` no hay datos publicados sobre si la inferencia cabe en RTX 4090 o GPU de 16-24 GB.
- Opciones de despliegue: servidor propio `rj/policy_server_openarm.py` del repositorio `EuroMinyoung186/openarm-mine` (`base/`), con `POST /act`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (el formato DCP y la cabeza de acción dificultan esos motores).
- Latencia y throughput: no disponibles; la política emite 32 pasos de 28 dimensiones a 20 Hz, lo que implica 1,6 s de trayectoria por llamada, pero no se publica tiempo de inferencia por paso ni throughput medido.

## Comparativa con modelos similares

| Aspecto | RLDX-2 OpenArm (este) | `Eurong2/rldx2-openarm-simonly` | Otros modelos de política robótica |
|---|---|---|---|
| Parametros | backbone Cosmos3-Nano (cifra no disponible) | mismo backbone | no disponible |
| Datos de entrenamiento | 7.412 sim + 3.892 GR1 (33 %) | solo datos simulados | no disponible |
| Accion supervisada real | ninguna (0 %; los 554 episodios reales son solo vídeo) | ninguna | no disponible |
| Salida | 28-D joint commands, 32 pasos a 20 Hz | misma interfaz | no disponible |
| Licencia | no disponible | no disponible | no disponible |
| Evaluacion en robot | no realizada | no realizada | no disponible |

La unica alternativa comparable documentada en la propia model card es el baseline sim-only `Eurong2/rldx2-openarm-simonly` (`slurm/oa_v5sq20_oursie_rel_b32_60k`), que sirve como referencia sin datos GR1. No se dispone de modelos comparables con datos de rendimiento.

## Limitaciones y advertencias

- Sin evaluacion en robot: ninguno de los checkpoints (incluido `iter_000060000`, final, y `iter_000030000`, intermedio) ha sido probado sobre OpenArm; el rendimiento real de manipulación es desconocido.
- Datos de accion real ausentes: los 554 episodios de teleoperacion de `gr1rv` solo condicionan la prediccion de video; la politica no ha visto acciones reales, con la brecha sim-to-real que ello implica.
- Normalizacion sensible: cada ejecucion tiene su propio indice (`oa_v5sq20gr1.json` o `oa_v5sq20gr1rv.json`). Reutilizar `oa_v5sq20.json` de ejecuciones sim-only produce acciones erroneas.
- Configuracion: debe usarse `config.yaml` (no `config_train.yaml`) en el robot, porque difiere en `task_balance` y en la ubicacion del checkpoint base y del VAE.
- Entrada de imagen: hay que enviar la imagen completa de camara; el servidor aplica el recorte central 0,9. Un pre-recorte duplicado alteraria la escala.
- Instrucciones sin marcador: `caption` debe ser la frase de tarea plana (por ejemplo `Move the bottle to the container`); no existe marcador de exito.
- Licencia no disponible: la ausencia de licencia publicada impide asumir permitido el uso comercial del modelo o de sus pesos, aunque el codigo de servicio esta en GitHub.
- Idiomas y sesgos: no hay informacion sobre sesgos ni sobre soporte multilingue; los ejemplos de instruccion estan en ingles.
- Riesgo de alucinacion: no evaluable con la informacion disponible; en modelos de difusion/video la prediccion de trayectorias puede divergir de la tarea especificada, situacion que solo se puede comprobar con evaluacion sobre el robot.
- Contexto y seguridad: no se documentan protocolos de parada de emergencia ni limites de velocidad en el servidor; cualquier despliegue fisico deberia incorporar limites externos y supervision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eurong2/rldx2-openarm-gr1mix-1227
- Baseline sin datos GR1: https://huggingface.co/Eurong2/rldx2-openarm-simonly
- Codigo y servidor de politicas: https://github.com/EuroMinyoung186/openarm-mine
- Paper, blog o demo: no disponibles en la informacion proporcionada.
