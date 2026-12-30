# Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-FITQ2-DERISKED-3.4bpw-no-zeros

## Resumen
NemoChonk-Flash-422B-A24B-Preview-FITQ2-DERISKED-3.4bpw-no-zeros es una cuantización FITQ 2.0 de 3,4 bits por peso del modelo multimodal NemoChonk-Flash-422B-A24B-DERISKED, publicado por Mia-AiLab y derivado a su vez de la variante DERISKED de Blackfrost Research sobre el checkpoint original mistralai/NemoChonk-Flash-422B-A24B-Preview. Se trata de un modelo de mezcla de expertos (MoE) de 422.000 millones de parámetros totales y 24.000 millones activos, con entrada image-text-to-text, orientado a conversación y razonamiento sobre imágenes y texto.

La relevancia práctica del paquete está en su reducción de huella: frente a los pesos BF16 del modelo base, esta versión ocupa 157,35 GiB en disco (44 shards en formato FITQ 2.0) y mantiene una asignación mixta de precisión por sensibilidad, con decodificación especulativa mediante un drafter MTP integrado de 8,15 GiB. Además, aplica una poda de neuronas muertas en los expertos enrutados (se eliminan 21.587.200 neuronas, un 15,9%, en 7.677 expertos) y re-encoda los 80 tensores modificados por la variante DERISKED para conservar su efecto.

El resultado es un checkpoint pensado para despliegues con memoria muy limitada por GPU (compatible con TP=1 y TP=2) y para equipos que necesitan el modelo cuantizado sin perder las modificaciones de dominio de la fuente DERISKED. No se han publicado resultados de benchmarks ni datos de rendimiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con drafter MTP para decodificación especulativa y torre de visión |
| Parametros totales | 422B según el nombre del modelo (metadatos del Hub: 45.653.926.169 parámetros de pesos); 77.432 tensores en la fuente |
| Parametros activos | 24B (A24B en el nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ 2.0 (3,4 bpw en expertos enrutados; 3,5 bpw en el modelo completo; A8 dinámico por bloques de 128 en activaciones) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (categoría license: other en el Hub) |
| Formato de pesos | FITQ 2.0 (safetensors, 44 shards, librería fitq) |

Detalles adicionales de la cuantización: 147,93 GiB de pesos GPU de texto, 157,30 GiB de pesos GPU totales (1,22 GiB de visión y 8,15 GiB de drafter MTP) y 157,35 GiB en disco. Los códigos de precisión usados van de `fq1p25` (1,25 bpw, 0,4% de los tensores) a `plain8` (8 bpw, 0,7%), concentrando el grueso en `fq3` (25,5%), `fq3p5` (25,3%) y `fq4` (22,8%). Compatibilidad de tensor parallelism verificada para TP=1 y TP=2, probada en directo con 2× RTX PRO 6000.

## Arquitectura y entrenamiento
El modelo es una MoE multimodal construida sobre mistralai/NemoChonk-Flash-422B-A24B-Preview, por lo que conserva la arquitectura del checkpoint Mistral original: expertos enrutados almacenados en MXFP4 (73.728 tensores de expertos enrutados), una torre de visión de estilo Pixtral (272 tensores) y un drafter MTP de 3 tokens con 2.072 tensores que habilita decodificación especulativa. La variante DERISKED de Blackfrost Research aplica Curvature-Weighted Domain Weight Modification (DWM) sobre exactamente 80 de los 77.432 tensores, dejando intactos el resto de componentes; esta ficha recodifica esos 80 tensores a representaciones FITQ 2.0 equivalentes (24 como BF16 exacto, 43 en `plain8` y 13 en `fq6`) para preservar la proyección del delta DWM, verificada en el rango 99,95%-100,02%.

La cuantización FITQ 2.0 procede de wrldsuksgo2mars, con asignación de sensibilidad y calibración 1x completa sobre un panel agéntico de 1.465.672 tokens activos (1.068 base + 24×8192 largos). La poda de neuronas muertas (`no-zeros`, PR #143) afecta a los expertos enrutados: 18.944 expertos con 7.168 neuronas intermedias cada uno; 22.148.692 neuronas (16,3%) tienen pesos de salida completamente a cero, y se eliminan 21.587.200 neuronas (15,9%) en 7.677 expertos en bloques completos de 128 neuronas. Como consecuencia, el ancho de los expertos retenidos es irregular ("ragged"), entre 1.664 y 7.168 neuronas, aunque `config.json` sigue declarando el ancho completo y el manifiesto lista los anchos por modelo. No hay información sobre el número de tokens de entrenamiento ni sobre procesos de RLHF/DPO en la documentación disponible.

## Capacidades
- Generación de texto conversacional multi-turno en el pipeline image-text-to-text.
- Razonamiento multimodal: interpretación conjunta de imagen y texto gracias a la torre de visión Pixtral.
- Cuantización mixta por sensibilidad que preserva las capas más críticas a mayor precisión.
- Decodificación especulativa nativa mediante el drafter MTP de 3 tokens incluido en el paquete.
- Soporte de tensor parallelism (TP=1 y TP=2) para distribuir los expertos en varias GPU.
- Poda de expertos sin cambio funcional en los bloques eliminados (solo se retiran neuronas de salida nula).
- Capacidades agénticas declaradas en el panel de calibración empleado por la receta FITQ 2.0.3-agentic-v1.
- Tool calling / function calling: no disponible explícitamente en la documentación.
- Capacidades de visión, audio o modo thinking: solo se documenta entrada image-text-to-text; no hay detalles adicionales.

## Casos de uso
- Despliegue de un MoE multimodal de 422B en un nodo con 2× RTX PRO 6000: el paquete verifica TP=2 y reduce los pesos a 157,30 GiB, permitiendo servir el modelo sin necesidad de clústeres de 8 GPU.
- Análisis de documentos con imágenes: el pipeline image-text-to-text permite describir figuras, extraer tablas o interpretar capturas en flujos de automatización documental, aprovechando el contexto del modelo base (longitud no publicada).
- Investigación sobre cuantización extrema (3,4 bpw): el paquete es una referencia reproducible para comparar FITQ 2.0 con poda de neuronas muertas frente a cuantizaciones convencionales.
- Evaluación de la variante DERISKED: equipos que necesitan las modificaciones DWM de Blackfrost Research sin re-cuantizar desde cero pueden usar este checkpoint directamente.
- Servido conversacional en entornos autogestionados con vLLM o motores compatibles FITQ, aprovechando la decodificación especulativa del drafter MTP para reducir latencia.
- Experimentación con modelos MoE "ragged" (expertos de anchura variable): útil para probar motores de inferencia que soporten anchos por experto a partir del manifiesto.
- Inferencia en un único nodo con TP=1 para pruebas de desarrollo o benchmarks internos, dado el soporte verificado de TP=1.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Tampoco se proporcionan cifras de latencia, throughput ni perplejidad comparativas frente al modelo base.

## Requisitos de hardware
- VRAM estimada: 147,93 GiB de pesos de texto + 1,22 GiB de visión + 8,15 GiB de drafter MTP = 157,30 GiB de pesos GPU totales; hay que sumar la memoria de activaciones con cuantización A8 dinámica por bloques de 128 y la caché KV del contexto elegido.
- GPU recomendadas: 2× RTX PRO 6000 en TP=2 (configuración probada en directo por el autor); para TP=1 hará falta un acelerador con al menos ~160 GiB de memoria libre.
- No cabe en una GPU de consumo típica (24-48 GB) ni en configuraciones de una sola RTX 4090; tampoco en A100 80 GB o H100 80 GB individuales por el tamaño de los pesos.
- Opciones de despliegue: librería `fitq` (verificado con `fitq verify`), con soporte declarado de TP=1 y TP=2; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. El paquete incluye un drafter MTP de 3 tokens que puede habilitar decodificación especulativa, pero no se publican cifras de aceleración.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Cuantización / tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-FITQ2-DERISKED-3.4bpw-no-zeros | 422B / 24B | No disponible | FITQ 2.0, 3,4 bpw, 157,35 GiB | mistral-5-ecosystem-open-weight-license | 0 descargas, 0 likes |
| wrldsuksgo2mars/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.4bpw-no-zeros | 422B / 24B | No disponible | FITQ 2.0, 3,4 bpw | no disponible | pública en HF |
| Blackfrost-Research/NemoChonk-Flash-422B-A24B-Derisked | 422B / 24B | No disponible | Pesos sin cuantizar (base de esta ficha) | no disponible | pública en HF |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B | No disponible | MXFP4 en expertos, pesos originales | no disponible | pública en HF |

La principal diferencia frente a la versión de wrldsuksgo2mars es el origen de los pesos: esta ficha usa el checkpoint DERISKED y recodifica sus 80 tensores modificados, mientras que la de wrldsuksgo2mars parte del checkpoint Mistral estándar. La variante empíricamente podada de wrldsuksgo2mars (FITQ2-3.4bpw-empirically-alive) elimina neuronas casi no usadas en calibración, mientras que esta elimina únicamente neuronas con salida exactamente nula, lo que garantiza que la poda no altera el cómputo funcional de los expertos.

## Limitaciones y advertencias
- Riesgo de alucinación no evaluado: no hay benchmarks ni evaluación de calidad publicada para esta cuantización.
- La poda de neuronas muertas reduce el ancho de los expertos de forma irregular (1.664-7.168 neuronas); los motores de inferencia deben leer el manifiesto de anchos, porque `config.json` declara el ancho completo.
- La cuantización a 3,4 bpw implica pérdida de precisión en los expertos enrutados; no se han documentado mediciones de degradación frente al modelo base.
- La licencia mistral-5-ecosystem-open-weight-license (`license: other`) impone condiciones de uso comercial que deben revisarse en el archivo LICENSE antes de desplegar en producción.
- No se documentan idiomas soportados; la cobertura multilingüe no puede darse por garantizada.
- La longitud de contexto no está publicada; los casos de uso con ventanas largas deben validarse empíricamente.
- El paquete ocupa 157,35 GiB en disco además de la VRAM requerida durante la carga y el servicio.
- Con 0 descargas y 0 likes en el Hub y ninguna verificación externa documentada, el soporte de la comunidad es limitado.

## Enlaces
- Hugging Face: https://huggingface.co/Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-FITQ2-DERISKED-3.4bpw-no-zeros
- Modelo base DERISKED: https://huggingface.co/Blackfrost-Research/NemoChonk-Flash-422B-A24B-Derisked
- Receta FITQ 2.0 original (wrldsuksgo2mars): https://huggingface.co/wrldsuksgo2mars/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.4bpw-no-zeros
- Variante empíricamente podada: https://huggingface.co/wrldsuksgo2mars/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.4bpw-empirically-alive
- Dataset de calibración de sensibilidad: https://huggingface.co/datasets/wrldsuksgo2mars/NemoChonk-Flash-422B-A24B-Preview-sensitivity-FITQ-2.0.3-agentic-v1
- Blackfrost AI: https://blackfrostai.com
- Blackfrost AI en X: https://x.com/Blackfrost_AI
