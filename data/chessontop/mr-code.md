# chessontop/Mr-Code

## Resumen

Mr-Code es un repositorio publicado en Hugging Face por el usuario `chessontop` bajo licencia Apache 2.0, que en realidad no contiene un modelo de lenguaje entrenado, sino un proyecto de asistente de programación local. El README describe una aplicación de escritorio y de terminal que ejecuta inferencia localmente mediante Docker y un endpoint compatible con OpenAI en `http://127.0.0.1:8000/v1`, con proveedores en la nube deshabilitados y sin API de inferencia alojada.

El propio autor indica que el checkpoint por defecto es `Aegis/Aegis-7B-Chat`, ejecutado en modo CPU, y que el modelo se carga en tiempo de ejecución desde el checkpoint configurado. El repositorio incluye scripts de entrenamiento, evaluación y utilidades de tokenizador, pero el autor aclara explícitamente que la presencia de scripts de entrenamiento no implica que el modelo haya sido entrenado.

El tamaño del repositorio es de 0.0 GB, no se declaran idiomas, no hay pipeline asignado, no hay descargas y únicamente 1 like, lo que indica que no se han publicado pesos, métricas ni resultados de evaluación asociados a esta ficha. La relevancia actual es limitada: se trata de un esqueleto de proyecto y no de un modelo evaluable.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene pesos; el checkpoint por defecto referenciado es `Aegis/Aegis-7B-Chat`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (tamano del repo: 0.0 GB) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo. El README no describe capas, tipo de transformer, mecanismos de atención ni configuración de entrenamiento. El proyecto se limita a documentar la infraestructura de ejecución: Docker Compose, un servicio de modelo local, un cliente de terminal y una aplicación de escritorio, ambos construidos con Bun 1.4.4.

En la sección de desarrollo se menciona un conjunto de datos semilla en `training/aegis_seed.jsonl`, descrito por el autor como un conjunto pequeño de arranque para validar el pipeline y realizar experimentos tempranos, y no como un corpus completo de preentrenamiento. También se incluye `training/train.py` para ajuste fino de un checkpoint causal compatible, con variables de entorno `AEGIS_BASE_MODEL` y `AEGIS_TRAIN_FILE`. No se documentan número de tokens, composición del dataset, ni uso de RLHF, DPO o técnicas de alineación.

## Capacidades

- Generación de texto: no verificable, ya que no se han publicado pesos ni evaluaciones en este repositorio.
- Razonamiento, código y matemáticas: el proyecto está orientado a asistencia de programación, pero no hay evidencia publicada de rendimiento en estas tareas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el campo de idiomas de la ficha de Hugging Face está vacío.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución local offline: el README documenta el modo offline mediante `MR_CODE_OFFLINE=1`, con inferencia sobre el checkpoint cacheado en un volumen de Docker y endpoint restringido a loopback.

## Casos de uso

- Asistente de programación en terminal: el proyecto incluye un cliente CLI que se conecta al endpoint local compatible con OpenAI en `http://127.0.0.1:8000/v1`, lo que permitiría trabajar con un asistente de código sin enviar peticiones a servicios externos, siempre que se configure un checkpoint compatible.
- Entornos con requisitos de privacidad: al deshabilitarse los proveedores en la nube y el refresco del catálogo de modelos, el flujo completo puede ejecutarse en una máquina local con Docker, útil en entornos donde no se permite tráfico saliente hacia APIs de terceros.
- Aplicación de escritorio para edición asistida: el README describe `bun --cwd cli/packages/desktop dev` para abrir una interfaz gráfica que abre el repositorio como espacio de trabajo, adecuada para equipos que quieran un asistente integrado en el proyecto.
- Reproducción de pipelines de ajuste fino: los scripts `training/train.py` y `training/validate_dataset.py` permiten validar un dataset en formato JSONL y lanzar un ajuste fino sobre un checkpoint causal local, útil como plantilla para experimentos propios.
- Evaluación comparativa de checkpoints: la variable `MR_CODE_CHECKPOINT_PATH` permite sustituir el checkpoint por defecto por otro modelo compatible de Hugging Face, lo que facilita probar distintos modelos bajo la misma interfaz.
- Base para proyectos derivados: al estar bajo Apache 2.0, el código de cliente y los scripts de entrenamiento pueden reutilizarse en herramientas internas de asistencia al desarrollo, respetando los avisos de terceros que menciona el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El README indica que el runtime usa por defecto `Aegis/Aegis-7B-Chat` en modo CPU, por lo que la inferencia puede ejecutarse sin GPU, aunque no se documenta latencia ni memoria consumida.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el modo por defecto documentado es CPU.
- Opciones de despliegue: Docker Compose (`docker compose up --build -d`), servicio local expuesto en `http://127.0.0.1:8000/v1` con API compatible con OpenAI, y modo offline con Hugging Face/Transformers (`MR_CODE_OFFLINE=1`). El cliente requiere Bun 1.4.4.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no publica pesos ni métricas que permitan compararlo con otros modelos de asistencia al código. Como referencia del ecosistema, el checkpoint por defecto que cita el README es `Aegis/Aegis-7B-Chat`, pero no se aportan datos comparativos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mr-Code (chessontop) | no disponible | no disponible | Apache 2.0 | repositorio sin pesos (0.0 GB) |
| Aegis/Aegis-7B-Chat (checkpoint por defecto citado) | no disponible en esta ficha | no disponible | no disponible en esta ficha | referenciado por el README |
| Alternativas de asistencia al código | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo: el tamaño es 0.0 GB y no hay archivos de checkpoint publicados, por lo que no es posible evaluar ni ejecutar "Mr-Code" como modelo.
- El autor advierte explícitamente de que la existencia de scripts y datos de entrenamiento no significa que el modelo esté entrenado.
- El dataset semilla `training/aegis_seed.jsonl` es un conjunto de arranque para validar el pipeline, no un corpus de preentrenamiento; su uso para entrenamiento real requeriría revisar fuentes y permisos.
- No se declaran idiomas soportados, por lo que no hay garantía de cobertura multilingüe.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento en producción.
- La licencia Apache 2.0 cubre las contribuciones originales del proyecto; el checkpoint por defecto (`Aegis/Aegis-7B-Chat`) puede tener condiciones propias y requerir token de Hugging Face si es privado o restringido.
- El proyecto no está publicado en npm, Homebrew ni paquetes de Linux: la instalación se realiza clonando el repositorio de GitHub y requiere Bun 1.4.4 y Docker.
- El endpoint local escucha únicamente en `127.0.0.1:8000`, lo que limita su uso a la propia máquina y no está pensado para exposición en red.
- El autor pide no compartir ni incluir el token de Hugging Face en el repositorio.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/chessontop/Mr-Code
- Repositorio de GitHub citado en el README: https://github.com/official-knightly/Mr-code
- Checkpoint por defecto referenciado: `Aegis/Aegis-7B-Chat` (ruta indicada en el README, sin URL completa en la información disponible)
- Instalador de Bun: https://bun.sh/install
- Instalador de Bun (alternativa): https://bun.com/install
