# geoffsym/OpenUncensored_Qwen4-35B-A3B-Uncensored-basalt

## Resumen

OpenUncensored_Qwen4-35B-A3B-Uncensored-basalt es un empaquetado (pack) en formato Basalt del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, un fine-tune sin censura del Qwen4-35B-A3B de Qwen. Lo publica el usuario geoffsym en Hugging Face y su funcion principal no es reentrenar el modelo, sino recuantizarlo y reestructurarlo para que pueda ejecutarse de forma eficiente en GPUs NVIDIA Blackwell mediante el motor de inferencia Basalt.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (de ahi el sufijo A3B). El pack incorpora una torre de vision en BF16, lo que habilita la modalidad image-text-to-text, y una ventana de contexto que el autor declara configurable hasta 1.048.576 tokens en su ejemplo de servicio.

La relevancia de esta ficha radica en dos factores: por un lado, demuestra un flujo de cuantizacion agresiva (NVFP4 en expertos enrutados, int8 en proyecciones densas y cabeza de salida, FP8 en hiperconexiones) que reduce el peso a 32,03 GiB; por otro, incluye un drafter de decodificacion especulativa (Dflash2) y pesos MTP actualizados, lo que permite decodificacion rapida incluso en hardware de consumo. Todo ello bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de vision; empaquetado Basalt |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | ~3B (sufijo A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuracion de ejemplo del autor |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 (proyecciones densas y cabeza de salida), FP8 (hiperconexiones), IQ4_NL (tabla n-gram), BF16 (torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .basalt (formato propio del motor Basalt) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos de Qwen con 35B parametros totales y unos 3B activos. Sobre el se aplico un fine-tune sin censura (OpenUncensored/Qwen4-35B-A3B-Uncensored), y este pack de geoffsym lo recuantiza y reestructura siguiendo el esquema del pack oficial jesdga/Qwen4-35B-A3B-Basalt: expertos enrutados en NVFP4, proyecciones densas y cabeza de salida en int8, hiperconexiones en FP8, tabla n-gram en IQ4_NL, torre de vision en BF16 y un drafter de decodificacion especulativa (RadixArk/Qwen4-35B-A3B-Dflash2).

Una innovacion tecnica destacable es la calibracion de los expertos NVFP4. El autor indica que la calibracion oficial (--expert-stats) exige ejecutar los pesos en BF16 en vLLM, algo imposible en su hardware, por lo que redondea los expertos enrutados con escalas de minimos cuadrados. Segun sus mediciones, esto anade aproximadamente 0,007 KLD (0,4% en top-1) respecto al pack calibrado, aunque sigue superando la regla NVFP4 por defecto de NVIDIA Model Optimizer. Ademas, los pesos MTP se sustituyeron por los tensores mtp.* actualizados de Qwen/Qwen4-35B-A3B (publicados el 2026-12-07), ya que el fine-tune previo a esa fecha contenia una capa MTP obsoleta. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset del fine-tune.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de gran tamano con solo ~3B parametros activos por token.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision en BF16.
- Decodificacion especulativa mediante el drafter Dflash2, con tasas de aceptacion de borrador del 61,8-62,0% segun el autor.
- Soporte de contexto muy largo: hasta 1.048.576 tokens en la configuracion de ejemplo.
- Pesos MTP (multi-token prediction) actualizados, que habilitan decodificacion acelerada.
- Comportamiento sin censura heredado del fine-tune OpenUncensored (sin filtros de rechazo incorporados).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la informacion disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Despliegue en GPU de consumo: el pack ocupa 32,03 GiB y, segun el autor, se sirve en una RTX 5060 Ti de 16 GB con 13,99 GiB de VRAM y 22,32 GiB de RAM del sistema, lo que permite ejecutar un MoE de 35B en hardware asequible.
- Analisis de documentos largos: con contexto de hasta 1M tokens y KV cache en int8, es adecuado para resumir o consultar corpus extensos (informes, expedientes, bases de codigo) en una sola pasada.
- Procesamiento multimodal: al ser image-text-to-text, sirve para extraer informacion de capturas, diagramas o documentos escaneados combinados con texto.
- Generacion de contenido sin restricciones editoriales: el fine-tune sin censura lo hace util para investigacion sobre alineacion, red teaming y estudios de sesgo, donde se necesita un modelo que no rechace peticiones.
- Inferencia de baja latencia en produccion: con 168,9-181,3 t/s de decodificacion y 2.019-2.064 t/s de prefill, encaja en servicios interactivos que requieran respuestas rapidas sobre hardware modesto.
- Experimentacion con cuantizacion extrema: el pack sirve como referencia practica para evaluar NVFP4 + int8 + FP8 en un MoE, comparando su KLD frente a otras estrategias de cuantizacion.
- Prototipado de asistentes conversacionales multi-turno: la ventana de contexto larga y la velocidad de decodificacion permiten mantener historiales extensos sin truncar.

## Benchmarks y rendimiento

El autor publica mediciones de servicio en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt 0.7.1.327.g516d7ade4:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Precision del drafter | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | fp16 | 2.048 | 2019,6 | 168,9 | 62,0% | 13,99 | 22,32 | --vision dynamic |
| 1.048.576 | int8 | 2.048 | 2064,4 | 181,3 | 61,8% | 13,99 | 22,31 | --vision dynamic |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 13,99 GiB en la configuracion medida por el autor con contexto de 1M y KV en int8.
- RAM del sistema: aproximadamente 22,3 GiB adicionales (el modelo descarga parte de los pesos a memoria del host).
- GPU recomendadas: NVIDIA Blackwell con sm_120 (requisito del motor Basalt 0.7.0+). El autor lo ejecuta en una RTX 5060 Ti de 16 GB.
- Cabe en GPU de consumo: si, al menos en RTX 5060 Ti de 16 GB segun la medicion del autor; no se confirma en otras GPU de consumo.
- Opciones de despliegue: exclusivamente el motor Basalt (basalt-inference serve); no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI con este formato .basalt.
- Latencia y throughput: prefill de 2.019-2.064 t/s y decodificacion de 168,9-181,3 t/s en el hardware citado, con precision del drafter en torno al 62%.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| OpenUncensored_Qwen4-35B-A3B-Uncensored-basalt (este) | 35B totales / ~3B activos | hasta 1.048.576 | .basalt / Basalt | Apache 2.0 | Pack NVFP4+int8+FP8 con drafter Dflash2 y MTP actualizado |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / ~3B activos | no disponible en la informacion | .basalt / Basalt | no disponible en la informacion | Pack oficial de referencia con calibracion NVFP4 completa |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / ~3B activos | no disponible en la informacion | safetensors (presumible) | Apache 2.0 | Fine-tune sin censura sin recuantizar |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible en la informacion | safetensors | Apache 2.0 | Modelo base original de Qwen |

## Limitaciones y advertencias

- El pack solo funciona con Basalt 0.7.0 o superior y requiere NVIDIA Blackwell (sm_120); no es portable a otros motores ni a GPUs anteriores.
- La calibracion NVFP4 no es la oficial: usa escalas de minimos cuadrados en lugar de --expert-stats, lo que introduce aproximadamente 0,007 KLD (0,4% top-1) de degradacion adicional.
- El modelo es un fine-tune sin censura, por lo que puede generar contenido ofensivo, ilegal o peligroso; requiere filtros y politicas de uso externas en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las condiciones del modelo base y del fine-tune upstream.
- La ventana de 1M tokens se declara en la configuracion de ejemplo, pero no se aportan pruebas de calidad de recuperacion en contextos extremos.
- La informacion sobre tool calling, capacidades de agente y benchmarks de calidad no esta disponible; conviene validar el comportamiento antes de integrarlo en pipelines criticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geoffsym/OpenUncensored_Qwen4-35B-A3B-Uncensored-basalt
- Modelo base (fine-tune): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack oficial de referencia: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter de decodificacion especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
- Benchmarks de precision de Basalt para Qwen4: https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen4-35b-a3b.md
- Licencia Apache 2.0: https://huggingface.co/geoffsym/OpenUncensored_Qwen4-35B-A3B-Uncensored-basalt/blob/main/LICENSE
