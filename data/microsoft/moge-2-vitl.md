# microsoft/moge-2-vitl

## Resumen

MoGe 2 (Monocular Geometry Estimation, version 2) es un modelo de vision por computador desarrollado por Microsoft Research que estima la geometria 3D de una escena a partir de una unica imagen monocula. La variante `moge-2-vitl` utiliza un backbone ViT-L (Vision Transformer Large) y esta disenada para predecir mapas de profundidad, normales de superficie y puntos 3D metricos con una escala y un sesgo de desplazamiento bien definidos, lo que permite reconstruir geometria consistente sin necesidad de calibracion adicional.

El modelo resuelve un problema clasico de la vision 3D: la ambiguedad de escala inherente a la estimacion de profundidad monocular. MoGe 2 aborda esta limitacion mediante un diseno que produce predicciones metricas directamente utilizables en pipelines de reconstruccion, robotica o realidad aumentada. El repositorio de pesos ocupa aproximadamente 1,3 GB y se distribuye bajo licencia CC BY-NC-SA 4.0, lo que restringe su uso a fines no comerciales.

Este lanzamiento es relevante porque ofrece una alternativa abierta (aunque no comercial) a soluciones propietarias de estimacion de profundidad, con pesos descargables y codigo fuente bajo licencia MIT en el repositorio oficial de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L) como backbone para estimacion de geometria monocula |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | CC BY-NC-SA 4.0 (pesos); MIT para el codigo fuente (salvo modulos DINOv2 bajo Apache 2.0) |
| Formato de pesos | no disponible (repositorio de 1,3 GB) |

## Arquitectura y entrenamiento

MoGe 2 emplea un backbone ViT-L (Vision Transformer Large) para extraer caracteristicas de la imagen de entrada y predecir geometria 3D monocula. El modelo produce representaciones de profundidad, normales y nubes de puntos 3D con escala metrica y desplazamiento definidos, lo que constituye su principal innovacion frente a estimadores de profundidad relativos. El codigo fuente esta disponible en el repositorio oficial `microsoft/MoGe` bajo licencia MIT, con la salvedad de que los modulos DINOv2 estan sujetos a Apache 2.0.

Los pesos se entrenaron sobre una mezcla de datasets publicos: Waymo Open Dataset, Argoverse 2, ARKitScenes, Taskonomy, Structured3D, 3D Ken Burns, Mid-Air, SYNTHIA, ScanNet++ y Synscapes. No se dispone de informacion sobre el numero exacto de tokens, imagenes de entrenamiento, ni sobre el uso de tecnicas de ajuste fino como RLHF o DPO (no aplicables a un modelo de vision). Tampoco se detalla en la informacion disponible si se emplearon tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Estimacion de profundidad monocula a partir de una unica imagen RGB.
- Prediccion de normales de superficie.
- Generacion de nubes de puntos 3D con escala metrica y desplazamiento definidos.
- Reconstruccion geometrica consistente sin calibracion de camara adicional.
- Capacidad de trabajar con escenas de interior y exterior, gracias a la diversidad de datasets de entrenamiento (Waymo, ARKitScenes, ScanNet++, SYNTHIA, etc.).
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.
- No se dispone de informacion sobre soporte de vision multi-imagen, video o audio.

## Casos de uso

- Reconstruccion 3D en robotica: el modelo puede generar nubes de puntos metricas a partir de imagenes monoculares capturadas por camaras de bajo coste, facilitando la navegacion y la planificacion de trayectorias en robots moviles sin necesidad de sensores LiDAR.
- Realidad aumentada y mixta: la estimacion de profundidad y normales permite insertar objetos virtuales de forma coherente con la geometria de la escena real, usando una sola camara RGB.
- Digitalizacion de interiores: con imagenes de ARKitScenes o capturas domesticas, el modelo puede reconstruir la geometria de habitaciones para aplicaciones de diseno de interiores o inventario 3D.
- Conduccion autonoma y analisis de escenas viales: entrenado con Waymo Open Dataset y Argoverse 2, puede estimar profundidad de vehiculos, peatones y carretera en imagenes monoculares para sistemas de percepcion.
- Efectos visuales y postproduccion: generacion de mapas de profundidad para desenfoque de fondo (bokeh), composicion de capas y rotoscopia asistida en pipelines de video.
- Simulacion y gemelos digitales: reconstruccion de entornos 3D a partir de fotografias para simuladores de entrenamiento o gemelos digitales de infraestructuras.
- Analisis de escenas en investigacion: herramienta de referencia para benchmarking de metodos de geometria monocula en entornos academicos, dado su entrenamiento sobre datasets estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio de pesos ocupa 1,3 GB, lo que sugiere que la inferencia en precision completa puede requerir del orden de 2-4 GB de VRAM, aunque este dato no esta confirmado.
- GPU recomendadas: no disponible. Por el tamano del backbone ViT-L, es razonable esperar que funcione en GPUs consumer de gama media-alta (RTX 3060 o superior), pero no hay confirmacion en la informacion disponible.
- Cabe en GPU consumer: no disponible de forma explicita.
- Opciones de despliegue: el codigo fuente esta en `microsoft/MoGe` (GitHub). No se especifican integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoGe 2 ViT-L (microsoft) | no disponible (backbone ViT-L) | no aplica | no disponible | CC BY-NC-SA 4.0 | Pesos en Hugging Face, codigo en GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente en la busqueda proporcionada para establecer una comparativa con modelos alternativos de estimacion de profundidad monocula (como Depth Anything, ZoeDepth o Metric3D). Se recomienda consultar el repositorio oficial de MoGe para obtener datos comparativos.

## Limitaciones y advertencias

- Licencia no comercial: los pesos estan bajo CC BY-NC-SA 4.0, lo que prohibe el uso comercial y exige atribucion y compartir bajo la misma licencia. El codigo fuente es MIT, pero esa licencia no se extiende a los pesos.
- Restricciones de datasets upstream: el modelo se entreno con datasets que incluyen terminos no comerciales o solo de investigacion (Waymo Open Dataset, entre otros). El usuario debe revisar y cumplir los terminos de cada dataset subyacente.
- Atribucion obligatoria a Waymo: el uso del modelo esta sujeto al Waymo Dataset License Agreement for Non-Commercial Use.
- Riesgo de alucinacion geometrica: como todo estimador monocular, puede producir geometria incorrecta en escenas con ambiguedades, superficies reflectantes, texturas repetitivas o condiciones de iluminacion extremas.
- Sesgos de dominio: el rendimiento puede degradarse en dominios poco representados en los datasets de entrenamiento (por ejemplo, escenas submarinas, microscopicas o con camaras no convencionales).
- Sin soporte de lenguaje ni multilingue: no es aplicable a tareas de NLP.
- Caveat para produccion: la licencia no comercial impide su despliegue en productos o servicios comerciales sin autorizacion adicional de Microsoft.

## Enlaces

- Hugging Face: https://huggingface.co/microsoft/moge-2-vitl
- Repositorio oficial en GitHub: https://github.com/microsoft/MoGe
- Licencia MIT del codigo fuente: https://github.com/microsoft/MoGe/blob/main/LICENSE
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Terminos del Waymo Open Dataset: https://waymo.com/open/terms
