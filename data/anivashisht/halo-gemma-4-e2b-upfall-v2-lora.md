# Anivashisht/halo-gemma-4-e2b-upfall-v2-lora

## Resumen

`Anivashisht/halo-gemma-4-e2b-upfall-v2-lora` es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base `google/gemma-4-E2B` para la deteccion de caidas en video, desarrollado por el usuario Anivashisht en el marco de la competicion White Circle Halo (pista `ft-gemma`). El adaptador no es un modelo autonomo: se carga sobre los pesos congelados de Gemma 4 E2B y anade la capacidad de puntuar ventanas de video de 2 segundos como caida o no caida mediante una interfaz de streaming que procesa 4 fotogramas JPG y texto de pose (RT-DETR + ViTPose-base) cada 0,25 segundos.

El modelo resuelve un problema acotado de vision-lenguaje aplicado a monitorizacion de personas: decidir si una secuencia de video contiene una caida, comparando el margen de logits entre los tokens de respuesta `" true"` y `" false"`. Su relevancia practica reside en que demuestra que un adaptador LoRA pequeno (repo de 0,1 GB, rango 16) puede transformar un modelo multimodal generalista en un detector de eventos especializado con F1 de clip de 0,95 en evaluacion sellada por sujeto, reduciendo las falsas alarmas del 100 % al 8,11 % frente al modelo base sin ajustar.

La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal `google/gemma-4-E2B` |
| Parametros totales | No disponible (adaptador LoRA con r=16, alpha=32, dropout 0,05) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | safetensors (repositorio PEFT, ~0,1 GB) |
| Modelo base | `google/gemma-4-E2B` (rev `433813a669639fd7eaa83155828e9000ed357d53`) |
| Libreria | peft |
| Modulos adaptados | `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` |

## Arquitectura y entrenamiento

El adaptador se entrena con la receta estandar de Halo SFT (`scripts/training/sft.py`, configuracion `scripts/fall_stream_v2/configs/e2b_sft_v2.yaml.tmpl`) aplicando LoRA de rango 16, alpha 32 y dropout 0,05 sobre las proyecciones de atencion y MLP del modelo de lenguaje de Gemma 4 E2B. El entrenamiento usa tasa de aprendizaje 1,5e-4 con decaimiento coseno, tamano de lote efectivo 16 y 2 epocas (246 pasos) sobre 1.965 ventanas equilibradas del dataset UP-Fall (945 de caida y 1.020 de no caida, procedentes de 11 sujetos de entrenamiento).

La interfaz de inferencia es especifica: cada 0,25 segundos el modelo puntua una ventana de 2 segundos compuesta por 4 fotogramas JPG (presupuesto de vision 70) mas lineas de texto con pose dispersa generada por RT-DETR y ViTPose-base. La decision se toma calculando el margen en fp32 entre los logits de los tokens de respuesta `" true"` y `" false"`, con una regla de alerta congelada de `0.25 s`, `1-of-1` y `margin >= +4.375` (frente a `margin >= +0.875` para el modelo base). El adaptador incluye hashes SHA-256 de pesos (`a73aa4ae...`) y de configuracion (`881da3f9...`) para verificacion de reproducibilidad.

## Capacidades

- Clasificacion binaria de ventanas de video como caida o no caida mediante el margen de logits entre los tokens `" true"` y `" false"`.
- Procesamiento multimodal conjunto de fotogramas de imagen y texto estructurado de pose (RT-DETR + ViTPose-base).
- Funcionamiento en streaming con evaluacion cada 0,25 s sobre ventanas deslizantes de 2 s.
- Generacion de alertas con regla de decision calibrada en desarrollo (margen >= +4.375).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, matematicas, codigo ni multilingues especificas del adaptador.
- El modelo base Gemma 4 E2B es multimodal, pero el adaptador solo ha sido entrenado y evaluado para la tarea de deteccion de caidas.

## Casos de uso

- Monitorizacion de caidas en residencias y entornos asistenciales: el adaptador puede integrarse en un pipeline que extraiga fotogramas y pose cada 0,25 s y dispare alertas cuando el margen supere +4.375, con una tasa de falsas alarmas medida de 15,19 por hora monitorizada en el conjunto sellado.
- Investigacion en deteccion de eventos con vision-lenguaje: sirve como referencia reproducible (hashes de pesos y configuracion, scripts de entrenamiento y evaluacion) para comparar adaptadores LoRA sobre modelos multimodales en tareas de video.
- Prototipado de sistemas de teleasistencia: permite sustituir clasificadores dedicados por un modelo generativo ajustado que combina senal visual y esqueleto de pose en una unica puntuacion.
- Evaluacion de tecnicas de calibracion de umbrales: el margen de logits entre tokens de respuesta ofrece una senal continua util para ajustar el compromiso entre sensibilidad (114 de 114 clips de caida detectados) y falsos positivos (12 de 148 clips sin caida).
- Docencia y experimentacion con PEFT: el repositorio de 0,1 GB y la receta LoRA r=16 permiten reproducir el ajuste en hardware modesto y estudiar el efecto del adaptador frente al modelo base (F1 de clip 0,6064 frente a 0,95).
- Analisis de video en entornos controlados de laboratorio: adecuado para validar algoritmos sobre el dataset UP-Fall antes de plantear despliegues reales, dado que el entrenamiento se hizo con voluntarios sanos y caidas escenificadas.

## Benchmarks y rendimiento

Evaluacion sellada sobre 262 clips no vistos (sujetos 2, 4, 15 y 16), 9.590 looks densos, 3 repeticiones deterministas por lado e intervalos de confianza bootstrap de 1.000 remuestreos de clip:

| Metrica | `google/gemma-4-E2B` sin ajustar | LoRA entrenado (`arm_g1_s42`, ckpt-246) |
|---|---:|---:|
| F1 de clip [IC 95 %] | 0,6064 [0,5525; 0,6633] | 0,95 [0,9182; 0,9764] |
| AUROC por look [IC 95 %] | 0,2669 [0,2381; 0,2979] | 0,9661 [0,9567; 0,9746] |
| Clips de caida detectados (de 114) | 114,0 | 114,0 |
| Clips sin caida con falsa alarma (de 148) | 148,0 (100 %) | 12,0 (8,11 %) |
| Falsas alarmas por hora monitorizada | 187,3481 | 15,1904 |
| Mediana de tiempo hasta alerta (s) | 1,3432 | 1,4089 |
| F1 de clip con umbral nativo sin calibrar `thr=0.0` (FA) | 0,6064 (148/148) | 0,8321 (46/148) |
| F1 de clip en semillas de reentrenamiento independientes 43 / 44 | 0,6064 | 0,95 / 0,95 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base `google/gemma-4-E2B` y del presupuesto de vision (70) y del numero de fotogramas (4 JPG por look).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan frameworks de servicio (vLLM, llama.cpp, Ollama, TGI); la libreria declarada es `peft`, con scripts de entrenamiento y evaluacion propios (`train_v2.sh`, `eval_v2.sh`).
- Latencia y throughput: no disponibles; la cadencia de evaluacion es de un look cada 0,25 s y la mediana de tiempo hasta alerta es de 1,4089 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Anivashisht/halo-gemma-4-e2b-upfall-v2-lora` | No disponible (LoRA r=16 sobre Gemma 4 E2B) | No disponible | F1 de clip 0,95; AUROC 0,9661; 15,19 FA/h | Apache 2.0 | Hugging Face, 27 descargas |
| `google/gemma-4-E2B` (base sin ajustar) | No disponible | No disponible | F1 de clip 0,6064; AUROC 0,2669; 187,35 FA/h | Apache 2.0 | Hugging Face |
| Otros adaptadores de deteccion de caidas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre grabaciones de laboratorio UP-Fall con voluntarios sanos, caidas escenificadas y secuencias ADL recortadas a 12,0 s; la tasa de falsas alarmas de 15,1904 por hora no calibra un despliegue domestico sin restricciones de varias horas.
- Las anotaciones temporales de OmniFall tienen licencia CC BY-NC-SA 4.0 y los fotogramas de UP-Fall estan sujetos a los terminos de investigacion del dataset; conviene revisar su compatibilidad con usos comerciales.
- La mediana de tiempo hasta alerta es ligeramente peor que la del modelo base con politica de alerta permanente (1,4089 s frente a 1,3432 s).
- No proporciona asesoramiento medico; es un adaptador para benchmarks de deteccion de caidas en video.
- El margen de logits no esta calibrado de forma nativa: con `thr=0.0` el F1 de clip baja a 0,8321 y se producen 46 falsas alarmas de 148 clips sin caida.
- No se documentan sesgos, cobertura idiomatica ni comportamiento fuera del dominio de UP-Fall.
- La licencia declarada es Apache 2.0, pero el enlace de licencia apunta a la licencia de Gemma 4; deben verificarse ambas condiciones antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Anivashisht/halo-gemma-4-e2b-upfall-v2-lora
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Scripts y receta de entrenamiento citados en la model card: `scripts/training/sft.py`, `scripts/fall_stream_v2/configs/e2b_sft_v2.yaml.tmpl`, `scripts/fall_stream_v2/train_v2.sh`, `scripts/fall_stream_v2/eval_v2.sh` (no se proporcionan URL directas)
