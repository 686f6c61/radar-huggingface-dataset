# Maltoor/oneplace-translator-m2m100

## Resumen

OnePlace Translator es una conversión a ONNX con cuantización int8 del modelo multilingüe facebook/m2m100_418M de Meta AI, publicada por el desarrollador Maltoor para la aplicación Android OnePlace (HumAIn Labs). Su propósito es traducir mensajes escolares entre 100 idiomas directamente en el dispositivo, sin enviar datos a ningún servidor: el modelo se descarga una vez y se ejecuta en local mediante ONNX Runtime Mobile.

El modelo base es un transformer encoder-decoder de tipo M2M-100 con 418 millones de parámetros, diseñado originalmente para traducción directa entre cualquier par de idiomas sin pasar por el inglés. Esta versión mantiene la arquitectura y los pesos originales, pero los exporta con `optimum` y los cuantiza dinámicamente a int8 con ONNX Runtime, reduciendo el peso total del repositorio a unos 1,2 GB repartidos en tres ficheros (encoder, decoder y decoder con caché KV).

La relevancia de esta ficha es práctica: ilustra un patrón de despliegue de traducción neuronal en dispositivos móviles con requisitos de privacidad estrictos, y documenta de forma explícita el contrato de uso (tokens de idioma, decodificación greedy, parámetros anti-repetición) y las limitaciones conocidas de la cuantización int8. La licencia MIT del modelo base se hereda en esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (M2M-100), exportado a ONNX |
| Parametros totales | 418 millones (modelo base facebook/m2m100_418M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinámica (ONNX Runtime `quantize_dynamic`) |
| Idiomas soportados | 100 idiomas en el modelo base; la model card declara da, en, pl, uk, bg, sv, de, fr, es |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | ONNX (`encoder_model.onnx`, `decoder_model.onnx`, `decoder_with_past_model.onnx`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de facebook/m2m100_418M: un transformer encoder-decoder con atención multi-cabeza estándar, entrenado por Meta AI para traducción multilingüe directa entre 100 idiomas. Esta versión no reentrena ni afina los pesos; únicamente realiza la exportación a ONNX con `optimum` y aplica cuantización dinámica int8 con ONNX Runtime. El repositorio incluye tres grafos separados: encoder (287 MB), decoder para el primer paso sin caché (469 MB) y decoder con caché KV para pasos posteriores (444 MB). El fichero `decoder_model_merged.onnx` se omite deliberadamente porque la cuantización dinámica int8 no lo reduce (la rama `If` conserva pesos fp32).

El contrato de inferencia está documentado de forma explícita: la entrada del encoder es `[__src_lang__] + tokens + [</s>]`, el decoder arranca con el token del idioma destino (`get_lang_id(tgt)`) y la decodificación es greedy con `no_repeat_ngram_size=3` y `repetition_penalty=1.3`. Sin estas salvaguardas anti-repetición, el modelo colapsa en bucles de un solo token. La implementación de referencia es `optimum.onnxruntime.ORTModelForSeq2SeqLM` con `generate(forced_bos_token_id=...)`. No se documentan datos de entrenamiento adicionales, RLHF ni DPO en la información disponible.

## Capacidades

- Traducción automática multilingüe directa entre los idiomas cubiertos por M2M-100 (hasta 100 en el modelo base; la model card declara da, en, pl, uk, bg, sv, de, fr, es).
- Traducción sin paso intermedio por inglés, gracias al diseño original de M2M-100.
- Ejecución completamente offline en dispositivo mediante ONNX Runtime Mobile.
- Inferencia con caché KV para reducir el coste computacional en decodificación multi-token.
- Integración en aplicaciones Android ligeras (la app OnePlace la usa para traducir mensajes escolares).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Traducción de mensajes escolares en una app Android: OnePlace usa este modelo para traducir comunicaciones entre familias y centros educativos en el propio teléfono, sin enviar texto a servidores externos. Es adecuado por su tamaño contenido (1,2 GB) y su ejecución offline.
- Aplicaciones de mensajería con requisitos de privacidad: cualquier app que no pueda enviar contenido a la nube puede empaquetar este modelo y traducir localmente conversaciones en los idiomas soportados.
- Traducción de documentos personales en dispositivos sin conectividad: al ejecutarse con ONNX Runtime Mobile, funciona en entornos sin red, útil en viajes o zonas con cobertura limitada.
- Preprocesado multilingüe en pipelines de datos: se puede usar para normalizar o traducir corpus en lote en servidores con CPU, gracias al formato ONNX y a la cuantización int8.
- Prototipado de sistemas de traducción en entornos con recursos limitados: el formato ONNX permite desplegar en CPU sin GPU y comparar calidad frente al modelo fp32 original.
- Filtrado y moderación de contenido multilingüe: traducir mensajes entrantes a un idioma común antes de aplicar clasificadores o reglas de moderación.
- Herramientas de accesibilidad para personas migrantes: traducción de avisos administrativos o sanitarios en el dispositivo, con la garantía de que los datos no salen del terminal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio pesa ~1,2 GB en int8; se recomienda al menos 1,5-2 GB de RAM libre en el dispositivo para cargar los tres grafos y el estado de decodificación.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU y ejecución móvil mediante ONNX Runtime Mobile. En servidor puede ejecutarse en CPU sin GPU.
- ¿Cabe en GPU de consumo? Sí, con margen amplio en cualquier GPU con 4 GB o más de VRAM, aunque el caso de uso previsto es CPU/móvil.
- Opciones de despliegue: ONNX Runtime (incluida la variante Mobile), `optimum.onnxruntime.ORTModelForSeq2SeqLM`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Maltoor/oneplace-translator-m2m100 (este) | 418 M | no disponible | hasta 100 (9 declarados) | MIT | ONNX int8 |
| facebook/m2m100_418M | 418 M | no disponible | 100 | MIT | PyTorch (safetensors/bin) |
| facebook/nllb-200-distilled-600M | 600 M | no disponible | 200 | CC-BY-NC-4.0 | PyTorch |
| Helsinki-NLP/opus-mt (pares específicos) | variable (~70-300 M) | no disponible | por par | variable (a menudo CC-BY-4.0) | PyTorch |

La comparación con NLLB-200 distilled destaca por su mayor cobertura idiomática (200 idiomas) pero licencia no comercial, frente a la MIT de este modelo. Los modelos OPUS-MT son más ligeros por par de idiomas pero no ofrecen traducción multilingüe unificada ni formato ONNX int8 listo para móvil.

## Limitaciones y advertencias

- La cuantización int8 puede omitir ocasionalmente alguna cláusula; la app de referencia verifica números, fechas y días de la semana contra la frase original y muestra el texto original danés cuando no coinciden.
- Los nombres propios y direcciones se protegen fuera del modelo; de lo contrario, el modelo puede inventar topónimos.
- Sin las salvaguardas de decodificación (`no_repeat_ngram_size=3`, `repetition_penalty=1.3`), el modelo colapsa en bucles de un solo token.
- La decodificación es greedy, lo que limita la calidad frente a búsqueda por haz.
- La model card declara solo nueve idiomas en el campo `language`, aunque el modelo base cubre 100; la cobertura real por idioma no está verificada en esta conversión.
- No se documentan evaluaciones de sesgo ni de alucinación específicas para esta versión cuantizada.
- Licencia MIT: permite uso comercial, pero se debe mantener la atribución a Meta AI y a la conversión original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción más allá de la app declarada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maltoor/oneplace-translator-m2m100
- Modelo base: https://huggingface.co/facebook/m2m100_418M
- Repositorio de Optimum (exportación ONNX): https://github.com/huggingface/optimum
- ONNX Runtime: https://onnxruntime.ai/
- Paper de M2M-100: https://arxiv.org/abs/2010.11125
