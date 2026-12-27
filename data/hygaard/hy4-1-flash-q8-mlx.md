# Hygaard/Hy4.1-flash-Q8-MLX

## Resumen

Hygaard/Hy4.1-flash-Q8-MLX es una cuantización en 8 bits del checkpoint BF16 de Tencent Hy4.1-flash, empaquetada en formato MLX para su ejecución en Apple Silicon. El modelo base es un transformer de arquitectura MoE (mixture of experts) con atención y tablas Engram, desarrollado por Tencent, y esta conversión la firma Hygaard como línea base de alta precisión para Macs de 192 GB y 256 GB. El repo ocupa 301,2 GB, con 280,55 GiB de pesos en disco, incluyendo el drafter y 118,02 GiB de tablas Engram en BF16.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran escala en hardware de consumo de Apple con cuantización selectiva: solo se cuantizan los expertos enrutados (MLX affine Q8, group size 64, escalas y sesgos en BF16), mientras que el resto de tensores mantienen su precisión original. Con decodificación especulativa DFly2.1 a profundidad 5 se alcanzan 64,55 tokens/s frente a 24,96 tokens/s sin especulación, con un pico de memoria de 167,25 GiB en un Mac de 256 GB (M5 Ultra).

La licencia es Tencent Hy License, Version 1.0, y el modelo se distribuye únicamente como pesos MLX en safetensors; no se proporcionan datos sobre idiomas soportados ni sobre el pipeline de la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tablas Engram, visión y drafter MTP/DFly2.1 |
| Parametros totales | No disponible (el autor no publica el recuento; no se infiere del tamaño en disco) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (experimentos del autor con prompts de 4.117 tokens y tope de generación de 2.048 tokens) |
| Tipos de cuantizacion | MLX affine Q8 (group size 64, escalas y sesgos BF16) en expertos enrutados; BF16/FP32/INT32 en el resto de tensores |
| Idiomas soportados | No disponible |
| Licencia | Tencent Hy License Version 1.0 (other) |
| Formato de pesos | MLX/safetensors; repo de 301,2 GB; 280,55 GiB en disco |

## Arquitectura y entrenamiento

El modelo base (`tencent/Hy4.1-flash`) es una arquitectura MoE (tags `moe`, `hunyuan`, `hy_v4_flash`), con tablas Engram que el runtime de oMLX puede descargar a SSD. El checkpoint incluye además pesos de visión en BF16 y un drafter de especulación DFly2.1, también en BF16. La ficha del repo no detalla el número de capas, la dimensión del modelo, el número de expertos ni la composición exacta del entrenamiento.

La conversión de Hygaard no modifica el checkpoint original más allá de la cuantización: deja intactos el drafter, los pesos de visión, las cuatro tablas Engram y el resto de tensores en BF16, FP32 o INT32, cuantizando exclusivamente los expertos enrutados. El resultado es una precisión efectiva de 10,94 bits por peso incluyendo la sobrecarga de cuantización (excluyendo buffers INT32). Para combatir la degradación típica de la cuantización agresiva, el autor ofrece una revisión `dfly2.1` que integra los pesos del drafter en el layout esperado por oMLX PR #7000, permite especulación a profundidad fija 3 o 5 y requiere activar el offload a SSD de Engram.

## Capacidades

- Generación de texto autoregresiva con modo de razonamiento, que en los experimentos del autor agotó el tope de 2.048 tokens en las tres ejecuciones.
- Razonamiento multi-paso con decodificación especulativa compatible (DFly2.1, profundidad fija 3 y 5).
- Capacidades de visión: el checkpoint incluye pesos de visión en BF16 (no se detallan tareas concretas).
- MoE con enrutamiento de expertos; las tablas Engram actúan como memoria externa descargable a SSD.
- No hay evidencia en la información disponible de tool calling, function calling, agentes ni capacidades de audio.
- Capacidades multilingües no documentadas en la ficha.

## Casos de uso

- Inferencia local de alta precisión en Apple Silicon: desplegar el modelo en Macs de 256 GB (M5 Ultra) con oMLX 0.8.9, usando la revisión `dfly2.1` con MTP activado a profundidad 5 para alcanzar 64,55 tokens/s en un prompt de 4.117 tokens.
- Evaluación comparativa de cuantizaciones: emplear esta variante Q8 como línea base de referencia frente a futuras conversiones Q4 del mismo checkpoint BF16, midiendo degradación de calidad y throughput en la misma plataforma.
- Investigación con decodificación especulativa: el repo y oMLX PR #7000 sirven como banco de pruebas para validar el drafter DFly2.1 en MoE con tablas Engram, sin necesidad de reempaquetar pesos.
- Procesamiento de prompts largos con razonamiento: con offload de Engram a SSD y prefix caching desactivado, el modelo mantiene un pico de memoria de 167,25 GiB, adecuado para tareas que exceden la RAM libre sin descargar por completo el modelo.
- Prototipado multimodal: los pesos de visión en BF16 permiten experimentar con tareas de imagen-texto en entornos locales, aunque no se documenta el detalle de las capacidades visuales.
- Pipelines de servidor privado multi-sesión: el formato MLX y el servidor oMLX permiten servir el modelo a un equipo de desarrollo sin salida a internet, siempre que se cumplan los requisitos de la licencia Tencent Hy.
- Dataset de pruebas para cuantización selectiva: replicar el enfoque de cuantizar solo expertos enrutados y medir el impacto en la precisión efectiva de 10,94 bits por peso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). El autor sí publica una medición de rendimiento del runtime, con un prompt de 4.117 tokens, temperatura 0, offload de Engram a SSD activado y prefix caching desactivado, en un M5 Ultra de 256 GB:

| Configuración (oMLX 0.8.9) | Decode (tokens/s) | Tiempo total (s) |
| --- | ---: | ---: |
| Stock, MTP off | 24,96 | 86,32 |
| Patched + DFly2.1, profundidad 3 | 54,54 | 39,97 |
| Patched + DFly2.1, profundidad 5 | 64,55 | 34,12 |

Las tres ejecuciones alcanzaron el tope de 2.048 tokens durante el razonamiento, por lo que los tiempos no corresponden a una respuesta final. Los tiempos incluyen procesamiento de prompt y generación.

## Requisitos de hardware

- Pico de memoria reportado: 167,25 GiB para el worker de oMLX con offload de Engram a SSD, medido en un Mac de 256 GB (M5 Ultra).
- Espacio en disco: 280,55 GiB de pesos (incluyendo drafter y 118,02 GiB de tablas Engram en BF16); el repo ocupa 301,2 GB.
- Hardware recomendado: Macs Apple Silicon con 192 GB o 256 GB de memoria unificada; el autor lo probó en un M5 Ultra de 256 GB.
- No cabe en GPUs convencionales de consumo (RTX 4090, 24 GB) ni en A100/H100 individuales con 80 GB sin técnicas adicionales de offload, dado que el checkpoint completo en Q8 con tablas Engram supera 280 GiB.
- Opciones de despliegue: oMLX 0.8.9 (stock o con PR #7000 para decodificación especulativa); la librería indicada es `mlx`. No se reporta compatibilidad con llama.cpp, vLLM, TGI u Ollama.
- Latencia y throughput: 64,55 tokens/s de decode con DFly2.1 a profundidad 5 y 24,96 tokens/s sin especulación en las condiciones descritas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos comparables en la misma categoría (MoE de gran escala en MLX o cuantizaciones Q8 del mismo checkpoint base) con mediciones homogéneas de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La model card no documenta idiomas soportados ni longitud de contexto oficial; cualquier uso en producción requiere verificarlo contra el repositorio del modelo base.
- No hay benchmarks de calidad publicados: el único dato de rendimiento es de tokens/s y tiempos de una sesión de prueba en hardware específico, con el tope de generación alcanzado.
- La licencia Tencent Hy License Version 1.0 es "other"; es imprescindible revisar sus restricciones (comerciales, de redistribución y de atribución) antes de usar el modelo en producción.
- La cuantización Q8 solo afecta a los expertos enrutados; el resto de componentes (drafter, visión, Engram) se mantienen en BF16, lo que eleva el tamaño en disco a 280,55 GiB y limita el despliegue a Macs de 192–256 GB.
- El rendimiento medido depende de oMLX PR #7000 para decodificación especulativa; con oMLX 0.8.9 stock, MTP debe quedar desactivado y hay un aviso explícito de que el offload de Engram a SSD debe activarse.
- Riesgo de alucinación y sesgos: no hay información en la ficha sobre evaluación de sesgos ni sobre tasas de alucinación; el modo de razonamiento agotó el límite de 2.048 tokens en las pruebas del autor, algo a considerar al presupuestar latencia.
- El repositorio tiene 0 likes y 177 descargas en el momento de la consulta: es una conversión de la comunidad, no un artefacto oficial de Tencent, y conviene validar su integridad frente al checkpoint origen.
- La arquitectura MoE con offload de Engram a SSD introduce degradación si la unidad de disco es lenta; no se documentan umbrales mínimos de velocidad.
- No hay soporte declarado de tool calling, function calling ni agentes, por lo que pipelines de automatización que dependan de esas capacidades deberían verificarse experimentalmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hygaard/Hy4.1-flash-Q8-MLX
- Revisión con DFly2.1 integrado: https://huggingface.co/Hygaard/Hy4.1-flash-Q8-MLX/tree/dfly2.1
- Modelo base Tencent Hy4.1-flash: https://huggingface.co/tencent/Hy4.1-flash
- Checkpoint BF16 de referencia: https://huggingface.co/tencent/Hy4.1-flash/tree/0db369642c550cab91645d0c4a6bc1739da2ac0c
- Licencia Tencent Hy 1.0: https://huggingface.co/tencent/Hy4.1-flash/blob/0db369642c550cab91645d0c4a6bc1739da2ac0c/LICENSE
- PR de oMLX para decodificación especulativa: https://github.com/jundot/omlx/pull/7000
