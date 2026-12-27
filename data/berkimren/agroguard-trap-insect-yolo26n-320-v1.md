# berkimren/agroguard-trap-insect-yolo26n-320-v1

## Resumen

`agroguard-trap-insect-yolo26n-320-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26N, en su variante nano, entrenado a una resolucion de 320 px para localizar y contar insectos genericos sobre la superficie de trampas de campo en el marco del proyecto AgroGuard RPI-01. Lo publica el usuario `berkimren` en Hugging Face como linea base reproducible de un pipeline de monitorizacion de plagas, con una unica clase (`insect`) orientada a deteccion y conteo, no a identificacion de especie.

El modelo parte de pesos preentrenados en COCO y se ha entrenado hasta 1 epoca sobre un conjunto de 100 imagenes a plena luz del dia con 4.572 cajas verificadas manualmente (7 imagenes verificadas como vacias), con una particion 65/16/19 (entrenamiento/validacion/prueba) heredada del dia de captura. El resultado publicado no es un detector utilizable: el propio autor advierte en la model card que el entrenamiento no ha aprendido y que los pesos se publican solo por transparencia. Las metricas oficiales del model-index son `mAP@50 = 0.0` y `mAP@50-95 = 0.0`, y las de validacion indican `Precision = 0.0 %` y `Recall = 0.0 %`.

Su relevancia es, por tanto, documental y de trazabilidad: sirve como registro de un experimento fallido o truncado en el marco de un dataset abierto de plagas agricolas bajo CC BY 4.0, y como punto de partida reproducible para reintentar el entrenamiento con mas epocas. No debe desplegarse en produccion ni utilizarse para inferencias reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26N (Ultralytics YOLO26, variante nano), detector de objetos en una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen a 320 px) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos `best.pt` en precision de entrenamiento) |
| Idiomas soportados | no disponible (modelo de vision; etiqueta de clase `insect`) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (Ultralytics) |

## Arquitectura y entrenamiento

Es un detector YOLO26N de Ultralytics, segun la model card, aunque la informacion disponible no detalla los bloques internos ni el numero de parametros. La entrada se fija en 320 px, un compromiso habitual de coste computacional para dispositivos de borde como el Raspberry Pi que sugiere la denominacion RPI-01.

El entrenamiento parte de pesos preentrenados en COCO y se ejecuta hasta 1 epoca sobre 1 GPU, con el dataset `berkimren/agroguard-trap-insect-yolo` (DOI `10.5281/zenodo.23972919`, CC BY 4.0): 100 imagenes diurnas a plena luz con 4.572 cajas verificadas de la clase `insect` y 7 imagenes vacias verificadas, con la particion original 65/16/19. Se realiza en la plataforma EVREN. No se documentan tecnicas de aumento, funciones de perdida, hiperparametros ni proceso de alineacion/RL, y la model card explicita que la corrida no aprendio un detector utilizable.

## Capacidades

- Deteccion de objetos en una unica clase (`insect`) sobre imagenes de superficie de trampa, en principio a 320 px.
- Estimacion de conteo de insectos por imagen mediante el numero de cajas predichas, aunque en el estado publicado el modelo no produce detecciones utiles.
- Inferencia con la API de Ultralytics (`YOLO(...).predict(...)`) y exportacion a formatos compatibles con Ultralytics, no documentada en la model card.
- Sin soporte documentado de identificacion de especie, tool calling, agentes, generacion de texto, vision genérica ni multilingüe.
- No se documentan modos especiales (thinking, audio, segmentacion, pose) mas alla de la tarea `object-detection`.

## Casos de uso

- Linea base reproducible en investigacion: el modelo sirve para citar y comparar un entrenamiento truncado de YOLO26N a 320 px en el pipeline AgroGuard, dado que la model card documenta dataset, particion, epocas y plataforma (EVREN).
- Auditoria de experimentos fallidos: investigadores que quieran entender por que 1 epoca sobre 100 imagenes no basta para aprender deteccion de insectos pueden reproducir la corrida y usar los pesos y metricas como referencia.
- Validacion de pipelines de evaluacion: con `mAP@50 = 0.0` se puede comprobar que el script de evaluacion, el flujo de carga de `best.pt` y la integracion con Hugging Face funcionan sin falsos positivos.
- Pruebas de integracion de infraestructura en borde: verificar que el forward a 320 px y la API de Ultralytics encajan en un dispositivo Raspberry Pi (RPI-01) antes de entrenar un modelo valido.
- Generacion de datos sinteticos de prueba: usar sus salidas nulas como caso de control negativo para validar contadores de detecciones en cuadros de trampas.
- Punto de partida para reentrenamiento: reanudar desde los pesos COCO-pretrained o desde estos en una corrida con mas epocas y aumentos, incrementando el tamano de entrada si el hardware lo permite.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados):

| Metric | Box |
|---|---|
| mAP@50 | 0.0 % |
| mAP@50-95 | 0.0 % |
| Precision | 0.0 % |
| Recall | 0.0 % |

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| insect | no disponible | 0.0 % | 0.0 % |

Dataset de evaluacion: `berkimren/agroguard-trap-insect-yolo`, tarea `object-detection`, nombre en la model card "Generic insect detection and counting on a field trap surface (AgroGuard RPI-01, 1 class)". No se publican comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un YOLO nano a 320 px el consumo tipico es de menos de 1-2 GB en FP16, aunque no hay dato publicado.
- GPU recomendadas: no disponible; el propio modelo no informa de GPU de entrenamiento salvo "1 GPU".
- GPU de consumo: no disponible; no hay datos de VRAM especificos para RTX 4090, 3090, etc.
- Opciones de despliegue: Ultralytics (via API Python y `best.pt`); no se documenta integracion verificada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: al no detectar nada en las evaluaciones, los requisitos de hardware solo aplican al forward del modelo, sin que sea usable para conteo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| agroguard-trap-insect-yolo26n-320-v1 | no disponible | 320 px | mAP@50 0.0 %, mAP@50-95 0.0 % | AGPL-3.0 | Hugging Face (repo 0.0 GB) |
| Otros checkpoints de AgroGuard RPI-01 | no disponible | no disponible | no disponible | no disponible | no disponible |
| YOLO26N con pesos COCO | no disponible | usualmente 640 px | no disponible en la informacion | AGPL-3.0 (Ultralytics) | Paquete Ultralytics |
| Modelos de deteccion de insectos de la misma tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay en la informacion proporcionada comparativas directas de rendimiento con otros modelos de la misma tarea.

## Limitaciones y advertencias

- El modelo no es funcional: las metricas oficiales son 0.0 % en mAP@50 y mAP@50-95, y el propio autor indica que no debe usarse para predicciones.
- Entrenamiento de 1 epoca sobre 100 imagenes; no se ha convergido y no ha aprendido la tarea.
- Solo detecta la clase `insect`; no identifica especies, no cuenta por debajo de 320 px con precision y no esta validado para especies concretas.
- Dominio limitado: imagenes diurnas a plena luz sobre superficie de trampa, con particion por dia de captura; la generalizacion a otras condiciones (noche, iluminacion variable, otras trampas) no esta probada.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere licencia Enterprise de Ultralytics.
- El dataset de entrenamiento es CC BY 4.0 y obliga a citar a Zentrix Lab y Mancic (2026), DOI `10.5281/zenodo.23972919`.
- No se han publicado datos de sesgo, alucinacion, latencia ni cuantizacion.
- Repositorio con 0 descargas y 0 likes; el tamano reportado es 0.0 GB, lo que impide confirmar que el archivo `best.pt` este realmente cargado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/agroguard-trap-insect-yolo26n-320-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/agroguard-trap-insect-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.23972919
- Experimento en EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/tarla-tuzaginda-bocek-tespiti-ve-sayimi-agroguard-rpi-01-1-sinif-cc-by-40-yolo26n
