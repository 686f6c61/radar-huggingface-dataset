# heavyrisem/Qwen4-35B-A3B-OpenUncensored-FITQ-5.00bpw

## Resumen

Qwen4-35B-A3B-OpenUncensored-FITQ-5.00bpw es una cuantizacion de 5.00 bits por peso (bpw) en formato FITQ del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante del Qwen4-35B-A3B del equipo Qwen a la que se le han eliminado los rechazos mediante ablacion direccional. El modelo lo publica el usuario heavyrisem y emplea el mapa de anchuras por tensor del fichero Qwen4-35B-A3B-FITQ-5.00bpw-Morrowmake, de modo que mantiene exactamente la misma distribucion de bits por experto y las mismas herramientas de despliegue.

Se trata de un modelo de arquitectura MoE (mixture of experts) con vision, pensado para tareas image-text-to-text, con un total de 35B parametros y 3B activos por token segun la nomenclatura A3B. El fichero pesa 43.834 GB en un unico model.fitq y esta pensado para servirse con TensorFold, con soporte de contexto de hasta 1M tokens, cache KV en int8 y decodificacion especulativa mediante un drafter DFlash2 independiente.

Su relevancia es doble: por un lado ofrece una cuantizacion de alta calidad (verificada con fitq verify: PASS) de un MoE multimodal de 35B en un tamano manejable para una sola GPU de 64 GB; por otro, al derivar de una version "uncensored/abliterated", esta orientado a casos donde se necesita reducir los rechazos del modelo base, con las advertencias de seguridad que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con vision tower (familia Qwen4, tags qwen4_moe, vision) |
| Parametros totales | 35B (segun denominacion del modelo base) |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | hasta 1.048.576 tokens en el ejemplo de serving (1M) |
| Tipos de cuantizacion | FITQ 5.00 bpw; expertos enrutados entre 3 y 6 bpw por experto (t3...t6); lm_head en plain8; 160 tensores pequenos en plain8 (8 bits rotados) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; las pruebas citadas usan coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | model.fitq (formato propio de FITQ/TensorFold), fichero unico |
| Tamano del repo | 43.834 GB |
| Verificacion | fitq verify: PASS |
| TP nativo | TP=1, TP=2 (--tp-safe 2) |
| MTP | omitido; se recomienda drafter DFlash2 independiente para decodificacion especulativa |
| Vision | la torre visual no esta incluida; requiere apuntar al BF16 model.visual.* del repo origen |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de la familia Qwen4 con 35B parametros totales y 3B activos, con capacidad multimodal (image-text-to-text) y una torre de vision que en este fichero cuantizado se ha excluido, tal como ocurre en el fichero de referencia de Morrowmake. La cuantizacion FITQ asigna anchuras por tensor: los expertos enrutados reciben entre 3 y 6 bpw segun el mapa de anchuras, el lm_head se almacena en plain8 y 160 tensores pequenos (mezclas de hiperconexion de atencion y MLP, y proyecciones key/value de PLE) se guardan en 8 bits rotados en lugar de BF16 exacto, debido a que esta ejecucion uso --bits 4 en lugar de --bits 5.

El proceso de cuantizacion emplea redondeo two-sided H_out (opcion --quality max de fitq) con esfuerzo 2x y cobertura de calibracion de 256 filas. Segun la model card, en ejecuciones pareadas contra el fichero censurado de Morrowmake (mismo servidor TensorFold, mismo sampler, 135 respuestas largas en coreano, prueba de vision con 6 imagenes y prueba de lectura con 100 imagenes) no se midio diferencia de calidad: vision 6/6, lectura 100/100 y recuentos de repeticiones y caracteres extranos comparables. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto multimodal: pipeline image-text-to-text, con soporte de entrada de imagenes y texto (la torre visual debe cargarse desde el repo BF16 origen).
- Razonamiento y generacion de texto de forma larga: las pruebas citadas incluyen respuestas extensas en coreano.
- Lectura de imagenes y documentos: la model card reporta 100/100 en una prueba de lectura de 100 imagenes.
- Contexto muy largo: hasta 1M tokens con cache KV en int8 en el ejemplo de serving.
- Decodificacion especulativa: compatible con drafter DFlash2 de 8.00 bpw para acelerar la generacion.
- Despliegue con TensorFold: servidor nativo con soporte de TP=1 y TP=2.
- Reduccion de rechazos: variante abliterated/uncensored del modelo base.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (solo se documentan pruebas en coreano).
- Capacidades de audio: no disponibles.

## Casos de uso

- Procesamiento de documentos escaneados con contexto largo: el modelo puede recibir imagenes de paginas y generar resumenes o extracciones en una sola pasada gracias a su ventana de hasta 1M tokens, lo que permite encadenar decenas de paginas sin truncar.
- Analisis de imagenes medicas o tecnicas en entornos de investigacion: la torre de vision, cargada desde el repo BF16, permite describir y clasificar imagenes; la cuantizacion a 5 bpw reduce el coste de servir el modelo en una sola GPU.
- Generacion de respuestas largas sin filtrado editorial: al ser una variante abliterated, encaja en tareas creativas o de investigacion donde los rechazos del modelo base resultan un obstaculo, siempre con las cautelas de seguridad descritas mas abajo.
- Serving de alto rendimiento en una GPU de 64 GB: con TensorFold, cache KV int8 y drafter DFlash2 se alcanzan aproximadamente 180 tok/s en un solo stream (medido en una CMP 170HX), adecuado para prototipos interactivos y demos.
- Pipelines de vision por lotes: la prueba de lectura de 100 imagenes sugiere su uso en tareas de OCR o comprension de capturas a escala moderada, con el modelo servido en paralelo (--parallel 2).
- Evaluacion comparativa de cuantizaciones: al compartir mapa de anchuras con el fichero de Morrowmake, sirve como referencia para estudiar el impacto de la ablacion direccional sobre la calidad de una cuantizacion FITQ.
- Investigacion sobre alineacion y seguridad: permite comparar el comportamiento del modelo censurado y el abliterated con el mismo layout de pesos y el mismo tooling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta pruebas internas pareadas:

| Prueba | Resultado |
|---|---|
| Vision (6 imagenes) | 6/6 |
| Lectura (100 imagenes) | 100/100 |
| Generacion larga en coreano (135 respuestas por modelo) | calidad comparable al fichero censurado de Morrowmake |
| Decodificacion single-stream (coreano, 600 tokens, CMP 170HX) | ~180 tok/s |
| Tiempo de conversion (1 GPU de 64 GB, CMP 170HX a 200 W) | ~4,7 h (reducido a ~520 s por capa con pipeline) |

## Requisitos de hardware

- VRAM estimada: el fichero pesa 43.834 GB; se necesita una GPU con al menos 48 GB para cargar los pesos, y 64 GB para dejar margen a cache KV y contexto largo.
- GPU recomendadas: A100 80 GB, H100 80 GB, o GPUs de 64 GB como la CMP 170HX empleada en las pruebas del autor. No cabe en GPUs consumer de 24 GB (RTX 4090) ni de 32 GB.
- Cabe en consumer GPU: no, salvo configuraciones multi-GPU no documentadas.
- Opciones de despliegue: TensorFold (tensorfold-native serve), con soporte de TP=1 y TP=2, cache KV int8 y drafter DFlash2. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~180 tok/s en decodificacion single-stream en una CMP 170HX con drafter DFlash2 de 8.00 bpw; no se dispone de datos de throughput agregado con --parallel 2.
- Requisito adicional: la torre de vision debe servirse desde el repo BF16 origen mediante TF_QWEN4_VISION_DIR.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OpenUncensored-FITQ-5.00bpw (este) | 35B totales / 3B activos | hasta 1M | FITQ 5.00 bpw, 43.834 GB | Apache-2.0 | Variante uncensored; vision externa |
| Morrowmake/Qwen4-35B-A3B-FITQ-5.00bpw-Morrowmake | 35B totales / 3B activos | hasta 1M | FITQ 5.00 bpw, ~43.3 GB estimados | Apache-2.0 | Version censurada; mismos codigos por experto; 160 tensores en BF16 exacto |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | BF16 | Apache-2.0 | Modelo origen sin cuantizar; incluye torre visual |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | BF16 | Apache-2.0 | Modelo base original del equipo Qwen |

## Limitaciones y advertencias

- Modelo abliterated/uncensored: la eliminacion de rechazos mediante ablacion direccional puede degradar la alineacion de seguridad y aumentar la probabilidad de contenido danino; no se recomienda su uso directo en produccion orientada al publico sin capas adicionales de moderacion.
- La torre de vision no esta incluida en el fichero; es necesario configurar TF_QWEN4_VISION_DIR apuntando al repo BF16, lo que anade dependencia y consumo de memoria.
- El MTP esta omitido; sin drafter DFlash2 la latencia de decodificacion sera considerablemente mayor.
- 160 tensores pequenos se almacenan en 8 bits en lugar de BF16 exacto respecto al fichero de referencia, por el uso de --bits 4; el autor no midio diferencias de calidad, pero es una desviacion documentada.
- La cobertura de calibracion (256 filas) difiere de la del fichero de referencia (384 filas), lo que puede afectar a la fidelidad en dominios no representados.
- No se documentan idiomas soportados oficialmente; las pruebas se limitan al coreano.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a los modelos generativos de este tamano.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la licencia del modelo base Qwen4 puede imponer condiciones adicionales que conviene revisar.
- Solo se documenta compatibilidad con TensorFold; la integracion con otros motores de inferencia no esta verificada.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/heavyrisem/Qwen4-35B-A3B-OpenUncensored-FITQ-5.00bpw
- Modelo base cuantizado: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fichero de referencia de Morrowmake: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-FITQ-5.00bpw-Morrowmake
- Drafter DFlash2: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw-Morrowmake
- Repositorio fitq: https://github.com/Morrowmake/fitq
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
