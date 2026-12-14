# JimmyLiaoo/LO-World

## Resumen

LO-World es un modelo de investigación publicado por Zhimin Liao, Ping Wei, Kai Mao y Shuaijia Chen (repositorio de Hugging Face bajo el usuario JimmyLiaoo) orientado a la conducción autónoma. Su objetivo no es la generación de lenguaje, sino el modelado del mundo (world model) en el espacio BEV (Bird's Eye View): predice conjuntamente la ocupación 3D futura y la nube de puntos LiDAR futura dentro de un espacio latente BEV compartido. Se distribuye como un conjunto de checkpoints de PyTorch (`.pth`) junto con un transformer denominado GenieDrive para la generación de vídeo de seis cámaras.

El paquete incluye varios world models preentrenados sobre nuScenes (6 fotogramas, 12 fotogramas autorregresivo, variante con condicionamiento BEVLayout y variante ajustada con entradas STCOcc), una variante entrenada sobre Waymo, un tokenizador conjunto de ocupación y LiDAR (`occ_lidar_vae.pth`) y el transformer de vídeo `geniedrive_448x800.safetensors`, que depende del modelo base Wan2.1-Fun-V1.1-1.3B-Control de Alibaba PAI.

Es relevante por su enfoque unificado: en lugar de tratar la predicción de ocupación y la de LiDAR como tareas separadas, las integra en un mismo latente BEV, lo que facilita el pronóstico espacio-temporal conjunto para planificación y simulación en conducción autónoma. El repositorio ocupa 12,5 GB e incluye además datos auxiliares (anotaciones de nuScenes, arrays BEVLayout a 2 Hz y 12 Hz). No se trata de un modelo de lenguaje y no dispone de pipeline declarado en Hugging Face.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model basado en transformer con espacio latente BEV compartido; tokenizador VAE conjunto de ocupación y LiDAR; transformer GenieDrive para generación de vídeo |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas de 6 y 12 fotogramas en los checkpoints publicados) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (metadatos del repositorio) |
| Licencia | no disponible (los datos BEVLayout derivados de nuScenes son de uso no comercial según los términos de nuScenes) |
| Formato de pesos | `.pth` (PyTorch) y `.safetensors` (GenieDrive) |

## Arquitectura y entrenamiento

LO-World se plantea como un modelo de mundo unificado: un tokenizador VAE conjunto (`occ_lidar_vae.pth`) codifica ocupación 3D y LiDAR en un latente BEV compartido, y sobre ese espacio se entrena un transformer que predice el futuro de forma autorregresiva. Los checkpoints publicados cubren ventanas de 6 fotogramas y de 12 fotogramas autorregresivas, con una variante adicional condicionada por BEVLayout (mapas de layout BEV a 2 Hz y paquetes opcionales a 12 Hz con 81 fotogramas por escena) y otra ajustada con entradas STCOcc. Existe además una variante entrenada sobre Waymo, lo que sugiere capacidad de generalización entre conjuntos de datos de conducción.

El componente GenieDrive es un transformer para generar vídeo de seis cámaras a resolución 448 × 800, condicionado por RGB y semántica de escena, y requiere el modelo base Wan2.1-Fun-V1.1-1.3B-Control. Los world models se entrenan sobre nuScenes (con etiquetas Occ3D y datos LiDAR originales que el usuario debe descargar por separado), y el repositorio proporciona infos de anotaciones de nuScenes, arrays BEVLayout y paquetes de condiciones a 12 Hz para 700 escenas de entrenamiento y 150 de validación. No se especifican en la información disponible el número de tokens de entrenamiento ni detalles sobre RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Predicción conjunta de ocupación 3D futura y nube de puntos LiDAR futura en un espacio latente BEV compartido.
- Pronóstico multi-fotograma: ventanas de 6 fotogramas y generación autorregresiva de 12 fotogramas.
- Condicionamiento por BEVLayout para incorporar información de layout del entorno.
- Ajuste con entradas STCOcc para integrar predicciones de ocupación de un modelo externo.
- Generalización a distintos conjuntos de datos: checkpoints específicos para nuScenes y Waymo.
- Generación de vídeo multivista de seis cámaras a 448 × 800 mediante GenieDrive, con salida en MP4 por cámara y GIF surround-view.
- Tokenización conjunta de ocupación y LiDAR mediante VAE.
- No soporta tool calling, function calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Simulación y validación de percepción en conducción autónoma: generar ocupación 3D y LiDAR futuros para escenas de nuScenes permite evaluar cómo respondería un planificador ante evoluciones plausibles del entorno sin necesidad de recoger datos reales.
- Aumento de datos para entrenamiento de detectores: los world models de 6 y 12 fotogramas pueden producir secuencias sintéticas de ocupación y LiDAR que amplíen la diversidad de escenarios de entrenamiento, especialmente en situaciones poco frecuentes.
- Predicción de ocupación para planificación de trayectorias: el checkpoint de 12 fotogramas autorregresivo proporciona pronósticos espacio-temporales que un módulo de planificación puede consumir para anticipar colisiones y obstáculos.
- Condicionamiento por layout para mapas y entorno: la variante BEVLayout permite integrar información de estructura de la escena (carreteras, carriles) en la predicción, útil en pipelines que ya dispongan de mapas vectoriales o rasterizados.
- Integración con modelos de ocupación existentes: el checkpoint ajustado con STCOcc permite reutilizar predicciones de un modelo de ocupación previo y propagarlas al futuro, encajando en arquitecturas modulares ya desplegadas.
- Generación de vídeo multivista para inspección cualitativa: GenieDrive produce vídeos de seis cámaras a 448 × 800 que permiten revisar visualmente la coherencia de las predicciones y comunicar resultados en investigación.
- Transferencia entre dominios: el checkpoint de Waymo permite evaluar el comportamiento del modelo en un conjunto de datos distinto al de entrenamiento principal, útil para estudiar generalización entre ciudades y sensores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 12,5 GB e incluye múltiples checkpoints y datos auxiliares, por lo que el requisito depende del checkpoint concreto que se cargue.
- GPU recomendadas: no disponible en la información proporcionada. Por el tipo de tarea (ocupación 3D, LiDAR y generación de vídeo multivista) es razonable esperar requisitos de GPU de datacenter, pero no se confirma en la model card.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: inferencia mediante el repositorio de código oficial (https://github.com/lzzzzzm/LO-World) con entornos Conda dedicados (`loworld-genie` para generación de vídeo). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparación rigurosa con otras propuestas de world models para conducción autónoma.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y los metadatos de idioma ("en") se refieren únicamente a la documentación.
- Licencia del modelo no especificada en la información disponible; es imprescindible contactar con los autores antes de cualquier uso comercial.
- Los datos BEVLayout derivados de nuScenes están restringidos a investigación no comercial según los términos de uso de nuScenes.
- Requiere descargar por separado los datos de sensores originales de nuScenes y las etiquetas Occ3D; los modelos STCOcc necesitan además predicciones STCOcc externas codificadas con el tokenizador publicado.
- GenieDrive depende del modelo base Wan2.1-Fun-V1.1-1.3B-Control, lo que añade una dependencia externa y requisitos adicionales de descarga y cómputo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validación por parte de la comunidad.
- Riesgo de alucinación en el sentido de predicciones futuras plausibles pero incorrectas: como todo world model generativo, puede producir evoluciones de escena que no se correspondan con la realidad física.
- Sesgos potenciales derivados de los conjuntos de datos de entrenamiento (nuScenes y Waymo): condiciones meteorológicas, geográficas y de tráfico limitadas a las presentes en esos datasets.
- No se documentan limitaciones específicas de contexto ni de idioma más allá de las anteriores.

## Enlaces

- Hugging Face: https://huggingface.co/JimmyLiaoo/LO-World
- Paper (arXiv): https://arxiv.org/abs/2611.11912
- Código: https://github.com/lzzzzzm/LO-World
- Modelo base de GenieDrive (Wan2.1-Fun-V1.1-1.3B-Control): https://huggingface.co/alibaba-pai/Wan2.1-Fun-V1.1-1.3B-Control
- Predicciones STCOcc (Google Drive): https://drive.google.com/file/d/1dXB9mtROLWChycBZlhYIf_JBLshXogBs/view?usp=drive_link
- Términos de uso de nuScenes: https://www.nuscenes.org/terms-of-use
