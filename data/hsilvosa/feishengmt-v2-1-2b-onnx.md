# hsilvosa/feishengmt-v2-1.2B-ONNX

## Resumen

feishengmt-v2-1.2B-ONNX es la exportación cuantizada en formato ONNX de feishengmt-v2-1.2B, un modelo de traducción automática multilingüe desarrollado por el usuario hsilvosa. Está pensado para ejecutarse íntegramente en el navegador mediante transformers.js y onnxruntime-web sobre WebGPU, con un peso de 614,61 MB en cuantización q4f16 (pesos int4, activaciones fp16). Deriva de tencent/Hy-MT2-1.8B (Apache-2.0) tras procesos de poda, destilación y cuantización, y no cuenta con el aval de Tencent.

La arquitectura es un transformer denso de 24 capas (24L) con dimensión intermedia I=4608, con una ventana de contexto utilizable de 8192 tokens tras recortar las tablas de caché RoPE de 262144 a 8192 entradas (reducción de 65,02 MB, bit-exacta hasta 8192 tokens). El modelo cubre 12 idiomas (chino, inglés, español, francés, portugués, indonesio, japonés, coreano, alemán, ruso, tailandés, árabe y vietnamita) con un pipeline de traducción y un glosario v3 de 210 términos por idioma. Es relevante porque demuestra que un modelo de traducción de 1,2B puede desplegarse en el cliente sin servidor, con verificación en Chrome WebGPU sobre una RTX 3060 con `shader-f16` (carga en 2,93 s, sin errores de shader).

La versión actual es la v2.6, que mejora los 11 idiomas secundarios respecto a v2.5 (MetricX-24-XL de 8,863 a 7,898, adherencia del 99,8 %) y reduce el leakage de `prev_context` a 0,0 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia hunyuan_v1_dense), 24 capas, I=4608 |
| Parametros totales | 1.2B (según nombre del modelo; no se detalla desglose) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens (tablas RoPE recortadas a 8192) |
| Tipos de cuantizacion | q4f16 (int4 pesos, fp16 activaciones, block_size=128, algo k_quant) |
| Idiomas soportados | zh, en, es, fr, pt, id, ja, ko, de, ru, th, ar, vi (12 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (onnx/model_q4f16.onnx + onnx/model_q4f16.onnx_data) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 24 capas con dimensión intermedia 4608, exportado mediante `onnxruntime_genai.models.builder` con `-p int4 -e webgpu`. La cuantización usa bloque de 128 y algoritmo k_quant, produciendo pesos int4 (614,61 MB / 586,14 MiB) y activaciones fp16. El grafo ONNX ocupa 0,29 MB con 390 tensores externos y 0 referencias faltantes. La caché KV tiene dimensión de cabeza estática 128, con 96 tensores fp16 de entrada/salida.

El modelo base hsilvosa/feishengmt-v2-1.2B se obtuvo mediante poda, destilación y cuantización a partir de tencent/Hy-MT2-1.8B (Apache-2.0). La versión 2.6 introdujo calibración equilibrada en los 12 idiomas (v2.5 estaba especializada en EN), el glosario v3 (210 términos × 12 idiomas) y la eliminación del leakage de `prev_context`. No se proporcionan detalles sobre el número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Traducción automática entre 12 idiomas con pipeline `translation` y formato de chat con plantilla embebida.
- Soporte de contexto previo (`prev_context`) para coherencia en traducciones multi-frase, con leakage verificado en 0,0 % en la v2.6.
- Glosario v3 de 210 términos por idioma para terminología especializada.
- Adherencia del 99,8 % a instrucciones de traducción según la model card.
- Capacidad multilingüe verificada en Chrome WebGPU (EN y español con glosario v3).
- Ejecución en cliente mediante transformers.js y WebGPU.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Traducción en el navegador sin backend: el modelo se ejecuta en WebGPU del cliente con 614,61 MB de pesos, permitiendo traducir texto sin enviar datos a servidores externos.
- Traducción de contenido editorial o literario de género wuxia/xianxia entre chino e inglés y otros idiomas, aprovechando el glosario v3 de terminología específica.
- Extensión de navegador para traducción de páginas o selecciones en tiempo real, con carga verificada en 2,93 s en una RTX 3060.
- Aplicaciones de mensajería o soporte multilingüe que requieran 12 idiomas en un único modelo compacto.
- Traducción de documentación técnica con control terminológico mediante el glosario de 210 términos por idioma.
- Prototipado y demos de traducción sin infraestructura de servidor, usando el tag de revisión `v2.6` y el dtype `q4f16`.
- Traducción por lotes de contenido multilingüe en entornos con VRAM limitada (GPUs consumer con soporte de `shader-f16`).

## Benchmarks y rendimiento

| Metrica | Valor (v2.6) |
|---|---|
| MetricX-24-XL (11 idiomas secundarios) | 7,898 (mejora desde 8,863 en v2.5) |
| Adherencia a instrucciones | 99,8 % |
| Leakage de `prev_context` | 0,0 % |
| Carga en Chrome WebGPU (RTX 3060, `shader-f16`) | 2,93 s, 0 errores de shader |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible, ya que se trata de un modelo de traducción y no de propósito general.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para los pesos (614,61 MB) más caché KV en fp16.
- GPU recomendadas: RTX 3060 o superior con soporte de `shader-f16` (verificado en RTX 3060); el despliegue objetivo son GPUs de baja VRAM en navegador.
- Cabe en GPU consumer con WebGPU y `shader-f16`.
- Opciones de despliegue: transformers.js + onnxruntime-web sobre WebGPU en navegador (verificado en Chrome); no se documentan despliegues con vLLM, llama.cpp u Ollama para este formato ONNX.
- Latencia y throughput: no disponible salvo el tiempo de carga de 2,93 s en RTX 3060.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| feishengmt-v2-1.2B-ONNX (v2.6) | 1.2B | 8192 | 12 | Apache-2.0 | ONNX q4f16 (614,61 MB) |
| hsilvosa/feishengmt-ONNX (v2.6) | No disponible | No disponible | No disponible | Apache-2.0 | ONNX (932,83 MB) |
| tencent/Hy-MT2-1.8B | 1.8B | No disponible | No disponible | Apache-2.0 | No disponible |

feishengmt-ONNX es la variante orientada a máxima fluidez no inglesa con 932,83 MB, mientras que feishengmt-v2-1.2B-ONNX prioriza un tamaño compacto para GPUs de baja VRAM en navegador. Hy-MT2-1.8B es el modelo base original de Tencent del que deriva este modelo.

## Limitaciones y advertencias

- Modelo derivado de Hy-MT2 sin aval de Tencent; el uso de la marca no está respaldado por el autor original.
- El contexto efectivo está limitado a 8192 tokens por el recorte de tablas RoPE (las tablas originales llegaban a 262144).
- Especializado en traducción; no es un modelo de propósito general para razonamiento, código o matemáticas.
- La versión v2.6 está optimizada para los 12 idiomas, pero la model card recomienda feishengmt-ONNX para máxima fluidez no inglesa.
- Riesgo de alucinación y errores terminológicos fuera del glosario de 210 términos.
- Requiere navegador con WebGPU y soporte de `shader-f16`; en Chrome verificado, pero otros navegadores no están documentados.
- Licencia Apache-2.0 permite uso comercial con atribución; debe consultarse el archivo NOTICE.
- Dataset de entrenamiento y sesgos no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/hsilvosa/feishengmt-v2-1.2B-ONNX
- Modelo base: https://huggingface.co/hsilvosa/feishengmt-v2-1.2B
- Modelo original: https://huggingface.co/tencent/Hy-MT2-1.8B
- Variante de alta fluidez: https://huggingface.co/hsilvosa/feishengmt-ONNX
- transformers.js: https://github.com/huggingface/transformers.js
- Artículo técnico: https://hsilvosa.com/projects/feishengmt/
