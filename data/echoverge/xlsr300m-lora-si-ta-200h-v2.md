# EchoVerge/xlsr300m-lora-si-ta-200h-v2

## Resumen

EchoVerge/xlsr300m-lora-si-ta-200h-v2 es un experimento de ajuste fino con LoRA sobre el encoder de reconocimiento de voz facebook/wav2vec2-xls-r-300m, publicado por el usuario EchoVerge. El objetivo era adaptar el modelo a la comprensión de صوت en sinhala y tamil mediante un preentrenamiento continuado con el objetivo contrastivo de wav2vec 2.0 sobre aproximadamente 200 horas de audio en ambos idiomas. Se entrenaron matrices LoRA únicamente en las proyecciones `q_proj` y `v_proj` de las 24 capas del encoder.

El resultado es relevante como caso de estudio negativo: pese a reducir la pérdida de entrenamiento, el modelo no mejora al XLS-R 300M congelado en el benchmark SLSB v0.5 (se compara 0,727 de WER frente a 0,742, y empeora en identificación de hablante, 0,863 frente a 0,884). El autor recomienda tratarlo como un resultado negativo y no como un adaptador útil para producción.

El repositorio no contiene pesos del modelo adaptado listos para usar: los ficheros `model.safetensors` son el encoder base sin cambios, y las matrices LoRA entrenadas están en `lora.safetensors`, que deben fusionarse explícitamente con los pesos base para obtener el modelo adaptado. No hay pipeline declarado en la ficha de Hugging Face y el repo pesa 1,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2-XLS-R (transformer encoder convolucional + atención, 24 capas) con adaptadores LoRA |
| Parametros totales | 300 M (base XLS-R 300M); 786.432 parametros entrenables en LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; no se especifica ventana de frames) |
| Tipos de cuantizacion | No disponible (no se publican variantes cuantizadas; compatible con cuantizacion estándar de safetensors) |
| Idiomas soportados | Sinhala (si), tamil (ta); base entrenado en 128 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` base + `lora.safetensors` adaptador) |

## Arquitectura y entrenamiento

El modelo parte de facebook/wav2vec2-xls-r-300m, un encoder de 24 capas transformer con un extractor de características convolucional (CNN feature encoder) y un cuantizador de características que se mantienen congelados. El ajuste añade LoRA con rango 8 y alpha 16 (escala 2,0) sobre las proyecciones `q_proj` y `v_proj` de las 24 capas, lo que supone 786.432 parámetros entrenables. Los cabezales de proyección también permanecen congelados.

El entrenamiento consistió en 13.500 actualizaciones, cada una con aproximadamente 1.600 segundos de audio, usando el objetivo contrastivo de wav2vec 2.0 (enmascaramiento de características y predicción contrastiva con los cuantizadores). El checkpoint seleccionado fue `checkpoint-13500`, elegido por el CER de desarrollo del proxy de ASR (0,2211), frente a 0,2261 en el paso 4.500 y 0,2245 en el 9.000. No se documenta uso de RLHF, DPO ni datos de alineación.

La innovación técnica es el método de adaptación parámetro-eficiente mediante LoRA simple (sin diseño específico para habla), lo que permite entrenar en 200 horas de audio sin tocar el backbone. Los autores señalan que la pérdida de entrenamiento desciende pero la pérdida en modo evaluación (con el encoder en modo eval, como se ejecuta el benchmark) permanece plana, lo que sugiere que el adaptador no generaliza a la tarea de ASR en evaluación real.

## Capacidades

- Extracción de representaciones acústicas para audio en sinhala y tamil (y, por herencia del base, de los idiomas cubiertos por XLS-R).
- Reconocimiento automático de habla (ASR) como fin downstream, aunque con rendimiento degradado frente al base congelado.
- Identificación de hablante (SID), detección de actividad de voz / errores (ER), diarización (DER) y verificación de hablante (ASV), evaluadas en el benchmark SLSB.
- No incluye cabeçales de generación de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder de audio.
- No soporta vision, audio generativo, ni modo de pensamiento.
- Soporte multilingüe limitado a sinhala y tamil en este adaptador; el base XLS-R cubre 128 idiomas.

## Casos de uso

- Solo como referencia de investigación de métodos LoRA para adaptación de habla: el modelo sirve para reproducir y estudiar por qué LoRA en `q_proj`/`v_proj` no mejora el ASR, con datos de la tabla SLSB v0.5 (WER 0,727 frente a 0,742 del congelado).
- Análisis de fallos de adaptación: permite comparar la pérdida en modo entrenamiento frente a modo evaluación y evaluar el impacto de congelar CNN y cuantizador.
- Punto de partida para futuros experimentos de adaptación a sinhala/tamil: el pipeline `pecopt` (SLSB v0.5.7) puede cargar `lora.safetensors` sobre `facebook/wav2vec2-xls-r-300m` para extender con nuevos datos o ajustar hiperparámetros.
- Evaluación de benchmarks de habla multi-tarea (ASR, SID, ER, DER, ASV, IC) para validar la reproducibilidad de SLSB v0.5 con semillas fijas.
- No recomendado para despliegue en producción de ASR, atención al cliente o transcripción: el rendimiento no supera al modelo base y empeora en identificación de hablante.

## Benchmarks y rendimiento

Resultados SLSB v0.5 (media sobre 3 semillas):

| Métrica | Este modelo | XLS-R 300M congelado |
|---|---|---|
| ASR (WER, menor es mejor) | 0,727 | 0,742 |
| SID | 0,863 | 0,884 |
| ER | 0,392 | 0,405 |
| SD (DER, menor es mejor) | 0,061 | 0,059 |
| ASV (EER, menor es mejor) | 0,128 | 0,132 |
| IC | 0,609 | 0,607 |

No hay más resultados de benchmarks publicados ni comparaciones con otros adaptadores en la información disponible.

## Requisitos de hardware

- VRAM no disponible en la ficha; el repo pesa 1,3 GB y el encoder base tiene 300 M de parámetros (pesos m.</br>o el adaptador LoRA solo ocupa unos 3 MB, pero al fusionarse el modelo completo ronda los 1,2–1,4 GB).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cualquier GPU consumer con 4 GB o más podría ejecutar el encoder en fp32.
- Cabe en GPU consumer (GTX 1660, RTX 3060, RTX 4090) con margen amplio, según el tamaño de 300 M de parámetros.
- Opciones de despliegue: no se documentan; el README indica que la carga del adaptador requiere el loader `pipeline.pecopt.lora` de Model-Training-Pipeline (rama `pecopt/lora-xlsr`) o el loader `pecopt` de SLSB v0.5.7.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado ASR SLSB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (LoRA si/ta) | 300 M + 786 k entrenables | No disponible | WER 0,727 | Apache 2.0 | Hugging Face (repo público) |
| facebook/wav2vec2-xls-r-300m (congelado) | 300 M | No disponible | WER 0,742 | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA para XLS-R | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparativas con modelos equivalentes de adaptación LoRA para sinhala/tamil en la información proporcionada.

## Limitaciones y advertencias

- Resultado negativo: el autor indica explícitamente que no hay ganancia significativa sobre XLS-R congelado y que la identificación de hablante empeora (0,863 frente a 0,884); no debe usarse en producción.
- El `model.safetensors` del repo contiene el encoder base sin adaptar; cargarlo sin fusionar `lora.safetensors` da XLS-R original, no el modelo adaptado.
- Requiere infraestructura específica: no se carga con un `AutoModel` estándar de Transformers sin aplicar la fusión y sin el loader `pecopt`.
- Sesgos y alucinación en el sentido habitual no aplican (es un encoder de audio, no generativo); los sesgos lingüísticos de XLS-R se heredan sin medir en sinhala/tamil.
- Cobertura lingüística limitada a los datos de 200 horas; no hay evaluación por dominio ni por acento.
- Licencia Apache 2.0 permitiría uso comercial, pero la degradación de rendimiento desaconseja cualquier uso en producción.
- No hay pipeline declarado y los recuentos de descargas y likes son cero; el modelo no está validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EchoVerge/xlsr300m-lora-si-ta-200h-v2
- Base: https://huggingface.co/facebook/wav2vec2-xls-r-300m
- Referencia al benchmark SLSB v0.5 y loader `pecopt`: no disponible como enlace directo en la información proporcionada (se mencionan SLSB v0.5.7 y Model-Training-Pipeline, rama `pecopt/lora-xlsr`, sin URL explícita).
- Paper de wav2vec 2.0 y XLS-R: no disponible en la información proporcionada.
