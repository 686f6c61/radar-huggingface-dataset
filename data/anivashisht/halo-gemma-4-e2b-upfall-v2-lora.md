# Anivashisht/halo-gemma-4-e2b-upfall-v2-lora

## Resumen

El modelo `Anivashisht/halo-gemma-4-e2b-upfall-v2-lora` es un adaptador LoRA (Low-Rank Adaptation) desarrollado por el usuario Anivashisht sobre el modelo base `google/gemma-4-E2B`. Su proposito es la deteccion de caidas en video, entrenado especificamente para el benchmark UP-Fall en el marco de la competicion White Circle Halo (pista `ft-gemma`). No es un modelo generativo de proposito general, sino un ajuste fino orientado a una tarea de clasificacion binaria (caida / no caida) a partir de secuencias de video.

El adaptador modifica las proyecciones de atencion y MLP del modelo base (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) con un rango LoRA de 16 y alpha de 32. La interfaz de inferencia es en streaming: cada 0,25 segundos el modelo puntua una ventana de 2 segundos compuesta por 4 fotogramas JPG y lineas de texto de pose generadas por RT-DETR y ViTPose-base, calculando el margen de logits entre los tokens de respuesta `" true"` y `" false"`.

La relevancia de este adaptador radica en su mejora sustancial sobre el modelo base en la tarea de deteccion de caidas: el F1 de clip pasa de 0,6064 a 0,95 en una evaluacion sellada con sujetos no vistos, y la tasa de falsas alarmas por hora monitoreada se reduce de 187,35 a 15,19. Es un ejemplo de como un ajuste fino ligero y de bajo coste (1965 ventanas de entrenamiento, 246 pasos) puede transformar el comportamiento de un modelo multimodal en una tarea de seguridad concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal (modelo base `google/gemma-4-E2B`) |
| Parametros totales | no disponible (adaptador LoRA de 0,1 GB; parametros del base no especificados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (interfaz de streaming con ventana de 2 s y 4 fotogramas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `google/gemma-4-E2B` mediante PEFT/LoRA con rango `r=16`, `alpha=32` y dropout `0,05`, aplicado a las proyecciones de atencion y MLP del modelo de lenguaje (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento sigue la receta "Stock Halo SFT" (`scripts/training/sft.py`, configuracion `e2b_sft_v2.yaml.tmpl`) con optimizador de tasa de aprendizaje `1,5e-4` coseno, tamano de lote efectivo 16 y 2 epocas (246 pasos) sobre 1.965 ventanas equilibradas de UP-Fall (945 caidas y 1.020 no caidas) distribuidas en 11 sujetos de entrenamiento.

La interfaz de inferencia es en streaming: cada 0,25 segundos el modelo procesa una ventana de 2 segundos con 4 fotogramas JPG (presupuesto de vision 70) mas lineas de texto de pose generadas por RT-DETR y ViTPose-base. A partir de ahi calcula el margen de logits en fp32 entre los tokens de respuesta `" true"` y `" false"`. La regla de alerta congelada, ajustada en el conjunto de desarrollo, es de 0,25 s, 1-de-1 y margen `>= +4.375` (para el modelo base la regla era `>= +0.875`). Los pesos del adaptador y su configuracion tienen hashes SHA-256 publicados en la model card.

## Capacidades

- Deteccion de caidas en video en streaming, con puntuacion cada 0,25 segundos sobre ventanas de 2 segundos.
- Clasificacion binaria caida / no caida mediante margen de logits entre tokens de respuesta.
- Procesamiento multimodal de entrada: fotogramas de video (4 JPG por ventana) y texto de pose (RT-DETR + ViTPose-base).
- Integracion con pipelines de vision por computador para extraccion de pose y deteccion de personas.
- Capacidad de operar con reglas de alerta calibradas sobre el conjunto de desarrollo.
- No se documentan capacidades de tool calling, agentes multi-paso, generacion de codigo ni matematicas; el adaptador esta especializado en la tarea de deteccion de caidas.

## Casos de uso

- Monitorizacion de personas mayores en residencias: el adaptador puede puntuar ventanas de 2 segundos cada 0,25 segundos sobre video de camaras fijas, generando alertas cuando el margen supera el umbral calibrado. Es adecuado porque su F1 de clip de 0,95 en sujetos no vistos reduce falsos positivos frente al modelo base.
- Teleasistencia domiciliaria: integrado en un pipeline con RT-DETR y ViTPose-base, permite detectar caidas en tiempo real con una mediana de tiempo de alerta de 1,41 segundos, adecuada para activar protocolos de emergencia.
- Investigacion en benchmarks de deteccion de caidas: sirve como referencia reproducible para comparar metodos sobre UP-Fall, con receta de entrenamiento y evaluacion publicadas (`train_v2.sh`, `eval_v2.sh`).
- Prototipado de sistemas de seguridad en entornos controlados: util para validar arquitecturas de streaming multimodal con reglas de alerta ajustables antes de desplegar en produccion.
- Analisis post-hoc de grabaciones: el modelo puede procesar secuencias de video ya almacenadas para identificar episodios de caida y generar informes de incidentes.
- Educacion y formacion en vision por computador: ejemplo documentado de ajuste fino LoRA sobre un modelo multimodal para una tarea de clasificacion temporal con ventanas deslizantes.

## Benchmarks y rendimiento

Evaluacion sellada sobre 262 clips no vistos (sujetos 2, 4, 15 y 16), con 9.590 looks densos, 3 repeticiones deterministas por lado e intervalos de confianza bootstrap del 95%:

| Metrica | `google/gemma-4-E2B` base | LoRA entrenado (`arm_g1_s42` ckpt-246) |
|---|---:|---:|
| F1 de clip [IC 95%] | 0,6064 [0,5525; 0,6633] | 0,95 [0,9182; 0,9764] |
| AUROC de look [IC 95%] | 0,2669 [0,2381; 0,2979] | 0,9661 [0,9567; 0,9746] |
| Clips de caida detectados (de 114) | 114,0 | 114,0 |
| Clips sin caida con falsa alarma (de 148) | 148,0 (100%) | 12,0 (8,11%) |
| Falsas alarmas por hora monitoreada | 187,3481 | 15,1904 |
| Mediana de tiempo hasta alerta (s) | 1,3432 | 1,4089 |
| F1 de clip nativo sin calibrar `thr=0.0` (FA) | 0,6064 (148/148) | 0,8321 (46/148) |
| F1 de clip con semillas de reentrenamiento 43 / 44 | 0,6064 | 0,95 / 0,95 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base `google/gemma-4-E2B` y de su cuantizacion, no especificada.
- GPU recomendadas: no disponibles; el adaptador LoRA en si ocupa 0,1 GB, pero requiere cargar el modelo base completo.
- Cabe en GPU de consumo: no disponible, condicionado al tamano y cuantizacion del modelo base.
- Opciones de despliegue: PEFT (libreria declarada), con scripts de entrenamiento y evaluacion (`train_v2.sh`, `eval_v2.sh`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: la interfaz puntua cada 0,25 segundos con ventana de 2 segundos y 4 fotogramas; la mediana de tiempo hasta alerta es de 1,4089 segundos. No se publican cifras de throughput.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de deteccion de caidas en video ni adaptadores LoRA equivalentes sobre Gemma 4 E2B.

## Limitaciones y advertencias

- Entrenado exclusivamente con grabaciones de laboratorio de UP-Fall (voluntarios sanos, caidas escenificadas, secuencias ADL recortadas de 12,0 s); la tasa de falsas alarmas de 15,1904 por hora no calibra un despliegue domestico sin restricciones de multiples horas.
- Las etiquetas originales de UP-Fall / OmniFall estan sujetas a licencia CC BY-NC 4.0 (investigacion no comercial), lo que limita el uso comercial de los datos de entrenamiento subyacentes.
- El tiempo mediano hasta la alerta es ligeramente superior al del modelo base sin ajustar (1,4089 s frente a 1,3432 s).
- No proporciona consejo medico; la model card lo declara explicitamente.
- No se documentan sesgos especificos, riesgos de alucinacion en texto generativo ni limitaciones de idioma, al tratarse de un adaptador especializado en clasificacion binaria.
- La licencia del adaptador es Apache 2.0, pero el modelo base Gemma 4 tiene su propia licencia enlazada, que debe revisarse para uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Anivashisht/halo-gemma-4-e2b-upfall-v2-lora
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Competicion White Circle Halo: no disponible (no se proporciona URL)
- Paper o blog del autor: no disponible
