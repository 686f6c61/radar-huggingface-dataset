# LuckyDong95/HUMANO-WAM

## Resumen

HUMANO-WAM es un repositorio de políticas de control para robots humanoides publicado por el usuario LuckyDong95 en Hugging Face. No es un modelo de lenguaje al uso, sino un paquete de ingeniería que contiene dos proyectos independientes de aprendizaje por imitación con entrada visión-acción: ContextWAM (106,65 GiB) y PhysicalWAM (81,82 GiB). Ambos se entrenan sobre el conjunto de datos HUMANO (8 suites, 100 tareas) y sobre datos de preentrenamiento Ψ₀ (SONIC), e incluyen scripts de instalación, pesos históricos, código de entrenamiento e inferencia y recursos de simulación Isaac para evaluación en bucle cerrado.

La propuesta técnica se apoya en un backbone de tipo Long-WAM (inicializado desde pesos Long-WAM YAM) con horizonte H32: 32 pasos de historial de acciones y predicción de 32×78 dimensiones futuras. ContextWAM añade supervisión de tipo Slot Teacher, máscaras de región de tarea y objetivos geométricos auxiliares, además de un entorno separado con Qwen3-VL + SAM 2.1 para generación de máscaras. PhysicalWAM incorpora aprendizaje contrastivo de desplazamientos articulares y supervisión SE(3) de pelvis y ambas muñecas.

El repositorio es relevante porque documenta un flujo completo y reproducible de entrenamiento distribuido (dos nodos B200 para preentrenamiento, un nodo para suites y ajuste fino), reanudación desde checkpoints y evaluación cerrada entre máquinas, con separación entre servicio de política y máquina de simulación RTX. La información disponible no detalla la arquitectura interna de la red ni el número de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Long-WAM (visión-acción) inicializada desde pesos Long-WAM YAM; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de política robótica); horizonte H32: 32 pasos de historial, predicción 32×78 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh (documentación y model card) |
| Licencia | no disponible (se remite a los ficheros de licencia de cada componente en `provenance/`) |
| Formato de pesos | archivos tar con pesos y código; formato concreto de pesos no disponible |

## Arquitectura y entrenamiento

El repositorio entrega dos proyectos desplegables de forma independiente. Ambos parten de un backbone Long-WAM inicializado con pesos Long-WAM YAM y se preentrenan con el conjunto completo de datos SONIC de Ψ₀ (USC-PSI-Lab/psi-data), con una partición por defecto de aproximadamente 50,15 horas. El entrenamiento se organiza en tres fases: preentrenamiento con dos nodos B200, entrenamiento sobre las suites HUMANO con un nodo y ajuste fino por tarea con un nodo. Se incluye una entrada de control "Original LongWAM" para comparación.

ContextWAM se supervisa con Slot Teacher, máscaras de región de tarea y objetivos geométricos auxiliares, y dispone de un entorno aislado con Qwen3-VL + SAM 2.1 para la generación de máscaras. PhysicalWAM se supervisa con aprendizaje contrastivo de desplazamientos articulares y con SE(3) de pelvis y ambas muñecas. El horizonte por defecto es H32 (historial de 32 pasos y predicción de 32×78); los ejemplos históricos incluidos corresponden a ContextWAM O1–O5 H32 y PhysicalWAM G1–G5 H40. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de acciones de control para robots humanoides a partir de observaciones visuales (visión-acción).
- Aprendizaje por imitación sobre 8 suites y 100 tareas del conjunto HUMANO, con 5.000 demostraciones de entrenamiento y 2.500 puntos de evaluación ID por suite.
- Predicción de trayectorias futuras de acciones con horizonte configurable (H32 por defecto, H40 en ejemplos históricos).
- Supervisión geométrica y de pose: SE(3) de pelvis y muñecas en PhysicalWAM; máscaras de región de tarea en ContextWAM.
- Generación de máscaras de segmentación mediante el entorno Qwen3-VL + SAM 2.1 incluido en ContextWAM.
- Evaluación en bucle cerrado en simulación Isaac, con servicio de política y máquina de simulación RTX desplegables por separado.
- Reanudación desde checkpoints y selección de checkpoint concreto durante el entrenamiento.
- Soporte de entrenamiento distribuido multi-nodo (dos nodos B200 en preentrenamiento).
- No se documentan capacidades de tool calling, agentes multi-paso ni procesamiento de audio.

## Casos de uso

- Manipulación humanoide en simulación: usar el paquete HUMANO_SIM/ para ejecutar políticas entrenadas en Isaac y validar tareas de las 8 suites antes de transferir a hardware real, aprovechando los 2.500 puntos de evaluación ID por suite.
- Ajuste fino por tarea: partir de los checkpoints preentrenados con datos SONIC y ajustar con un solo nodo para una tarea concreta de manipulación, reduciendo el coste frente al preentrenamiento con dos nodos B200.
- Investigación en aprendizaje por imitación: comparar ContextWAM frente a PhysicalWAM y frente a la entrada Original LongWAM bajo el mismo protocolo de 5.000 demostraciones y evaluación ID, aislando el efecto de las supervisiones auxiliares.
- Segmentación de regiones de tarea en robótica: emplear el entorno Qwen3-VL + SAM 2.1 de ContextWAM para generar máscaras de región que alimenten el entrenamiento o la inferencia de la política.
- Despliegue separado de política y simulador: ejecutar el servicio de política en una máquina y la simulación RTX en otra, útil para escalar evaluaciones o compartir un servidor de políticas entre varios simuladores.
- Reproducción de experimentos: usar RUNBOOK.md, verify_assets.py y los registros de validación incluidos para verificar la integridad de activos y reproducir las comprobaciones de CPU, offline y simulación.
- Estudio de representaciones físicas: aprovechar el aprendizaje contrastivo de desplazamientos articulares y la supervisión SE(3) de PhysicalWAM para analizar cómo influye la señal física en el rendimiento de la política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 202,4 GB; ContextWAM.tar pesa 106,65 GiB y PhysicalWAM.tar 81,82 GiB. Se recomienda un sistema de ficheros Linux x86-64 con espacio libre suficiente para la extracción, los entornos, la caché de datos y los checkpoints.
- Entrenamiento: preentrenamiento con dos nodos B200; entrenamiento de suites y ajuste fino con un nodo. No se especifica el número de GPU por nodo ni la VRAM por GPU.
- Inferencia: no se indica la VRAM necesaria. El despliegue previsto separa el servicio de política de la máquina de simulación RTX, por lo que la simulación requiere una GPU RTX; el modelo concreto de RTX no está disponible.
- Opciones de despliegue: scripts de instalación incluidos en cada paquete (install.sh), servicio de política y simulación Isaac; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HUMANO-WAM (ContextWAM / PhysicalWAM) | Política visión-acción para humanoides | no disponible | H32 por defecto (H40 en ejemplos) | no disponible | Hugging Face, 202,4 GB |
| Original LongWAM | Política visión-acción (referencia incluida en el paquete) | no disponible | H32 | no disponible | Incluido como entrada de control |
| Long-WAM YAM | Backbone de inicialización | no disponible | no disponible | no disponible | Referenciado como origen de pesos |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está indicada en la model card; cada peso, dataset y dependencia (Isaac, HUMANO, GEAR SONIC) se rige por sus propios términos, recogidos en `provenance/` y en los ficheros de licencia de cada componente. La accesibilidad del repositorio no modifica las licencias upstream.
- El modelo está orientado exclusivamente a robótica humanoide; no es un modelo de lenguaje general y no ofrece generación de texto, código ni razonamiento conversacional.
- La documentación está en chino (zh); no se declaran otros idiomas.
- Los ejemplos históricos incluidos (ContextWAM O1–O5 H32 y PhysicalWAM G1–G5 H40) corresponden a pesos de inferencia históricos y deben distinguirse de los pesos nuevos producidos por el entrenamiento completo en tres fases.
- El conjunto de datos SONIC completo debe descargarse o montarse por separado; la partición por defecto es de aproximadamente 50,15 horas.
- No se especifican parámetros, arquitectura interna, cuantizaciones ni requisitos de VRAM, lo que dificulta estimar costes de despliegue.
- El tamaño del repositorio (202,4 GB) y los archivos tar de más de 80 GiB imponen requisitos altos de almacenamiento y tiempo de descarga.
- El rendimiento en hardware real no está documentado en la información disponible; la evaluación descrita se realiza en simulación Isaac.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia pública de validación por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LuckyDong95/HUMANO-WAM
- README de ContextWAM: https://huggingface.co/LuckyDong95/HUMANO-WAM/blob/main/ContextWAM/README.md
- README de PhysicalWAM: https://huggingface.co/LuckyDong95/HUMANO-WAM/blob/main/PhysicalWAM/README.md
- Guía de operación (RUNBOOK): https://huggingface.co/LuckyDong95/HUMANO-WAM/blob/main/RUNBOOK.md
- Directorio ContextWAM: https://huggingface.co/LuckyDong95/HUMANO-WAM/tree/main/ContextWAM
- Directorio PhysicalWAM: https://huggingface.co/LuckyDong95/HUMANO-WAM/tree/main/PhysicalWAM
- Dataset HUMANO: https://huggingface.co/datasets/Symbiosis-Robotics/HUMANO
- Dataset Ψ₀ SONIC: https://huggingface.co/datasets/USC-PSI-Lab/psi-data/tree/main/sonic
