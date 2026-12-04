# maternion/LFM3-VL-2B-NVFP4-GGUF

## Resumen

LFM3-VL-2B-NVFP4-GGUF es una conversión no oficial a formato GGUF del checkpoint multimodal LiquidAI/LFM3-VL-2B-NVFP4, publicada por el usuario maternion. El modelo original lo desarrolla Liquid AI y pertenece a la familia LFM3 (Liquid Foundation Models, tercera generación), especializada en modelos compactos de alto rendimiento para despliegue en el borde. Se trata de un modelo vision-lenguaje de aproximadamente 1.730 millones de parámetros (1,73 B) que procesa entradas imagen-texto y genera texto.

La particularidad de esta conversión es que preserva los pesos NVFP4 originales sin desquantizar: las proyecciones FFN mantienen su formato de 4 bits con super-bloques de 4,5 bits por peso (36 bytes por cada 64 pesos), mientras que atención, convoluciones, embeddings y cabeza de salida permanecen en BF16, tal como los publicó Liquid AI. Esto reduce el peso del torre de texto a 1,71 GiB, frente a lo que ocuparía una versión BF16 equivalente.

Es relevante ahora porque permite ejecutar un modelo multimodal de Liquid AI en llama.cpp con cuantización de 4 bits nativa, algo que hasta la versión b12818 de llama.cpp no era posible (el soporte para escalas de cuantización fp8 y nvfp4 se fusionó el 27 de noviembre de 2026). El repositorio incluye además el proyector visual en un archivo `mmproj` separado, necesario para el procesamiento de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de texto + torre de visión con proyector), según la model card del modelo base; detalles específicos de la arquitectura no disponibles |
| Parametros totales | 1.728.801.744 (≈1,73 B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | NVFP4 (FFN, 4,5 bpw en super-bloques de 64 pesos) + BF16 (atención, convoluciones, embeddings, lm_head); el proyector visual en BF16/F32/F16 |
| Idiomas soportados | No disponible |
| Licencia | LFM1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (dos archivos: torre de texto + mmproj) |

## Arquitectura y entrenamiento

La información disponible describe la estructura de la conversión, no los detalles del entrenamiento original. El modelo base es un vision-lenguaje de Liquid AI con una torre de texto transformer y una torre de visión separada que se conecta mediante un proyector multimodal. En la conversión GGUF, el torre de texto contiene 431 tensores: 72 en NVFP4 (proyecciones gate/up/down de la FFN), 277 en F32 (escalas `.scale` y `.input_scale`, además de normalizaciones) y 82 en BF16 (atención, convoluciones, embeddings y lm_head). El proyector visual contiene 139 tensores en BF16/F32/F16.

La conversión se realizó con `convert_hf_to_gguf.py` en dos pasadas sobre el mismo checkpoint ModelOpt NVFP4 (con tensores `weight`, `weight_scale`, `weight_scale_2`, `input_scale`). Solo se reempaquetan los tensores que llevan `weight_scale`, por lo que la atención y toda la torre de visión permanecen en BF16. No se aplicó requantización, imatrix ni pérdida adicional. El `hf_quant_config.json` original indica `quant_algo: NVFP4`, `group_size: 16`, con atención, convoluciones, embeddings y `lm_head` excluidos de la cuantización. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento sobre entradas de imagen y texto (pipeline `image-text-to-text`).
- Procesamiento de imágenes mediante la torre de visión y el proyector multimodal (requiere cargar el archivo `mmproj`).
- Conversación multi-turno (etiqueta `conversational` en los metadatos).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Ejecución solo texto si se omite el proyector visual.
- Soporte de tool calling, function calling, agentes, modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos escaneados: el modelo puede recibir una imagen de factura, formulario o recibo y extraer texto y campos estructurados, aprovechando su torre de visión y su tamaño compacto para ejecutarse en hardware modesto.
- Asistencia visual en el borde: al pesar 1,71 GiB en NVFP4, cabe en GPUs de consumo y permite clasificación o descripción de imágenes en dispositivos locales sin depender de la nube.
- Moderación de contenido visual: integrado en un pipeline con llama.cpp, puede analizar imágenes y texto asociado para detectar contenido inapropiado en foros o aplicaciones de mensajería.
- Descripción automática de imágenes para accesibilidad: generación de texto alternativo para catálogos, redes sociales o repositorios de imágenes, con latencia baja gracias a la cuantización de 4 bits.
- Chat multimodal en local: conversaciones multi-turno que combinan preguntas sobre una imagen con seguimiento textual, útil para prototipos de asistentes personales en portátiles con GPU.
- Extracción de información de capturas de pantalla: procesar capturas de interfaces, gráficos o tableros para resumir datos o responder preguntas sobre ellos en herramientas internas.
- Prototipado de agentes visuales: servir el modelo con `llama-server` y combinarlo con tool calling a nivel de orquestación externa para tareas como abrir tickets a partir de una foto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento medido es el del autor de la conversión: en ROCm sobre una AMD Radeon RX 9060 XT, con `-dev ROCm0 -ngl 99 -c 1024` y el proyector cargado, se obtuvieron 12,0 t/s de procesamiento de prompt y 99,4 t/s de generación.

## Requisitos de hardware

- VRAM estimada: el torre de texto ocupa 1,71 GiB y el proyector 361 MiB, por lo que la inferencia completa requiere aproximadamente 2,1 GiB de pesos más el espacio para caché KV y contexto.
- GPU recomendadas: cualquier GPU con soporte CUDA, HIP/ROCm o Metal; el autor midió sobre una AMD Radeon RX 9060 XT.
- Cabe en GPU de consumo: sí, con margen amplio en tarjetas de 4 GB o más; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (obligatorio build b12818 o superior, commit `a38695013`), con `llama-cli` y `llama-server`. No es compatible con versiones anteriores a b12816.
- Latencia y throughput: 12,0 t/s de prompt y 99,4 t/s de generación en RX 9060 XT con ROCm y contexto de 1024.
- Backends soportados: CPU, CUDA/HIP (ROCm) y Metal, que aplican las escalas NVFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-NVFP4-GGUF (esta ficha) | 1,73 B | No disponible | LFM1.0 | GGUF (NVFP4 + BF16) | Conversion no oficial, requiere llama.cpp b12818+ |
| LiquidAI/LFM3-VL-2B-NVFP4 (base) | 1,73 B | No disponible | LFM1.0 | Safetensors (ModelOpt NVFP4) | Checkpoint original de Liquid AI |
| Otros modelos vision-lenguaje de ~2 B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por Liquid AI; el autor lo indica explícitamente.
- Requiere llama.cpp build b12818 o superior (commit `a38695013`); versiones anteriores rechazan los tipos NVFP4 o cargan sin las escalas, produciendo resultados incorrectos.
- `llama-quantize` no puede requantizar este archivo: los tensores NVFP4 son un tipo de almacenamiento con escalas externas.
- El archivo GGUF de texto por sí solo funciona únicamente en modo texto; para entrada de imagen es imprescindible cargar también el `mmproj`.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; se recomienda evaluar en el caso de uso concreto.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe.
- Licencia LFM1.0: es una licencia "other" que puede imponer restricciones al uso comercial; es necesario revisar el texto completo en el enlace de licencia antes de desplegar en producción.
- Longitud de contexto máxima: no disponible; el autor usa `-c 4096` y `-c 1024` en sus ejemplos, pero no se confirma el límite del modelo.
- El rendimiento medido (12 t/s de prompt) es bajo para cargas con prompts largos o muchas imágenes; conviene validar el throughput en el hardware objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/maternion/LFM3-VL-2B-NVFP4-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B-NVFP4
- Licencia LFM1.0: https://huggingface.co/LiquidAI/LFM3-VL-2B-NVFP4/blob/main/LICENSE
- Commit de llama.cpp con soporte NVFP4: https://github.com/ggml-org/llama.cpp/commit/a38695013
- Pull request de soporte de escalas fp8 y nvfp4: https://github.com/ggml-org/llama.cpp/pull/28898
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentación de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Consola/API de Liquid AI: https://console.liquid.ai/dashboard
- Playground de Liquid AI: https://playground.liquid.ai/
