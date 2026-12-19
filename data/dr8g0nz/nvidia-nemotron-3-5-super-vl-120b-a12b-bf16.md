# Dr8g0nZ/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16

## Resumen

NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 es la version de precision completa (BF16) del modelo vision-lenguaje Nemotron 3.5 Super VL de NVIDIA, orientado a razonamiento, programacion, uso de herramientas, comprension de documentos y comprension de video. Desarrollado por NVIDIA Corporation, el modelo combina capas intercaladas de Mamba-2, Mixture-of-Experts (MoE) y atencion, junto con un codificador visual C-RADIO y un conector vision-lenguaje. Cuenta con 120.000 millones de parametros totales y 12.000 millones activos, y soporta contextos de hasta 1 millon de tokens.

Su relevancia actual radica en que NVIDIA publica pesos abiertos, datos de entrenamiento y recetas, lo que permite adaptacion a dominio y evaluacion en precision completa. La prediccion multi-token (MTP) habilita decodificacion especulativa nativa, y el modo de razonamiento es configurable mediante la plantilla de chat. La licencia OpenMDW-1.1 permite uso comercial y no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrido Mamba-2 + Transformer con Mixture-of-Experts y codificador visual C-RADIO |
| Parametros totales | 120B (124.453.395.976 segun metadatos del Hub) |
| Parametros activos | 12B |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | BF16 (referencia de precision completa); existe release NVFP4 para despliegue optimizado |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW-1.1 (uso comercial y no comercial) |
| Formato de pesos | safetensors (repo de 248,9 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida que intercala capas Mamba-2 (modelo de espacio de estados) con capas de atencion y bloques de Mixture-of-Experts. El modulo de vision es un codificador C-RADIO conectado al modelo de lenguaje mediante un conector vision-lenguaje, lo que permite procesar entradas de texto, imagen y video y producir salidas de texto. La prediccion multi-token (MTP) permite decodificacion especulativa nativa, con 3 tokens especulativos configurados en los ejemplos de despliegue con vLLM.

El entrenamiento se apoya en los conjuntos de datos publicados por NVIDIA: `nvidia/nemotron-pre-training-datasets` para preentrenamiento y `nvidia/nemotron-post-training-v3` para postentrenamiento. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni de si se aplicaron tecnicas concretas de RLHF o DPO. El modelo admite tres niveles de razonamiento configurables mediante la plantilla de chat (`enable_thinking=True/False`), incluyendo un nivel intermedio que reduce el numero de tokens generados a costa de posible perdida de precision.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (desactivado, medio y activado).
- Comprension de imagenes y video como entrada, con salida de texto.
- Comprension de documentos.
- Generacion y razonamiento de codigo.
- Uso de herramientas y function calling (soporte de `tool calling` en vLLM con parser `qwen3_coder`).
- Razonamiento multi-paso y flujos de agentes.
- Capacidades multilingues en ingles, espanol, frances, aleman, italiano y japones.
- Decodificacion especulativa nativa mediante Multi-Token Prediction.
- Procesamiento de video con control de tasa de muestreo (por ejemplo, 2 fps y 256 fotogramas) y tasa de poda de video configurable.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales largos y documentacion de referencia sin truncar.
- Analisis de documentos empresariales: extraccion y resumen de informacion de PDF, facturas y contratos combinando entrada de imagen y texto, con salida estructurada mediante tool calling.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD como asistente de revision o generacion de parches, con razonamiento configurable para equilibrar latencia y precision.
- Comprension de video para vigilancia o analitica: el modelo procesa video con control de fps y numero de fotogramas, adecuado para resumen de eventos y deteccion de contenido relevante en grabaciones.
- Agentes autonomos multi-paso: la combinacion de razonamiento configurable, uso de herramientas y contexto largo permite orquestar tareas que requieren varias llamadas a APIs y consulta de documentos.
- Evaluacion y adaptacion a dominio: al ser la release BF16 de referencia, es adecuada para fine-tuning, ajuste a dominios especializados y evaluacion en precision completa antes de desplegar la variante NVFP4.
- Asistencia multilingue: cubre seis idiomas (en, es, fr, de, it, ja), util para soporte y documentacion en mercados europeos y japones.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks con las columnas "Nemotron 3.5 SuperGA BF16", "Qwen3.5-122B-A10B", "Qwen3.8-Flash-Next" y "DeepSeek-V4-Flas", pero los valores numericos no aparecen en la informacion proporcionada (la tabla esta truncada). No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repo pesa 248,9 GB, por lo que se requiere aproximadamente 250 GB de memoria de GPU para cargar los pesos en precision completa.
- GPU recomendadas: 4x H100 o 2x GB200 segun la model card; el ejemplo de despliegue con vLLM usa `--tensor-parallel-size 4` sobre 4x H100.
- No cabe en GPU de consumo (RTX 4090, etc.) en BF16; para despliegue en DGX Spark o GPUs de centro de datos con menor huella se recomienda la release NVFP4.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:nightly-3f1bcfd82bb2e93fcd364fc7a5491718453a77e2` o `vllm/vllm-openai:v0.32.0`), con soporte de `--trust-remote-code`, `--enable-auto-tool-choice`, parser de razonamiento `nemotron_v3` y decodificacion especulativa MTP. La model card menciona tambien ejemplos con SGLang.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 | 120B totales / 12B activos | Hasta 1M tokens | OpenMDW-1.1 | Pesos abiertos en Hugging Face |
| Qwen3.5-122B-A10B | 122B totales / 10B activos | No disponible | No disponible | No disponible |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible |
| DeepSeek-V4-Flash (referencia truncada en la model card) | No disponible | No disponible | No disponible | No disponible |

Los modelos comparables aparecen unicamente como columnas de la tabla de benchmarks de la model card; no se dispone de sus especificaciones completas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: no se cuantifica en la model card; como modelo generativo de gran escala, existe riesgo en tareas de recuperacion factual y comprension de documentos.
- Limitaciones de contexto o idioma: el contexto maximo es de 1M tokens, pero el rendimiento en contextos muy largos no esta cuantificado en la informacion disponible. Los idiomas soportados se limitan a en, es, fr, de, it y ja.
- Restricciones de licencia: la licencia OpenMDW-1.1 permite uso comercial y no comercial, pero conviene revisar los terminos completos en el enlace oficial antes de desplegar.
- Caveats para produccion: el despliegue en BF16 exige 4x H100 o 2x GB200; para entornos con menos recursos debe usarse la variante NVFP4. El modo de razonamiento intermedio reduce tokens pero puede afectar la precision. El modelo requiere `--trust-remote-code` en vLLM. La tabla de benchmarks de la model card esta truncada en la informacion disponible, por lo que no se pueden verificar cifras de rendimiento.

## Enlaces

- Hugging Face (BF16): https://huggingface.co/Dr8g0nZ/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Release NVFP4: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4
- Pagina de desarrollador Nemotron: https://developer.nvidia.com/nemotron
- Informe tecnico (PDF): https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Super-and-Lightning-Technical-Report.pdf
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Coleccion de datasets de preentrenamiento: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
