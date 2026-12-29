# gladskikh/Yandex-8B-WMT26-GGUF

## Resumen

Yandex-8B-WMT26-GGUF es una versión cuantizada en formato GGUF del modelo yandex/Yandex-8B-WMT26, un modelo de traducción automática de 8.036.552.704 parámetros desarrollado por Yandex y especializado en la dirección inglés → ruso, bielorruso, kazajo y armenio. La ficha corresponde a la conversión publicada por el usuario gladskikh para su uso con llama.cpp, orientada a la herramienta GladTranslate.

El modelo base deriva de yandex/YandexGPT-5-Lite-8B-pretrain y está afinado específicamente para las tareas de traducción del dominio WMT26 (noticias, redes sociales, habla y software). Su relevancia radica en que ofrece capacidades de traducción multilingüe de alta calidad en un tamaño de 8B ejecutable en hardware de consumo gracias a las cuantizaciones Q4_K_M (4,92 GB) y Q8_0 (8,54 GB).

La distribución del repositorio ocupa 13,5 GB e incluye únicamente los dos archivos GGUF mencionados. La licencia no es estándar: se rige por la YandexGPT-5-Lite-8B License, con umbral de uso comercial gratuito hasta 10 millones de tokens de salida mensuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de YandexGPT-5-Lite-8B-pretrain; detalles exactos no disponibles) |
| Parametros totales | 8.036.552.704 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M |
| Idiomas soportados | en, ru, be, kk, hy |
| Licencia | YandexGPT-5-Lite-8B License (other) |
| Formato de pesos | GGUF (llama.cpp); los pesos originales del modelo base están en safetensors |

Detalle de archivos:

| Archivo | Cuantizacion | Tamano (bytes) |
|---|---|---:|
| Yandex-8B-WMT26.Q8_0.gguf | Q8_0 | 8.543.111.936 |
| Yandex-8B-WMT26.Q4_K_M.gguf | Q4_K_M | 4.920.745.760 |

## Arquitectura y entrenamiento

El modelo es un transformer de 8B parámetros derivado de yandex/YandexGPT-5-Lite-8B-pretrain y posteriormente afinado como Yandex-8B-WMT26 para tareas de traducción automática del benchmark WMT26. La model card del repositorio GGUF no documenta el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; toda esa información queda en el modelo base original y no está disponible en la información proporcionada.

Las cuantizaciones se generaron con llama.cpp en la etiqueta b13368: Q4_K_M se produjo desde un intermedio bf16 y Q8_0 se convirtió directamente desde safetensors mediante scripts/convert-hf-gguf.py. El uso previsto es la generación de completados con decodificación greedy (temperature 0.0, repeat_penalty 1.0) a través del endpoint /v1/completions, con prompts de instrucción del tipo "Текст для перевода на русский:".

## Capacidades

- Traducción automática inglés → ruso, bielorruso, kazajo y armenio.
- Instrucciones por dominio WMT26: noticias (news), redes sociales (social), habla (speech) y software.
- Generación de texto mediante el pipeline text-generation y completados en formato /v1/completions.
- Compatible con llama.cpp y con endpoints OpenAI-compatibles (tag endpoints_compatible).
- Decodificación greedy recomendada para salidas deterministas de traducción.
- No se documenta soporte de tool calling, function calling, modo agente, visión ni audio en la información disponible.
- Capacidades multilingües limitadas a los cinco idiomas etiquetados (en, ru, be, kk, hy).

## Casos de uso

- Traducción de noticias en tiempo real: el modelo está afinado en el dominio news de WMT26 y puede invocarse con decodificación greedy para generar traducciones reproducibles de titulares y artículos en ruso, bielorruso, kazajo o armenio.
- Localización de software: la instrucción específica del dominio software de WMT26 permite traducir cadenas de interfaz y documentación técnica manteniendo consistencia terminológica.
- Moderación de contenido en redes sociales: el dominio social está soportado de forma explícita, útil para traducir y revisar publicaciones en los cuatro idiomas de destino.
- Subtitulado y transcripciones: el dominio speech permite postprocesar transcripciones de habla inglesa hacia lenguas de Eurasia sin requerir un pipeline adicional.
- Despliegue local con llama.cpp: los GGUF cuantizados (Q4_K_M de 4,92 GB y Q8_0 de 8,54 GB) permiten ejecutar traducción en estaciones de trabajo o portátiles con GPU de gama media sin depender de APIs en la nube.
- Integración en GladTranslate: el repositorio está preparado específicamente para esta herramienta, por lo que constituye una opción directa para pipelines de traducción de documentos en local.
- Servicios multilingües regionales: cobertura de bielorruso, kazajo y armenio poco frecuente en modelos abiertos, útil para atención al cliente y contenidos dirigidos a esas comunidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5 GB para Q4_K_M y 8,5 GB para Q8_0, más la sobrecarga de contexto y de la capa KV.
- GPU recomendadas: cualquier GPU con al menos 8 GB (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) para Q4_K_M y 10-12 GB (RTX 3080, RTX 4080, RTX 4090) para Q8_0; en centros de datos, A100, H100 o L40S con holgura.
- Cabe en GPU de consumo: sí, en prácticamente cualquier modelo con 8 GB o más para Q4_K_M.
- Opciones de despliegue: llama.cpp (la librería declarada), servidor OpenAI-compatible mediante llama-server, y compatible con endpoints_compatible; vLLM, TGI u Ollama no se mencionan en la documentación, aunque Ollama consume GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas destino | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| Yandex-8B-WMT26 (8B) | 8,04B | no disponible | ru, be, kk, hy | YandexGPT-5-Lite-8B | sí (este repo) |
| NLLB-200 1.3B | 1,3B | 512 | ~200 | CC-BY-NC-4.0 | no oficial |
| M2M-100 12B | 12B | 1024 | ~100 | MIT | no oficial |
| NLLB-200 54B | 54B | 512 | ~200 | CC-BY-NC-4.0 | no oficial |

Los modelos de la familia NLLB y M2M de Meta son los comparables directos en tamaño y cobertura; ninguno está publicado en GGUF oficialmente, mientras que Yandex-8B-WMT26 se distribuye con cuantizaciones listas para llama.cpp. El tamaño de 8B lo sitúa entre NLLB-1.3B y M2M-100-12B, pero con licencia más restrictiva que M2M-100.

## Limitaciones y advertencias

- Solo se documenta la dirección inglés → ruso/bielorruso/kazajo/armenio; las direcciones inversas y otros idiomas no están soportadas explícitamente.
- Licencia YandexGPT-5-Lite-8B License: uso comercial gratuito hasta 10 millones de tokens de salida mensuales; por encima del umbral, el usuario debe contactar con cloud-sales@yandex-team.ru en 30 días naturales según la sección I.b.
- Los archivos cuantizados son derivados del modelo base; las garantías y obligaciones de atribución se mantienen sobre el original.
- Q4_K_M introduce pérdida de precisión respecto a bf16, evaluada de forma no documentada; para producción crítica se recomienda Q8_0.
- La longitud de contexto no se especifica, por lo que debe validarse experimentalmente con textos largos.
- Riesgo de alucinación y sesgos propios del modelo base, no evaluados en el repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta (creado en diciembre de 2026), por lo que no existe evidencia comunitaria de calidad ni de estabilidad.
- La decodificación recomendada es greedy; el muestreo con temperatura introduce variabilidad no validada por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gladskikh/Yandex-8B-WMT26-GGUF
- Modelo base: https://huggingface.co/yandex/Yandex-8B-WMT26
- Modelo pretrain: https://huggingface.co/yandex/YandexGPT-5-Lite-8B-pretrain
- Script de inferencia del modelo base: https://huggingface.co/yandex/Yandex-8B-WMT26/blob/main/inference.py
- Herramienta GladTranslate: https://github.com/gladskikhda/GladTranslate
- Release de llama.cpp b13368: https://github.com/ggml-org/llama.cpp/releases/tag/b13368
