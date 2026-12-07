# espnet/esc50_esp2_cls_train_cls_beats_iter3_omniio_fold1

## Resumen

El modelo `espnet/esc50_esp2_cls_train_cls_beats_iter3_omniio_fold1` es un clasificador de audio desarrollado por el proyecto ESPnet (autor del bundle: Masao-Someki) dentro de la receta `egs3/esc50/esp2_cls`. No es un modelo generativo de lenguaje, sino un sistema de clasificacion de eventos acusticos entrenado sobre el corpus ESC-50 (Environmental Sound Classification), que contiene 2.000 grabaciones de 50 clases de sonidos ambientales. El modelo recibe una senal de audio y devuelve una etiqueta de clase.

Tecnicamente se trata de un encoder BEATs (BEATs_iter3, un transformer preentrenado en audio) con una cabeza de clasificacion lineal con pooling de media. Cuenta con 90.350.898 parametros totales (361,4 MB en float32), de los cuales practicamente todos son entrenables. La innovacion principal no esta en el modelo en si, sino en el empaquetado como bundle reproducible de ESPnet3 con pipeline de inferencia unificado (`InferenceModel`).

Su relevancia es acotada: es un artefacto de investigacion ligado a una rama de desarrollo de ESPnet (`pr-6762-takeover`), con cero descargas y sin licencia declarada. Resulta util como referencia para reproducir el flujo de clasificacion de audio de ESPnet3 y como baseline de clasificacion acustica con BEATs, pero no esta pensado para uso en produccion ni para tareas de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder BEATs (transformer de audio) + decoder lineal con pooling de media |
| Parametros totales | 90.350.898 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente del frontend; no especificada) |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no disponible (clasificacion de eventos acusticos, no lenguaje) |
| Licencia | no disponible |
| Formato de pesos | Bundle de ESPnet3 (`model_pack`); pesos en torch.float32, sin safetensors ni GGUF declarados |
| Tamano del repositorio | 0,7 GB |
| Frecuencia de muestreo | 16.000 Hz |
| Tipo de clasificacion | Multi-clase |
| Corpus | ESC-50 (50 clases de sonidos ambientales) |
| Fold de validacion cruzada | fold1 |
| Inicializacion | BEATs_iter3 preentrenado + Xavier normal en la cabeza |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder clasico de ESPnet. El encoder es BEATs (BEATs_iter3), un transformer preentrenado en audio cuyos pesos se cargan desde `BEATs_iter3.pt`. Sobre las caracteristicas del encoder se aplica un decoder lineal con pooling de media y dropout de 0,1. El frontend usa fbank con media 11,72215 y desviacion tipica 10,60431, y aplica SpecAugment con time warping y una mascara temporal (hasta el 6 % de la longitud), ademas de un `roll_augment` con intervalo de 16.000 muestras (1 segundo) para aumentar la robustez frente a desplazamientos temporales. El encoder incorpora ademas layer-wise gradient decay (0,2), encoder layerdrop (0,1) y dropout 0,0.

El entrenamiento se realizo con AdamW (lr 1e-4, weight decay 0,01, betas 0,9/0,98), scheduler CosineAnnealingWarmupRestarts (300 pasos de warmup, ciclo de 6.000 pasos, lr maximo 1e-4 y minimo 5e-6), batch de 128 con 4.000.000 de bins y hasta 700 epocas, seleccionando el mejor checkpoint por `valid/acc`. Se entreno en un unico dispositivo (1 GPU, 1 nodo) sobre el split `train` del fold1 de ESC-50, con validacion en el split `valid`. No se documenta el numero de tokens ni de horas de audio, ni el uso de RLHF o DPO (no aplica en una tarea de clasificacion supervisada).

## Capacidades

- Clasificacion de eventos acusticos en 50 clases de sonido ambiental (ESC-50: animales, lluvia, cristales, sirenas, musica, electrodomesticos, etc.).
- Entrada de audio a 16 kHz mediante fbank; salida de etiqueta unica (clasificacion multi-clase, no multietiqueta).
- Inferencia mediante la API de ESPnet3: `InferenceModel.from_pretrained(...)` y llamada con `{"speech": "speech.wav"}`.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no aplica (no procesa lenguaje).
- Capacidades especiales: aumento de datos integrado (SpecAugment, roll augment) durante el entrenamiento; no dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Clasificacion de sonidos ambientales en investigacion acustica: usar el modelo como baseline reproducible sobre el fold1 de ESC-50 para comparar nuevas arquitecturas de clasificacion con BEATs; su AUC de 99,63 en test facilita la comparacion.
- Etiquetado automatico de datasets de audio ambiental: procesar lotes de grabaciones cortas y asignar una de las 50 clases para preanotar corpus y reducir el trabajo manual de revision.
- Monitorizacion acustica urbana: detectar sirenas, trafico, obras o gritos en grabaciones de sensores desplegados en ciudad, aprovechando que el modelo esta entrenado en clases como sirenas, martillos o taladros.
- Vigilancia de entornos industriales: identificar sonidos de maquinaria, alarmas o roturas en flujos de audio continuos, con un coste computacional bajo (90 M de parametros, 361 MB en float32).
- Deteccion de eventos en dispositivos de borde: el tamano reducido del modelo permite integrarlo en Raspberry Pi o mini-PC con CPU, aunque requiere convertir el bundle de ESPnet a un runtime mas ligero (no se proporcionan pesos GGUF/ONNX).
- Docencia y replicacion de pipelines ESPnet3: servir como ejemplo completo de la receta `egs3/esc50/esp2_cls`, incluyendo configuracion de entrenamiento, empaquetado y API de inferencia.
- Preprocesado para sistemas de audio mas complejos: usar las etiquetas de sonido ambiental como caracteristica auxiliar en pipelines de monitorizacion o analitica de medios.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test del fold1 de ESC-50:

| Metrica | Valor |
|---|---|
| AUC | 99,63 |
| MacroF1 | 93,54 |
| UA (unweighted accuracy) | 94,0 |
| WA (weighted accuracy) | 94,0 |
| mAP | 95,93 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible; los valores anteriores corresponden unicamente a este modelo sobre su propio split de test.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en float32 (361,4 MB de pesos mas activaciones y buffers de audio). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para lotes grandes, cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente todas, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: el bundle esta pensado para la libreria `espnet3` (API `InferenceModel`). No se proporcionan pesos en GGUF, ONNX ni safetensors, por lo que llama.cpp, Ollama o vLLM no son aplicables directamente; seria necesario exportar el modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo orientativo de categoria:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| esc50_esp2_cls_train_cls_beats_iter3_omniio_fold1 | 90,35 M | no disponible | Clasificacion audio (ESC-50) | no disponible | Hugging Face (ESPnet) |
| Alternativas de la misma categoria (p. ej. AST, PANNs, otros clasificadores ESC-50) | no disponible | no disponible | Clasificacion audio | no disponible | no disponible |

No se han publicado comparativas con modelos similares en la informacion disponible.

## Limitaciones y advertencias

- Modelo de investigacion con cero descargas y cero likes: no hay evidencia de uso ni validacion externa.
- Licencia no declarada: no se puede asumir uso comercial; es imprescindible contactar con el autor o revisar el repositorio ESPnet antes de cualquier despliegue productivo.
- Entrenado exclusivamente sobre ESC-50 (2.000 grabaciones, 50 clases): el dominio esta muy acotado y el rendimiento fuera de esas clases o condiciones acusticas sera pobre.
- Clasificacion multi-clase de etiqueta unica: no detecta multiples eventos simultaneos en una misma grabacion.
- El bundle proviene de una rama de desarrollo (`pr-6762-takeover`, git dirty): la reproducibilidad exacta no esta garantizada.
- Sin pesos en formatos estandar (GGUF, ONNX, safetensors): el despliegue esta atado al ecosistema ESPnet3.
- Riesgo de sobreajuste al fold1: los resultados de test corresponden a un unico fold de validacion cruzada y no se han publicado medias sobre los cinco folds.
- No procesa lenguaje: no es adecuado para tareas de texto, codigo o razonamiento, pese a que su ficha pueda confundirse con la de un LLM.
- No se documentan sesgos especificos del dataset ESC-50 en la informacion disponible, aunque la composicion del corpus condiciona las clases reconocibles.

## Enlaces

- Hugging Face: https://huggingface.co/espnet/esc50_esp2_cls_train_cls_beats_iter3_omniio_fold1
- Repositorio ESPnet: https://github.com/espnet/espnet
- Paper de ESPnet (Interspeech 2018): https://doi.org/10.21437/Interspeech.2018-1456
- Corpus ESC-50: https://github.com/karolpiczak/ESC-50
- Paper de BEATs: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible
