# LiquidAI/LFM3-VL-2B-DFlash2

## Resumen

LFM3-VL-2B-DFlash2 es un modelo borrador (draft model) de decodificacion especulativa desarrollado por LiquidAI, disenado especificamente para acelerar la inferencia del modelo multimodal LiquidAI/LFM3-VL-2B sin degradar la calidad de las respuestas. No es un modelo generativo autonomo: su funcion es proponer bloques de tokens candidatos que el modelo objetivo verifica en una unica pasada forward.

Tecnicamente, adapta el metodo DFlash2 a la arquitectura LFM3 y cuenta con 338,8 millones de parametros en BF16. En cada paso propone un bloque de 15 tokens con los 16 mejores candidatos por posicion, que el modelo objetivo valida como un arbol de tokens. Esta entrenado sobre conversaciones de imagen y video, y esta pensado para despliegue en dispositivo (edge), con soporte del backend Metal en Apple silicon y de la NPU del Snapdragon 8 Elite Gen 5.

Su relevancia actual radica en que la decodificacion especulativa permite reducir la latencia de generacion en modelos de 2B en entornos con recursos limitados, un escenario clave para asistentes multimodales en movil y portatil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 5 capas de atencion completa, condicionado a los estados ocultos del modelo objetivo en las capas 2, 6, 10, 18 y 22 |
| Parametros totales | 338,8 M (BF16) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | safetensors |

Detalles adicionales de la arquitectura: hidden_size=2048, intermediate_size=6144 con activacion SiLU/SwiGLU, GQA con 16 cabezas de atencion y 4 cabezas key-value, head_dim=128. Incluye cabezas extra: convolucion dinamica local por bloque (2 taps) y selector de candidatos de rango 256 con top-16 candidatos por posicion redactada.

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa basado en DFlash2, adaptado a la arquitectura LFM3. Su backbone consta de 5 capas de atencion completa que se condicionan en los estados ocultos del modelo objetivo LFM3-VL-2B en cinco capas concretas (2, 6, 10, 18 y 22), lo que le permite alinear sus predicciones con la distribucion del modelo grande. Sobre el backbone se anaden dos componentes: una convolucion dinamica local por bloque de 2 taps y un selector de candidatos de rango 256 que elige los 16 mejores candidatos para cada posicion redactada, formando un arbol de tokens que el modelo objetivo verifica en una sola pasada forward.

El entrenamiento se realizo sobre conversaciones de imagen y video, segun indica la model card. No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Decodificacion especulativa para el modelo objetivo LiquidAI/LFM3-VL-2B: propone bloques de 15 tokens con 16 candidatos por posicion.
- Verificacion en una sola pasada forward del modelo objetivo mediante arbol de tokens.
- Entrenado sobre conversaciones multimodales de imagen y video, por lo que el borrador cubre tanto texto como entradas visuales.
- Ejecucion en dispositivo: soporte del backend Metal en Apple silicon y de la NPU del Snapdragon 8 Elite Gen 5.
- No es un modelo de proposito general: no genera respuestas finales de forma autonoma, no tiene tool calling propio ni modos de razonamiento independientes.

## Casos de uso

- Aceleracion de asistentes multimodales en movil: el modelo se empareja con LFM3-VL-2B para reducir la latencia de generacion en dispositivos con Snapdragon 8 Elite Gen 5, aprovechando la verificacion en una sola pasada del modelo objetivo.
- Inferencia local en portatiles Apple silicon: mediante el backend Metal, permite desplegar un asistente de vision y video en Mac con menor tiempo por token que la decodificacion autoregresiva estandar.
- Descripcion de imagenes en tiempo real: en aplicaciones de accesibilidad o analisis de camara, el borrador acelera la generacion de descripciones mientras el modelo objetivo mantiene la calidad.
- Analisis de video en edge: para resumenes o etiquetado de clips en dispositivos sin GPU dedicada, la reduccion de latencia hace viable el procesamiento cuasi interactivo.
- Integracion en pipelines de inferencia con vLLM o motores compatibles con decodificacion especulativa, donde el drafter se carga junto al modelo objetivo para aumentar el throughput.
- Evaluacion comparativa de tecnicas de especulacion: sirve como referencia para medir la ganancia de DFlash2 frente a otros drafters en modelos multimodales de 2B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el drafter: aproximadamente 0,7 GB en BF16 (338,8 M de parametros), segun el tamano del repositorio en el Hub.
- El modelo objetivo LFM3-VL-2B debe cargarse adicionalmente; su huella no esta detallada en la informacion disponible.
- GPU recomendadas: no disponible. El modelo esta orientado a ejecucion en dispositivo, con soporte documentado para Apple silicon (Metal) y Snapdragon 8 Elite Gen 5 (NPU).
- Cabe en GPU de consumo por su tamano reducido, aunque no se especifican modelos concretos.
- Opciones de despliegue: motores compatibles con decodificacion especulativa y el modelo objetivo; no se detallan integraciones concretas como vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de otros drafters comparables en la informacion proporcionada. Como referencia, el propio autor publica una coleccion de drafters LFM3-DFlash2, pero no se incluyen especificaciones de los modelos alternativos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-VL-2B-DFlash2 | 338,8 M | no disponible | lfm1.0 | Hugging Face |
| Otros drafters LFM3-DFlash2 | no disponible | no disponible | no disponible | Coleccion en Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo LiquidAI/LFM3-VL-2B para producir texto final; su salida son candidatos que deben verificarse.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible para el drafter; la calidad final depende del modelo objetivo.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: licencia lfm1.0 (license: other), con enlace a LICENSE en el repositorio; deben revisarse las condiciones para uso comercial antes de desplegar en produccion.
- Caveat de produccion: el rendimiento de la especulacion depende de la tasa de aceptacion de los candidatos; no se han publicado metricas de aceptacion ni de speedup en la informacion disponible.
- El soporte de hardware esta documentado para Apple silicon (Metal) y Snapdragon 8 Elite Gen 5 (NPU); otros backends no estan confirmados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LiquidAI/LFM3-VL-2B-DFlash2
- Modelo objetivo: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Coleccion de drafters LFM3: https://huggingface.co/collections/LiquidAI/lfm3-drafters-6b23ec765c7b18808ac4f99a
- Blog de LiquidAI sobre LFM3-DFlash2: https://www.liquid.ai/blog/lfm3-dflash2
- Documentacion sobre decodificacion especulativa: https://docs.liquid.ai/lfm/key-concepts/speculative-decoding
- Consola de LiquidAI: https://console.liquid.ai/dashboard
- Playground de LiquidAI: https://playground.liquid.ai/
- Paper referenciado (arXiv:2612.00514): https://arxiv.org/abs/2612.00514
