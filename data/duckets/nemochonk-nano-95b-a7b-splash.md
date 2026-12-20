# Duckets/NemoChonk-Nano-95B-A7B-Splash

## Resumen

NemoChonk-Nano-95B-A7B-Splash es una conversion MXFP4 del modelo NemoChonk Nano 95B-A7B de Mistral (identificado en la model card como Mistral 5 Nano Preview), reempaquetada en el formato nativo de Mistral (`params.json`, `tekken.json` y cuatro shards consolidados de safetensors con 60.749 tensores) para el motor de inferencia Splash. El modelo base es un Mixture of Experts de 95.000 millones de parametros totales con 7.000 millones activos por token, segun indica el sufijo A7B del nombre.

La relevancia de este checkpoint es de infraestructura mas que de modelado: no introduce reentrenamiento ni recuantizacion, sino que remapea claves, divide tensores fusionados, consolida shards y aplica casts F32 a BF16 verificados tensor a tensor contra el checkpoint nativo oficial. El repo ocupa 63,2 GB y fue creado el 20 de diciembre de 2026, con 1 descarga y 0 likes en el momento de la consulta.

Es un artefacto de nicho: requiere una build de Splash con el PR #1312 de incoai/splash, que estaba sin fusionar a fecha de creacion del repo. Las builds publicadas de Splash (hasta 1.9.0) no soportan la familia NemoChonk y rechazan el layout MLX dialectal de mlx_vlm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts con atencion dispersa (sparse attention) y torre de vision Pixtral; detalles completos no disponibles |
| Parametros totales | 95B (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | 7B (segun el sufijo A7B; no confirmado en la model card) |
| Longitud de contexto | 32.768 tokens en la configuracion de referencia del autor (`--max-context 32768`); maximo nativo no disponible |
| Tipos de cuantizacion | MXFP4 (pesos); clases qscale en rejilla FP8 E4M3; torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base; terminos concretos no disponibles) |
| Formato de pesos | safetensors (4 shards consolidados) + `params.json` + `tekken.json` (tokenizer TEKKEN) |

## Arquitectura y entrenamiento

La model card no documenta el entrenamiento (tokens, composicion del dataset, RLHF/DPO): no disponible. Lo que si se deduce del material proporcionado es que la familia NemoChonk-Nano-95B-A7B es un MoE de Mistral con atencion dispersa, expertos compartidos, FFN denso, un predictor MTP (multi-token prediction) integrado como drafter por defecto y una torre de vision Pixtral en BF16. El checkpoint conserva la nomenclatura de tensores de Mistral (`tekken.json` como tokenizer, `params.json` como configuracion).

La innovacion tecnica de este repo concreto es el reempaquetado sin recuantizacion: todos los tensores se trasladan bit a bit desde la build MLX de origen (`Duckets/NemoChonk-Nano-95B-A7B-MLX-MXFP4`); las unicas transformaciones son remapeo de claves, division de tensores fusionados, consolidacion de shards y casts F32 a BF16 que reproducen el checkpoint oficial. La model card advierte de una salvedad de fidelidad: las clases `.qscale_weight` (qkv/o_proj de atencion dispersa, expertos compartidos, FFN denso y mtp_linear) tienen valores en rejilla FP8 E4M3 con coseno aproximado de 0,99964 frente a los oficiales, propiedad heredada de la procedencia de la build MLX de origen. El resto de pesos (expertos, trunk, embeddings, lm_head y vision) es byte a byte identico al checkpoint oficial.

## Capacidades

- Generacion de texto autoregresiva con decodificacion especulativa: el predictor MTP integrado actua como drafter por defecto y se puede sustituir por un drafter externo via `--draft-model`.
- Razonamiento aritmetico y matematicas basicas: la model card reporta aciertos en una bateria de matematicas (17 x 23 = 391; raiz de 169 = 13).
- Vision: torre Pixtral en BF16; el autor verifico la identificacion de una imagen PNG solida roja de 64x64 con la respuesta "Red".
- Atencion dispersa y expertos compartidos, que reducen el coste por token al activar solo 7B de los 95B.
- Tool calling y function calling: no disponible (no se menciona en la informacion proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente; el predictor MTP sugiere generacion multi-token, pero no se documenta uso agentico.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon de gama alta: el autor sirvio el modelo en un M5 Max de 128 GB con `--expert-memory 28G` y `--max-context 32768`, lo que lo hace adecuado para despliegues on-device o en estaciones de trabajo con memoria unificada amplia.
- Evaluacion de infraestructura de inferencia: util para probar el motor Splash con la familia NemoChonk, validar el dispatch sobre el layout nativo de Mistral y medir el rendimiento de la decodificacion especulativa con MTP frente a DFlash2.
- Decodificacion especulativa con drafter externo: el checkpoint acepta `--draft-model` con TensorFold DFlash2 (39,3 % de aceptacion en la medicion del autor), escenario tipico para optimizar latencia en serving interactivo.
- Tareas multimodales ligeras: la torre Pixtral permite clasificacion o descripcion de imagenes sencillas, aunque la verificacion publicada se limita a un caso trivial.
- Razonamiento aritmetico de baja complejidad: la bateria de matematicas verificada sugiere uso en calculos basicos, aunque no hay evidencia de rendimiento en matematicas avanzadas.
- Reproduccion y auditoria de checkpoints: al ser byte a byte identico al oficial fuera de las clases qscale, sirve como referencia para validar conversiones de formato MLX a layout nativo de Mistral.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas mediciones son del autor, en un M5 Max de 128 GB con la build del PR #1312:

| Medicion | Resultado |
|---|---|
| Bateria de matematicas | 17 x 23 = 391; raiz de 169 = 13 (correctos) |
| Vision (PNG rojo solido 64x64) | "Red" (correcto) |
| Decodificacion (temp 0, prompt ~60 tokens, 400 tokens de salida) | Warmup 72,2 tok/s; 81,9 / 84,2 tok/s en regimen |
| Aceptacion del drafter TensorFold DFlash2 | 39,3 % |
| Comprobacion del motor | Aceptado, familia `NemoChonk-Nano-95B-A7B` |

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 63,2 GB en disco; el autor reservo 28 GB para expertos (`--expert-memory 28G`) en un equipo con 128 GB de memoria unificada. No hay estimaciones oficiales de VRAM para GPU discreta.
- GPU recomendadas: no disponible en la informacion proporcionada; la unica plataforma verificada es Apple Silicon (M5 Max, 128 GB) mediante el motor Splash.
- Cabe en GPU de consumo: no disponible; con 95B totales en MXFP4 el peso ronda los 63 GB, por encima de las GPUs de consumo habituales, aunque el autor no confirma requisitos en CUDA.
- Opciones de despliegue: Splash (build con el PR #1312 de incoai/splash o release posterior que lo incluya); las builds publicadas hasta 1.9.0 no soportan la familia. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 81,9-84,2 tok/s en decodificacion con drafter DFlash2 en M5 Max; sin datos para otras configuraciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales conocidas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Splash | 95B totales / 7B activos | 32.768 en config de referencia | other | Requiere Splash con PR #1312 |
| Duckets/NemoChonk-Nano-95B-A7B-MLX-MXFP4 | 95B totales / 7B activos | no disponible | other | Layout MLX (mlx_vlm) |
| Checkpoint nativo oficial de Mistral (Mistral 5 Nano Preview) | 95B totales / 7B activos | no disponible | no disponible | Formato nativo de Mistral |

## Limitaciones y advertencias

- Dependencia de una build no fusionada: el checkpoint exige Splash con el PR #1312 de incoai/splash, sin fusionar a fecha de creacion del repo; las builds publicadas (hasta 1.9.0) lo rechazan.
- Salvedad de fidelidad en pesos: las clases `.qscale_weight` estan en rejilla FP8 E4M3 con coseno aproximado de 0,99964 frente a los valores oficiales, heredado de la build MLX de origen.
- Licencia "other" heredada del modelo base: los terminos concretos no estan disponibles en la model card y deben consultarse en el repo base antes de uso comercial.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue.
- Sin benchmarks estandar publicados: no hay evidencia de rendimiento en tareas generales (razonamiento, codigo, matematicas avanzadas) mas alla de las pruebas triviales del autor.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- Uso muy limitado en el ecosistema: 1 descarga y 0 likes en el momento de la consulta; no es un artefacto con validacion comunitaria.
- Contexto de referencia de 32.768 tokens: el maximo nativo del modelo no se documenta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Duckets/NemoChonk-Nano-95B-A7B-Splash
- Modelo base MLX MXFP4: https://huggingface.co/Duckets/NemoChonk-Nano-95B-A7B-MLX-MXFP4
- Drafter TensorFold DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- PR del motor Splash: https://github.com/incoai/splash/pull/1312
