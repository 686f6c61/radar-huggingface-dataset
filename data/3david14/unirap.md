# 3David14/UniRAP

## Resumen

UniRAP es un modelo de segmentación de imágenes y vídeo guiada por texto, orientado a robótica y visual grounding, publicado por el usuario 3David14 en Hugging Face. Se construye como un fine-tuning del backbone visión-lenguaje UniPixel-3B (PolyU-ChenLab/UniPixel-3B) al que se añaden cabezas específicas de tarea y un decodificador SAM2, dando lugar a varios submodelos empaquetados en el mismo repositorio.

El modelo resuelve la tarea de segmentar objetos a partir de descripciones en lenguaje natural y, en algunas variantes, de generar además cajas y puntos de agarre (grasps) para manipulación robótica. Su relevancia radica en que unifica segmentación guiada por texto, affordance y grasping en un único paquete de inferencia, con ramas separadas para distintos escenarios (con y sin prompt visual).

El repositorio ocupa 67,7 GB e incluye cinco carpetas de modelo (UniRAP-Seg, UniRAP-Affordance, UniRAP-Visual-Ref, UniRAP-No-Visual-Ref y UniRAP-Unified). No se dispone de datos publicados sobre número de parámetros exactos, licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone visión-lenguaje UniPixel-3B + decodificador SAM2 + cabezas de tarea |
| Parametros totales | no disponible (modelo base UniPixel-3B; tamaño del repo 67,7 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

UniRAP se organiza en cinco variantes dentro del repositorio, cada una con el backbone visión-lenguaje, SAM2, cabezas de tarea y procesador: UniRAP-Seg (segmentación de imagen y vídeo guiada por texto), UniRAP-Affordance (segmentación y razonamiento de affordance), UniRAP-Visual-Ref (segmentación y grasping con prompt visual), UniRAP-No-Visual-Ref (segmentación y grasping guiados por texto sobre RealVLG) y UniRAP-Unified (modelo experimental S4 con 158 tensores de decodificador de máscara procedentes de S5, sin fine-tuning conjunto).

El entrenamiento parte de UniPixel-3B y emplea los datasets PolyU-ChenLab/UniPixel-SFT-1M, wudongming/RAGNet y 3David14/RealVLG-11B-Clean. La guía de entrenamiento del repositorio cubre la inicialización, la conversión de RAGNet y las ramas de entrenamiento separadas. RealVLG-11B-Clean se usa como dataset de evaluación en esta release. No se dispone de detalles sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Segmentación de imágenes guiada por texto mediante prompts en lenguaje natural.
- Segmentación de vídeo guiada por texto (variante UniRAP-Seg).
- Segmentación de affordance y razonamiento asociado (variante UniRAP-Affordance).
- Segmentación y generación de puntos de agarre (grasps) para robótica.
- Segmentación y grasping con prompt visual (UniRAP-Visual-Ref) y sin prompt visual (UniRAP-No-Visual-Ref).
- Salida estructurada con máscaras, cajas delimitadoras y grasps (atributos `masks`, `boxes`, `grasps` en la API de inferencia).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Manipulación robótica en almacén: dado un prompt como "segmenta la caja azul junto a la estantería", el modelo devuelve máscara, caja y punto de agarre que un brazo robótico puede usar para planificar la pinza. La variante UniRAP-No-Visual-Ref está pensada exactamente para este flujo guiado por texto.
- Pick-and-place con prompt visual: en un entorno donde ya se ha detectado un objeto de referencia, UniRAP-Visual-Ref permite segmentar y calcular el agarre de un objeto relacionado ("el objeto a la derecha de este"), útil en células de montaje con cámara fija.
- Segmentación interactiva en vídeo para robótica móvil: UniRAP-Seg permite seguir objetos descritos en texto a lo largo de secuencias de vídeo, aplicable a seguimiento de personas u obstáculos en robots de servicio.
- Análisis de affordance en automatización: UniRAP-Affordance identifica qué partes de un objeto son manipulables (asa, botón, tirador), lo que sirve para generar planes de interacción en robots domésticos o industriales.
- Etiquetado automático de datasets de robótica: el modelo puede preanotar máscaras y cajas sobre imágenes de cámaras robóticas a partir de descripciones textuales, acelerando la creación de datasets de grounding para entrenamiento posterior.
- Evaluación de percepción en pipelines de investigación: el repositorio incluye informes de evaluación y un CSV de puntuaciones que permiten comparar las cinco variantes sobre datasets como RealVLG-11B-Clean, útil para seleccionar la rama adecuada antes de desplegar.
- Prototipado de interfaces de percepción en simulación: al exponer una API Python sencilla (`UniRAP.from_pretrained` + `predict`), se puede integrar en entornos simulados para validar prompts y umbrales antes de pasar a hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a los informes del repositorio de GitHub (reports/README.md y reports/scores.csv), pero no se incluyen cifras en la información proporcionada. La propia model card advierte de que el solapamiento en el espacio de imagen y la precisión anotada de los grasps no establecen rendimiento físico, y que los datos Kinect limpiados difieren del benchmark original del paper.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio pesa 67,7 GB e incluye cinco variantes con backbone de 3B y SAM2; cada carpeta individual sería sustancialmente menor, pero no se detalla el tamaño por carpeta.
- GPU recomendadas: no disponible. Por el tamaño del backbone (3B) y la presencia de SAM2, se requeriría al menos una GPU con suficiente VRAM para cargar el backbone y el decodificador; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el paquete Python `unirap` del repositorio de GitHub, con carga mediante `UniRAP.from_pretrained` y selección de subcarpeta por tarea. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con modelos alternativos. Como referencia cualitativa, el propio repositorio menciona cinco variantes internas de UniRAP (Seg, Affordance, Visual-Ref, No-Visual-Ref y Unified) que compiten entre sí según la tarea, pero no se ofrecen comparaciones con modelos externos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UniRAP | no disponible (base 3B) | no disponible | no disponible | no disponible | Hugging Face (3David14/UniRAP) |
| Alternativas externas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no especificada: la model card indica que deben seguirse los términos de los modelos y datasets upstream (UniPixel-3B, UniPixel-SFT-1M, RAGNet, RealVLG-11B-Clean), pero no se declara una licencia propia, lo que supone un riesgo para uso comercial.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no se documenta; al ser un modelo de segmentación, el riesgo principal es segmentar regiones incorrectas ante prompts ambiguos, aunque no se cuantifica.
- Limitaciones de contexto o idioma: no disponible; los idiomas soportados no se especifican.
- Advertencia del autor: el solapamiento en el espacio de imagen y la precisión anotada de los grasps no establecen rendimiento físico real en robots.
- Los datos Kinect limpiados difieren del benchmark original del paper, por lo que las comparaciones con resultados publicados previos pueden no ser directas.
- La variante UniRAP-Unified es experimental (S4 con tensores de S5 y sin fine-tuning conjunto), por lo que su fiabilidad puede ser menor que la de las ramas específicas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- Tamaño del repositorio de 67,7 GB: requiere espacio en disco considerable y gestión cuidadosa de las subcarpetas por tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/3David14/UniRAP
- Repositorio de código: https://github.com/lif314/UniRAP
- Paper: https://arxiv.org/abs/2610.29768
- Informes de evaluación: https://github.com/lif314/UniRAP/tree/main/reports
- Resultados de los cinco modelos: https://github.com/lif314/UniRAP/blob/main/reports/README.md
- CSV de puntuaciones: https://github.com/lif314/UniRAP/blob/main/reports/scores.csv
- Comprobaciones de datasets: https://github.com/lif314/UniRAP/blob/main/reports/data.md
- Guía de entrenamiento: https://github.com/lif314/UniRAP/blob/main/TRAINING.md
- Modelo base: https://huggingface.co/PolyU-ChenLab/UniPixel-3B
