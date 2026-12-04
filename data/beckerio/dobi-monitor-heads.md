# Beckerio/dobi-monitor-heads

## Resumen

DOBI monitor heads es un conjunto de 12 cabezas de monitorizacion (monitor heads) publicadas por Stefan Becker (usuario Beckerio) como artefactos del articulo "Detector Operating Behavior Inference via Data-Space Sampling" (arXiv:2611.34252). No se trata de un modelo generativo ni de un detector autonomo, sino de modulos ligeros que leen las caracteristicas intermedias de un detector YOLOv10-N congelado y predicen, a partir de una unica imagen sin etiquetar, la curva completa de respuesta del detector frente al umbral de confianza: recall, FPR, FPPI, precision y F1.

El problema que resuelve es la seleccion de umbrales de operacion en produccion: en lugar de fijar un umbral global, el sistema permite escoger por imagen un punto de operacion ajustado a una politica concreta (mejor F1, presupuesto de FPPI). Las cabezas se entrenaron sobre COCOMiniPerson-D, un subconjunto de COCO-2017 filtrado a la clase persona y degradado sinteticamente con 17 tipos de corrupcion en severidades 3-5.

La relevancia es acotada y muy especifica: son pesos de investigacion (repo de 0,1 GB, sin descargas ni likes en el momento de la consulta) que solo funcionan junto al release sin modificar `yolov10n.pt` de Ultralytics y al codigo del repositorio `beckerio/dobi`. La licencia es AGPL-3.0 por herencia del detector base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas de monitorizacion sobre caracteristicas congeladas de YOLOv10-N (canales 64, 128, 256); variantes PCHIP-16, interpolacion lineal y baseline PC1 |
| Parametros totales | no disponible (no se publica el recuento; el repo completo ocupa 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: mapas de caracteristicas de una imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | AGPL-3.0 para los pesos; Apache-2.0 para el codigo de las cabezas |
| Formato de pesos | checkpoints PyTorch `.pt` con `monitor_state_dict`, `train_args`, `tau_grid` y `subsets_info` |

## Arquitectura y entrenamiento

Cada cabeza toma las caracteristicas agrupadas (pooled) de tres niveles del backbone de YOLOv10-N (64, 128 y 256 canales) y produce la respuesta del detector a lo largo de una rejilla de umbrales `tau_grid`. La salida se decodifica con `decode_monitor_output` en curvas de recall, FPPI y F1 frente al umbral, y `select_operating_threshold` elige el punto de operacion segun la politica ("f1" o presupuesto de FPPI). Se publican tres familias: PCHIP-16 (la propuesta DOBI, interpolacion spline monotona), interpolacion lineal y un baseline PC1 de comportamiento.

El entrenamiento se realizo sobre COCOMiniPerson-D, subconjunto de COCO-2017 con solo la clase persona y degradaciones sinteticas (17 tipos de corrupcion, severidades 3-5). Hay tres semillas por familia (s0, s1, s2) y tres variantes leave-one-degradation-out que excluyen gaussian noise, glass blur o fog del entrenamiento. Los pesos son identicos bit a bit a los checkpoints del articulo; se eliminaron el estado del optimizador y el historial de perdida. El detector YOLOv10-N permanece congelado y sin modificar.

## Capacidades

- Prediccion de la curva umbral completa (recall, FPR, FPPI, precision, F1) de YOLOv10-N para una imagen individual sin etiquetas.
- Seleccion por imagen de umbrales de operacion segun politica (mejor F1 o presupuesto de FPPI).
- Monitorizacion de deriva del detector bajo degradaciones de imagen (ruido gaussiano, glass blur, niebla, etc.).
- Evaluacion sin ground truth: no requiere anotaciones para estimar el comportamiento del detector.
- Variantes LODO para estudiar generalizacion ante corrupciones no vistas.
- Reproducibilidad por semilla (tres seeds por familia).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Monitorizacion en produccion de un detector de personas: desplegar la cabeza junto a YOLOv10-N para estimar por fotograma si el detector esta operando en su regimen esperado y disparar alertas cuando la curva de F1 cae por debajo de un umbral.
- Ajuste dinamico de umbral por imagen: en lugar de un umbral global fijo, elegir por imagen el umbral que maximiza F1 o que respeta un presupuesto de FPPI, usando `select_operating_threshold`.
- Deteccion de deriva ante degradaciones ambientales: usar las variantes LODO (niebla, glass blur, ruido) para cuantificar cuanto se degrada el detector ante condiciones no vistas y decidir si reentrenar.
- Auditoria de sistemas de vision ya desplegados: estimar el comportamiento del detector sobre trafico real sin etiquetar, aprovechando que la cabeza no necesita ground truth.
- Investigacion en evaluacion de detectores: reproducir los experimentos del articulo con las tres semillas y las tres familias de cabezas para comparar PCHIP-16 frente a interpolacion lineal y baseline PC1.
- Control de calidad en pipelines de anotacion: priorizar imagenes donde la curva predicha indica alto FPPI para revision humana, reduciendo el coste de etiquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo arXiv:2611.34252 para los resultados del estudio principal, pero no incluye tablas de metricas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; las cabezas son modulos ligeros que operan sobre mapas de caracteristicas de 64, 128 y 256 canales. El coste dominante es el del detector YOLOv10-N subyacente, no la cabeza.
- GPU recomendadas: cualquier GPU con suficiente memoria para YOLOv10-N (una RTX 3060 o superior es suficiente en la practica); las cabezas en si pueden ejecutarse en CPU, como muestra el ejemplo de la model card con `map_location="cpu"`.
- Cabe en GPU de consumo: si, incluidas GPUs de gama media y baja, porque el modelo pesado es el detector.
- Opciones de despliegue: el codigo oficial es el repositorio `beckerio/dobi` (entorno conda + `pip install --no-deps -e .`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modulo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DOBI monitor heads (este) | Cabezas de monitorizacion sobre YOLOv10-N | no disponible | no aplica | AGPL-3.0 (pesos) / Apache-2.0 (codigo) | Hugging Face + GitHub |
| YOLOv10-N (Ultralytics) | Detector de objetos | no disponible en la informacion | no aplica | AGPL-3.0 | Release oficial de Ultralytics |
| Alternativas de monitorizacion de detectores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos de monitorizacion comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- No son modelos autonomos: requieren el `yolov10n.pt` sin modificar (SHA-256 `11287ed0...`) y el codigo de `beckerio/dobi`; sin ambos no funcionan.
- Entrenados y evaluados solo para un detector (YOLOv10-N), una clase (persona) y degradaciones sinteticas derivadas de COCO (17 tipos, severidades 3-5); su comportamiento con otros detectores, clases o condiciones no esta cubierto por la evaluacion del articulo.
- Licencia AGPL-3.0 en los pesos por herencia del detector base y del codigo de entrenamiento; el uso comercial implica obligaciones de la AGPL. La nota de la model card no constituye asesoramiento legal.
- Riesgo de extrapolacion: las predicciones de curva pueden no ser fiables fuera del dominio de entrenamiento (condiciones reales no sinteticas, otras camaras, otras clases).
- Sin datos publicados de benchmarks en el repositorio; la validacion cuantitativa debe consultarse en el articulo.
- Sin descargas ni likes en el momento de la consulta: ecosistema minimo, poca validacion externa.
- No aplica a tareas de generacion de texto, codigo, vision general ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Beckerio/dobi-monitor-heads
- Articulo: https://arxiv.org/abs/2611.34252
- Repositorio de codigo: https://github.com/beckerio/dobi
- Pesos del detector YOLOv10-N: https://github.com/ultralytics/assets/releases/download/v8.3.0/yolov10n.pt
