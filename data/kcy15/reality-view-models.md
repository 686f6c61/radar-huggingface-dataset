# kcy15/reality-view-models

## Resumen

Reality View Models es una colección de pesos entrenados por kcy15 (Kim Cheol-young) en el marco de un proyecto académico de minería de datos titulado "Un mundo de bloques dibujado con 4 cámaras". El modelo resuelve una tarea concreta de percepción para conducción autónoma: a partir de las imágenes de segmentación semántica de cuatro cámaras montadas en un vehículo, infiere un mapa en vista de pájaro (birds-eye-view) de 6 clases y resolución 256×160 píxeles. La arquitectura se basa en Cam2BEV, un esquema de codificador-decodificador variacional (VED) con una variante determinista (det) como referencia.

El repositorio no contiene un modelo único, sino 16 conjuntos de pesos organizados por condición experimental: 10 entrenados sobre el dataset Cam2BEV (variantes det y ved con semillas 0 a 2, valores de β de 0,1 y 4, y tamaños de espacio latente de 16 y 256) y 6 entrenados sobre CARLA (ft_det, ft_ved e ipm_ved, con 10.000 y 50.000 imágenes cada uno). Cada carpeta incluye el checkpoint de mejor validación (`best.pt`), configuración, historial de entrenamiento y puntuaciones.

Es relevante como material de referencia reproducible para investigadores que trabajen en transformación de perspectiva cámara-a-vista-aérea, ya que publica sistemáticamente variantes de ablación con sus métricas, algo poco habitual en repositorios de este tamaño. No es un modelo de lenguaje ni un modelo generativo de propósito general: es un modelo de visión específico, de aproximadamente 0,4 GB de pesos, sin pipeline declarado en Hugging Face y limitado a uso de investigación en simulador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador-decodificador variacional (VED) sobre Cam2BEV; variante determinista (det) y variacional (ved) |
| Parametros totales | no disponible (repo de 0,4 GB con 16 checkpoints) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 4 cámaras de segmentación semántica, salida de 256×160 píxeles con 6 clases |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, `best.pt`) |
| Idiomas soportados | no aplica (modelo de visión, sin entrada de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best.pt`), acompañado de `config.json`, `done.json` y `history.csv` |

## Arquitectura y entrenamiento

El modelo sigue el diseño Cam2BEV: un codificador procesa las cuatro vistas de segmentación semántica de las cámaras y un decodificador genera la representación cenital. La familia variacional (VED) introduce un espacio latente explícito, con dos configuraciones de dimensionalidad latente (16 y 256) y dos valores de peso β en la pérdida KL (0,1 y 4), lo que permite estudiar el compromiso entre reconstrucción y regularización del latente. La variante determinista (det) sirve como línea base sin componente estocástico. Se entrenaron tres semillas por configuración para evaluar la varianza entre ejecuciones.

Los datos de entrenamiento proceden de dos fuentes. Por un lado, el dataset Cam2BEV, que no se incluye en el repositorio y debe descargarse con los scripts oficiales. Por otro, el dataset propio `kcy15/reality-view-carla`, generado en el simulador CARLA. Sobre CARLA se entrenaron tres variantes (ft_det, ft_ved e ipm_ved) con dos volúmenes de datos (10.000 y 50.000 imágenes). No se documentan en la información disponible el número total de tokens, la composición detallada del dataset ni el uso de RLHF o DPO, algo esperable al no tratarse de un modelo de lenguaje. Tampoco se especifican innovaciones como decodificación especulativa o atención lineal, que no aplican a esta arquitectura convolucional/variacional.

## Capacidades

- Inferencia de mapa cenital (birds-eye-view) a 256×160 píxeles con 6 clases semánticas a partir de 4 cámaras.
- Segmentación semántica de escenas viarias proyectada a vista de pájaro.
- Modelado probabilístico del espacio latente en las variantes VED, útil para analizar incertidumbre y regularización.
- Variante determinista como línea base para comparación de ablaciones.
- Adaptación a dominio simulado mediante fine-tuning sobre CARLA (ft_det, ft_ved) y comparación con una línea base de transformación inversa de perspectiva (ipm_ved).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Investigación en transformación cámara-a-vista-aérea: el repositorio ofrece 10 configuraciones de ablación con métricas, lo que permite reproducir y comparar el efecto de β y del tamaño latente sin reentrenar desde cero.
- Estudio de incertidumbre en percepción: las variantes VED con latente de 16 y 256 dimensiones permiten analizar cómo la regularización KL afecta a la calidad del mapa generado en escenas del dataset Cam2BEV.
- Evaluación de robustez ante dominio simulado: los modelos entrenados en CARLA (10.000 y 50.000 imágenes) sirven para medir la brecha entre datos sintéticos y el dataset Cam2BEV.
- Comparación con líneas base geométricas: la variante ipm_ved permite contrastar el aprendizaje profundo frente a la transformación inversa de perspectiva clásica en el mismo entorno simulado.
- Docencia y proyectos académicos: el flujo de descarga mediante el notebook RV_00_hf_download y la evaluación directa con RV_all y RV_06 facilitan prácticas reproducibles de percepción en conducción autónoma.
- Análisis de la máscara del ego: el fichero `analysis/ego_mask.npy` permite estudiar la ocupación del propio vehículo en la representación cenital, útil para tareas de planificación que necesiten enmascarar esa región.
- Generación de vídeos de demostración: las carpetas `carla/results*/` incluyen vídeos y puntuaciones que pueden reutilizarse como material de validación cualitativa en publicaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye ficheros `history.csv` y CSV de puntuaciones por carpeta, y una tabla de resultados en `analysis/`, pero los valores numéricos concretos (mIoU de validación, puntuaciones por clase) no se detallan en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo ocupa 0,4 GB, por lo que un único checkpoint es ligero y cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA, desde una GTX 1650 hasta una RTX 4090; para evaluación por lotes de los 16 checkpoints conviene una RTX 3060 o superior.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño reducido de los pesos.
- Opciones de despliegue: PyTorch nativo (carga de `best.pt` con la configuración de `config.json`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reality View Models (kcy15) | BEV desde 4 cámaras | VED / Cam2BEV | 256×160, 6 clases | MIT | Hugging Face, pesos y métricas |
| Cam2BEV (referencia académica) | BEV desde 4 cámaras | Encoder-decoder | Configurable | no disponible en la información | Repositorio académico |
| LSS (Lift, Splat, Shoot) | BEV desde múltiples cámaras | Proyección implícita | Configurable | no disponible en la información | Código abierto |
| FIERY | BEV temporal | Red recurrente | Configurable | no disponible en la información | Código abierto |

La comparación cuantitativa con estas alternativas no está disponible en la información proporcionada; el repositorio se posiciona como una reproducción con ablaciones sistemáticas de Cam2BEV más una extensión a CARLA, no como un modelo que compita en leaderboards públicos.

## Limitaciones y advertencias

- Modelo entrenado exclusivamente con datos de simulador (Cam2BEV y CARLA); el propio autor advierte que no es utilizable en conducción real.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas y no tiene capacidades de razonamiento simbólico.
- No se documentan sesgos específicos, pero la distribución de escenas de CARLA y Cam2BEV condiciona fuertemente el dominio de aplicación.
- Riesgo de alucinación no aplica en el sentido habitual, aunque sí existe riesgo de predicciones plausibles pero incorrectas en regiones ocluidas u ocupadas por el ego.
- Limitación de resolución: la salida es de 256×160 píxeles, insuficiente para planificación de precisión fina.
- Limitación de clases: solo 6 clases semánticas, sin información de profundidad, velocidad ni dinámica de otros agentes.
- Licencia MIT, que permite uso comercial del código y los pesos, pero el dataset Cam2BEV no se incluye y debe obtenerse por separado bajo sus propios términos.
- El repositorio mezcla pesos, métricas y vídeos sin un pipeline declarado en Hugging Face; la integración requiere cargar manualmente cada checkpoint.
- Fechas de creación y actualización del repositorio (diciembre de 2026) posteriores a la fecha actual, lo que sugiere un posible error de metadatos que conviene verificar antes de citarlo.

## Enlaces

- Hugging Face: https://huggingface.co/kcy15/reality-view-models
- Dataset CARLA del autor: https://huggingface.co/datasets/kcy15/reality-view-carla
- Dataset Cam2BEV: no disponible en la información (debe descargarse con los scripts oficiales del proyecto Cam2BEV)
- Paper Cam2BEV: no disponible en la información
- Repositorio de código: no disponible en la información
- Demos: vídeos en `carla/results*/` dentro del propio repositorio de Hugging Face
