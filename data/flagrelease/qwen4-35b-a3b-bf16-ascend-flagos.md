# FlagRelease/Qwen4-35B-A3B-BF16-ascend-FlagOS

## Resumen

Qwen4-35B-A3B es un modelo MoE multimodal de código abierto desarrollado por Alibaba Qwen. Acepta entradas de texto, imagen y vídeo, activa únicamente 3B de parámetros por ejecución y soporta de forma nativa una ventana de contexto de 1M de tokens. Su arquitectura es híbrida, combinando atención lineal y atención dispersa, lo que mejora el rendimiento en flujos de trabajo de agentes de largo horizonte.

La ficha que nos ocupa, `FlagRelease/Qwen4-35B-A3B-BF16-ascend-FlagOS`, no es el modelo original sino un paquete de despliegue publicado por la comunidad Zhongzhi FlagOS. Se trata de la adaptación cross-chip de día 0 del modelo a hardware Ascend 910C mediante la pila de software unificada FlagOS, con integración SGLang y un plugin específico. El paquete incluye pesos en BF16 (checkpoint `Qwen4-35B-A3B-1202`) y una imagen Docker lista para ejecutar el modelo sobre dos NPU lógicas Ascend 910C de 64 GiB cada una.

Este artefacto es relevante para equipos que operan infraestructura Ascend y necesitan desplegar un modelo MoE multimodal de gran contexto sin depender de GPU NVIDIA. La comunidad FlagOS ha publicado 11 variantes de despliegue para 10 chips distintos, desde 16 bits hasta 4 bits, cubriendo T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlunxin, MetaX, Moore Threads e Iluvatar. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con arquitectura híbrida de atención lineal y atención dispersa |
| Parametros totales | 56.823.261.843 (según safetensors del repo) |
| Parametros activos | 3B por ejecución |
| Longitud de contexto | 1M tokens nativa (en este despliegue concreto, la API expone hasta 81.920 tokens de entrada y salida) |
| Tipos de cuantizacion | BF16 en este paquete; la familia FlagOS incluye variantes W4A16, W8A8 y W4A8 para otros chips |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards en el checkpoint BF16) |

## Arquitectura y entrenamiento

Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con atención híbrida que combina mecanismos de atención lineal y atención dispersa. Esta combinación está orientada a mantener eficiencia computacional en contextos muy largos, lo que habilita la ventana nativa de 1M de tokens. El modelo activa solo 3B de parámetros por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño total (56,8B de parámetros según los pesos publicados).

El modelo es nativamente multimodal: procesa texto, imagen y vídeo en la misma arquitectura. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. El despliegue FlagOS utiliza TP2 sobre dos NPU Ascend 910C, con offload en CPU fijado para los embeddings n-gram PLE, prefill en modo eager y replay de grafos NPU para la decodificación. En esta configuración se desactivan el prefix caching y la predicción multi-token (MTP). La integración incluye el plugin `sglang-plugin-FL` (Qwen4 R4) y FlagGems para el operador `ones`.

## Capacidades

- Generación de texto y razonamiento en chino e inglés.
- Comprensión de imágenes y vídeo (modelo nativamente multimodal).
- Razonamiento matemático y tareas de conocimiento general.
- Ingeniería de software y automatización de tareas, según los benchmarks reportados (DeepSWE v1.1, AutomationBench-AA).
- Flujos de agentes de largo horizonte gracias a la ventana de contexto extendida.
- Análisis de documentos largos.
- API compatible con OpenAI en este despliegue, aceptando texto e imágenes.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Modo thinking: no confirmado en la información disponible.

## Casos de uso

- Análisis de documentos largos: la ventana nativa de 1M tokens permite procesar informes, contratos o expedientes completos sin fragmentación, manteniendo coherencia entre secciones distantes del documento.
- Bases de conocimiento empresariales: el modelo puede indexar y consultar corpus extensos en chino e inglés, combinando recuperación con razonamiento sobre el contexto recuperado.
- Automatización de tareas de back-office: con una puntuación de 57,9 en AutomationBench-AA, es adecuado para pipelines que ejecutan tareas administrativas multi-paso sobre sistemas corporativos.
- Ingeniería de software asistida: la puntuación de 61,8 en DeepSWE v1.1 lo sitúa como candidato para generación y revisión de código, integrable en flujos de CI/CD mediante la API compatible con OpenAI.
- Atención al cliente multimodal: al aceptar texto e imágenes, puede gestionar conversaciones donde el usuario adjunta capturas o documentos, con contexto multi-turno amplio.
- Despliegue en infraestructura Ascend: este paquete concreto está pensado para organizaciones con NPU Ascend 910C que necesitan servir el modelo sin GPU NVIDIA, usando la imagen Docker y SGLang ya integrados.
- Procesamiento de vídeo para análisis de contenido: la entrada de vídeo nativa permite tareas de descripción, resumen o extracción de información de material audiovisual.
- Inferencia en el borde: la familia FlagOS incluye variantes cuantizadas (W4A8 para Mac ARM, W4A16 para Iluvatar MR100) que extienden el despliegue a endpoints personales.

## Benchmarks y rendimiento

Resultados reportados en la model card, comparando el despliegue Ascend FlagOS con el original en NVIDIA:

| Métrica | Qwen4-35B-A3B-Nvidia-Origin | Qwen4-35B-A3B-Ascend-FlagOS |
|---|---|---|
| Math_500 | 90,98 | 92,4 |
| GPQA_Diamond | 82,65 | 85,35 |
| Mmbench_en | 91,8 | 92,7 |
| MmStar | 78,53 | 81 |

Según la model card, el modelo obtiene 61,8 en DeepSWE v1.1 y 57,9 en AutomationBench-AA, superando a Qwen3.8-Flash-Next en ambas y a Qwen3.8-27B e Inkling2 Mini en la mayoría de benchmarks evaluados. No se detallan las condiciones exactas de evaluación de estos dos últimos resultados.

## Requisitos de hardware

- VRAM/NPU estimada: el checkpoint BF16 ocupa 113,7 GB en el repositorio; el despliegue de referencia usa dos NPU Ascend 910C lógicas de 64 GiB cada una (128 GiB totales) con TP2.
- GPU/NPU recomendadas: Ascend 910C (configuración validada en este paquete). La familia FlagOS cubre además chips T-Head, NVIDIA, Hygon, Kunlunxin, MetaX, Moore Threads e Iluvatar en BF16.
- GPU de consumo: no confirmado para el checkpoint BF16; las variantes cuantizadas de la familia (W4A8 para Mac ARM, W4A16 para Iluvatar MR100) apuntan a endpoints de menor capacidad, pero no se especifican requisitos de memoria para GPU de consumo.
- Opciones de despliegue: imagen Docker de FlagOS con SGLang (`0.0.0.dev0+gc808dcac9007`), FlagGems, FlagTree y Triton Ascend 3.5.1; API compatible con OpenAI en el puerto configurado. vLLM, llama.cpp, Ollama y TGI no están confirmados para este paquete.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B | 3B | 1M | Apache 2.0 | Multimodal, MoE híbrido |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Superado por Qwen4 en DeepSWE v1.1 y AutomationBench-AA según la model card |
| Qwen3.8-27B | 27B (según nombre) | denso (no confirmado) | no disponible | no disponible | Superado por Qwen4 en la mayoría de benchmarks evaluados |
| Inkling2 Mini | no disponible | no disponible | no disponible | no disponible | Superado por Qwen4 en la mayoría de benchmarks evaluados |

Los datos de los modelos comparables provienen únicamente de las afirmaciones de la model card; no se dispone de sus especificaciones completas.

## Limitaciones y advertencias

- Idiomas: solo chino e inglés declarados; el rendimiento en castellano u otras lenguas no está garantizado.
- Contexto efectivo en este despliegue: aunque el modelo soporta 1M tokens, la API de este paquete limita a 81.920 tokens de entrada y salida combinados.
- Funcionalidades desactivadas: prefix caching y predicción multi-token (MTP) están deshabilitados en la configuración Ascend publicada, lo que puede reducir el throughput en cargas con prefijos repetidos.
- Riesgo de alucinación: no se documentan medidas específicas de mitigación en la información disponible.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible.
- Tool calling y modo thinking: no confirmados explícitamente; conviene validarlos antes de usarlos en producción.
- Madurez del artefacto: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; la validación reportada se limita a la carga de los 33 shards y a peticiones de texto e imagen a través de la API.
- Dependencia de hardware: el paquete está atado a Ascend 910C, CANN 9.1.0, driver 25.5.0 y openEuler 22.03; la portabilidad a otros entornos requiere usar las variantes correspondientes de FlagOS.
- Licencia Apache 2.0: permite uso comercial, pero el despliegue depende de componentes FlagOS y SGLang cuyas licencias deben verificarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FlagRelease/Qwen4-35B-A3B-BF16-ascend-FlagOS
- ModelScope (descarga del checkpoint): https://modelscope.ai/models/FlagRelease/Qwen4-35B-A3B-BF16-ascend-FlagOS
- Imagen Docker FlagOS: harbor.baai.ac.cn/flagrelease-public/qwen4-35b-a3b-ascend001-gems0.0-tree0.7.1-cxnone-pluginnone-vllmnone-sglang0.0.0-sglangfl0.1.0-cp312-ptnpu210-cann91-a64-25.5.0:202612030944
- Paper, blog oficial o repositorio del modelo original Qwen4-35B-A3B: no disponible en la información proporcionada.
