# ct-tranchau/Rootscope

## Resumen

RootScope es un sistema de clasificación de tipos celulares en raíces de plantas a partir de imágenes de microscopía confocal. Lo desarrolla Tran Chau (afiliación institucional no disponible en la información proporcionada) y se publica en Hugging Face bajo el identificador `ct-tranchau/Rootscope`. El problema que resuelve es la anotación automática de secciones transversales de raíz: el pipeline segmenta cada célula con Cellpose-SAM y asigna una de nueve clases (root cap, epidermis, exodermis, cortex, endodermis, pericycle, stele, xylem, phloem).

Técnicamente no es un modelo único, sino un conjunto de pesos heterogéneo: un backbone DINOv2 ViT-B/14 afinado sobre recortes celulares (`v4/backbone.pt`, 346 MB) y varios clasificadores LightGBM serializados con joblib (`v4/lgbm_*.joblib`, entre 170 y 180 MB cada uno), junto con un modelo de geometría que decide las capas externas a partir de forma, posición y vecindad. El repositorio ocupa 2,9 GB y la librería de carga es `rootscope`, no `transformers`.

Su relevancia es de nicho pero concreta: ofrece una precisión reportada del 0,886 (IC 95 %: 0,864-0,909) y un macro-F1 de 0,858 sobre secciones retenidas, con gestión explícita de la ausencia de exodermis según especie y un informe de confianza por ejecución. La licencia MIT facilita su reutilización en investigación y en pipelines de fenotipado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: backbone DINOv2 ViT-B/14 (transformer de visión) + clasificadores LightGBM (gradient boosting sobre características) + modelo de geometría para capas externas; segmentación previa con Cellpose-SAM |
| Parametros totales | No disponible (el repo contiene pesos de 346 MB para el backbone y 170-180 MB por cada fichero joblib; no se indica el recuento de parámetros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`backbone.pt`) y joblib (`.joblib`) con `meta.json` asociado al backbone |

## Arquitectura y entrenamiento

RootScope combina dos etapas. Primero, Cellpose-SAM segmenta cada célula de la sección transversal de la raíz. Después, un DINOv2 ViT-B/14 afinado sobre recortes celulares extrae representaciones que alimentan clasificadores LightGBM, uno por ronda de refinamiento, con escalador, nombres de características y orden de clases serializados en el propio fichero joblib. Existen tres semillas (42, 1 y 7); la semilla 42 por sí sola reproduce el resultado, y las tres en conjunto lo reproducen de forma completa.

Además del modelo de características completas hay un modelo de geometría (`lgbm_geom_*`) entrenado con la misma sección y el mismo script, que usa solo forma, posición y vecindad, sin intensidad ni embeddings, y que se aplica únicamente a las capas externas. El conjunto de entrenamiento comprende 51.763 células etiquetadas en 27 secciones. Antes del entrenamiento se corrigieron 80 etiquetas (de esas 51.763) cuya clase pintada estaba en la capa equivocada, un artefacto de lectura de los bitmaps de anotación; la corrección mueve la puntuación en retención 0,1 puntos. Tras la clasificación se aplica un suavizado a lo largo de las capas epidermis, exodermis y cortex que sustituye una célula aislada cuando sus dos vecinas en la capa coinciden en otro tipo; los empates se dejan sin tocar. No se menciona RLHF, DPO ni datos de texto: el entrenamiento es supervisado sobre anotaciones de imagen.

## Capacidades

- Segmentación celular en imágenes de microscopía confocal de secciones transversales de raíz mediante Cellpose-SAM.
- Clasificación de cada célula segmentada en nueve tipos: root cap, epidermis, exodermis, cortex, endodermis, pericycle, stele, xylem y phloem.
- Clasificación entre especies: el modelo está entrenado con secciones de varias especies y el paquete decide a partir de la imagen si la capa de exodermis está presente.
- Decisión de presencia de exodermis asistida por tabla de especies cuando se proporciona el nombre de la especie; si la capa no existe, la clase se elimina.
- Refinamiento por contexto de vecindad (ronda 2) y suavizado por capa.
- Estimación de confianza por célula en tres tramos (por encima de 0,99; de 0,9 a 0,99; por debajo de 0,9) con precisión reportada por tramo.
- Generación de informes por ejecución con proporción de células por tramo de confianza, precisión y exhaustividad por clase, decisión de exodermis con su motivo y avisos.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: es un modelo de visión especializado.

## Casos de uso

- Fenotipado de raíces en alto rendimiento: procesar lotes de secciones confocales y obtener el recuento y la proporción de cada tipo celular por sección, lo que permite comparar genotipos o tratamientos sin anotación manual.
- Anotación asistida para biología vegetal: usar la salida del modelo como propuesta inicial y revisar solo las células del tramo de confianza bajo (precisión reportada de 0,49 por debajo de 0,9), reduciendo el trabajo de anotación.
- Estudios de desarrollo y meristemo: el modelo distingue capas y tipos vasculares, útil para cuantificar cambios en la organización radial entre condiciones.
- Análisis comparativo entre especies: con la tabla de especies y la detección automática de exodermis, se pueden comparar especies con y sin exodermis sin reentrenar (en la validación dejando una especie fuera, 16 de 20 secciones sin exodermis se clasificaron como ausente).
- Control de calidad de preparaciones histológicas: el informe por ejecución con avisos y la distribución de confianza sirven para detectar secciones mal teñidas o fuera de foco antes de analizarlas.
- Integración en pipelines de imagen en Python: los pesos en joblib y el backbone en PyTorch permiten cargarlos desde un script propio para procesar directorios de TIFF de forma desatendida.
- Investigación sobre clasificación celular débilmente contextual: el par de modelos (características completas frente a solo geometría) es un punto de partida reproducible para estudiar cuánto aporta la textura frente a la posición espacial.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Ronda 1 (sin contexto de vecindad), accuracy | 0,845 |
| Modelo final, características completas, accuracy | 0,881 (IC 95 %: 0,858-0,905) |
| Modelo final, características completas, macro-F1 | 0,852 |
| Modelo final con modelo de geometría en capas externas, accuracy | 0,886 (IC 95 %: 0,864-0,909) |
| Modelo final con modelo de geometría, macro-F1 | 0,858 |

F1 por clase con el modelo de geometría: root cap 97,8; epidermis 89,2; exodermis 90,5; cortex 93,6; endodermis 89,8; pericycle 87,0; stele 84,2; xylem 71,4; phloem 69,0. Precisión por tramo de confianza en secciones retenidas: por encima de 0,99 → 0,93; de 0,9 a 0,99 → 0,68; por debajo de 0,9 → 0,49. El modelo de geometría mantiene la exhaustividad de exodermis en 0,876 y sube su precisión de 0,84 a 0,93, reduciendo un 6 % las células de capa externa mal etiquetadas. Detección de exodermis dejando una especie fuera: de 20 secciones sin exodermis, 16 ausente, 2 incierta, 2 presente; de 106 con exodermis, 104 presente, 1 incierta, 1 ausente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El backbone DINOv2 ViT-B/14 (346 MB en disco) y los ficheros joblib (170-180 MB cada uno) caben con holgura en una GPU de consumo; el coste dominante es la segmentación con Cellpose-SAM, cuyo requisito no se detalla.
- GPU recomendadas: no disponible. Por tamaño de los pesos, cualquier GPU con 8 GB o más debería ser suficiente; no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño de los ficheros; no se proporciona la cifra exacta de VRAM.
- Opciones de despliegue: paquete Python `rootscope` (descarga los pesos en el primer uso) y carga directa de `backbone.pt` con PyTorch y de los `.joblib` con joblib. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia de categoría, Cellpose-SAM se usa como segmentador dentro del propio pipeline, pero no se ofrecen métricas comparativas frente a otros clasificadores de tipos celulares en raíz.

## Limitaciones y advertencias

- Las clases vasculares son las más difíciles: xylem (F1 71,4) y phloem (69,0), con la mayor parte de la confusión entre ellas.
- El tramo de confianza bajo (por debajo de 0,9) tiene una precisión de solo 0,49; conviene revisar o descartar esas células en producción.
- El modelo depende de la calidad de la segmentación previa con Cellpose-SAM: errores de segmentación se propagan a la clasificación.
- La detección de exodermis no es perfecta: 2 de 20 secciones sin exodermis se marcaron como presentes y 1 de 106 con exodermis se marcó como ausente.
- El suavizado por capa puede ocultar células realmente atípicas aisladas.
- La corrección de etiquetas de entrenamiento (80 células) indica sensibilidad a artefactos de anotación; no se garantiza el mismo comportamiento con protocolos de tinción distintos.
- El modelo está entrenado con un conjunto limitado de especies (27 secciones); el rendimiento en especies no representadas no está caracterizado.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero no se ofrece garantía ni soporte.
- No es un modelo de lenguaje: no acepta prompts de texto ni tiene ventana de contexto; las entradas son imágenes TIFF confocales.

## Enlaces

- Hugging Face: https://huggingface.co/ct-tranchau/Rootscope
- Repositorio GitHub: https://github.com/ct-tranchau/Rootscope
- Contacto del autor: tnchau@vt.edu
