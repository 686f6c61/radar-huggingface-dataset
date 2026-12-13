# insomnia-ye/ELEC5690-Group02-Docker-Submission

## Resumen

ELEC5690-Group02-Docker-Submission es un artefacto publicado en Hugging Face por el usuario insomnia-ye que contiene una imagen Docker de inferencia offline para la tarea TriALS Task 1: segmentación de lesiones hepáticas en fase venosa. No se trata de un modelo de lenguaje ni de un modelo fundacional: es un contenedor de despliegue que empaqueta el pipeline de segmentación desarrollado por el Grupo 02 (Runze Liu y Yuxiao Ye) para la asignatura ELEC5690 en el otoño de 2026.

El repositorio pesa 9,3 GB y aloja un archivo `finalproj-group02.tar.gz` que se carga con `docker load` y se ejecuta con un contrato de evaluación concreto (un CSV de test, un directorio de entradas y un directorio de predicciones) sin acceso a red (`--network none`). La model card está orientada a que el equipo docente pueda verificar y ejecutar la entrega de forma reproducible.

Por tanto, esta ficha describe un contenedor de segmentación médica, no un modelo generativo. Los datos sobre arquitectura interna, parámetros, contexto, cuantización o benchmarks no están disponibles en la información proporcionada, ya que la model card solo documenta el procedimiento de verificación y ejecución de la imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (contenedor Docker de segmentación de imágenes médicas; la red neuronal interna no se documenta) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la tarea es de imagen, no de texto) |
| Licencia | MIT |
| Formato de pesos | no disponible (se distribuye como imagen Docker en `finalproj-group02.tar.gz`) |
| Tamano del repositorio | 9,3 GB |
| Tarea | Segmentación de lesiones hepáticas en fase venosa (TriALS Task 1) |
| Entrada del contenedor | `test.csv`, directorio `inputs` |
| Salida del contenedor | directorio `predictions` |
| Modo de ejecución | 100 % offline (`--network none`), requiere GPU (`--gpus all`) |
| Checksum del archivo | `096a9c61773e0ec18b76d4b4da0b2a785e3021c9381f9fee90a9ab1c90f8ce8c` |
| Etiqueta de imagen | `finalproj-group02:latest` |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura de la red neuronal empleada para la segmentación. La model card únicamente describe el empaquetado y el contrato de ejecución del contenedor, no la topología del modelo (por ejemplo, si se trata de una U-Net, nnU-Net, Swin-UNETR u otra variante), ni el número de parámetros, ni la estrategia de entrenamiento.

Lo que sí se documenta es el flujo de inferencia: el contenedor recibe un CSV de test y un directorio de imágenes de entrada, y produce predicciones de segmentación en un directorio de salida, todo ello sin conexión a red y con acceso a GPU. No se indica composición del dataset de entrenamiento, número de épocas, técnicas de aumento de datos ni si hubo ajuste fino o validación cruzada.

## Capacidades

- Segmentación de lesiones hepáticas en imágenes de fase venosa dentro del marco de la tarea TriALS Task 1.
- Ejecución de inferencia por lotes a partir de un manifiesto CSV (`test.csv`) y un directorio de entradas.
- Generación de máscaras o predicciones de segmentación en un directorio de salida predefinido.
- Funcionamiento completamente offline, adecuado para entornos de evaluación aislados sin acceso a red.
- Ejecución acelerada por GPU mediante el flag `--gpus all` de Docker.
- Reproducibilidad verificable mediante checksum del archivo comprimido de la imagen.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Evaluación académica reproducible: el equipo docente carga la imagen con `docker load` y ejecuta el contrato de evaluación sobre datos de test, obteniendo predicciones comparables entre grupos gracias al aislamiento de red y a la GPU dedicada.
- Segmentación automática de lesiones hepáticas en fase venosa: el contenedor procesa un lote de imágenes y genera máscaras de lesión que pueden revisarse posteriormente por radiólogos en un flujo de asistencia al diagnóstico.
- Investigación en imagen médica: sirve como línea base reproducible para comparar nuevas arquitecturas de segmentación frente a la solución del Grupo 02, al estar empaquetada con un contrato de entrada y salida fijo.
- Despliegue en entornos clínicos aislados: al ejecutarse con `--network none`, puede integrarse en infraestructuras sin conectividad externa, como las habituales en hospitales con requisitos de seguridad estrictos.
- Docencia y reproducción de resultados: permite a otros estudiantes o investigadores reproducir exactamente la inferencia de la entrega sin reinstalar dependencias, gracias al empaquetado Docker con checksum verificado.
- Automatización de pipelines de evaluación: el contrato basado en CSV y directorios facilita su orquestación en scripts de evaluación por lotes o en sistemas de CI con runners con GPU.
- Archivo y auditoría de entregas: el repositorio conserva una instantánea verificable de la solución presentada, útil para revisión posterior o replicación del experimento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- GPU requerida: el contenedor se ejecuta con `--gpus all`, por lo que necesita al menos una GPU compatible con el runtime NVIDIA Container Toolkit.
- VRAM estimada: no disponible; la model card no especifica el consumo de memoria de la red de segmentación.
- GPU recomendadas: no disponible; no se indica un modelo concreto (A100, H100, RTX 4090 u otros).
- Compatibilidad con GPU de consumo: no disponible; no puede confirmarse si cabe en tarjetas consumer.
- Almacenamiento: el repositorio ocupa 9,3 GB, por lo que se necesita espacio suficiente para el archivo comprimido y para la imagen Docker una vez cargada.
- Opciones de despliegue: Docker con soporte GPU (`docker load` y `docker run --gpus all`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros contenedores o modelos de segmentación hepática comparables, ni datos de rendimiento que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La model card no documenta la arquitectura interna, los parámetros ni el proceso de entrenamiento, lo que dificulta evaluar la solidez metodológica del modelo subyacente.
- No se especifican métricas de validación (Dice, IoU u otras), por lo que no puede valorarse su precisión real en la tarea de segmentación.
- El contenedor está diseñado para un contrato de evaluación concreto (CSV de test, directorio de entradas y directorio de predicciones); desviarse de ese formato puede provocar fallos de ejecución.
- Requiere GPU y el runtime NVIDIA para Docker; sin ellos, la ejecución con `--gpus all` fallará.
- El modo `--network none` impide cualquier descarga de dependencias en tiempo de ejecución, de modo que la imagen debe ser autosuficiente.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda verificar la procedencia de los datos y pesos incluidos en la imagen antes de reutilizarla fuera del ámbito académico.
- Al tratarse de una entrega académica, no hay garantías de mantenimiento, soporte ni actualizaciones.
- No se dispone de información sobre sesgos, riesgo de alucinación o limitaciones idiomáticas, al no ser un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/insomnia-ye/ELEC5690-Group02-Docker-Submission
- No se han encontrado otros enlaces (papers, blogs, repositorios de código o demos) en la información disponible.
