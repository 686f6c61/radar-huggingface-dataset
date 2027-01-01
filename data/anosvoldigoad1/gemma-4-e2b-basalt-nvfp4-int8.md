# AnosVoldigoad1/Gemma-4-E2B-Basalt-NVFP4-INT8

## Resumen

Gemma-4-E2B-Basalt-NVFP4-INT8 es un paquete de cuantizaciones del modelo multimodal `google/gemma-4-E2B-it`, publicado por el usuario AnosVoldigoad1 y curado por P.AI Studio para su uso con el motor de inferencia PAI-Basalt. Incluye seis ficheros: variantes oficiales y "Heretic" (sin censura) en formato propietario `.basalt` con cuantización NVFP4 (en versiones Compact de 4,02 GB y Standard de 8,21 GB) y en formato `.safetensors` con cuantización INT8 rotacional (ConvRot) de 8,39 GB.

El objetivo es habilitar la inferencia local de Gemma-4-E2B (visión, audio, vídeo, MTP y PLE) en GPUs NVIDIA Blackwell `sm_120` de gama consumer, incluidas las RTX 5050 y 5060 con 8 GB de VRAM. La relevancia inmediata es la disponibilidad de pesos FP4 nativos para arquitecturas Blackwell junto a un motor que implementa perfiles automáticos de margen de memoria para 8 GB.

El repositorio ocupa 41,2 GB y se publica bajo licencia Apache-2.0. No se han publicado benchmarks ni métricas de rendimiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base `google/gemma-4-E2B-it`; el paquete incluye componentes de visión, audio, vídeo, PLE y MTP según la model card) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (formato `.basalt`, variantes Compact y Standard; MLP en FP4 y tablas auxiliares en BF16 o cuantizadas según variante) e INT8-ConvRot (cuantización INT8 con rotación, en `.safetensors`) |
| Idiomas soportados | en, fa, ar, zh, de, fr, es, ja, ko, ru, tr y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (propietario de PAI-Basalt) y `.safetensors` |

## Arquitectura y entrenamiento

No se dispone de detalles del entrenamiento del modelo base en la información proporcionada. El paquete es una publicación de cuantizaciones derivada de `google/gemma-4-E2B-it`, con dos ramas: la oficial y una variante "Heretic" sin censura derivada a su vez de `p-e-w/gemma-4-E2B-it-heretic-ara`.

La innovación técnica del paquete reside en la cuantización y el motor de ejecución. La variante NVFP4 Compact (4,02 GB) reduce el tamaño a la mitad respecto a la Standard (8,21 GB) manteniendo soporte de audio, visión, vídeo, PLE y MTP, con el objetivo de caber en GPUs de 8 GB. La variante Standard conserva las tablas auxiliares PLE, audio y visión en BF16 sin cuantizar y cuantiza las capas MLP en NVFP4, apuntando a GPUs de 12 a 32 GB. La variante INT8-ConvRot aplica cuantización INT8 con rotación sobre pesos en `.safetensors`, pensada para mayor precisión que NVFP4.

Los ficheros `.basalt` requieren PAI-Basalt v0.12.0 o superior (Windows x64, `sm_120`); el motor original `jesdga95/basalt` no habilita todas las anchuras de capa y características necesarias para este modelo.

## Capacidades

- Generación de texto multimodal con entrada de imagen (visión), audio y vídeo.
- Pipeline `any-to-any` según los metadatos del repositorio.
- Soporte de MTP (multi-token prediction) y PLE (per-layer embeddings) según la model card.
- Capacidades multilingües en 11 idiomas declarados (inglés, persa, árabe, chino, alemán, francés, español, japonés, coreano, ruso y turco) más etiqueta multilingüe.
- Variante "Heretic" sin censura con las salvaguardas eliminadas del modelo base.
- Servidor local compatible con las API de OpenAI y Anthropic mediante `basalt.exe serve`.
- Modo de visión dinámica configurable mediante el parámetro `--vision dynamic`.

No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso ni modo de razonamiento explícito.

## Casos de uso

- Asistente multimodal local en equipos con RTX 5050 o 5060 de 8 GB: la variante Compact (4,02 GB) permite ejecutar un modelo con visión, audio y vídeo en GPUs consumer de gama de entrada sin salir del equipo.
- Transcripción y análisis de audio en local: el soporte de audio incluido en el paquete permite integrar el modelo en flujos de procesamiento de voz sin depender de servicios externos.
- Análisis de vídeo para vigilancia o revisión de contenido: el soporte de vídeo permite resumir o describir clips en entornos con GPU Blackwell de 8 a 32 GB según variante.
- Servidor local compatible con OpenAI y Anthropic: `basalt.exe serve` expone una API HTTP en el puerto configurado, lo que permite sustituir llamadas a APIs en la nube por inferencia local en aplicaciones existentes.
- Evaluación de cuantizaciones en investigación: el repositorio reúne tres esquemas (NVFP4 Compact, NVFP4 Standard e INT8-ConvRot) del mismo modelo, lo que facilita comparar pérdida de calidad frente a tamaño de fichero.
- Despliegue en entornos sin conexión con requisitos de privacidad: al ejecutarse íntegramente en local bajo Apache-2.0, es adecuado para procesar audio, imagen o vídeo sensible sin transmisión de datos.
- Prototipado con variante sin restricciones: la rama Heretic permite experimentar en escenarios donde las negativas del modelo oficial resultan limitantes, siempre asumiendo los riesgos de una versión sin salvaguardas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 6-8 GB para la variante NVFP4 Compact (4,02 GB de fichero, con margen para vision dinámica y contextos); 12-16 GB o más para la variante NVFP4 Standard (8,21 GB de fichero con tablas PLE, audio y visión en BF16); 8,39 GB de fichero para INT8-ConvRot, con VRAM proporcionalmente mayor al cargar.
- GPU recomendadas: familia NVIDIA Blackwell `sm_120`, explícitamente RTX 5050, 5060, 5070 (laptop y escritorio) hasta RTX 5090. Los ficheros `.basalt` requieren la arquitectura Blackwell.
- Cabe en GPU consumer: sí, en RTX 5050 y 5060 de 8 GB con la variante Compact; RTX 5070 y superiores con las variantes Standard y INT8.
- Opciones de despliegue: PAI-Basalt v0.12.0 o superior (Windows x64, `sm_120`) mediante `basalt.exe serve` con API compatible con OpenAI y Anthropic. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables con especificaciones medibles.

## Limitaciones y advertencias

- No se han publicado benchmarks: no es posible evaluar la pérdida de calidad de las cuantizaciones NVFP4 o INT8-ConvRot frente al modelo base.
- Dependencia de motor: los ficheros `.basalt` no funcionan en el motor original `jesdga95/basalt`; requieren PAI-Basalt v0.12.0 o superior en Windows x64 con GPU Blackwell. No hay soporte documentado para Linux, GPUs Ampere o Ada, ni para herramientas estándar como llama.cpp o vLLM.
- Variante Heretic sin censura: las salvaguardas del modelo base están eliminadas; no es adecuada para productos de cara al público sin filtros adicionales.
- Sesgos y alucinaciones: no hay documentación específica de sesgos ni tasas de alucinación para esta publicación.
- Licencia: Apache-2.0 según los metadatos, aunque el modelo base es Google Gemma, cuyos términos originales deben verificarse por separado antes de su explotación comercial; la model card indica Apache-2.0 sin más detalle.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la ficha, y última actualización el 1 de enero de 2027, lo que limita la evidencia externa sobre su estabilidad.
- Tamaño del repo: 41,2 GB, lo que exige descargar ficheros individuales con `hf download` en lugar del repositorio completo.

## Enlaces

- Hugging Face: https://huggingface.co/AnosVoldigoad1/Gemma-4-E2B-Basalt-NVFP4-INT8
- Modelo base: `google/gemma-4-E2B-it` (no se proporciona URL directa en la información disponible)
- Base Heretic: `p-e-w/gemma-4-E2B-it-heretic-ara` (no se proporciona URL directa en la información disponible)
- Motor PAI-Basalt (repositorio y releases): https://github.com/P-AI-Studio/PAI-Basalt/releases
- Organización curadora: https://huggingface.co/P-AI-Studio
- Motor original `jesdga95/basalt` (referenciado como base de PAI-Basalt, sin URL directa en la información disponible)
