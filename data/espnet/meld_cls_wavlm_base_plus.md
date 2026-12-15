# espnet/meld_cls_wavlm_base_plus

## Resumen

`espnet/meld_cls_wavlm_base_plus` es un modelo de clasificacion de audio publicado por el proyecto ESPnet, empaquetado como bundle de inferencia listo para usar mediante la libreria `espnet3`. El modelo combina un frontend preentrenado WavLM (`wavlm_base_plus`, con extraccion de caracteristicas multicapa) con un encoder transformer de 4 bloques y una capa de salida lineal para clasificacion multiclase. Se ha entrenado sobre el corpus MELD (Multimodal EmotionLines Dataset), orientado a la clasificacion de emociones en audio conversacional.

El modelo tiene 95.801.220 parametros totales (todos entrenables, 383,2 MB en `float32`) y un diseno compacto: el frontend WavLM permanece congelado durante el entrenamiento (`freeze_param: frontend.upstream`) y solo se ajustan el transformer y la cabeza de clasificacion. Su relevancia radica en que ejemplifica el flujo de publicacion de ESPnet3: un experimento reproducible de la receta `egs3/meld/cls` empaquetado con configuracion de entrenamiento completa y metricas de validacion y test.

Es un modelo de nicho, con 37 descargas y sin likes en el momento de la consulta, pensado para investigacion en reconocimiento de emociones y para servir como referencia reproducible de la receta MELD en ESPnet3, no como un sistema listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WavLM `wavlm_base_plus` congelado (frontend s3prl, `multilayer_feature: true`) + encoder transformer (4 bloques, `output_size` 128, 4 cabezas, `linear_units` 1024, dropout 0,4) + decoder lineal |
| Parametros totales | 95.801.220 (100 % entrenables; 383,2 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio; duracion filtrada entre 0,1 s y 20 s) |
| Tipos de cuantizacion | No disponible; el bundle se distribuye en `torch.float32` al 100 % |
| Idiomas soportados | No disponible (corpus MELD, grabaciones en ingles segun el dataset original, no confirmado en la model card) |
| Licencia | No disponible |
| Formato de pesos | Bundle `model_pack` de ESPnet3 (`InferenceModel.from_pretrained`), pesos en `torch.float32` |

Otros datos tecnicos: 308 modulos (250 hojas), 0 buffers, `DType composition: torch.float32 (100.0%)`, tamano del repo 0,4 GB.

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de ESPnet para clasificacion de audio: un frontend `s3prl` con el modelo preentrenado WavLM (`wavlm_base_plus`) que extrae representaciones multicapa del audio a 16 kHz, seguido de normalizacion `utterance_mvn`, un encoder transformer de 4 bloques (dimension 128, 4 cabezas de atencion, 1024 unidades lineales, dropout 0,4, `input_layer: linear`) y un decoder lineal para clasificacion multiclase. El frontend WavLM esta congelado (`freeze_param: frontend.upstream`), de modo que el entrenamiento ajusta unicamente el transformer y la cabeza de clasificacion.

El entrenamiento se realizo con la receta `egs3/meld/cls` sobre el corpus MELD, con filtrado de duraciones (`min_wav_duration: 0.1`, `max_wav_duration: 20`), optimizador Adam (`lr: 0.001`, `weight_decay: 0`), scheduler `WarmupLR` con 3180 pasos de calentamiento, `batch_size` 32, `batch_bins` 4.000.000, `gradient_clip_val` 5,0, hasta 30 epocas con `EarlyStopping` sobre `valid/acc` (paciencia 5) y seleccion del mejor modelo por `valid/acc`. No se indica en la model card el numero de tokens o de horas de audio utilizadas, ni si hubo tecnicas de ajuste adicional como RLHF o DPO (no aplicables a una tarea de clasificacion).

## Capacidades

- Clasificacion de audio multiclase (`classification_type: multi-class`), orientada a emociones en el corpus MELD.
- Extraccion de caracteristicas de audio mediante WavLM `wavlm_base_plus` con representaciones multicapa.
- Entrada de audio a 16 kHz con normalizacion por enunciado (`utterance_mvn`).
- Inferencia mediante la API de publicacion de ESPnet3 (`InferenceModel.from_pretrained`).
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No dispone de tool calling, function calling, modo agente ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No dispone de modo thinking ni de procesamiento de audio-vision conjunta.

## Casos de uso

- Clasificacion de emociones en conversaciones: el modelo recibe audio (0,1-20 s por segmento) y devuelve la etiqueta de emocion segun las clases del corpus MELD; es adecuado para investigacion en reconocimiento de emociones en habla conversacional.
- Reproduccion de experimentos ESPnet3: el bundle incluye la configuracion completa de entrenamiento (`recipe_dir`, `exp_dir`, hiperparametros), lo que permite reproducir o comparar la receta `egs3/meld/cls` en nuevos entornos.
- Linea base para benchmarking: sirve como referencia con metricas publicadas (AUC 70,05 en test, MacroF1 26,17) para comparar modelos de clasificacion de emociones sobre MELD.
- Prototipado de analisis de sentimiento en audio: integrable en pipelines de investigacion para etiquetar clips cortos de conversacion y analizar la distribucion de emociones en un conjunto de grabaciones.
- Extraccion de caracteristicas para modelos posteriores: el frontend WavLM con representaciones multicapa puede reutilizarse como extractor de embeddings de audio para tareas aguas abajo.
- Demostraciones y validacion de la libreria ESPnet3: el modelo ilustra el flujo `InferenceModel.from_pretrained` y el empaquetado `model_pack`, util para equipos que quieran publicar sus propios modelos en el ecosistema ESPnet.

## Benchmarks y rendimiento

Resultados publicados en la model card (metricas sobre MELD):

| Dataset | AUC | MacroF1 | UA | WA | mAP |
|---|---|---|---|---|---|
| test | 70,05 | 26,17 | 25,44 | 52,72 | 28,3 |
| valid | 69,57 | 26,07 | 26,07 | 48,55 | 30,45 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el bundle pesa 383,2 MB en `float32`; con overhead de activaciones y del frontend WavLM, se estima un uso inferior a 2 GB de VRAM (estimacion propia, no confirmada en la model card).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el modelo cabe en GPU de consumo como GTX 1660, RTX 3060 o superiores.
- Cabe en GPU de consumo: si, con margen amplio.
- Opciones de despliegue: inferencia mediante `espnet3.publication.InferenceModel`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de clasificacion de audio de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna, el propio modelo reporta metricas sobre MELD (AUC 70,05 en test), pero no se han incluido resultados de alternativas como wav2vec2, HuBERT o WavLM fine-tuned para clasificacion de emociones, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse con el autor antes de cualquier uso en produccion.
- Metricas bajas en clasificacion: MacroF1 de 26,17 y UA de 25,44 en test indican un rendimiento limitado en clases minoritarias, probablemente por desbalanceo del corpus MELD.
- Sesgos conocidos: no documentados en la model card; al entrenarse sobre MELD (conversaciones en ingles, dominio especifico), es probable que el modelo no generalice bien a otros idiomas, dominios o condiciones acusticas.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas en audio fuera de dominio.
- Limitaciones de contexto: entrada de audio filtrada entre 0,1 s y 20 s; clips mas largos o mas cortos no estan cubiertos por el preprocesado de entrenamiento.
- Caveat para produccion: el modelo es un artefacto de investigacion con 37 descargas y sin soporte declarado; no se recomienda su uso en produccion sin validacion adicional.
- El frontend WavLM esta congelado, lo que limita la adaptacion del modelo a dominios acusticos distintos de MELD.

## Enlaces

- Hugging Face: https://huggingface.co/espnet/meld_cls_wavlm_base_plus
- Repositorio de origen del experimento: https://github.com/itoten/espnet.git (rama `recipe/meld-cls-espnet3`, commit `322d199a02`)
- ESPnet (proyecto): https://github.com/espnet/espnet
- Cita de ESPnet (Interspeech 2018): https://doi.org/10.21437/Interspeech.2018-1456
