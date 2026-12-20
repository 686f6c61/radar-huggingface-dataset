# GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-Hybrid

## Resumen

Muse-Glimmer-1.5-30B-INT4-Hybrid es una reconstrucción comunitaria cuantizada de Muse Glimmer 1.5 30B, un modelo multimodal de tipo image-text-to-text desarrollado por Meta. El checkpoint lo publica el usuario GuilhermeCBR y no está publicado, respaldado ni afiliado a Meta; los pesos derivan del checkpoint INT4 oficial de Meta (licencia Apache-2.0) y están reorganizados en el layout INT4-vLLM, con la cabeza de salida restaurada a 8 bits y los MLP de las capas 46 a 51 restaurados a 6 bits a partir del modelo BF16.

El objetivo de esta variante es mejorar la fidelidad respecto al modelo original en BF16 sin salir del presupuesto de memoria de tarjetas Ampere como la RTX 3090: reduce la perplejidad frente al INT4 de Meta en todos los tramos evaluados y aumenta la coincidencia de top-1 en texto y portugués, a costa de un tamaño algo mayor (16,64 GiB frente a 14,92 GiB) y de una velocidad inferior. Es relevante ahora porque permite servir un modelo multimodal de 30B en configuraciones de dos o cuatro GPU de consumo con vLLM, un escenario que el NVFP4 oficial de Meta no cubre de forma nativa en Ampere.

La información disponible no detalla la arquitectura interna del modelo base, el número exacto de parámetros ni la longitud de contexto nominal; la model card sí menciona experimentos con contexto de 1M de tokens y decodificación especulativa con un drafter propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal image-text-to-text; layout INT4-vLLM con cabeza de salida en 8 bits y MLP de capas 46-51 en 6 bits) |
| Parametros totales | No disponible (el nombre del checkpoint indica 30B; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como valor nominal; la model card reporta evaluaciones con contexto de 1M de tokens y una KV pool de 3,07M tokens en dos tarjetas y 7,46M en cuatro |
| Tipos de cuantizacion | INT4 (layout INT4-vLLM), con cabeza de salida en 8 bits y MLP de capas 46-51 en 6 bits; formato compressed-tensors; KV cache en FP8 en las capas globales |
| Idiomas soportados | No disponible (la evaluación cubre inglés, texto general y portugués de Brasil) |
| Licencia | Apache-2.0 (se aplica además la política de uso de Meta, USAGE_POLICY.md) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base (tipo de transformer, atención, número de capas o composición del dataset de entrenamiento). Lo que sí documenta la model card es el proceso de construcción de este checkpoint: parte del INT4 oficial de Meta en layout INT4-vLLM, restaura la cabeza de salida a 8 bits y los MLP de las capas 46 a 51 a 6 bits tomando los pesos del modelo BF16 original, y mantiene el resto en INT4. El resultado ocupa 16,64 GiB frente a los 14,92 GiB del INT4 de Meta y los 55,46 GiB del BF16.

La innovación principal es de tipo práctico: un esquema de cuantización híbrida por capas orientado a GPU Ampere, donde el NVFP4 de Meta no se sirve de forma nativa. La model card reporta que la decodificación especulativa con el drafter de Meta funciona peor en este checkpoint que en el INT4 sin modificar, porque el drafter se entrenó contra los pesos INT4 originales y se acepta con menos frecuencia; además, cada paso lee 1,1 GiB más de pesos. No se mencionan datos sobre RLHF, DPO ni número de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional (pipeline image-text-to-text, etiqueta conversational).
- Procesamiento de imagen y texto combinados (entrada multimodal).
- Razonamiento y matemáticas: la model card reporta resultados en GSM8K (0,9719 sobre 1.319 preguntas).
- Generación de código: se evalúa velocidad y perplejidad en tramos de código, aunque no se reportan benchmarks de código específicos.
- Multilingüe parcial: evaluación explícita en inglés, texto general y portugués de Brasil.
- Servido con vLLM, incluyendo decodificación especulativa con un drafter separado.
- No se documentan tool calling, function calling, modo de razonamiento explícito ni capacidades de audio.

## Casos de uso

- Servicio multimodal en GPU de consumo: desplegar un modelo de 30B con entrada de imagen y texto en dos RTX 3090 (16,64 GiB de pesos más KV cache FP8), un escenario que el BF16 no permite y que el NVFP4 oficial no cubre en Ampere.
- Asistentes conversacionales de contexto largo: la KV pool de 3,07M tokens en dos tarjetas y 7,46M en cuatro permite conversaciones multi-turno con historiales muy extensos.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede usarse para extraer y resumir información de capturas, formularios o páginas escaneadas en flujos de back office.
- Evaluación de cuantizaciones: sirve como referencia para comparar fidelidad frente a BF16 (top-1, perplejidad, KL) antes de elegir un checkpoint en producción.
- Razonamiento matemático moderado: con un GSM8K de 0,9719, es adecuado para tutores o asistentes de ejercicios donde la precisión aritmética importa.
- Generación de código en entornos con VRAM limitada: la model card reporta 231 tok/s en código con dos tarjetas y 193 tok/s con cuatro, suficiente para autocompletado y generación asistida.
- Atención al cliente en portugués de Brasil: el checkpoint mejora la coincidencia top-1 en PT-BR frente al INT4 de Meta (90,24% frente a 89,74%), lo que lo hace preferible para despliegues en ese idioma.

## Benchmarks y rendimiento

| Metrica | BF16 (original) | Meta INT4 | Este checkpoint |
|---|---:|---:|---:|
| Tamano (GiB) | 55,46 | 14,92 | 16,64 |
| Top-1 vs BF16: assistant / text / PT-BR | 100% | 93,76% / 90,13% / 89,74% | 93,78% / 90,57% / 90,24% |
| Perplejidad vs BF16: assistant / text / PT-BR / code | 0 | -2,6% / +2,6% / +2,0% / -0,3% (ns) | -3,1% / +1,8% / +1,6% / -0,6% |
| KL vs BF16: assistant / text / PT-BR | 0 | 0,0720 / 0,0677 / 0,0867 | 0,0744 / 0,0615 / 0,0809 |
| GSM8K (1.319 preguntas) | 0,9750 | 0,9727 (plugin comunitario) | 0,9719 (4 tarjetas) |
| 2x RTX 3090: prosa / codigo, tok/s | no cabe | 79 / 324 (plugin comunitario) | 84 / 231 |
| 2x RTX 3090: tok/s total a 1 / 4 / 8 / 16 peticiones | n/m | 77 / 171 / 257 / 258 | 78 / 198 / 249 / 270 |
| KV pool en 2 tarjetas | no cabe | 3,38M | 3,07M |
| KV pool en 4 tarjetas con vision | n/m | n/m | 7,46M |

Las mediciones de calidad son offline contra BF16 sobre 48 secuencias retenidas de 4.096 tokens. Las de velocidad se tomaron en un host con tarjetas clase RTX 3090 sobre PCIe 3.0 sin NVLink, contexto de 1M de tokens, siete tokens de draft, KV cache FP8 en capas globales y muestreo con temperatura 1,0, top_p 0,95 y top_k 64; las diferencias por debajo del 10% no se consideran resueltas.

## Requisitos de hardware

- Pesos: 16,64 GiB en disco y en VRAM para cargar el checkpoint completo.
- Configuración mínima evaluada: dos RTX 3090 (24 GB cada una), con KV pool de 3,07M tokens y velocidad de 84 tok/s en prosa y 231 tok/s en código.
- Configuración con visión: cuatro RTX 3090, con KV pool de 7,46M tokens y 193 tok/s en código.
- El BF16 original (55,46 GiB) no cabe en dos RTX 3090; en cuatro tarjetas rinde 34-35 tok/s en prosa y 103 tok/s en código.
- El NVFP4 de Meta no se sirve de forma nativa en Ampere; solo se evaluó en modo weight-only.
- Opciones de despliegue: vLLM (requisito del layout INT4-vLLM), con plugin comunitario para el INT4 de Meta en Ampere y drafter separado para decodificación especulativa.
- Throughput agregado en dos tarjetas: 78 tok/s con 1 petición, 198 con 4, 249 con 8 y 270 con 16.
- No se dispone de datos de latencia por petición ni de rendimiento en H100 o A100.

## Comparativa con modelos similares

| Modelo | Tamano (GiB) | Top-1 text / PT-BR | GSM8K | 2x RTX 3090 prosa / codigo (tok/s) | Licencia |
|---|---:|---|---:|---|---|
| Meta BF16 (original) | 55,46 | 100% / 100% | 0,9750 | no cabe | Apache-2.0 |
| Meta NVFP4 (weight-only) | 16,21 | 92,17% / 91,59% | n/m | n/m en Ampere | Apache-2.0 |
| Meta INT4 | 14,92 | 90,13% / 89,74% | 0,9727 | 79 / 324 | Apache-2.0 |
| INT4-vLLM (mismo autor) | 15,51 | 90,21% / 89,85% | no medido | 95 / 333 | Apache-2.0 |
| INT4-Hybrid (este) | 16,64 | 90,57% / 90,24% | 0,9719 | 84 / 231 | Apache-2.0 |
| W4 (mismo autor) | 16,99 | 92,67% / 92,45% | 0,9727 | 99 / 277 | Apache-2.0 |
| W6 (mismo autor) | 23,47 | 97,67% / 97,39% | 0,9735 | n/m | Apache-2.0 |
| W8 (mismo autor) | 29,39 | 98,68% / 98,50% | 0,9750 | n/m | Apache-2.0 |

Frente al INT4-vLLM del mismo autor, el Hybrid gana 0,36 puntos de top-1 en texto y 0,39 en PT-BR, pero pierde velocidad (84 frente a 95 tok/s en prosa y 231 frente a 333 en código). Frente al W4, el Hybrid es más pequeño pero peor en calidad y velocidad. No se dispone de comparativas con modelos de otros fabricantes.

## Limitaciones y advertencias

- Checkpoint comunitario: no está publicado, respaldado ni afiliado a Meta; se aplica la política de uso de Meta además de la licencia Apache-2.0.
- La decodificación especulativa con el drafter de Meta se acepta con menos frecuencia que en el INT4 sin modificar, porque el drafter se entrenó contra los pesos originales.
- Cada paso de decodificación lee 1,1 GiB más de pesos que el INT4-vLLM, lo que reduce el throughput.
- La cuantización introduce deriva frente a BF16: top-1 del 90,57% en texto y 90,24% en PT-BR, con perplejidad entre +1,6% y +1,8% en esos tramos.
- El GSM8K (0,9719) es ligeramente inferior al BF16 (0,9750) y al INT4 de Meta (0,9727).
- No hay información sobre sesgos, riesgos de alucinación específicos, idiomas soportados distintos del inglés y el portugués, ni sobre tool calling o uso agéntico.
- Las mediciones de velocidad se hicieron en un único host con PCIe 3.0 sin NVLink; las diferencias por debajo del 10% no se consideran resueltas y pueden no trasladarse a otros entornos.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño real de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-Hybrid
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- BF16 original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- NVFP4 oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Variante INT4-vLLM: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-vLLM
- Variante W4: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W4
- Variante W4W6: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W4W6
- Variante W6: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W6
- Variante W8: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W8
- Drafter: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-assistant-vLLM
- Repositorio con código, parches y mediciones: https://github.com/guilhermedemelocabral/muse-glimmer-1.5-int4-vllm-ampere
