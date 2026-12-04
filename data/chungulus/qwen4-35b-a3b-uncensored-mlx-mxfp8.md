# Chungulus/Qwen4-35B-A3B-Uncensored-MLX-MXFP8

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-MXFP8 es una conversión cuantizada a formato MLX-MXFP8 del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario Chungulus. Se trata de una variante afinada para retirar los mecanismos de rechazo del modelo original (variante "uncensored") y posteriormente cuantizada a 8 bits para su ejecución en hardware Apple Silicon mediante el framework MLX. El pipeline declarado es image-text-to-text, por lo que conserva el codificador visual del modelo base y admite entradas multimodales.

El nombre del repositorio indica una arquitectura Qwen4 de tipo MoE con 35B de parámetros totales y 3B activos (sufijo A3B), aunque el recuento real de tensores en safetensors asciende a 55.964.637.075 parámetros. Esta discrepancia entre la denominación comercial y el inventario real de pesos conviene tenerla en cuenta al planificar el despliegue. El paquete incluye además un drafter MTP nativo en el directorio `mtp-drafter/`, lo que habilita decodificación especulativa dentro del ecosistema MLX.

La relevancia del modelo es acotada: se publicó el 4 de diciembre de 2026, cuenta con cero descargas y cero likes, y no dispone de documentación sobre datos de entrenamiento, idiomas o benchmarks. Su interés principal es práctico para desarrolladores con equipos Apple que quieran ejecutar localmente un modelo multimodal de gran tamaño sin censura, no como referencia de calidad o rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (qwen4_moe), multimodal con codificador visual |
| Parametros totales | 55.964.637.075 (recuento real en safetensors); la denominación comercial indica 35B |
| Parametros activos | 3B (según el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (8 bits, formato MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (quantized), más drafter MTP en `mtp-drafter/` |

## Arquitectura y entrenamiento

La model card no aporta información sobre la arquitectura interna más allá de la etiqueta `qwen4_moe`, que apunta a un transformer con mezcla de expertos. El nombre sugiere 35B de parámetros totales con 3B activos por token, pero el recuento real de tensores (55,96B) no coincide con esa cifra, de modo que la proporción exacta de expertos y la dimensión del FFN no están documentadas. El modelo conserva el codificador visual del checkpoint original, confirmando su naturaleza image-text-to-text.

No se detalla el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El proceso de "uncensoring" aplicado por OpenUncensored tampoco se describe. La innovación técnica documentada es la inclusión del drafter MTP nativo para decodificación especulativa, que permite generar varios tokens candidatos y validarlos en paralelo, reduciendo la latencia en inferencia con MLX. Los parámetros de cuantización concretos quedan registrados en `config.json`, pero no se reproducen en la model card.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imágenes junto con texto (pipeline image-text-to-text), gracias al codificador visual conservado.
- Decodificación especulativa mediante el drafter MTP incluido en `mtp-drafter/`.
- Ejecución local en Apple Silicon a través de MLX y MLX-VLM.
- Comportamiento sin censura: el ajuste del modelo base elimina los rechazos habituales del modelo original.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking explícito: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX-MXFP8 está diseñado específicamente para ejecutarse en el framework MLX de Apple, de modo que un Mac Studio o un MacBook Pro con memoria unificada suficiente puede cargar el modelo sin GPU dedicada.
- Análisis de imágenes con descripción textual: al conservar el codificador visual, el modelo puede recibir una imagen y generar descripciones, resúmenes o respuestas sobre su contenido, útil para prototipos de accesibilidad o catalogación.
- Investigación sobre alineación y censura: la variante uncensored permite estudiar el comportamiento del modelo sin los filtros de rechazo, en entornos controlados de evaluación de sesgos y seguridad.
- Generación de texto creativo sin restricciones temáticas: escritura de ficción, guiones o contenido narrativo donde los filtros del modelo original limitarían la salida.
- Desarrollo y pruebas de pipelines MLX-VLM: sirve como banco de pruebas para validar integraciones con la rama de MLX-VLM que da soporte a Qwen4, incluyendo el drafter MTP.
- Experimentación con decodificación especulativa: el drafter incluido permite medir la ganancia de throughput frente a decodificación autoregresiva estándar en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 59,9 GB, por lo que la carga completa en MXFP8 requiere al menos esa cantidad de memoria unificada, más overhead del runtime y del codificador visual.
- Hardware objetivo: Apple Silicon con memoria unificada amplia (Mac Studio con 64 GB o más, MacBook Pro de gama alta con 64-128 GB). No es ejecutable en GPUs NVIDIA mediante MLX.
- GPU consumer dedicadas (RTX 4090, etc.): no aplicable, el formato MLX no está soportado por los runtimes CUDA habituales.
- Despliegue: MLX y MLX-VLM (rama con soporte Qwen4), invocación mediante `python -m mlx_vlm.generate`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El drafter MTP debería reducir la latencia por token, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Chungulus/Qwen4-35B-A3B-Uncensored-MLX-MXFP8 | 55,96B reales (3B activos según nombre) | no disponible | Apache 2.0 | MLX MXFP8 | Conversión comunitaria, sin benchmarks |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | safetensors | Modelo base sin cuantizar del que deriva |
| Modelos Qwen4 oficiales | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas de la misma categoría en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, por lo que la calidad real es desconocida.
- El ajuste "uncensored" elimina los rechazos de seguridad, lo que incrementa el riesgo de generar contenido dañino, ilegal o sesgado; no es apto para aplicaciones de cara al público sin capas de moderación adicionales.
- Discrepancia entre el nombre (35B) y el recuento real de parámetros (55,96B): verificar el consumo de memoria antes de desplegar.
- Sin información sobre idiomas soportados; no se puede asumir un buen rendimiento en castellano.
- Longitud de contexto no documentada, lo que impide planificar casos de uso con documentos largos.
- Riesgo de alucinación no cuantificado; al ser un modelo sin censura y sin evaluaciones publicadas, conviene validar las salidas en producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el proceso de uncensoring no están documentados, lo que traslada el riesgo legal al usuario.
- Repositorio sin descargas ni validación comunitaria: la integridad y el funcionamiento del paquete no han sido contrastados por terceros.
- Dependencia de una rama concreta de MLX-VLM (commit fijado) y del tokenizador Python del checkpoint original, lo que puede romper la reproducibilidad si esas referencias cambian.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-MLX-MXFP8
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/5b438b32b6332ddaafd8ce9a61ff52c86c2dfcff
- MLX-VLM con soporte Qwen4: https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
- Framework MLX: no disponible en la información proporcionada
- Paper o blog del modelo: no disponible
