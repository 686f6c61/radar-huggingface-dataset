# hsilvosa/feishengmt-ONNX

## Resumen

feishengmt-ONNX es la exportación a ONNX y cuantización q4f16 de hsilvosa/feishengmt (v2.6), un modelo de traducción automática de 1.8B parámetros derivado de tencent/Hy-MT2-1.8B y distribuido bajo licencia Apache-2.0. Está pensado para ejecutarse íntegramente en el navegador del cliente mediante transformers.js y onnxruntime-web con aceleración WebGPU, sin necesidad de servidor ni backend de inferencia.

El modelo traduce desde chino hacia 12 idiomas objetivo (inglés, español, francés, portugués, indonesio, japonés, coreano, alemán, ruso, tailandés, árabe y vietnamita) y está especialmente ajustado a contenido literario de género wuxia y xianxia. Su relevancia práctica reside en el tamaño reducido de los pesos cuantizados (932,83 MB, un 13,2 % menos que la versión v1.2), el soporte de contexto deslizante `prev_context` sin fugas y un glosario integrado de 210 términos en 12 idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta `hunyuan_v1_dense`, base Hy-MT2-1.8B) |
| Parámetros totales | 1,8B (modelo base hsilvosa/feishengmt v2.6) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explícita; la caché RoPE de la exportación está recortada a 8.192 tokens, bit-exacta hasta ese límite |
| Tipos de cuantización | q4f16 (pesos int4, activaciones fp16; `block_size=128`, `k_quant`, `MatMulNBits` con zero-points) |
| Idiomas soportados | zh como origen; salida a en, es, fr, pt, id, ja, ko, de, ru, th, ar, vi |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_q4f16.onnx` + `onnx/model_q4f16.onnx_data`), con tokenizer y `chat_template` embebidos |

## Arquitectura y entrenamiento

La exportación se construye con `onnxruntime_genai.models.builder` (`-p int4 -e webgpu`) a partir del modelo base denso de 1,8B parámetros, inicialmente cuantizado desde tencent/Hy-MT2-1.8B (Apache-2.0). La cuantización usa `block_size=128` y `algo_config=k_quant`, generando operadores `MatMulNBits` con zero-points y un grafo de 0,39 MB con 518 tensores externos. Se han normalizado `rope_scaling`/`rope_theta`, las tablas `cos_cache` y `sin_cache` se han recortado de `[262144, 64]` a `[8192, 64]` (-65,01 MB, bit-exacto hasta 8.192 tokens) y la caché KV usa una dimensión de cabeza estática de 128 con 128 tensores fp16 de entrada/salida.

El ajuste específico del modelo base incluye contexto deslizante `prev_context` para procesar ventanas consecutivas sin que el contexto previo se filtre en la traducción (comportamiento verificado en v2.6 con `leak=False`), un glosario v3 de 210 términos por idioma y una plantilla de chat que acepta nombres de idioma en inglés o chino. La model card no documenta el número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO del modelo base.

## Capacidades

- Traducción de chino a 12 idiomas objetivo con calidad medida en 6,133 MetricX-24-XL promedio sobre los 11 idiomas secundarios.
- Generación de texto causal (`transformers.js` pipeline `text-generation`) con decodificación greedy (`do_sample: false`).
- Contexto deslizante con prefijo opcional `上文参考（无需翻译）：` para mantener coherencia entre ventanas de un mismo documento.
- Glosario v3 de 210 términos en 12 idiomas para terminología consistente, especialmente en wuxia y xianxia.
- Ejecución en navegador con WebGPU (`onnxruntime-web` con `shader-f16` y argmax GPU sin readback).
- Soporte de instrucciones en inglés y chino para seleccionar el idioma destino.
- Compatibilidad con `revision: "<tag>"` para fijar versiones concretas (v1.0 a v2.6).

## Casos de uso

- Traducción literaria de novelas wuxia/xianxia en el navegador: el modelo procesa capítulos por ventanas de 8.192 tokens con `prev_context` sin fugas, lo que permite traducir capítulos largos manteniendo nombres propios y terminología sectaria.
- Extensión de navegador para lectura de web chinas: al ejecutarse con WebGPU y 932,83 MB de pesos, se puede distribuir vía CDN y traducir páginas en cliente sin enviar contenido a servidores.
- Traducción por lotes en páginas estáticas: despliegue con transformers.js en un worker web para subtítulos o descripciones de producto, usando el glosario v3 para nombres de marca y términos fijos.
- Herramienta de subtítulos multilingües: la velocidad de decodificación medida (94,0 tok/s en RTX 3060) permite procesar transcripciones en streaming sin backend dedicado.
- Localización de documentación técnica: el prompt de idioma acepta español, francés, alemán y otros nueve destinos, cubriendo una matriz amplia de mercados con un único modelo.
- Prototipado en investigación de traducción: el tamaño compacto y la licencia Apache-2.0 facilitan evaluar propuestas de prompting y glosarios en entornos sin GPU dedicada.
- Traducción offline en dispositivos de usuario: el runtime ONNX con WebGPU evita dependencias de servicios externos y funciona en equipos equipados con GPU compatible.

## Benchmarks y rendimiento

| Métrica | Valor | Condición |
|---|---|---|
| MetricX-24-XL | 6,133 | Promedio sobre los 11 idiomas secundarios |
| Carga del modelo | 2,53 s | Chrome WebGPU, RTX 3060 con `shader-f16` |
| Prefill 300 tokens | 414,9 ms | Chrome WebGPU, RTX 3060 |
| Decodificación | 94,0 tok/s | Chrome WebGPU, RTX 3060 |
| Ventana de capítulo de 8 ventanas | 25,37 s | Chrome WebGPU, RTX 3060 |
| Decodificación en contexto wuxia | 84,9 tok/s | Chrome WebGPU, ventanas `prev_context` no vistas |
| Fuga de `prev_context` | `leak=False` | Verificado en v2.6; v2.5 falló con bucle de 82 líneas |

No se han publicado resultados de comparativa frente a Hy-MT2-1.8B original ni frente a otros modelos de traducción en la información disponible.

## Requisitos de hardware

- Pesos q4f16 de 932,83 MB (889,61 MiB); el almacenamiento del repositorio completo es de 7,1 GB, pero la descarga en tiempo de ejecución es el archivo cuantizado.
- GPU de cliente compatible con WebGPU y soporte de shader fp16 (`shader-f16`), requisito usado en la verificación con RTX 3060.
- Rango de VRAM estimado para inferencia en GPU de escritorio: no disponible explícitamente; por tamaño de pesos, cabe en cualquier GPU consumer con más de 2 GB de VRAM libre, aunque la model card solo verifica RTX 3060.
- Despliegue: transformers.js + onnxruntime-web con WebGPU; la model card no documenta opciones de servidor como vLLM, llama.cpp, Ollama o TGI para esta exportación.
- Latencia y throughput medidos: prefill 414,9 ms para 300 tokens y decodificación 94,0 tok/s en RTX 3060; en contexto wuxia, 84,9 tok/s y 25,37 s para una ventana de 8 capítulos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas destino | Licencia | Formato/ejecución | Métrica conocida |
|---|---|---|---|---|---|---|
| feishengmt-ONNX v2.6 | 1,8B | 8.192 tokens (RoPE recortado) | 12 | Apache-2.0 | ONNX q4f16, WebGPU | MetricX-24-XL 6,133 (11 secundarios) |
| hsilvosa/feishengmt (base) | 1,8B | No disponible | 12 | Apache-2.0 | PyTorch/Transformers | No disponible |
| hsilvosa/feishengmt-v2-1.2B-ONNX | 1,2B | No disponible en la información | 12 | Apache-2.0 | ONNX, 614,61 MB | No disponible |
| tencent/Hy-MT2-1.8B | 1,8B | No disponible | No disponible | Apache-2.0 | Transformers | No disponible |

Las alternativas directas de la misma categoría de traducción cubierta en la información son el modelo base y la variante compacta del mismo autor; la model card no publica comparativas con otros sistemas de traducción.

## Limitaciones y advertencias

- La exportación está cuantizada a int4 con `block_size=128`, lo que introduce una pérdida de precisión no cuantificada en la model card frente al modelo base.
- El contexto de la caché RoPE está recortado a 8.192 tokens; ventanas más largas no están garantizadas como bit-exactas.
- El modelo está ajustado a wuxia y xianxia; puede no mantener el mismo rendimiento en textos técnicos o administrativos.
- La dirección de traducción documentada es chino a idioma objetivo; no se garantiza traducción en sentido inverso.
- La model card declara que el modelo deriva de tencent/Hy-MT2-1.8B pero no cuenta con el respaldo de Tencent, dato relevante para evaluaciones de soporte en producción.
- No se documentan datos de sesgos, riesgo de alucinación ni evaluación de idiomas distintos de los 12 declarados.
- La licencia Apache-2.0 permite uso comercial con atribución y aviso correspondiente; la model card referencia un archivo `NOTICE` para atribución.
- La verificación en navegador se realizó únicamente en Google Chrome con WebGPU y `shader-f16`; en dispositivos sin soporte de shader fp16 el rendimiento o la ejecución no están garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hsilvosa/feishengmt-ONNX
- Modelo base: https://huggingface.co/hsilvosa/feishengmt
- Variante compacta de 1,2B: https://huggingface.co/hsilvosa/feishengmt-v2-1.2B-ONNX
- Modelo original de Tencent: https://huggingface.co/tencent/Hy-MT2-1.8B
- Repositorio de transformers.js: https://github.com/huggingface/transformers.js
- Documentación técnica del proyecto: https://hsilvosa.com/projects/feishengmt/
