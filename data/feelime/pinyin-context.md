# Feelime/pinyin-context

## Resumen

Feelime pinyin-context (denominado M1 `v0.4.1` en la documentación del autor) es un modelo de reordenamiento contextual de pinyin para motores de entrada (IME) en chino mandarín. Lo desarrolla Feelime y está pensado para ejecutarse en el dispositivo (端侧, on-device), no en servidor: reordena los candidatos que produce un motor de pinyin basado en frecuencia pura, mejorando la selección de la frase correcta a partir del contexto. Está basado en una arquitectura ELECTRA (discriminador RTD) small y se distribuye en formato ONNX.

El modelo parte de `hfl/chinese-electra-180g-small-discriminator` y se ha ajustado (fine-tuning) para la tarea de reranking de candidatos de pinyin en contexto. El repositorio ocupa aproximadamente 0.1 GB e incluye dos variantes de pesos: una cuantizada a INT8 para CPU móvil (12,50 MiB) y otra en FP16 para WebGPU (23,93 MiB), además del vocabulario y un archivo de informe de evaluación.

Su relevancia actual es de nicho pero concreta: proporciona un salto medido de +17,31 puntos porcentuales en la tasa de reordenamiento correcto (de 45,43 % a 62,74 %) sobre 5.736 frases del conjunto Nova, con latencias de decenas de milisegundos en móviles de gama alta. Es, por tanto, un componente listo para integrar en un IME chino que quiera mejorar la precisión sin salir del dispositivo. La licencia GPL-3.0 y la ausencia de descargas o likes en el momento de la consulta indican un proyecto muy reciente y de adopción incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (discriminador RTD), transformer |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CPU), FP16 (WebGPU GPU) |
| Idiomas soportados | zh (chino) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`electra-rtd-m1-cpu.int8.onnx`, `electra-rtd-m1-webgpu.fp16.onnx`), vocabulario `context.vocab` |

## Arquitectura y entrenamiento

El modelo se basa en el discriminador de ELECTRA, una arquitectura transformer entrenada originalmente con objetivo *replaced token detection* (RTD). El punto de partida declarado es `hfl/chinese-electra-180g-small-discriminator`, un checkpoint chino de ELECTRA small; sobre él se ha realizado un ajuste específico para reordenar candidatos de pinyin según el contexto de la frase.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de alineamiento como RLHF o DPO. Sí se indica que el código de entrenamiento y el informe están en el repositorio `feelime/feelime-ml`, y que el paquete de lanzamiento incluye `m1-v0.4.1-report.json` con los resultados de evaluación y exportación. La innovación práctica del modelo no es arquitectónica, sino de despliegue: exportación doble a ONNX (INT8 para CPU y FP16 para WebGPU) con un backend (`libfeelime`) que permite elegir en tiempo de ejecución entre ambas opciones mediante una prueba de velocidad integrada en el IME.

## Capacidades

- Reordenamiento contextual de candidatos de pinyin: recibe los candidatos generados por frecuencia y devuelve el orden propuesto según el contexto de la frase.
- Ejecución en dispositivo (端侧) en CPU con INT8 y en GPU móvil con WebGPU FP16.
- Integración con el cliente Feelime: paquete de lanzamiento (`feelime-m1-v0.4.1-release.zip`) con descarga en un clic.
- Selección automática de backend (GPU o CPU) mediante prueba de velocidad en la sección «设置 → 推理加速» del IME.
- Idioma único: chino (zh).
- No se declaran capacidades de generación abierta de texto, razonamiento general, código, matemáticas, visión, audio, tool calling ni agentes; la documentación disponible solo describe la tarea de reranking de pinyin.

## Casos de uso

- Mejora de la barra de candidatos en un IME chino: el modelo puntúa y reordena los candidatos producidos por el diccionario de frecuencias para que la frase contextualmente correcta aparezca primero; el salto medido de 45,43 % a 62,74 % en el conjunto Nova es directamente la métrica que percibe el usuario.
- Input method en dispositivos sin conexión: al ejecutarse por completo en el terminal, permite reordenamiento contextual sin enviar texto del usuario a servidores, lo que encaja con escenarios de privacidad y aviación/entornos aislados.
- Aplicaciones de mensajería y redes sociales: mejora la predicción de frases cortas habituales en chats, donde los homófonos pinyin son frecuentes y el contexto de la frase desambigua el candidato.
- Teclados de terceros integrados en Android: la variante WebGPU FP16 (29,0 ms en Snapdragon 8 Gen 3 y 138,7 ms en Dimensity 8100) hace viable el reordenamiento en tiempo real durante la pulsación.
- Dispositivos de gama media o sin GPU utilizable: la variante CPU INT8 (12,50 MiB, 50,8 ms en Snapdragon 8 Gen 3) ofrece una alternativa degradada pero funcional.
- Investigación y evaluación comparativa de rerankers de pinyin: el repositorio `feelime/feelime-ml` expone el pipeline de entrenamiento y el informe de evaluación para reproducir o ampliar el ajuste sobre otros diccionarios.

## Benchmarks y rendimiento

| Conjunto / prueba | Métrica | Resultado |
|---|---|---|
| Nova (5.736 frases) | Tasa de reordenamiento correcto, línea base por frecuencia pura (`libfeelime`) | 45,43 % |
| Nova (5.736 frases) | Tasa de reordenamiento correcto, M1 `v0.4.1` | 62,74 % |
| Nova (5.736 frases) | Mejora absoluta | +17,31 puntos porcentuales |
| Android, Snapdragon 8 Gen 3, WebGPU FP16 (12×32) | Latencia por inferencia | 29,0 ms |
| Android, Snapdragon 8 Gen 3, CPU INT8 (12×32) | Latencia por inferencia | 50,8 ms |
| Android, Dimensity 8100, WebGPU FP16 (24×32) | Latencia por inferencia | 138,7 ms |

No constan resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K ni equivalentes): la evaluación publicada es la latencia en dispositivos móviles y la tasa de reordenamiento end-to-end. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Huella de pesos: 12,50 MiB (CPU INT8) y 23,93 MiB (WebGPU FP16); el archivo de lanzamiento completo ocupa 32,09 MiB. El repositorio en total ocupa 0,1 GB.
- Inferencia en Android: 29,0 ms con WebGPU FP16 y 50,8 ms con CPU INT8 en un Snapdragon 8 Gen 3 con configuración de 12×32; 138,7 ms con WebGPU FP16 en un Dimensity 8100 con configuración de 24×32.
- No se declara una geometría de modelo ni parámetros totales, por lo que no se puede estimar VRAM convencional para GPU de escritorio; el formato ONNX permite inferencia en CPU sin GPU dedicada.
- Opciones de despliegue indicadas: `libfeelime` (cliente propio) con backend WebGPU GPU o CPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Al ser una variante orientada a terminal móvil, no se detallan requisitos para A100, H100 ni RTX 4090, ni se han publicado cifras de throughput para esos aceleradores.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con modelos alternativos de reranking de pinyin o IME. Los únicos puntos de referencia numéricos son la línea base de frecuencia pura de `libfeelime` (45,43 %) frente al modelo M1 `v0.4.1` (62,74 %), y la latencia de las dos variantes entre sí. El modelo base `hfl/chinese-electra-180g-small-discriminator` no está evaluado en la información proporcionada para esta tarea, por lo que no se dispone de comparación de rendimiento con él.

## Limitaciones y advertencias

- Sesgos no documentados: la model card no describe las fuentes de datos de ajuste ni posibles sesgos en vocabulario o distribución de frases.
- Riesgo de alucinación o de reordenamiento incorrecto: el modelo reordena candidatos de pinyin; un puntuaje erróneo puede anteponer una frase plausible pero no deseada. La tasa de acierto publicada (62,74 %) implica que más de un tercio de las frases evaluadas no se reordenan correctamente.
- Cobertura lingüística limitada a chino (zh); no se soporta otros idiomas ni pinyin sin contexto.
- Licencia GPL-3.0: impone obligaciones de copyleft para obras derivadas y para la distribución combinada con el cliente; cualquier integración en producto propietario debe revisarse legalmente.
- No se detalla la descriptografía ni el contexto máximo que acepta el modelo, ni si la ventana de contexto es suficiente para frases largas.
- El repositorio no registra descargas ni likes y las fechas de creación y actualización son del mismo día; se trata de una versión muy reciente sin validación independiente conocida.
- No se dispone de datos sobre estabilidad en modelos de dispositivo distintos a los dos medidos ni sobre consumo energético en uso continuado.

## Enlaces

- Hugging Face: https://huggingface.co/Feelime/pinyin-context
- Repositorio principal: https://github.com/feelime/feelime
- Código e informe de entrenamiento: https://github.com/feelime/feelime-ml
- Checkpoint base: https://huggingface.co/hfl/chinese-electra-180g-small-discriminator
