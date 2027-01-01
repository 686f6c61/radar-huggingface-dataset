# NeilLeeNTU/RL-AWB

## Resumen

RL-AWB (Reinforcement Learning Auto White Balance) es un método de corrección automática de balance de blancos orientado a escenas nocturnas y de baja luminosidad, desarrollado por investigadores de la Universidad Nacional de Taiwán (Yuan-Kang Lee, Kuan-Lin Chen, Chia-Che Chang y Yu-Lun Liu) y publicado en ECCV 2026. A diferencia de los modelos generativos de lenguaje, se trata de un agente de aprendizaje por refuerzo que aprende una política Soft Actor-Critic (SAC) para ajustar de forma iterativa el estimador de iluminante SGP-LRD, un componente clásico de constancia de color.

El repositorio `NeilLeeNTU/RL-AWB` distribuye tres checkpoints preentrenados (LEVI, NCC y Gehler) junto con código de inferencia en CPU basado en Stable-Baselines3, y depende del conjunto de datos LEVI (también publicado por los autores) para la evaluación. El problema que resuelve es la deriva de color en fotografías de baja luz, donde los estimadores tradicionales de constancia de color fallan con frecuencia por la baja relación señal-ruido y la escasa presencia de superficies neutras fiables.

Es relevante ahora porque plantea un enfoque híbrido poco común: en lugar de sustituir el pipeline de constancia de color por una red neuronal extremo a extremo, aprende una política de ajuste sobre un estimador existente, lo que permite interpretar las acciones paso a paso (hasta 100 iteraciones) y evaluar el error angular del iluminante estimado. El tamaño del repositorio es de 1,1 GB e incluye los tres checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política Soft Actor-Critic (SAC) sobre el estimador de iluminante SGP-LRD (no es un transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión; no procesa texto) |
| Licencia | Apache 2.0 (código y checkpoints); los datasets externos tienen sus propios términos |
| Formato de pesos | ZIP de Stable-Baselines3 (`LEVI_model.zip`, `NCC_model.zip`, `Gehler_model.zip`) |

## Arquitectura y entrenamiento

RL-AWB emplea un agente de aprendizaje por refuerzo con algoritmo Soft Actor-Critic (SAC) implementado con Stable-Baselines3. La política actúa de forma iterativa sobre el estimador de iluminante SGP-LRD: en cada paso propone un ajuste (acción) que modifica la estimación actual del iluminante, y el proceso puede ejecutarse hasta 100 pasos. La salida del sistema es la estimación RGB del iluminante junto con el error angular respecto a la verdad de referencia en cada paso, lo que permite analizar la trayectoria de convergencia.

El entrenamiento se apoya en el conjunto de datos LEVI (Low-light Enhanced Vision Illuminant), publicado por los mismos autores en Hugging Face. Se distribuyen tres checkpoints especializados por benchmark: LEVI (escenas 1–700), NCC (escenas 1–513) y Gehler (escenas 1–559). La model card no detalla el número de tokens, la composición exacta del dataset de entrenamiento ni si se aplicaron técnicas adicionales como DPO o RLHF (no aplicables en este dominio). El pipeline declarado en Hugging Face es `reinforcement-learning` y la librería `stable-baselines3`.

## Capacidades

- Estimación del iluminante RGB en imágenes de baja luminosidad mediante ajuste iterativo de la política SAC sobre SGP-LRD.
- Evaluación de constancia de color en tres benchmarks: LEVI, NCC y Gehler.
- Salida detallada por paso: estimación RGB del iluminante, errores angulares y acciones en cada iteración (hasta 100 pasos).
- Ejecución de inferencia en CPU mediante el script `inference.py` incluido.
- Procesamiento de imágenes lineales en PNG numeradas junto con máscaras de Color Checker y ficheros `gt.mat` de verdad de referencia.
- No soporta tool calling, function calling, agentes conversacionales, generación de texto ni capacidades multilingües: es un modelo específico de visión por computador.
- No exporta imágenes corregidas ni acepta JPEG arbitrarios: la evaluación se limita a estimar el iluminante y calcular errores.

## Casos de uso

- Evaluación académica de constancia de color: el modelo permite reproducir los experimentos de ECCV 2026 sobre LEVI, NCC y Gehler ejecutando `inference.py` con los checkpoints correspondientes, generando CSV con errores angulares por paso.
- Análisis de trayectorias de ajuste del iluminante: al registrar acciones y errores en cada uno de los hasta 100 pasos, es útil para investigar la estabilidad y convergencia de estimadores SGP-LRD en condiciones de baja luz.
- Integración en pipelines de investigación de fotografía nocturna: el estimador de iluminante resultante puede alimentar etapas posteriores de corrección de color en sistemas de procesado de imagen RAW o lineal.
- Baseline para comparación de métodos de AWB: al distribuir checkpoints específicos por benchmark, sirve como referencia reproducible frente a estimadores clásicos (grey-world, white-patch) o métodos basados en aprendizaje profundo.
- Validación de datasets de iluminantes: el código de evaluación exige PNG lineales, máscaras de Color Checker y `gt.mat`, por lo que puede usarse para comprobar la consistencia de nuevos conjuntos de datos de constancia de color.
- Prototipado en entornos sin GPU: al incluir inferencia en CPU con Stable-Baselines3, es adecuado para pruebas rápidas en máquinas de desarrollo o servidores sin acelerador gráfico.
- Investigación en RL aplicado a visión: el diseño de una política SAC que ajusta un estimador clásico es un caso de estudio reutilizable para experimentos de refuerzo en tareas de procesado de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe los benchmarks evaluados (LEVI, NCC y Gehler) y el formato de salida (errores angulares por paso), pero no incluye cifras numéricas de error angular ni comparaciones con otros métodos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio (1,1 GB) contiene tres checkpoints SAC; la model card indica que la inferencia puede ejecutarse en CPU, por lo que no requiere GPU.
- GPU recomendadas: no disponible. No se especifican GPU concretas (A100, H100, RTX 4090, etc.) en la información proporcionada.
- Cabe en consumer GPU: sí, aunque no se detalla el consumo; al ser inferencia en CPU con Stable-Baselines3, cualquier equipo con Python 3.11 y suficiente RAM para cargar el checkpoint puede ejecutarlo.
- Opciones de despliegue: inferencia directa con `inference.py` y Stable-Baselines3 (carga de ficheros `.zip`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. RL-AWB pertenece a la categoría de métodos de constancia de color y balance de blancos automático en baja luz; no se proporcionan datos de rendimiento frente a estimadores clásicos (grey-world, white-patch, SGP-LRD sin política) ni frente a métodos basados en aprendizaje profundo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al entrenarse sobre LEVI, NCC y Gehler, su comportamiento fuera de esos dominios (por ejemplo, escenas diurnas o sensores distintos) no está documentado.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero la política puede converger a estimaciones de iluminante erróneas en escenas fuera de distribución; el error angular por paso se registra precisamente para detectarlo.
- Limitaciones de contexto o idioma: no procesa texto ni tiene ventana de contexto; el límite operativo es de hasta 100 pasos de ajuste por imagen.
- Restricciones de licencia: código y checkpoints bajo Apache 2.0, que permite uso comercial; sin embargo, los datasets externos (LEVI, NCC, Gehler) tienen sus propios términos y deben revisarse por separado.
- Caveat de seguridad: los checkpoints son ficheros ZIP de Stable-Baselines3 que incluyen objetos Python serializados; la model card advierte explícitamente de cargarlos solo desde fuentes de confianza.
- Restricción funcional: el script de evaluación no exporta imágenes corregidas ni acepta JPEG arbitrarios; requiere PNG lineales numerados, máscaras de Color Checker y `gt.mat`.
- Requisito de acceso: la reproducción de los ejemplos requiere autenticación (`hf auth login`) con permiso de lectura sobre el repositorio del modelo y el dataset LEVI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeilLeeNTU/RL-AWB
- Dataset LEVI: https://huggingface.co/datasets/NeilLeeNTU/LEVI
- Paper (ECCV 2026): https://doi.org/10.1007/978-3-032-37032-7_5
- Página del proyecto: https://ntuneillee.github.io/research/rl-awb/
- Código fuente: https://github.com/BrianChen1120/RL-AWB/tree/e7241a92d702df846cb09e995ca4d413f2315d89
- Instrucciones de datasets NCC y Gehler: https://github.com/BrianChen1120/RL-AWB/blob/e7241a92d702df846cb09e995ca4d413f2315d89/dataset/README.md
