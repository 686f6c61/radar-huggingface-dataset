# Coldcelestial/Amuse-Glummer-30B-v1-MXFP8-basalt

## Resumen
Amuse-Glummer-30B-v1-MXFP8-basalt es un empaquetado cuantizado a 8 bits en formato MXFP8 del modelo TheDrummer/Amuse-Glummer-30B-v1, un ajuste fino orientado a escritura creativa de Muse Glimmer 1.5 30B desarrollado por Meta. Lo publica Coldcelestial y lo distribuye en un único archivo `.basalt` que integra los pesos de texto, un drafter de decodificación especulativa DFlash 2 y una torre de visión ViT-G/14, pensado para el motor de inferencia Basalt en GPUs NVIDIA Blackwell.

El modelo resuelve la demanda de una alternativa de mayor fidelidad que el empaquetado NVFP4 de 4 bits, manteniendo el rendimiento nativo en Blackwell, la decodificación especulativa y el soporte multimodal. Con 26,8 GiB de pesos de texto y un contexto que puede alcanzar 1.048.576 tokens según la configuración de KV cache, está dirigido a usuarios con 32 GiB o más de VRAM en una sola GPU o dividida entre varias.

Su relevancia actual radica en que combina un ajuste fino creativo con infraestructura de inferencia muy especializada: el uso de MXFP8 con escala de potencia de dos cada 32 valores, la verificación exacta de tokens del drafter y la capacidad de configurar la ventana de contexto y la cuantización de la KV cache.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas con mezcla de capas de atención global y de ventana deslizante (no disponible el detalle de atención lineal o híbrida) |
| Parametros totales | 30B (según la nomenclatura del modelo base); no disponible el recuento exacto por componente |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | Hasta 131.072 tokens con `--max-context 131072` en configuración típica; hasta 1.048.576 con KV en fp16 en tarjetas de 96 GB o más |
| Tipos de cuantizacion | MXFP8 (8-bit, códigos E4M3 con escala de potencia de dos cada 32 valores); KV cache configurable en fp16, int8, nvfp4 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (el empaquetado); el ajuste fino base TheDrummer/Amuse-Glummer-30B-v1 pide contactar al autor para uso comercial |
| Formato de pesos | `.basalt` (~30,14 GiB), con tensor de texto MXFP8, drafter DFlash 2 y torre de visión ViT-G/14 integrados; conversión desde BF16 safetensors |

## Arquitectura y entrenamiento
El modelo es un transformer denso con 52 capas, construido a partir de Muse Glimmer 1.5 30B de Meta y ajustado por TheDrummer para escritura creativa. El empaquetado MXFP8 se obtiene cuantizando directamente desde el checkpoint BF16 safetensors mediante `tools/convert/convert.py`, redondeando embedding de tokens, cabeza de salida y proyecciones de las 52 capas a códigos E4M3 con escala de potencia de dos cada 32 valores, mientras que las capas de normalización permanecen como en el checkpoint original. La arquitectura de atención combina capas globales y capas de ventana deslizante: según la model card, hay 13 capas globales y 39 anillos de ventana deslizante, lo que reduce el coste de KV cache en contextos largos.

El paquete integra además dos componentes de Meta bajo Apache-2.0: un drafter DFlash 2 de 1,74 GiB copiado byte a byte de `meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant` para decodificación especulativa, y una torre de visión ViT-G/14 de 1,61 GiB procedente de `meta-models/Muse-Glimmer-1.5-30B-NVFP4`. La decodificación especulativa usa verificación contra los pesos exactos del ajuste fino, por lo que, afirma el autor, la calidad de salida es idéntica a la de ejecutar sin drafter; no se especifican en la información disponible los datos de entrenamiento del ajuste fino, el número de tokens ni si se empleó RLHF o DPO.

## Capacidades
- Generación de texto en inglés orientada a escritura creativa, prosa y contenido literario.
- Razonamiento con control de esfuerzo (`reasoning_effort` con valores `low`, `medium`, `high`, `xhigh`; el autor advierte que `xhigh` puede presentar problemas).
- Decodificación especulativa de 16 tokens (`--spec 16`) activada automáticamente por Basalt al detectar MXFP8.
- Capacidad multimodal de visión mediante la torre ViT-G/14 integrada, que puede cargarse dinámicamente desde RAM fijada en memoria.
- Modo de pensamiento o razonamiento interno según la plantilla de chat de Muse Glimmer 1.5.
- Soporte de plantilla de chat con control de parámetros de muestreo (se recomienda temperature 1.0, top_p 0.95, top_k 64).
- No se menciona soporte de tool calling, function calling ni uso como agente en la información disponible.

## Casos de uso
- Escritura creativa asistida en inglés: el ajuste fino de TheDrummer está optimizado para prosa y ficción, y el modo de razonamiento configurable permite alternar entre borradores rápidos y refinamiento con más esfuerzo de razonamiento.
- Generación de narrativa de larga extensión: con hasta 131.072 tokens de contexto en configuración típica y hasta 1.048.576 con KV fp16 en tarjetas de gran memoria, el modelo puede mantener la coherencia de novelas o guiones extensos.
- Edición de contenido multimodal: la torre ViT-G/14 integrada permite describir o analizar imágenes en el flujo de una conversación, útil para generar texto descriptivo o escenas a partir de material visual.
- Prototipado de asistentes conversacionales creativos con cuantización de menor coste: el pack MXFP8 ofrece una fidelidad media KLD de 0,0084 frente a BF16, muy superior a la del pack NVFP4 (0,0493), para aplicaciones donde la calidad del texto importa más que la velocidad.
- Inferencia en estaciones de trabajo Blackwell: con 32 GiB o más de VRAM, un investigador puede ejecutar un modelo de 30B en 8-bit con decodificación especulativa y KV cache comprimida sin despliegue en la nube.
- Investigación sobre cuantización y decodificación especulativa: la verificación exacta de tokens del drafter DFlash 2 frente a los pesos objetivo permite medir tasas de aceptación y su efecto en distintos tipos de prosa.
- Despliegue multi-GPU en equipos con varias tarjetas Blackwell: `--gpu-mode split` distribuye capas entre GPUs, adecuado para entornos de laboratorio con varias RTX PRO o RTX 50 series de 32 GB.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí incluye una comparativa interna de calidad de cuantización del motor Basalt:

| Formato | Pesos activos | KLD media frente a BF16 | Concordancia top-1 frente a BF16 |
|---|---:|---:|---:|
| MXFP8 (este pack) | 26,8 GiB | 0,0084 | 97,19% |
| NVFP4 (4-bit) | 14,6 GiB | 0,0493 | 93,09% |

## Requisitos de hardware
- VRAM recomendada: 32 GiB o más en una sola tarjeta (26,8 GiB de pesos de texto + 1,74 GiB del drafter DFlash 2 + KV cache y buffers), o repartida entre varias GPUs con `--gpu-mode split`.
- GPU compatibles: NVIDIA Blackwell (`sm_120`), como la serie RTX 50 o RTX PRO Blackwell; no hay soporte mencionado para generaciones anteriores.
- Torre de visión: 1,61 GiB en modo `--vision dynamic`, que se transmite desde RAM fijada en memoria y ocupa 0 GiB de VRAM en reposo; requiere unos 2 GiB de RAM libre.
- En tarjetas de 32 GB, texto y drafter ocupan unos 28,54 GiB antes de KV cache y buffers de trabajo; se recomienda KV en nvfp4 (3,7 KiB por token), reducir `--max-context` (por ejemplo a 65.536) o pasar `--spec 0` para liberar 1,74 GiB.
- Opciones de despliegue: exclusivamente el motor Basalt v0.11.0 o superior; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras; la model card indica que MXFP8 decodifica aproximadamente a la mitad de velocidad que NVFP4 porque cada paso lee 26,8 GiB de pesos de 8 bits frente a 14,6 GiB del pack de 4 bits. Las tasas de aceptación del drafter en el ajuste fino serán algo menores que en el modelo base, especialmente en prosa creativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento/cuanticación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amuse-Glummer-30B-v1-MXFP8-basalt | 30B (26,8 GiB MXFP8) | Hasta 131.072 por defecto; hasta 1.048.576 con KV fp16 en 96 GB+ | KLD 0,0084 vs BF16; 97,19% top-1 | Apache-2.0 (el ajuste fino base pide contactar para uso comercial) | Hugging Face; solo Basalt en Blackwell |
| Amuse-Glummer-30B-v1 (BF16 original) | 30B | No disponible | Referencia sin pérdida de cuantización | Según la model card de TheDrummer; pide contactar para uso comercial | Hugging Face; requiere más VRAM que el pack MXFP8 |
| Muse Glimmer 1.5 30B NVFP4 (meta-models) | 30B (14,6 GiB NVFP4) | No disponible en la información | KLD 0,0493 vs BF16; 93,09% top-1 | Apache-2.0 | Hugging Face; solo Basalt en Blackwell; aproximadamente el doble de velocidad que MXFP8 |
| Amuse-Glummer-30B-v1-NVFP4 | 30B (4-bit) | No disponible | Menor fidelidad que MXFP8 (según la comparativa de este pack) | Apache-2.0 (base TheDrummer) | Mencionado en la model card como pack de 4 bits alternativo; datos de descarga no disponibles |

## Limitaciones y advertencias
- Solo soporta inglés; no se anuncia cobertura multilingüe.
- Requiere hardware Blackwell (`sm_120`) y el motor Basalt v0.11.0 o superior, lo que excluye GPUs anteriores y otros motores de inferencia habituales.
- La licencia general es Apache-2.0, pero el ajuste fino base de TheDrummer pide contactar al autor para uso comercial; conviene verificar esta restricción antes de desplegarlo en producción.
- El modo `xhigh` de `reasoning_effort` puede presentar problemas; se recomienda usar `low`, `medium` o `high` (por defecto `medium`).
- El rendimiento de la decodificación especulativa con DFlash 2 es sensible al tipo de texto y será menor en prosa creativa que en el modelo base; la salida sigue siendo idéntica a la de ejecutar sin drafter.
- En tarjetas de 32 GB la memoria es ajustada: sin reducir contexto, usar KV nvfp4 o desactivar el drafter puede producir fallos por falta de VRAM.
- No se dispone de información sobre sesgos, riesgo de alucinación ni tasas de error en tareas fijas; al ser un ajuste fino creativo y de reciente publicación (0 descargas y 0 likes en el momento de la consulta), la validación comunitaria es inexistente.
- Las capacidades de agentes, tool calling y function calling no están documentadas; no deben asumirse en producción.

## Enlaces
- Página del modelo en Hugging Face: https://huggingface.co/Coldcelestial/Amuse-Glummer-30B-v1-MXFP8-basalt
- Modelo base del ajuste fino: https://huggingface.co/TheDrummer/Amuse-Glummer-30B-v1
- Motor y formato Basalt: https://github.com/jesdga95/basalt
- Drafter DFlash 2 (Apache-2.0): `meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant`
- Torre de visión (Apache-2.0): `meta-models/Muse-Glimmer-1.5-30B-NVFP4`
- Modelo base de Meta: `meta-models/Muse-Glimmer-1.5-30B`
