# AMAImedia/Ling3.2-air-FP8-GGUF

## Resumen

Ling-3.2-air es un modelo de lenguaje de arquitectura híbrida MoE (mezcla de expertos) con capacidades multimodales nativas, desarrollado por inclusionAI (equipo vinculado a Ant Group, según los recursos de Alipay referenciados en la model card). El modelo cuenta con 124B parámetros totales y 5,5B parámetros activos por token, lo que lo sitúa en la categoría de modelos grandes pero con un coste de inferencia contenido gracias a su diseño disperso. Su predecesor arquitectónico es Ling-3.0-flash-VL, con quien comparte la arquitectura multimodal nativa.

La ficha que nos ocupa, `AMAImedia/Ling3.2-air-FP8-GGUF`, es una cuantización en FP8 publicada por AMAImedia (Ilia Bolotnikov) el 24 de noviembre de 2026, derivada de la cuantización GGUF de bartowski y del modelo original de inclusionAI. El modelo base destaca por su salto en tareas de automatización de flujos de trabajo y razonamiento sobre documentos profesionales: AutomationBench-AA pasa del 15,7% al 61%, y Terminal-Bench 4.0 del 0% al 27%. Obtiene una puntuación de 23 en el Artificial Analysis Intelligence Index v5.0.1.

La relevancia actual del modelo radica en su combinación de contexto largo (hasta 256K tokens), soporte multilingüe amplio (30 idiomas declarados) y licencia MIT, lo que facilita su adopción tanto en investigación como en producción comercial. La cuantización FP8 en formato GGUF permite desplegarlo en hardware más modesto que el modelo original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (35 capas KDA + 7 capas Gated MLA, ratio 5:1) |
| Parametros totales | 124B (127.920.654.544 según safetensors) |
| Parametros activos | 5,5B |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | FP8 (esta ficha); GGUF disponible en bartowski/Ling-3.2-air-GGUF |
| Idiomas soportados | zh, en, ru, vi, ja, hi, es, fr, de, pt, it, ar, ko, th, id, ms, bn, tr, pl, uk, nl, cs, sv, ro, el, he, fa, ur, kk, uz (30 idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF (FP8) |

Otros parámetros arquitectónicos: 2 capas densas, 512 expertos enrutados, 1 experto compartido, 8 expertos activados, 32 cabezas de atención, hidden size de 2560, tamaño intermedio de experto de 768, tamaño intermedio denso de 6144 y vocabulario de 157.184 tokens.

## Arquitectura y entrenamiento

Ling-3.2-air emplea una arquitectura híbrida que combina capas de atención lineal (KDA, probablemente Kernelized/Linear Delta Attention) con capas de atención Gated MLA (Multi-head Latent Attention) en una proporción 5:1: 35 capas KDA y 7 capas Gated MLA, más 2 capas densas. Esta mezcla busca reducir el coste computacional del contexto largo manteniendo la calidad de atención completa en puntos clave de la red. El componente MoE incorpora 512 expertos enrutados más un experto compartido, activando 8 expertos por token, lo que explica la relación entre los 124B parámetros totales y los 5,5B activos.

El modelo es multimodal nativo (etiqueta `bailing_moe_v3_vl`), lo que indica soporte de entrada de visión integrado en la arquitectura, no como adaptador externo. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Sí se documenta soporte de decodificación especulativa MTP (NEXTN) en la imagen de SGLang recomendada, lo que acelera la generación en despliegues Hopper y Blackwell. La cuantización FP8 de esta ficha se generó con imatrix (según las etiquetas), lo que suele mejorar la fidelidad de la cuantización respecto a métodos sin calibración.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento configurable (reasoning parser `ling3`).
- Razonamiento sobre documentos profesionales: análisis de datos cuantitativos y trabajo legal (evaluado en Harvey LAB-AA v1.1 y GDP.pdf).
- Automatización de flujos de trabajo (workflow automation) y tareas de terminal (Terminal-Bench 4.0).
- Capacidades multimodales de visión (arquitectura VL nativa).
- Soporte de tool calling / function calling (tool-call parser `ling3` integrado en la plantilla de chat).
- Soporte de agentes y razonamiento multi-paso.
- Multilingüe: 30 idiomas declarados, incluyendo español, inglés, chino, ruso, árabe, hindi, japonés, coreano y varios europeos.
- Decodificación especulativa MTP (NEXTN) para acelerar inferencia.
- Contexto largo de hasta 256K tokens.

## Casos de uso

- Análisis de documentos legales y contractuales: el modelo obtiene un 87,7% de criterios superados en Harvey LAB-AA v1.1, por lo que es adecuado para revisión de contratos, extracción de cláusulas y resumen de expedientes largos aprovechando su ventana de 256K tokens.
- Automatización de flujos de trabajo profesionales: con AutomationBench-AA al 61%, puede orquestar tareas multi-paso con tool calling en pipelines de back-office (gestión de tickets, generación de informes, validación de datos).
- Análisis de datos cuantitativos: la model card destaca su rendimiento en análisis cuantitativo, útil para generar informes financieros, interpretar tablas y series temporales a partir de documentos y hojas de cálculo.
- Agentes de terminal y DevOps: con un 27% de éxito en Terminal-Bench 4.0, puede emplearse en automatización de tareas de línea de comandos, diagnóstico de entornos y ejecución de scripts supervisada.
- Atención al cliente multilingüe: los 30 idiomas soportados y el contexto largo permiten conversaciones multi-turno con historial extenso en español, inglés, árabe o hindi sin truncar contexto.
- Procesamiento de documentos con visión: al ser multimodal nativo, puede extraer información de PDFs escaneados, facturas e imágenes junto con texto, integrándose en pipelines de digitalización.
- Plataformas de doblaje y localización: la propia organización publica el modelo en el marco de su plataforma de doblaje multilingüe (NOESIS/DHCF-FNO), por lo que encaja en tareas de traducción y adaptación de guiones con contexto largo.

## Benchmarks y rendimiento

Datos publicados en la model card (modelo base Ling-3.2-air, no necesariamente idénticos tras cuantización FP8):

| Benchmark | Ling-3.0-flash-VL (predecesor) | Ling-3.2-air |
|---|---|---|
| AutomationBench-AA | 15,7% | 61% |
| GDP.pdf (all-pass) | 8,4% | 16% |
| AA-Briefcase v1.1 (Elo) | 987 | 1340 (+353) |
| Terminal-Bench 4.0 | 0% | 27% |
| Artificial Analysis Intelligence Index v5.0.1 | no disponible | 23 |
| Harvey LAB-AA v1.1 (criterios superados) | no disponible | 87,7% |
| Harvey LAB-AA v1.1 (all-pass, antes de chequeo de alucinación) | no disponible | 8,3% |
| Harvey LAB-AA v1.1 (all-pass, tras chequeo de alucinación) | no disponible | 0,8% |

No se han publicado en la información disponible resultados de MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP8, los 124B parámetros ocupan aproximadamente 124 GB solo en pesos, más overhead de KV cache y activaciones; se recomienda un mínimo de 4 GPUs de 141 GB (H20-3e, H200) o nodos Blackwell (B300/GB300), según la receta oficial de SGLang.
- En GPUs de 80 GB (H100/H800), la receta indica escalar a `--tp 8` (8 GPUs).
- No cabe en GPUs de consumo (RTX 4090, 3090) en FP8; requeriría cuantizaciones GGUF de menor precisión (Q4/Q5, disponibles en bartowski/Ling-3.2-air-GGUF) y aún así superaría la VRAM de una sola tarjeta de consumo, siendo necesario offloading a RAM/CPU.
- Opciones de despliegue: SGLang (recomendado, con soporte day-0, MTP y parsers `ling3`), llama.cpp/Ollama para GGUF, y potencialmente vLLM/TGI (no confirmado en la información disponible).
- Latencia y throughput: no disponibles en la información proporcionada. La decodificación especulativa NEXTN y las optimizaciones de decode para Hopper están pensadas para mejorar el throughput en producción.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ling-3.2-air (esta ficha) | 124B / 5,5B | 256K | MIT | Multimodal nativo, MoE híbrido KDA+MLA |
| Ling-3.0-flash-VL | no disponible | no disponible | no disponible | Predecesor arquitectónico; peor en AutomationBench y Terminal-Bench |
| Alternativas de categoría MoE grande open-weight | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks ni especificaciones de modelos alternativos concretos en la información proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Riesgo de alucinación material: en Harvey LAB-AA v1.1, el all-pass cae del 8,3% al 0,8% tras el chequeo de alucinación, lo que indica que el modelo puede producir contenido plausible pero incorrecto en tareas legales de alta exigencia.
- El rendimiento en Terminal-Bench 4.0 es del 27%, lo que implica que falla en la mayoría de tareas de terminal; no debe usarse sin supervisión en automatización de shell.
- La cuantización FP8 puede degradar ligeramente la calidad respecto al modelo original en BF16; no se han publicado evaluaciones específicas de esta versión cuantizada.
- La model card no detalla sesgos conocidos, composición del dataset ni procesos de alineación (RLHF/DPO), lo que limita la evaluación de riesgos.
- Aunque la licencia es MIT (permisiva para uso comercial), conviene verificar las condiciones del modelo base inclusionAI/Ling-3.2-air y de la cuantización intermedia de bartowski.
- El contexto de 256K requiere hardware de gama alta; en configuraciones reducidas el contexto efectivo será menor.
- El repo ocupa 263,8 GB, lo que exige almacenamiento considerable para su descarga y despliegue.
- La fecha de creación (2026) y la ausencia de likes/downloads elevados sugieren una comunidad aún pequeña en torno a esta cuantización concreta.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/AMAImedia/Ling3.2-air-FP8-GGUF
- Modelo original: https://huggingface.co/inclusionAI/Ling-3.2-air
- Cuantización GGUF de referencia: https://huggingface.co/bartowski/Ling-3.2-air-GGUF
- Modelo predecesor: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- ModelScope: https://www.modelscope.cn/models/inclusionAI/Ling-3.2-air
- Hugging Face de inclusionAI: https://huggingface.co/inclusionAI
- Organización AMAImedia: https://AMAImedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/djbionicl
