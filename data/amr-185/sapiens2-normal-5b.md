# Amr-185/sapiens2-normal-5b

## Resumen

Sapiens2-normal-5b es un checkpoint de estimacion de normales de superficie por pixel (vectores unitarios de tres canales en el sistema de coordenadas de la camara) para imagenes centradas en personas. El modelo lo desarrolla Meta y este repositorio concreto (Amr-185/sapiens2-normal-5b) es una redistribucion del checkpoint oficial, afinado a partir del backbone preentrenado facebook/sapiens2-pretrain-5b. La arquitectura es un Vision Transformer (ViT) de 56 capas con dimension de embedding 2432, 32 cabezas de atencion y tamaño de parche 16, con 5.071 mil millones de parametros en el backbone y un total de 5.316.358.294 parametros en los pesos completos segun los metadatos del Hub.

El modelo resuelve una tarea densa de vision por computador: predecir la orientacion de la superficie de cada pixel, algo relevante para reconstruccion 3D, renderizado y analisis de cuerpo humano. Funciona a una resolucion de inferencia de 1024 x 768 (alto x ancho) y consume 15.722 TFLOPs por pasada de backbone, lo que lo situa en el segmento alto de la familia Sapiens2-Surface, junto a variantes de 0.4B, 0.8B y 1B.

Es relevante ahora porque forma parte de la segunda generacion de la linea Sapiens de Meta, con paper en arXiv (2604.21681) y coleccion oficial en Hugging Face. La licencia no es abierta estandar: se distribuye bajo la Sapiens2 License, con enlace a los terminos en el repositorio de GitHub de Meta, por lo que su uso comercial requiere revisar dichos terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) Sapiens2 + cabeza de estimacion de normales de superficie |
| Parametros totales | 5.316.358.294 (backbone: 5.071 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de inferencia 1024 x 768, patch 16) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Sapiens2 License (license: other) |
| Formato de pesos | safetensors (archivo `sapiens2_5b_normal.safetensors`) |

Otros detalles tecnicos del model card: dimension de embedding 2432, 56 capas, 32 cabezas de atencion, FLOPs de backbone 15.722 T, tamaño de repo 21.3 GB.

## Arquitectura y entrenamiento

El modelo es un ViT con backbone Sapiens2 de 5.071B de parametros, 56 capas, dimension de embedding 2432 y 32 cabezas de atencion, con patch de 16 pixels y resolucion de inferencia de 1024 x 768. Sobre el backbone se anade una cabeza de estimacion de normales de superficie que produce vectores unitarios de tres canales por pixel en el marco de la camara. El checkpoint parte del backbone preentrenado facebook/sapiens2-pretrain-5b y se afina para la tarea "normal".

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF/DPO (no aplicable a una tarea densa de vision de este tipo). Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal. El model card referencia el paper arXiv:2604.21681 para los detalles metodologicos.

## Capacidades

- Estimacion de normales de superficie por pixel: devuelve vectores unitarios de tres canales en el sistema de coordenadas de la camara para cada pixel de la imagen de entrada.
- Procesamiento de imagenes a resolucion 1024 x 768 (alto x ancho) con patch de 16.
- Especializacion en imagenes centradas en personas (human-centric imagery).
- Inferencia con el paquete `sapiens2` (libreria `sapiens2` en el Hub) y scripts de demo del repositorio oficial.
- No se documentan capacidades de generacion de texto, tool calling, agentes, razonamiento multi-paso ni vision generalista fuera de la tarea de normales de superficie; el pipeline declarado es `depth-estimation` y la tarea es `normal`.
- No se documenta soporte multilingue (no aplica a un modelo de vision).

## Casos de uso

- Reconstruccion 3D de cuerpo humano: las normales de superficie por pixel permiten integrar la geometria y mejorar mallas o nubes de puntos en pipelines de captura de personas.
- Renderizado y relighting: usar el mapa de normales como entrada para tecnicas de iluminacion y sombreado en postproduccion de video con personas.
- Analisis de forma corporal en investigacion: estimar orientacion de superficie en imagenes human-centric para estudios de ergonomia, antropometria o biomecanica.
- Preprocesado para modelos de avatar: generar mapas de normales como entrada intermedia de pipelines de creacion de avatares o digital humans.
- Control de calidad en captura de imagen: detectar irregularidades geometricas o artefactos en escaneos de personas comparando mapas de normales previstos frente a observados.
- Investigacion en vision human-centric: servir como checkpoint de referencia de la familia Sapiens2-Surface (5B) en experimentos comparativos frente a las variantes 0.4B, 0.8B y 1B.
- Generacion de datos sinteticos: producir normales de referencia para entrenar modelos mas pequenos de estimacion densa en dominios especificos de personas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion. Como referencia, el repositorio pesa 21.3 GB en safetensors, lo que da una cota inferior del orden de decenas de GB para cargar los pesos en precision completa.
- GPU recomendadas: no disponibles como recomendacion oficial. Por el tamaño del checkpoint (5.3B parametros) y los 15.722 TFLOPs de backbone, se requiere hardware de gama alta (no se especifica modelo concreto en la informacion).
- Encaje en GPU de consumo: no disponible; no se indica que quepa en GPU consumer.
- Opciones de despliegue: paquete y repositorio oficiales `sapiens2` (instalacion con `pip install -e .`), scripts de demo en `sapiens/dense/scripts/demo/normal.sh`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a ViT de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | FLOPs | Embed dim | Capas | Cabezas | Contexto/resolucion | Licencia |
|---|---|---|---|---|---|---|---|
| Sapiens2-0.4B | 0.398 B | 1.260 T | 1024 | 24 | 16 | 1024 x 768 | Sapiens2 License |
| Sapiens2-0.8B | 0.818 B | 2.592 T | 1280 | 32 | 16 | 1024 x 768 | Sapiens2 License |
| Sapiens2-1B | 1.462 B | 4.715 T | 1536 | 40 | 24 | 1024 x 768 | Sapiens2 License |
| Sapiens2-5B (este) | 5.071 B (backbone) | 15.722 T | 2432 | 56 | 32 | 1024 x 768 | Sapiens2 License |

Las alternativas inmediatas son las otras tres variantes de la familia Sapiens2-Surface del mismo autor (Meta), con la misma resolucion de inferencia y licencia, pero menor tamaño y coste computacional. No hay datos de rendimiento comparativo publicados en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; el modelo esta especializado en imagenes centradas en personas, por lo que su rendimiento fuera de ese dominio no esta garantizado.
- Riesgo de alucinacion: no aplica en el sentido textual; al ser un estimador denso de normales, puede producir predicciones geometricamente inconsistentes en oclusiones, iluminacion extrema o resoluciones distintas de 1024 x 768.
- Limitaciones de contexto o idioma: no aplica (modelo de vision); la resolucion de entrada esta fijada a 1024 x 768 con patch 16.
- Restricciones de licencia: la licencia es "other" (Sapiens2 License) con terminos en GitHub; revisar antes de cualquier uso comercial.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-29, por lo que conviene verificar la integridad y procedencia frente al checkpoint oficial de Meta. No se documentan cuantizaciones ni requisitos de hardware explicitos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Amr-185/sapiens2-normal-5b
- Backbone base: https://huggingface.co/facebook/sapiens2-pretrain-5b
- Checkpoint oficial Sapiens2-Surface 5B: https://huggingface.co/facebook/sapiens2-normal-5b
- Coleccion Sapiens2: https://huggingface.co/collections/facebook/sapiens2
- Paper: https://arxiv.org/pdf/2604.21681
- Pagina del proyecto: https://rawalkhirodkar.github.io/sapiens2
- Codigo: https://github.com/facebookresearch/sapiens2
- Guia de estimacion de normales de superficie: https://github.com/facebookresearch/sapiens2/blob/main/docs/NORMAL.md
- Licencia: https://github.com/facebookresearch/sapiens2/blob/main/LICENSE.md
- Variantes de la familia: https://huggingface.co/facebook/sapiens2-normal-0.4b , https://huggingface.co/facebook/sapiens2-normal-0.8b , https://huggingface.co/facebook/sapiens2-normal-1b
