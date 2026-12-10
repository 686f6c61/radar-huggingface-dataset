# moconnor/Qwen4-35B-A3B-QB2-ttq

## Resumen

Qwen4-35B-A3B-QB2-ttq es una distribución pre-cuantizada del modelo Qwen4-35B-A3B de Alibaba Qwen, empaquetada por el usuario moconnor para su ejecución en hardware Tenstorrent Blackhole QuietBox 2 (dos tarjetas p300c, cuatro chips en total). El modelo base es un transformer de tipo Mixture-of-Experts con 35 mil millones de parámetros totales y 3 mil millones activos por token, con capacidades multimodales (image-text-to-text), ventana de contexto de hasta 1 millón de tokens y soporte de tool calling.

El paquete incluye los pesos cuantizados en formato nativo de Blackhole (BFP4 para las capas MoE enrutadas y BFP8 para el resto de componentes densos), una tabla de embeddings por capa (PLE) en BFP8 alojada en RAM del host, una torre de visión ViT de 27 capas, un drafter especulativo DFlash2 opcional de 5 capas y los pesos multi-step MTP de Qwen. La cuantización se realizó en una sola pasada round-to-nearest desde los safetensors BF16 originales, sin calibración ni doble cuantización.

Su relevancia es acotada: no es un modelo para servidores GPU convencionales, sino un artefacto altamente especializado para servir el modelo sobre aceleradores Tenstorrent mediante el stack tt-model-manager. Resulta útil para quienes despliegan inferencia en hardware Blackhole y necesitan un paquete listo para servir con decodificación especulativa y esquemas JSON restringidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con torre de visión ViT; incluye componentes QSA, GDN y MTP |
| Parámetros totales | 35 mil millones (modelo base) |
| Parámetros activos | 3 mil millones (modelo base) |
| Longitud de contexto | 1 millón de tokens |
| Tipos de cuantización | BFP4 (MoE enrutado), BFP8 (densas, shared, QSA, GDN, LM-head, MTP, PLE, ViT, DFlash2), BF16 (router y embeddings) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ttq` (formato nativo Tenstorrent) + `.bin` (tabla PLE) + JSON de configuración |
| Vocabulario | 248.320 tokens (tokenizer BPE) |
| Tamaño del repo | 67,6 GB |
| Modelo base | Qwen/Qwen4-35B-A3B y RadixArk/Qwen4-35B-A3B-Dflash2 |
| Hardware objetivo | Tenstorrent Blackhole QuietBox 2 (2× p300c, 4 chips) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35 mil millones de parámetros totales y 3 mil millones activos por token, lo que equilibra capacidad y coste computacional por token generado. Incorpora componentes QSA y GDN en las capas densas, además de pesos multi-step MTP (multi-token prediction) publicados por Qwen el 7 de diciembre, que permiten decodificación especulativa nativa con profundidad 3/1 por defecto.

Esta distribución no entrena ni afina el modelo: realiza una cuantización RTN en una sola pasada desde los safetensors BF16 upstream (commit `e45bb9529f2e6c3f4c2c91984926a3e1619f296d` de Qwen y `cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7` de RadixArk) hacia formatos Block Floating-Point nativos de Blackhole. Se incluye además un drafter DFlash2 opcional (5 capas densas Qwen3 con selector de rango 256) para decodificación especulativa con SAM, y una torre de visión ViT de 27 capas con merger espacial 2×2 para entrada de imágenes con `smart_resize` de alta resolución.

## Capacidades

- Generación de texto y razonamiento multi-paso en contexto largo (hasta 1M tokens).
- Procesamiento de imágenes (image-text-to-text) mediante torre ViT con preprocesado `smart_resize`.
- Tool calling y function calling.
- Decodificación restringida por JSON Schema (Draft 2020-12).
- Decodificación especulativa: MTP-3/1 adaptativo por defecto y DFlash2 + SAM opcional.
- Razonamiento agéntico multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servicio de inferencia en hardware Tenstorrent Blackhole: despliegue directo con `tt-model serve moconnor/qwen4-35b-a3b-qb2-regen` sobre un QuietBox 2, aprovechando los pesos ya cuantizados sin necesidad de conversión adicional.
- Procesamiento de documentos largos con visión: análisis de contratos, informes o expedientes escaneados combinando la torre ViT y la ventana de 1M tokens para razonar sobre múltiples páginas en una sola pasada.
- Extracción estructurada de datos: uso de decodificación restringida por JSON Schema para generar salidas válidas contra un esquema Draft 2020-12, útil en pipelines ETL y APIs.
- Agentes con tool calling: orquestación de llamadas a funciones externas en flujos multi-paso, aprovechando el soporte nativo de function calling.
- Asistentes sobre corpus extensos: atención al cliente o soporte técnico con contexto de 1M tokens para mantener conversaciones multi-turno con documentación de referencia.
- Generación de código asistida en entornos con aceleradores Tenstorrent: integración en pipelines internos donde el hardware disponible es Blackhole en lugar de GPU NVIDIA.
- Evaluación de decodificación especulativa: comparación de MTP-3/1 frente a DFlash2 + SAM en cargas reales para medir aceleración en el hardware objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo exclusivo: Tenstorrent Blackhole QuietBox 2 con 2× p300c (4 chips). No es un paquete para GPU convencionales.
- VRAM en GPU: no aplicable; el formato `.ttq` es nativo de Tenstorrent.
- Memoria requerida: pesos del modelo 20,88 GiB (22,42 GB) en BFP4/BFP8, tabla PLE de 20,27 GiB (21,76 GB) en RAM del host vía mmap, drafter DFlash2 515,2 MiB, torre de visión 456,2 MiB.
- Despliegue: tt-model-manager (`tt-model serve`); no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-QB2-ttq (este) | 35B totales / 3B activos | 1M | Apache-2.0 | Solo Tenstorrent Blackhole |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | Apache-2.0 | Safetensors BF16, GPU convencionales |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos | 1M | no disponible | Safetensors, incluye drafter especulativo |

La diferencia principal frente a los modelos base es el formato y el hardware: este paquete solo funciona en Blackhole, mientras que los originales se sirven en GPU. Los datos de rendimiento comparado no están disponibles.

## Limitaciones y advertencias

- Dependencia total del hardware Tenstorrent Blackhole QuietBox 2; no ejecutable en GPU NVIDIA/AMD ni en CPU con los runtimes habituales.
- La cuantización BFP4 en las capas MoE enrutadas puede degradar la calidad frente al BF16 original; no se aportan métricas de degradación.
- La tabla PLE de 21,76 GB debe residir en RAM del host, lo que impone requisitos de memoria del sistema además de la memoria del acelerador.
- Idiomas soportados no documentados en esta distribución; el modelo base puede tener cobertura multilingüe, pero no se confirma aquí.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de fidelidad.
- Sesgos: no documentados en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen y del drafter RadixArk por separado.
- El drafter DFlash2 es opcional y su activación requiere el flag `--dflash2`; su impacto en latencia no está cuantificado.
- Repositorio con 63 descargas y 0 likes: ecosistema muy reducido, sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/moconnor/Qwen4-35B-A3B-QB2-ttq
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime de servicio: https://huggingface.co/moconnor/qwen4-35b-a3b-qb2-regen
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
