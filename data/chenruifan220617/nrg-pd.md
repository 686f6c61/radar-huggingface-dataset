# ChenruiFan220617/NRG-PD

## Resumen

NRG-PD (Non-Rigidly Generated Pixel Detector) es un modelo de vision por computador desarrollado por Chenrui Fan, Qiyang Hu, Luca Scharr y Paolo Favaro, orientado a la deteccion densa de violaciones de rigidez en videos generados. Para cada pixel de un video, el modelo predice el llamado angulo NRG: una medida en grados de cuanto se aleja el contenido de una escena rigida observada a lo largo de la trayectoria de camara del propio video.

Tecnicamente no es un modelo entrenado desde cero, sino un adaptador LoRA de rango 16 aplicado sobre los ultimos 8 bloques de atencion de frames y 8 bloques de atencion global de VGGT-1B (un transformer de reconstruccion 3D de aproximadamente 1.000 millones de parametros), junto con una cabeza DPT inicializada a partir de la cabeza de profundidad de VGGT. Los ficheros publicados contienen unicamente los parametros entrenables (36.849.031 valores en float32, unos 0,4 GB), mientras que los pesos congelados de VGGT-1B se descargan por separado desde `facebook/VGGT-1B`.

Su relevancia actual radica en que proporciona una senal densa a nivel de pixel para auditar la coherencia 3D de videos sinteticos, un problema creciente a medida que los generadores de video producen contenido cada vez mas realista pero con artefactos de rigidez dificiles de detectar. El modelo se distribuye con licencia MIT y se acompana del dataset NRG-Twins y de un paper en arXiv.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VGGT-1B (transformer de reconstruccion 3D) con LoRA de rango 16 en los ultimos 8 bloques de atencion de frames y 8 bloques de atencion global, mas cabeza DPT inicializada desde la cabeza de profundidad de VGGT |
| Parametros totales | 36.849.031 parametros entrenables (float32) en los ficheros publicados; los pesos congelados de VGGT-1B se cargan aparte desde `facebook/VGGT-1B` |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los checkpoints publicados estan en float32) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (tres checkpoints: `nrgpd_seed20261108.safetensors`, `nrgpd_seed20261109.safetensors`, `nrgpd_seed20261110.safetensors`) |

## Arquitectura y entrenamiento

NRG-PD se construye sobre VGGT-1B, un transformer de reconstruccion 3D que procesa secuencias de frames mediante bloques de atencion de frames y bloques de atencion global. Sobre ese backbone congelado se inserta un adaptador LoRA de rango 16 en los ultimos 8 bloques de atencion de frames y en los ultimos 8 bloques de atencion global. La salida densa se genera con una cabeza DPT (Dense Prediction Transformer) inicializada a partir de la cabeza de profundidad original de VGGT, lo que aprovecha el sesgo inductivo de prediccion densa ya aprendido por el backbone.

El entrenamiento se realizo sobre el dataset NRG-Twins, que proporciona verdad de terreno a nivel de pixel para violaciones de rigidez en videos generados. Se publican tres checkpoints correspondientes a tres semillas de entrenamiento (20261108, 20261109 y 20261110), seleccionados por la menor perdida sobre 20 "twins" de validacion. Los pasos de entrenamiento registrados son 2715 para la semilla 20261108 y 3000 para las semillas 20261109 y 20261110. El modelo produce como salida un angulo NRG por pixel, que mide en grados la desviacion respecto a una escena rigida vista a lo largo de la trayectoria de camara del video. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni el uso de tecnicas de RLHF o DPO.

## Capacidades

- Prediccion densa por pixel del angulo NRG: estima en grados cuanto se aleja cada pixel de una escena rigida observada a lo largo de la trayectoria de camara del video.
- Deteccion de violaciones de rigidez en videos generados: separa pixeles NRG (angulo critico mayor o igual a 0,6 grados) de pixeles rigidos (angulo critico menor que 0,075 grados).
- Procesamiento de video como entrada: el modelo consume secuencias de frames de video (por ejemplo, ficheros MP4) y produce una salida densa guardada en formato NPZ.
- Reconstruccion 3D implicita: hereda del backbone VGGT-1B la capacidad de razonar sobre geometria y trayectoria de camara, aunque el modelo publicado no expone directamente esas salidas.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, tool calling, capacidades de agente ni soporte multilingue: es un modelo puramente de vision densa.

## Casos de uso

- Auditoria de calidad en pipelines de generacion de video: integrado como paso de control de calidad, el modelo marca los pixeles donde el contenido generado deja de comportarse como una escena rigida, permitiendo descartar o corregir clips antes de publicarlos.
- Deteccion de artefactos en modelos de video generativo: durante la evaluacion de un generador de video, NRG-PD proporciona una metrica densa y objetiva de coherencia 3D que complementa metricas perceptuales como FVD o CLIPScore.
- Etiquetado y curacion de datasets de video sintetico: el modelo puede filtrar clips con violaciones de rigidez severas antes de incorporarlos a un dataset de entrenamiento, reduciendo el ruido en los datos.
- Investigacion en coherencia 3D: como herramienta de analisis para estudiar que regiones de un video generado rompen la rigidez esperada y correlacionarlas con la trayectoria de camara o el prompt de generacion.
- Control de calidad en postproduccion y efectos visuales: en flujos donde se insertan elementos generados en escenas reales, el modelo senala pixeles cuya geometria no es consistente con el movimiento de camara.
- Benchmarking reproducible de generadores de video: los tres checkpoints con semillas distintas y sus hashes SHA-256 publicados permiten reproducir evaluaciones y comparar generadores bajo una misma referencia.
- Supervision para modelos de reconstruccion 3D: las predicciones densas de angulo NRG pueden usarse como senal auxiliar para entrenar o afinar modelos de reconstruccion y percepcion 3D en presencia de contenido no rigido.

## Benchmarks y rendimiento

El unico resultado publicado en la informacion disponible es el siguiente:

| Metrica | Valor | Detalle |
|---|---|---|
| AUROC por pixel | 0,863 | Checkpoint `nrgpd_seed20261108.safetensors`, evaluado sobre 83 "twins" de test, cada semilla puntuada sobre sus propios pixeles validos |
| Tarea | Separacion de pixeles NRG (angulo critico mayor o igual a 0,6 grados) frente a pixeles rigidos (angulo critico menor que 0,075 grados) | — |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni metricas adicionales como precision, recall o F1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Los ficheros LoRA publicados ocupan unos 0,4 GB en float32, pero la inferencia requiere cargar ademas el backbone VGGT-1B completo (aproximadamente 1.000 millones de parametros), lo que en float32 supone del orden de 4 GB solo en pesos, mas las activaciones de los frames procesados.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del backbone (VGGT-1B), se espera que requiera GPU con al menos 8-16 GB de VRAM, aunque el dato no esta confirmado.
- Cabe en GPU de consumo: no disponible; depende de la longitud de la secuencia de frames y de la precision usada.
- Opciones de despliegue: el flujo oficial documentado es el repositorio `Sosekie/NRG-Twins` con el modulo `nrgpd.infer` (`python -m nrgpd.infer video.mp4 --weights nrgpd_seed20261108.safetensors --out pred.npz`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de vision densa de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con modelos similares. El modelo se presenta como una adaptacion especifica de VGGT-1B para prediccion densa de violaciones de rigidez, y no se dispone de datos de rendimiento de alternativas en la misma tarea.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NRG-PD | 36,8 M entrenables sobre VGGT-1B (1B congelado) | no disponible | AUROC por pixel 0,863 en 83 twins de test | MIT | Hugging Face (`ChenruiFan220617/NRG-PD`) |
| VGGT-1B | 1B | no disponible | no disponible para esta tarea | no disponible en la informacion | Hugging Face (`facebook/VGGT-1B`) |
| Alternativas de deteccion de rigidez en video | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no es autocontenido: los ficheros publicados solo contienen los parametros LoRA y la cabeza DPT; es obligatorio descargar los pesos congelados de VGGT-1B desde `facebook/VGGT-1B` en la revision `860abec7937da0a4c03c41d3c269c366e82abdf9` para poder ejecutarlo.
- La evaluacion publicada se limita a 83 "twins" de test y a una unica metrica (AUROC por pixel de 0,863 con la semilla 20261108); no hay datos de precision, recall ni de robustez en dominios distintos al dataset NRG-Twins.
- El modelo esta entrenado especificamente sobre videos generados del dataset NRG-Twins; su generalizacion a videos reales, a otros generadores o a dominios visuales distintos no esta documentada.
- No se dispone de informacion sobre sesgos, comportamiento en escenas con movimiento no rigido legitimo (personas, fluidos, deformaciones) ni sobre falsos positivos en ese tipo de contenido.
- No hay informacion sobre requisitos de hardware, latencia ni consumo de memoria, lo que dificulta planificar su despliegue en produccion.
- La licencia MIT permite uso comercial, pero al depender de VGGT-1B conviene verificar la licencia y condiciones de uso de los pesos base de `facebook/VGGT-1B` antes de un despliegue comercial.
- El modelo no procesa lenguaje ni texto: no debe esperarse soporte multilingue, tool calling ni capacidades conversacionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChenruiFan220617/NRG-PD
- Dataset NRG-Twins: https://huggingface.co/datasets/ChenruiFan220617/NRG-Twins
- Paper en arXiv: https://arxiv.org/abs/2611.32431
- Repositorio de codigo: https://github.com/Sosekie/NRG-Twins
- Pesos base VGGT-1B: https://huggingface.co/facebook/VGGT-1B (revision 860abec7937da0a4c03c41d3c269c366e82abdf9)
