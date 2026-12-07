# FlagRelease/Qwen4-35B-A3B-W4A16-iluvatar-FlagOS

## Resumen

Qwen4-35B-A3B es un modelo multimodal nativo de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen. Acepta entradas de texto, imagen y vídeo, activa únicamente 3B de parámetros por pasada de inferencia y soporta de forma nativa una ventana de contexto de 1M de tokens. Su arquitectura híbrida combina atención lineal y atención dispersa, lo que lo orienta a flujos de trabajo agénticos de largo horizonte y a tareas especializadas.

La entrada `FlagRelease/Qwen4-35B-A3B-W4A16-iluvatar-FlagOS` no es el modelo original, sino una variante de despliegue cuantizada a W4A16 producida por la comunidad Zhongzhi FlagOS para la tarjeta Iluvatar MR100. Forma parte de un paquete de 11 variantes de despliegue para 10 chips distintos, todas liberadas el mismo día del lanzamiento del modelo, gracias a la pila de software multi-chip unificada de FlagOS.

Esta ficha es relevante para quien necesite ejecutar Qwen4-35B-A3B en hardware no NVIDIA (concretamente Iluvatar MR100) con pesos de 4 bits, manteniendo licencia Apache 2.0 y pesos abiertos. El repositorio ocupa 66 GB y contiene 33 shards de safetensors en formato compressed-tensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (atención lineal + atención dispersa), multimodal nativa |
| Parametros totales | 56.823.261.843 (~56,8B) |
| Parametros activos | 3B por pasada de inferencia |
| Longitud de contexto | 1M tokens (nativo) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits); variantes adicionales del paquete FlagOS: BF16, W8A8 (AMD), W4A8 (Mac ARM) |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 33 shards |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal nativo con una arquitectura híbrida que combina mecanismos de atención lineal y atención dispersa. Esta combinación está pensada para sostener contextos de hasta 1M de tokens con costes de atención reducidos frente a un transformer denso de atención cuadrática completa. Al ser MoE, activa solo 3B de parámetros por token generado, lo que reduce el coste computacional por inferencia frente a sus 56,8B totales.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificación especulativa. Lo que sí se documenta es el proceso de adaptación de esta variante: FlagOS ejecuta los pesos cuantizados a W4A16 sobre Iluvatar MR100 mediante COREX 4.5.0, PyTorch 2.10.0+corex y vLLM 0.32.0, y valida la consistencia de la salida comparándola contra una referencia nativa vLLM 0.32 sobre los mismos pesos.

## Capacidades

- Generación de texto y razonamiento de propósito general en chino e inglés.
- Comprensión multimodal nativa: acepta entradas de texto, imagen y vídeo.
- Razonamiento matemático, con puntuación de 93,8 en MATH-500 y 94,6 en la variante FlagOS.
- Razonamiento científico y de conocimiento, con 84,85 en GPQA-Diamond (modelo original).
- Comprensión visual: 93,2 en MMBench-en y 79,93 en MMStar (modelo original).
- Ingeniería de software: 61,8 en DeepSWE v1.1.
- Automatización de tareas y flujos agénticos: 57,9 en AutomationBench-AA.
- Soporte de contexto muy largo (1M tokens) para documentos extensos y conversaciones multi-turno.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modo thinking.

## Casos de uso

- Análisis de documentos largos: con 1M tokens de contexto, el modelo puede ingerir informes completos, expedientes o bases de conocimiento extensas en una sola pasada sin trocear el contenido.
- Bases de conocimiento empresariales: su combinación de contexto largo y capacidades multimodales permite indexar y consultar documentación con imágenes y tablas incrustadas.
- Despliegue en borde y centros de datos no NVIDIA: esta variante W4A16 está optimizada para Iluvatar MR100, lo que permite integrar el modelo en infraestructura ya existente sin migrar a GPU NVIDIA.
- Automatización de tareas multi-paso: la puntuación de 57,9 en AutomationBench-AA lo hace adecuado para orquestar flujos de trabajo agénticos con varios pasos encadenados.
- Asistencia en ingeniería de software: con 61,8 en DeepSWE v1.1 puede emplearse en revisión de código, generación de parches y tareas de mantenimiento dentro de pipelines de desarrollo.
- Procesamiento de vídeo e imagen: la entrada multimodal nativa permite clasificar, describir o extraer información de material audiovisual en aplicaciones de moderación o análisis de contenido.
- Razonamiento matemático y científico: los resultados en MATH-500 y GPQA-Diamond lo sitúan como opción para tutoría técnica, verificación de cálculos y asistencia en investigación.

## Benchmarks y rendimiento

Resultados de calidad (modelo original frente a la variante FlagOS):

| Métrica | Qwen4-35B-A3B-Nvidia-Origin | Qwen4-35B-A3B-Iluvatar-FlagOS |
|---|---|---|
| MATH-500 | 93,8 | 94,6 |
| GPQA-Diamond | 84,85 | En evaluación |
| MMBench-en | 93,2 | En evaluación |
| MMStar | 79,93 | En evaluación |

Resultados de rendimiento de la variante FlagOS (4.096 tokens de entrada, 1.024 de salida, vía API HTTP):

| Batch | Time to first token por petición (s) | Decode (tok/s) | Salida end-to-end (tok/s) |
|---|---|---:|---:|
| 1 | 2,07 | 49,22 | 44,80 |
| 2 | 2,94 / 4,70 | 77,18 | 65,67 |

La validación de consistencia confirmó que las tres secuencias de salida coincidieron con una ejecución previa sobre los mismos pesos de ModelScope para los 1.024 tokens de cada secuencia.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 66 GB en cuantización W4A16; se requiere al menos esa cantidad de memoria de dispositivo, más overhead de runtime.
- GPU objetivo: Iluvatar MR100 (variante específica de este repositorio).
- El paquete FlagOS cubre además T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlunxin, MetaX y Moore Threads (variante BF16), AMD (W8A8) y Mac ARM CPU (W4A8).
- No se documenta compatibilidad con GPU de consumo (RTX 4090 u otras) en la información disponible.
- Despliegue: contenedor Docker FlagOS-Iluvatar con vLLM 0.32.0, COREX 4.5.0, PyTorch 2.10.0+corex y FlagTree 0.7.0+iluvatar3.6.
- Latencia y throughput medidos: 2,07 s de TTFT con batch 1 y 49,22 tok/s de decodificación; con batch 2, hasta 77,18 tok/s de decodificación y 65,67 tok/s end-to-end.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (esta variante) | 56,8B totales / 3B activos | 1M | Apache 2.0 | Multimodal MoE, W4A16 para Iluvatar MR100 |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | Superado por Qwen4-35B-A3B en DeepSWE v1.1 y AutomationBench-AA según la model card |
| Qwen3.8-27B | No disponible | No disponible | No disponible | Superado por Qwen4-35B-A3B en la mayoría de benchmarks evaluados |
| Inkling2 Mini | No disponible | No disponible | No disponible | Superado por Qwen4-35B-A3B en la mayoría de benchmarks evaluados |

Los datos de los modelos comparables provienen únicamente de las afirmaciones de la model card; no se dispone de sus especificaciones técnicas completas en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: solo se declaran chino e inglés; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Riesgo de alucinación: no se documentan medidas específicas de mitigación en la información disponible.
- Sesgos: no se detallan sesgos conocidos en la model card.
- La variante está acoplada a hardware Iluvatar MR100 y a la pila FlagOS/COREX; no es portable directamente a otras GPU sin usar otra variante del paquete.
- Varios benchmarks de la variante FlagOS (GPQA-Diamond, MMBench-en, MMStar) figuran como "en evaluación", por lo que su calidad no está verificada para esta build concreta.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene revisar las condiciones de los drivers y el runtime propietarios de Iluvatar/COREX para producción.
- El contexto de 1M tokens requiere gestión cuidadosa de memoria; no se documenta el consumo real de VRAM a esa longitud.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Qwen4-35B-A3B-W4A16-iluvatar-FlagOS
- ModelScope (pesos referenciados): descarga mediante `modelscope download FlagRelease/Qwen4-35B-A3B-W4A16-iluvatar-FlagOS`
- Imagen de contenedor FlagOS: `harbor.baai.ac.cn/flagrelease-public/flagrelease-qwen4-35b-a3b-w4a16-iluvatar-...`
- Resultados de benchmark de la variante: `evidence/online-results.json` (referenciado en la model card)
