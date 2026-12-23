# GuilhermeCBR/Muse-Glimmer-1.5-30B-W4

## Resumen

Muse-Glimmer-1.5-30B-W4 es una cuantización de posentrenamiento a 4 bits del modelo multimodal Muse-Glimmer-1.5-30B de Meta (licencia Apache-2.0), publicada por el usuario GuilhermeCBR. No es un lanzamiento oficial de Meta: se trata de una build comunitaria derivada de los pesos originales, orientada a ejecutar el modelo en configuraciones de dos o cuatro GPU de 24 GB (clase RTX 3090) mediante vLLM sobre arquitecturas Ampere.

El checkpoint ocupa 16,99 GiB con la torre de visión en 8 bits (16,21 GiB si se cuantiza la torre a 4 bits) y está empaquetado en formato `compressed-tensors`, con etiquetas de `vllm`, `quantized` y `rtx-3090`. El modelo base es de tipo image-text-to-text, por lo que conserva capacidades de visión además de generación de texto conversacional.

Su relevancia práctica es doble: por un lado, reduce el peso de 55,46 GiB (BF16) a unos 17 GiB, lo que permite servirlo en hardware de consumo profesional; por otro, el autor documenta mediciones de calidad frente al BF16 (top-1, perplejidad, KL) y frente a las cuantizaciones oficiales de Meta (NVFP4 e INT4), lo que permite evaluar el compromiso calidad/tamaño con datos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; detalles de arquitectura no publicados en la información disponible) |
| Parametros totales | 30B (según el nombre del modelo base; el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (según las mediciones del autor con 1M de contexto) |
| Tipos de cuantizacion | W4 (pesos a 4 bits, esquema `compressed-tensors`); torre de visión en 8 bits (16,99 GiB) o 4 bits (16,21 GiB) |
| Idiomas soportados | no disponible en la metadata; las evaluaciones del autor cubren inglés y portugués de Brasil (PT-BR) |
| Licencia | Apache-2.0 (con la política de uso de Meta aplicable, `USAGE_POLICY.md`) |
| Formato de pesos | safetensors, `compressed-tensors`, compatible con vLLM |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (tipo de transformer, número de capas, mecanismo de atención ni si emplea mezcla de expertos). Se sabe que es un modelo multimodal de tipo image-text-to-text con una torre de visión separada, cuyo peso puede cuantizarse de forma independiente (8 o 4 bits). El contexto operativo medido por el autor alcanza 1M de tokens, con caché KV en FP8 en las capas globales.

El entrenamiento del modelo base corresponde a Meta y no está documentado en esta ficha. Lo que sí está documentado es el proceso de cuantización: una cuantización de posentrenamiento a 4 bits de los pesos BF16, con recetas, parches y mediciones publicadas en el repositorio de GitHub del autor. La evaluación offline se realizó sobre 48 secuencias retenidas de 4.096 tokens, midiendo acuerdo top-1 con BF16, cambio de perplejidad y divergencia KL. El autor también documenta el uso de decodificación especulativa con un drafter de 1,67 GiB que produce 1,78 tokens por paso con INT4-vLLM, y siete tokens de borrador en las mediciones de velocidad.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de contexto largo (hasta 1M de tokens según las mediciones).
- Comprensión de imágenes (pipeline image-text-to-text), con torre de visión cuantizable a 8 o 4 bits.
- Razonamiento matemático: el autor reporta 0,9727 en GSM8K (1.319 preguntas, dos tarjetas), prácticamente idéntico al BF16 (0,9750).
- Generación de código: las mediciones de throughput incluyen cargas de código (237 tok/s en cuatro tarjetas).
- Multilingüe parcial: evaluado en inglés y portugués de Brasil (PT-BR); no hay lista oficial de idiomas soportados.
- Compatible con vLLM, incluyendo decodificación especulativa con drafter comunitario.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Despliegue multimodal en estaciones de trabajo con 2 o 4 GPU de 24 GB: el checkpoint permite servir un modelo de 30B con visión en hardware Ampere (RTX 3090) donde el BF16 de 55,46 GiB no cabe; con dos tarjetas se obtienen 99 tok/s en prosa y 277 tok/s en código.
- Asistentes conversacionales con documentos e imágenes: la ventana de 1M tokens permite mantener conversaciones largas con contexto extenso, y la torre de visión habilita preguntas sobre capturas, diagramas o fotos dentro del mismo hilo.
- Evaluación comparativa de cuantizaciones: el autor publica métricas top-1, perplejidad y KL frente a BF16, NVFP4 e INT4, lo que convierte este checkpoint en una referencia para decidir el nivel de cuantización según la tolerancia a pérdida de calidad.
- Generación de código asistida en local: el rendimiento medido en cargas de código (237 tok/s en cuatro tarjetas, 277 en dos) lo hace viable para autocompletado y generación de código en entornos sin acceso a la nube.
- Investigación en cuantización y decodificación especulativa: el repositorio del autor incluye parches, recetas y mediciones reproducibles para vLLM sobre Ampere, útil como base para experimentos de compresión.
- Procesamiento de documentos con imagen y texto en entornos con requisitos de soberanía de datos: al ejecutarse en hardware propio con licencia Apache-2.0, encaja en flujos donde no se permite enviar contenido a servicios externos.
- Razonamiento matemático de nivel escolar: el resultado de GSM8K (0,9727) lo hace adecuado para tutores o validadores de problemas aritméticos en producción.

## Benchmarks y rendimiento

| Metrica | BF16 (original) | Meta NVFP4 (weight-only) | Meta INT4 | Este checkpoint (W4) |
|---|---:|---:|---:|---:|
| Tamano | 55,46 GiB | 16,21 GiB | 14,92 GiB | 16,99 GiB |
| Top-1 vs BF16: assistant / text / PT-BR | 100% | 94,19% / 92,17% / 91,59% | 93,76% / 90,13% / 89,74% | 95,14% / 92,67% / 92,45% |
| Perplejidad vs BF16: assistant / text / PT-BR | 0 | +5,4% / +2,2% / +3,8% | -2,6% / +2,6% / +2,0% | +0,6% / +2,0% / +1,5% |
| KL vs BF16: assistant / text / PT-BR | 0 | 0,0769 / 0,0492 / 0,0738 | 0,0720 / 0,0677 / 0,0867 | 0,0615 / 0,0430 / 0,0606 |
| GSM8K (1.319 preguntas) | 0,9750 | n/m | 0,9727 | 0,9727 (dos tarjetas) |
| 4 tarjetas: prosa / codigo, tok/s | 34-35 / 103 | n/m (no servido en Ampere) | 82-83 / 203 | 80-84 / 237 |
| 2 tarjetas: prosa / codigo, tok/s | no cabe | n/m | 79 / 324 (plugin comunitario) | 99 / 277 |

Frente a Meta NVFP4 en comparación pareada, este checkpoint mejora +0,95 pt / +0,50 pt / +0,87 pt en top-1 (assistant / text / PT-BR), reduce la perplejidad -4,9 pt / -0,2 pt (no significativo) / -2,4 pt y reduce la KL en -0,015 / -0,006 / -0,013. Las mediciones de velocidad se hicieron en un solo host con tarjetas clase RTX 3090 sobre PCIe 3.0 sin NVLink, contexto de 1M tokens, siete tokens de borrador, caché KV FP8 en capas globales y muestreo de Meta (temperatura 1,0, top_p 0,95, top_k 64); diferencias por debajo del 10% no se consideran resueltas.

## Requisitos de hardware

- VRAM estimada: 16,99 GiB de pesos con torre de visión en 8 bits; 16,21 GiB con torre en 4 bits. El autor indica que está pensado para dos o cuatro tarjetas de 24 GB.
- GPU recomendadas: RTX 3090 (clase Ampere de 24 GB), dos o cuatro unidades. Meta NVFP4 no se sirve de forma nativa en Ampere, por lo que este checkpoint cubre ese hueco.
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB, en configuración de dos o cuatro tarjetas; no se documenta ejecución en una sola tarjeta.
- Opciones de despliegue: vLLM (formato `compressed-tensors`), con decodificación especulativa mediante el drafter comunitario de 1,67 GiB. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: en cuatro tarjetas, 80-84 tok/s en prosa y 237 tok/s en código; en dos tarjetas, 99 tok/s en prosa y 277 tok/s en código. Con dos tarjetas, la caché KV alcanza 3,11M tokens; con cuatro, 7,54M tokens (con visión).

## Comparativa con modelos similares

| Modelo | Tamano | Top-1 vs BF16 (assistant / text / PT-BR) | GSM8K | 2x RTX 3090: prosa / codigo, tok/s | 4x RTX 3090: prosa / codigo, tok/s |
|---|---:|---|---:|---|---|
| Meta BF16 (original) | 55,46 GiB | 100% | 0,9750 | no cabe | 34-35 / 103 |
| Meta NVFP4 (weight-only) | 16,21 GiB | 94,19% / 92,17% / 91,59% | n/m | n/m | n/m |
| Meta INT4 | 14,92 GiB | 93,76% / 90,13% / 89,74% | 0,9727 | 79 / 324 (plugin comunitario) | n/m |
| Muse-Glimmer-1.5-30B-INT4-vLLM | 15,51 GiB | 93,79% / 90,21% / 89,85% | no medido | 95 / 333 | 82-83 / 203 |
| Muse-Glimmer-1.5-30B-W4 (este) | 16,99 GiB | 95,14% / 92,67% / 92,45% | 0,9727 (2 tarjetas) | 99 / 277 | 80-84 / 237 |
| Muse-Glimmer-1.5-30B-W6 | 23,47 GiB | 98,15% / 97,67% / 97,39% | 0,9735 | n/m | 72-81 / 178 |
| Muse-Glimmer-1.5-30B-W8 | 29,39 GiB | 98,93% / 98,68% / 98,50% | 0,9750 | n/m | 61-64 / 126 |

La comparativa es interna a la familia Muse-Glimmer 1.5 30B y a las cuantizaciones oficiales de Meta; no se dispone de comparación con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Build comunitaria: no está publicada, respaldada ni afiliada a Meta; los pesos derivan del modelo de Meta y se aplica su política de uso (`USAGE_POLICY.md`), además de la licencia Apache-2.0.
- Calidad inferior al BF16: la perplejidad aumenta entre +0,6% y +2,0% y el acuerdo top-1 baja al 95,14% / 92,67% / 92,45%; para tareas sensibles a la fidelidad exacta conviene valorar W6 o W8.
- Riesgo de alucinación: no se documentan tasas específicas; como cualquier modelo generativo de 30B cuantizado, puede producir contenido incorrecto, y la cuantización añade una fuente adicional de desviación.
- Idiomas: solo se han evaluado inglés y portugués de Brasil; no hay lista oficial de idiomas soportados, por lo que el rendimiento en castellano no está verificado.
- Hardware: requiere dos o cuatro GPU de 24 GB; no se documenta funcionamiento en una sola tarjeta ni en GPUs con menos VRAM. Meta NVFP4 no se sirve de forma nativa en Ampere, lo que limita la comparación directa.
- Rendimiento: las cifras de velocidad son de un único host con PCIe 3.0 sin NVLink y con muestreo fijo; diferencias por debajo del 10% no están resueltas y pueden variar en otros entornos.
- Reproducibilidad: las métricas de calidad son offline sobre 48 secuencias de 4.096 tokens; no sustituyen a una evaluación en el dominio de producción.
- Estado del repositorio: 40 descargas y 0 likes en el momento de la consulta, sin verificación del recuento de parámetros; conviene validar el checkpoint antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W4
- Repositorio con código, parches, recetas y mediciones: https://github.com/guilhermedemelocabral/muse-glimmer-1.5-int4-vllm-ampere
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Meta NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Meta INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Muse-Glimmer-1.5-30B-INT4-vLLM: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-vLLM
- Muse-Glimmer-1.5-30B-INT4-Hybrid: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-Hybrid
- Muse-Glimmer-1.5-30B-W4W6: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W4W6
- Muse-Glimmer-1.5-30B-W6: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W6
- Muse-Glimmer-1.5-30B-W8: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W8
- Muse-Glimmer-1.5-30B-INT4-assistant-vLLM (drafter): https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-assistant-vLLM
