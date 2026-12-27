# Dexmal/DM1-Flash

## Resumen

DM1-Flash es un modelo fundacional de robotica de 5B parametros desarrollado por Dexmal, disenado como una politica unica de vision-lenguaje-accion (VLA) que unifica razonamiento y manipulacion diestra. A diferencia de los pipelines clasicos que separan planificacion y control, DM1-Flash aprende simultaneamente que hacer y como moverse a partir de demostraciones anotadas con el razonamiento subyacente a cada accion.

El modelo se construye sobre Qwen/Qwen3.5-4B como modelo base y anade una cabeza de accion que genera comandos para robots reales. Soporta dos modos de inferencia: Thinking (con razonamiento explicito mediante etiquetas think) y Non-Thinking (generacion directa de acciones con baja latencia). Una representacion compartida de acciones permite transferencia zero-shot entre configuraciones de robot distintas, con perfiles soportados como PiperX, Franka, Aloha, SO101, ARX5, YAM, NexArm y DOSW1.

Es relevante ahora porque se publica bajo licencia Apache 2.0 con un runtime Docker propio (Dexinf) y soporte de despliegue en GPU consumer (RTX 4090 de 24 GB), lo que reduce la barrera de entrada para investigacion en manipulacion robotica frente a modelos VLA cerrados o de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en transformer sobre Qwen/Qwen3.5-4B con cabeza de accion; tipo interno dexboti_dm05_qwen35 |
| Parametros totales | 5.399.509.568 (~5.4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el runtime Dexinf no documenta opciones de cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | robotics |
| Tamano del repositorio | 21.6 GB |

## Arquitectura y entrenamiento

DM1-Flash adopta un diseno de modelo fundacional de robotica que combina un backbone de lenguaje multimodal (Qwen3.5-4B) con una cabeza de accion capaz de emitir secuencias de comandos de control. La arquitectura interna etiquetada en el Hub como dexbotic_dm05_qwen35 indica una integracion especifica de action tokens o representaciones de accion sobre el transformer del modelo base. El modelo recibe instrucciones textuales, estados articulares y varias camaras (por ejemplo head, left y right en el configuracion PiperX) y produce trayectorias de 50 pasos con 14 valores cada una en el ejemplo publicado.

El entrenamiento se basa en demostraciones de manipulacion emparejadas con el razonamiento que motiva cada accion, lo que da lugar al modo Thinking con etiquetas think y a un modo Non-Thinking para control reactivo. La representacion compartida de acciones es la innovacion tecnica central, ya que permite ejecutar el mismo checkpoint sobre robots con cinematica y espacios de estado distintos. No se han publicado detalles sobre numero de tokens de entrenamiento, composicion del dataset ni sobre si se empleo RLHF o DPO.

## Capacidades

- Generacion de acciones de manipulacion diestra para brazos roboticos, con salidas en espacio TCP o articular.
- Razonamiento explicito en modo Thinking (etiquetas think) para tareas de multiples pasos.
- Generacion directa de acciones de baja latencia en modo Non-Thinking.
- Percepcion visual multicamara (por ejemplo camaras de cabeza y de cada brazo).
- Lectura de texto en escena segun la model card.
- Planificacion y ejecucion de tareas multistep.
- Correccion de errores en bucle cerrado mediante realimentacion visual.
- Transferencia zero-shot entre configuraciones de robot mediante representacion compartida de acciones.
- Soporte de multiples perfiles de robot: dosw1, aloha, yam, nexarm, franka, so101_nexarm, so101, arx5 y piperx.
- Conversiones de espacio de accion: salida TCP absoluta o resuelta a comandos articulares mediante cinematica inversa.
- Capacidades multilingues y de tool calling: no disponibles.

## Casos de uso

- Manipulacion de laboratorio con robot de bajo coste: sobre un SO101 o PiperX, el modelo recibe imagenes y estados articulares y devuelve comandos de hasta 50 pasos, permitiendo experimentos de recogida y colocacion sin desarrollar un controlador a medida.
- Automatizacion de tareas de pick-and-place en almacen: el perfil de robot selecciona el espacio de accion y el modelo genera trayectorias TCP, util para prototipos de logistica con un unico checkpoint.
- Investigacion en aprendizaje por imitacion con razonamiento: el modo Thinking devuelve cadena de razonamiento y accion, adecuado para estudiar politicas interpretables en entornos de investigacion publicos.
- Correccion de errores en tiempo real: la realimentacion visual en bucle cerrado permite al modelo reajustar la trayectoria cuando el objeto se desplaza durante la tarea.
- Orquestacion de tareas multistep: lectura de texto en escena combinada con planificacion de varios pasos para tareas tipo "coge la pieza marcada y colocala en la bandeja correspondiente".
- Despliegue en GPU consumer: sobre una RTX 4090 de 24 GB con el runtime Dexinf se pueden servir ambos modos, lo que permite llevar evaluaciones en laboratorio universitario sin clúster dedicado.
- Integracion como servicio interno: el servidor Dexinf expone POST /v1/infer con metadatos de latencia, facilitando su uso como backend de control para scripts de robotica o simuladores.
- Adaptacion a nuevas plataformas roboticas: la representacion compartida de acciones y la seleccion de perfiles permiten evaluar el mismo checkpoint en distintos brazos sin reentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que existe una seccion de resultados de evaluacion, pero el detalle no se ha incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el modelo ocupa 20.2 GiB en disco y se ha ejecutado en una RTX 4090 de 24 GB en ambos modos, lo que sugiere un requisito de VRAM proximo a los 20-24 GB para el checkpoint completo sin cuantizacion documentada.
- GPU probadas: RTX 4090, H100 80GB HBM3 y RTX PRO 6000 Blackwell. Se declaran no soportadas RTX 4090 D, H100 PCIe y H200.
- RAM host: alrededor de 21 GiB libres en el arranque del contenedor Dexinf.
- Almacenamiento: 20.2 GiB para el modelo, mas espacio para Docker, runtime y caches.
- Consumer GPU: si, cabe en una RTX 4090 de 24 GB.
- Despliegue: runtime Docker oficial dexinf (imagen dexmal/dexinf:runtime-0.1.0) con `serve-checkpoint`; perfiles seleccionables mediante `--target nvidia/rtx4090`, `--target nvidia/h100` o `--target nvidia/pro6000`.
- Requisitos del sistema: Linux x86-64, Docker, NVIDIA Container Toolkit y driver compatible con CUDA 12.8.
- Latencia y throughput: el servidor devuelve `metadata.latency_ms` por peticion, pero no se han publicado cifras concretas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue consumer | Transferencia entre robots | Disponibilidad |
|---|---|---|---|---|---|---|
| DM1-Flash (Dexmal) | ~5.4B | no disponible | Apache 2.0 | Si (RTX 4090 24 GB) | Si, representacion compartida | HF, ModelScope, MaaS |
| Modelos VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado datos de modelos comparables en la informacion disponible que permitan establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos: no se han documentado sesgos especificos; al entrenarse sobre demostraciones de robotica, el rendimiento dependera de la distribucion de escenas y objetos del dataset de entrenamiento, no publicado.
- Alucinacion: como modelo de lenguaje multimodal puede generar objetivos o acciones incoherentes con la escena; la model card declara correccion de errores con realimentacion visual, pero no cuantifica la tasa de fallo.
- Contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles; la lectura de texto en escena no especifica idiomas cubiertos.
- Compatibilidad de hardware limitada: RTX 4090 D, H100 PCIe y H200 no estan soportadas por el runtime Dexinf, lo que restringe despliegues en algunos clusters.
- Dependencia del runtime: la inferencia documentada pasa por Dexinf y el flag `--candidate` es obligatorio en la version 0.1.0, lo que ata la ejecucion a versiones concretas de la imagen Docker.
- Datos de cuantizacion no publicados: no hay evidencia de que existan pesos GGUF o cuantizaciones oficiales, por lo que el despliegue se limita al checkpoint completo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; conviene revisar las condiciones del modelo base Qwen/Qwen3.5-4B.
- Madurez: el modelo se ha publicado el 25 de diciembre de 2026 con 3 descargas y 0 likes, por lo que la validacion externa es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/Dexmal/DM1-Flash
- Blog tecnico: https://www.dexmal.com/blog/dm1-flash
- GitHub OpenDM: https://github.com/dexmal/opendm
- ModelScope: https://www.modelscope.cn/models/Dexmal/Dexmal-DM1-Flash
- Plataforma MaaS: https://maas.dexmal.com/
- Runtime Docker Dexinf: https://hub.docker.com/r/dexmal/dexinf
