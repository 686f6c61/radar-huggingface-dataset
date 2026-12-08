# caslca/Ornith-1.0-35B-mlx-uniform-4bit-mtp-drafter

## Resumen

Ornith-1.0-35B-mlx-uniform-4bit-mtp-drafter es un modelo predictor externo de decodificacion especulativa (speculative decoding) para el modelo objetivo Ornith-1.0-35B-mlx-uniform-4bit, una cuantizacion uniforme de 4 bits del modelo Qwen/Qwen3.5-35B-A3B. No es un modelo de chat independiente: se trata de una cabeza MTP (multi-token prediction) trasplantada del modelo base Qwen3.5-35B-A3B que se usa como drafter para acelerar la decodificacion del modelo objetivo en el framework MLX de Apple Silicon.

El modelo lo publica el usuario caslca y su proposito es puramente de aceleracion de inferencia: propone tokens candidatos que el modelo objetivo verifica en paralelo, manteniendo la salida identica a la decodificacion sin predictor. Segun la model card, en el runtime certificado (MLX-VLM y MLX-Serve con MLX/Metal 0.32.4) se logra una aceleracion de decodificacion de 1.45x en longitudes normales con una tasa de aceptacion de borradores de 0.87, aunque el beneficio se invierte cerca del limite de contexto de 262144 tokens.

Con 844.640.768 parametros y un tamano de repositorio de 0.5 GB, el drafter es ligero en comparacion con el modelo objetivo de 35B (MoE con 3B activos). Su relevancia actual radica en que permite reducir el coste de decodificacion de un modelo grande en hardware Apple Silicon sin sacrificar exactitud, un aspecto critico para despliegues locales de modelos de razonamiento con ventanas de contexto muy largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (cabeza MTP de una capa, 256 expertos enrutados mas un experto compartido) |
| Parametros totales | 844.640.768 |
| Parametros activos | no disponible (el modelo objetivo Qwen3.5-35B-A3B tiene 3B activos; el drafter no especifica activos propios) |
| Longitud de contexto | 262144 tokens (limite del modelo objetivo segun la configuracion recomendada) |
| Tipos de cuantizacion | 4 bits uniforme, grupo 64 (int4/group 64) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos de la cabeza); el tronco del modelo objetivo es MIT |
| Formato de pesos | safetensors (MLX) |
| Tipo de modelo en serving | qwen3_5_mtp |
| Modelo base | caslca/Ornith-1.0-35B-mlx-uniform-4bit, Qwen/Qwen3.5-35B-A3B |
| Tamano del repositorio | 0.5 GB |
| Tokens borrador por ronda | 2 (config block_size 3 es metadato del splitter) |

## Arquitectura y entrenamiento

El drafter es una cabeza MTP nativa trasplantada desde Qwen/Qwen3.5-35B-A3B. Concretamente, se extrajeron 785 tensores `mtp.*` de los shards 13 y 14 del modelo base y se apilaron en 9 tripletas de cuantizacion `switch_mlp`. La arquitectura consta de una sola capa con 256 expertos enrutados mas un experto compartido, cuantizada en int4 con grupo 64, ocupando aproximadamente 450 MB mas el tokenizador. El tronco del modelo objetivo omitia su predictor base, de ahi el trasplante de la cabeza nativa.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que el drafter hereda los pesos de la cabeza MTP del modelo base sin un entrenamiento adicional documentado. La innovacion tecnica principal es el uso de decodificacion especulativa con verificacion exacta: el modelo objetivo verifica los tokens propuestos por el drafter, garantizando identidad byte a byte con la decodificacion sin predictor (distancia de variacion total maxima 0 en la campana de exactitud). Se documenta tambien el uso de enrutamiento nativo de expertos y una temperatura de 0.4 en la configuracion recomendada.

## Capacidades

- Decodificacion especulativa: propone tokens candidatos para el modelo objetivo, acelerando la generacion sin alterar la salida.
- Prediccion multi-token (MTP): cabeza de una capa con 256 expertos enrutados y un experto compartido.
- Exactitud certificada: identidad byte a byte con la decodificacion sin predictor en pruebas forzadas a 1K, 8K, 32K y 64K de contexto, y en 24 items de matematicas, codigo y juicio con decodificacion greedy.
- Continuidad multi-turno: verifica la coherencia en conversaciones de varios turnos.
- Integracion con MLX-VLM y MLX-Serve: disenado para el stack de inferencia MLX en Apple Silicon.
- No es un modelo de chat autonomo: no genera respuestas por si mismo, solo borradores para el modelo objetivo.
- Capacidades del modelo objetivo (heredadas, no del drafter): vision limitada documentada (20/20 en una puerta de descripcion de fotos COCO con predictor OFF), razonamiento con modo thinking y generacion de codigo.

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: desplegar el modelo objetivo Ornith-1.0-35B en un Mac con chip M5 Max y usar este drafter para reducir el tiempo de decodificacion en un 1.45x en longitudes normales, manteniendo la salida identica.
- Servicio de razonamiento con contexto largo: atender consultas que requieren ventanas de hasta 262144 tokens (analisis de documentos extensos, revision de codigo) con el modelo objetivo, aceptando que cerca del limite de contexto el beneficio del drafter se invierte (de 45.57 a 41.59 tok/s) y conviene desactivarlo.
- Generacion de codigo en pipelines de desarrollo: usar el modelo objetivo con el drafter activado para tareas de HumanEvalPlus y MBPPPlus, donde la aceptacion de borradores es de 0.778 y 1.56x de aceleracion en decodificacion emparejada, con la advertencia de una tendencia adversa en la cola estricta de MBPPPlus.
- Evaluacion de calidad de modelos: aprovechar la exactitud certificada del drafter para realizar campanas de evaluacion donde la identidad de salida ON/OFF esta garantizada, eliminando la variabilidad introducida por el muestreo.
- Investigacion en decodificacion especulativa: usar este repositorio como referencia para estudiar el trasplante de cabezas MTP entre modelos y la medicion de tasas de aceptacion en diferentes cargas de trabajo.
- Despliegue de agentes multi-paso: el modelo objetivo con thinking budget de 81920 tokens y max_tokens de 102400 puede gestionar razonamiento multi-paso; el drafter acelera la generacion de pasos intermedios en longitudes normales.
- Prototipado con MLX-Serve: configurar el servidor con el YAML recomendado (draft_kind: mtp, draft_model apuntando a este repositorio) para entornos de desarrollo que requieran baja latencia en Apple Silicon.

## Benchmarks y rendimiento

| Prueba | Resultado | Condiciones |
|---|---|---|
| Exactitud de decodificacion especulativa | Distancia de variacion total maxima 0 | Forzado ON vs OFF a corto, 1K, 8K, 32K y 64K de contexto |
| Identidad greedy | 24/24 items | Matematicas, codigo y juicio |
| Decodificacion normal (math500) | 1.45x [1.43, 1.47] | 20 items sembrados, sampling desplegado, thinking ON, M5 Max 128 GB |
| Tokens por segundo (normal) | 150.9 (ON) vs 106.2 (OFF) | Ponderado por tokens, media 13.1K generados (max 82.2K) |
| Tasa de aceptacion de borradores | 0.87 | Decodificacion normal |
| Contexto de 262144 tokens | 41.59 tok/s (ON) vs 45.57 tok/s (OFF), -9% | Prefill sin cambios; pico de decodificacion 30.67 a 31.58 GB |
| HumanEvalPlus (164 tareas) | 92.07% (ON) vs 92.68% (OFF), delta -0.61 pp | Temperatura 0.4, thinking 81920, aceptacion 0.778 |
| HumanEvalPlus estricto | 85.98% (ON) vs 86.59% (OFF), delta -0.61 pp | Inconcluso (intervalo [-6.7, +5.5]) |
| MBPPPlus (100 tareas) | 83% ambos (ordinario); 78% ON vs 81% OFF (estricto) | Delta -3 pp [-8, +2], inconcluso (MDE 12.5 pp) |
| Vision COCO | 20/20 descripciones | Predictor OFF, sin ranking de vision |

## Requisitos de hardware

- VRAM estimada: aproximadamente 450 MB para los pesos del drafter mas el tokenizador; el modelo objetivo requiere memoria adicional (pico de decodificacion de 30.67 a 31.58 GB con contexto de 262144 tokens).
- Hardware medido: M5 Max de 128 GB con alimentacion de red electrica.
- GPU recomendadas: Apple Silicon (M5 Max documentado); no se dispone de datos para GPU NVIDIA u otras plataformas.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para el modelo objetivo; el drafter por si solo ocupa 0.5 GB.
- Opciones de despliegue: MLX-VLM (commit 1c7c8fa1) y MLX-Serve (commit 1ddf6f84) con MLX/Metal 0.32.4; configuracion via models.yaml con draft_kind: mtp.
- Latencia y throughput: 150.9 tok/s con MTP ON frente a 106.2 tok/s con MTP OFF en longitudes normales; 41.59 tok/s con MTP ON frente a 45.57 tok/s con MTP OFF en el limite de 262144 tokens.
- Carga bajo demanda: el modelo se carga on_demand segun la configuracion recomendada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.0-35B-mlx-uniform-4bit-mtp-drafter | 844.640.768 | 262144 (objetivo) | Predictor MTP para decodificacion especulativa | Apache 2.0 (cabeza), MIT (tronco) | Hugging Face (39 descargas) |
| Qwen/Qwen3.5-35B-A3B | 35B totales, 3B activos | no disponible en la informacion | Modelo MoE de proposito general | no disponible en la informacion | Hugging Face |
| caslca/Ornith-1.0-35B-mlx-uniform-4bit | 35B (cuantizado 4 bits) | 262144 | Modelo objetivo de chat/vision | MIT (tronco) | Hugging Face |

No se dispone de informacion sobre otros drafters MTP comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: no puede usarse como modelo de chat; requiere el modelo objetivo Ornith-1.0-35B-mlx-uniform-4bit.
- Rendimiento dependiente de la longitud de contexto: cerca del limite de 262144 tokens el coste de atencion de verificacion supera el beneficio de los borradores aceptados, con una caida del 9% en tok/s; el punto de cruce se situa entre 82K y 262K tokens y no fue localizado.
- Mediciones limitadas: las cifras de velocidad provienen de una sola maquina y un solo par por estado en longitudes normales; son descriptivas, no concluyentes.
- Tendencia adversa en codigo: MBPPPlus estricto muestra 78% ON frente a 81% OFF (delta -3 pp, inconcluso con MDE 12.5 pp); no se deben agrupar corpus distintos en una equivalencia global.
- Calidad de vision no establecida: las 20/20 descripciones COCO con predictor OFF no demuestran calidad de OCR, documentos o graficos.
- Licencia: la cabeza es Apache 2.0 y el tronco MIT, pero el uso comercial debe verificar las condiciones del modelo base Qwen3.5-35B-A3B, cuya licencia no se detalla en la informacion.
- Compatibilidad estricta: requiere las revisiones concretas de MLX-VLM y MLX-Serve documentadas; otras versiones pueden invalidar las cifras de rendimiento y exactitud.
- Idiomas: no se dispone de informacion sobre cobertura linguistica del drafter ni del modelo objetivo.
- Riesgo de alucinacion: no aplica directamente al drafter (solo propone tokens verificados), pero si al modelo objetivo en produccion.

## Enlaces

- Hugging Face del drafter: https://huggingface.co/caslca/Ornith-1.0-35B-mlx-uniform-4bit-mtp-drafter
- Modelo objetivo: https://huggingface.co/caslca/Ornith-1.0-35B-mlx-uniform-4bit
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Commit MLX-VLM: https://github.com/ivan-avramov/mlx-vlm/commit/1c7c8fa166582ac1a1c23ae9063527b2b5215b11
- Commit MLX-Serve: https://github.com/ivan-avramov/mlx-serve/commit/1ddf6f842f159a62d240f3ac6965fc33cbdb0b0d
