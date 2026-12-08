# MLAdaptiveIntelligence/PRIMA

## Resumen

PRIMA (Boosting Animal Mesh Recovery with Taxonomic Priors and Adaptation-Driven Data Bootstrapping) es un modelo de visión por computador desarrollado por el M.W. Mathis Lab (EPFL) en 2026, presentado en WACV 2027. Resuelve la estimación de forma y pose 3D de cuadrúpedos a partir de una única imagen, produciendo una malla SMAL con vértices y articulaciones en el espacio 3D. Es relevante para investigadores en neurociencia, ecología y análisis del comportamiento animal que necesitan reconstruir la geometría corporal de animales a partir de imágenes de una sola vista.

El modelo se distribuye en dos checkpoints: `s1ckpt` (etapa 1, entrenado con Animal3D, CtrlAni3D y Quadruped2D) y `s3ckpt` (etapa 3, entrenado con Animal3D, CtrlAni3D y Quadruped3D). La innovación principal es el uso de priors taxonómicos y un esquema de bootstrapping de datos orientado a la adaptación, que mejora la recuperación de malla frente a enfoques genéricos. El repositorio ocupa 34,5 GB y la licencia es un MIT modificado restringido a uso académico no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de recuperación de malla 3D animal; detalles en el paper) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT modificado, solo uso académico no comercial |
| Formato de pesos | checkpoints PyTorch (`.ckpt`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de que se trata de un modelo de estimación de forma y pose de cuadrúpedos que predice una malla SMAL (vértices y articulaciones 3D) a partir de una imagen de una sola vista. El título del paper indica dos componentes clave: priors taxonómicos (información jerárquica sobre la especie del animal) y un esquema de bootstrapping de datos dirigido por adaptación, que permite aprovechar datasets 2D y 3D de forma combinada.

El entrenamiento se organiza en etapas. La etapa 1 (`s1ckpt`) usa Animal3D, CtrlAni3D y Quadruped2D; la etapa 3 (`s3ckpt`) usa Animal3D, CtrlAni3D y Quadruped3D. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a este tipo de modelo). La evaluación se realiza sobre Animal3D, CtrlAni3D, Quadruped2D y AnimalKingdom.

## Capacidades

- Estimación de forma y pose 3D de cuadrúpedos a partir de una imagen de una sola vista.
- Predicción de malla SMAL con vértices y articulaciones 3D.
- Dos checkpoints especializados por etapa de entrenamiento (s1 y s3).
- Integración con el ecosistema DeepLabCut para análisis de comportamiento animal.
- Orientado a investigación en neurociencia, ecología y comportamiento animal.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales fuera de la imagen de entrada.

## Casos de uso

- Análisis de comportamiento animal en neurociencia: reconstruir la pose 3D de roedores o cuadrúpedos experimentales a partir de grabaciones de una sola cámara, sustituyendo configuraciones multi-vista costosas.
- Ecología de campo: estimar la forma corporal de animales salvajes en imágenes de trampas cámara para estudios morfométricos, con la cautela de que no es zero-shot para dominios muy distintos.
- Punto de partida para ajuste fino: usar los checkpoints como inicialización y optimizar con anotaciones de keypoints 2D o desde SuperAnimal para mejorar la precisión en una especie concreta.
- Investigación en visión por computador: benchmark de recuperación de malla animal sobre Animal3D, CtrlAni3D, Quadruped2D y AnimalKingdom.
- Docencia y reproducción científica: replicar los resultados del paper WACV 2027 con el código oficial del repositorio de GitHub.
- Preprocesado para pipelines de análisis conductual: generar mallas 3D que alimenten análisis cinemáticos posteriores en estudios de locomoción.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card define las métricas empleadas (PA-MPJPE, PA-MPVPE, PCK y AUC) y los conjuntos de evaluación (Animal3D, CtrlAni3D, Quadruped2D y AnimalKingdom), pero no incluye los valores. Consulte el paper para las cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: descarga de checkpoints vía `huggingface_hub` e inferencia con la implementación oficial de PyTorch del repositorio de GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible.
- Tamaño del repositorio: 34,5 GB, lo que condiciona el espacio en disco necesario para alojar ambos checkpoints.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PRIMA | Recuperación de malla animal | Imagen única | Malla SMAL 3D | MIT modificado, solo académico | Hugging Face + GitHub |
| Animal3D (referencia de dataset) | Dataset y benchmarks | Imagen | Anotaciones 3D | según dataset | Público |
| AniMer (CtrlAni3D) | Estimación de pose y forma animal | Imagen | Malla | no disponible | Paper CVPR 2025 |
| SuperAnimal | Pose estimation 2D | Imagen | Keypoints 2D | no disponible | DeepLabCut |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es adecuado como modelo zero-shot para aplicaciones que exijan alta precisión de forma y pose; requiere optimización con anotaciones 2D o desde SuperAnimal.
- No es adecuado para vídeos o imágenes que difieran drásticamente de los dominios mostrados en el paper.
- Licencia restringida a uso académico no comercial; para uso comercial es necesario contactar con Mackenzie Mathis o la oficina TTO de EPFL.
- La licencia prohíbe explícitamente el uso para dañar deliberadamente a animales.
- Riesgo de sesgo por la composición de los datasets de entrenamiento (Animal3D, CtrlAni3D, Quadruped2D/3D), que puede limitar la generalización a especies o condiciones no representadas.
- Riesgo de alucinación en el sentido de predicciones plausibles pero incorrectas en poses o formas no vistas; la model card no reporta métricas de calibración.
- No se especifican limitaciones idiomáticas ni de contexto porque no es un modelo de lenguaje.
- El modelo se distribuye como herramienta de investigación "tal cual", sin garantías de ningún tipo.

## Enlaces

- Hugging Face: https://huggingface.co/MLAdaptiveIntelligence/PRIMA
- Paper (WACV 2027): https://huggingface.co/papers/2606.02366
- Repositorio oficial: https://github.com/AdaptiveMotorControlLab/PRIMA
- Laboratorio: http://www.mackenziemathislab.org/
- Animal3D (referencia): Xu et al., ICCV 2023
- AniMer (referencia): Lyu et al., CVPR 2025
- SuperAnimal (referencia): Ye et al., Nature Communications 15(1), 5165, 2024
