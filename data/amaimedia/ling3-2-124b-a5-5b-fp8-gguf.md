# AMAImedia/Ling3.2-124B-A5.5B-FP8-GGUF

## Resumen

Ling3.2-124B-A5.5B-FP8-GGUF es una cuantización en GGUF con precisión FP8 del modelo Ling-3.2-air, publicada por AMAImedia sobre el trabajo original de inclusionAI. Ling-3.2-air es un modelo de lenguaje de arquitectura híbrida lineal-MoE (Hybrid-linear MoE) con 124.000 millones de parámetros totales y 5.500 millones activos por token, orientado a generación de texto, razonamiento y automatización de flujos de trabajo sobre documentos profesionales.

El modelo original se presenta como una evolución de Ling-3.0-flash-VL, con mejoras notables en tareas de automatización y razonamiento documental: AutomationBench-AA pasa del 15,7 % al 61 %, AA-Briefcase v1.1 sube de 987 a 1340 Elo y Terminal-Bench 4.0 pasa del 0 % al 27 %. La versión publicada por AMAImedia es una redistribución cuantizada en FP8 con ficheros GGUF e imatrix, pensada para despliegue local y en servidores de inferencia compatibles con llama.cpp y SGLang.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 124B con solo 5,5B de parámetros activos en hardware de gama alta, manteniendo un contexto nativo de 256K tokens y soporte multilingüe en 30 idiomas, bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (35 capas KDA + 7 capas Gated MLA, ratio 5:1) |
| Parametros totales | 124B |
| Parametros activos | 5.5B (8 expertos enrutados de 512 + 1 experto compartido) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | FP8 (esta publicacion); GGUF con imatrix; el repo base ofrece cuantizaciones GGUF adicionales |
| Idiomas soportados | 30 idiomas: zh, en, ru, vi, ja, hi, es, fr, de, pt, it, ar, ko, th, id, ms, bn, tr, pl, uk, nl, cs, sv, ro, el, he, fa, ur, kk, uz |
| Licencia | MIT |
| Formato de pesos | safetensors y GGUF |
| Capas densas | 2 |
| Cabezas de atencion | 32 |
| Hidden size | 2560 |
| Tamano intermedio de experto | 768 |
| Tamano intermedio denso | 6144 |
| Vocabulario | 157.184 tokens |
| Tamano del repositorio | 263,8 GB |
| Libreria | transformers (custom_code, bailing_moe_v3_vl) |

## Arquitectura y entrenamiento

Ling-3.2-air emplea una arquitectura híbrida que combina 35 capas KDA (atención lineal) con 7 capas Gated MLA (Multi-head Latent Attention con compuerta), en proporción 5:1, más 2 capas densas. El componente MoE consta de 512 expertos enrutados, 1 experto compartido y 8 expertos activados por token, lo que da lugar a 5,5B de parámetros activos sobre un total de 124B. El vocabulario es de 157.184 tokens y el hidden size de 2560. Esta configuración híbrida busca reducir el coste computacional de la atención en contextos largos (hasta 256K tokens) manteniendo capacidad de razonamiento.

El modelo comparte arquitectura multimodal nativa con Ling-3.0-flash-VL, según la model card. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí se menciona soporte de decodificación especulativa MTP (NEXTN) en la imagen de SGLang recomendada, con optimizaciones de decodificación para GPUs Hopper y Blackwell. La model card indica que los parsers de razonamiento y de tool calling se resuelven automáticamente al identificador `ling3` desde la plantilla de chat.

La publicación de AMAImedia es una cuantización FP8 con GGUF e imatrix derivada de bartowski/Ling-3.2-air-GGUF, orientada a despliegue local y servidores de inferencia.

## Capacidades

- Generación de texto en 30 idiomas, incluyendo español, inglés, chino, ruso, japonés, árabe y coreano.
- Razonamiento de varios pasos y modo de razonamiento (etiquetas think) gestionado mediante parser automático.
- Automatización de flujos de trabajo sobre documentos profesionales (AutomationBench-AA: 61 %).
- Razonamiento sobre documentos legales y financieros (Harvey LAB-AA v1.1: 87,7 % de criterios superados).
- Análisis cuantitativo de datos y trabajo con ficheros PDF complejos (GDP.pdf all-pass: 16 %).
- Tareas en terminal y entornos de línea de comandos (Terminal-Bench 4.0: 27 %).
- Soporte de tool calling / function calling con parser automático.
- Capacidad multimodal nativa heredada de la arquitectura de Ling-3.0-flash-VL (la model card menciona arquitectura multimodal nativa, aunque la ficha de esta cuantización se etiqueta como text-generation).
- Contexto largo de hasta 256K tokens para conversaciones multi-turno y documentos extensos.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 256K tokens, suficiente para mantener el historial completo de una sesión prolongada y consultar documentación de producto sin truncar.
- Automatización de flujos documentales: con una puntuación de 61 % en AutomationBench-AA y 16 % de all-pass en GDP.pdf, es adecuado para pipelines que extraen, validan y transforman información de PDFs y documentos profesionales.
- Asistente legal y financiero: el 87,7 % de criterios superados en Harvey LAB-AA v1.1 lo hace utilizable como apoyo en revisión de contratos y análisis de informes, siempre con verificación humana por la tasa de alucinación documentada.
- Agentes de terminal y DevOps: el 27 % de éxito en Terminal-Bench 4.0 permite integrarlo en agentes que ejecutan comandos, interpretan salidas y encadenan pasos en entornos de CI/CD.
- Generación de código asistida: el soporte de tool calling y el modo de razonamiento permiten integrarlo en asistentes de programación que consultan herramientas externas y razonan sobre el resultado.
- Despliegue multilingüe en producción: con 30 idiomas soportados y licencia MIT, es viable para servicios de atención y generación de contenido en mercados con múltiples idiomas sin restricciones comerciales.
- Análisis de datos cuantitativo: la model card destaca su rendimiento en análisis cuantitativo, por lo que puede emplearse para resumir series, interpretar tablas y generar informes numéricos.

## Benchmarks y rendimiento

| Benchmark | Ling-3.2-air | Referencia (versión anterior) |
|---|---|---|
| AutomationBench-AA | 61 % | 15,7 % |
| GDP.pdf (all-pass) | 16 % | 8,4 % |
| AA-Briefcase v1.1 (Elo) | 1340 | 987 (+353) |
| Terminal-Bench 4.0 | 27 % | 0 % |
| Artificial Analysis Intelligence Index v5.0.1 | 23 | no disponible |
| Harvey LAB-AA v1.1 (criterios superados) | 87,7 % | no disponible |
| Harvey LAB-AA v1.1 (all-pass antes de control de alucinación) | 8,3 % | no disponible |
| Harvey LAB-AA v1.1 (all-pass tras control de alucinación) | 0,8 % | no disponible |

No se han publicado en la información disponible resultados de benchmarks clásicos como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 263,8 GB en FP8/GGUF; con cuantizaciones GGUF más agresivas del repo base (bartowski/Ling-3.2-air-GGUF) el requisito baja, pero no se dispone de cifras exactas por variante en la información proporcionada.
- GPU recomendadas: la receta oficial de SGLang indica 4× GPUs de clase 141 GB (H20-3e / H200) o nodos Blackwell de 4 GPUs (B300 / GB300) para contexto de 256K. En GPUs de 80 GB (H100 / H800) se recomienda escalar a `--tp 8`.
- Cabe en GPU consumer: no con la configuración FP8 completa; sería necesario recurrir a cuantizaciones GGUF de menor precisión del repo base, cuyo requisito exacto no está disponible.
- Opciones de despliegue: SGLang (recomendado, imagen `lmsysorg/sglang:dev-Ling-3.0-flash-VL` con soporte day-0, decodificación especulativa NEXTN y optimizaciones Hopper), llama.cpp y Ollama mediante los ficheros GGUF, y transformers con `trust_remote_code`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.2-air (esta ficha, cuantización AMAImedia) | 124B totales / 5,5B activos | 256K | MIT | Hugging Face (GGUF FP8) |
| Ling-3.0-flash-VL | no disponible | no disponible | no disponible | Hugging Face (inclusionAI) |
| bartowski/Ling-3.2-air-GGUF | 124B totales / 5,5B activos | 256K | MIT | Hugging Face (GGUF) |

No se dispone en la información proporcionada de datos suficientes para comparar con modelos de otros autores de la misma categoría (MoE de ~100B con ~5B activos).

## Limitaciones y advertencias

- Riesgo de alucinación documentado: en Harvey LAB-AA v1.1 el all-pass cae del 8,3 % al 0,8 % tras aplicar el control de alucinación de material, lo que indica una tasa alta de invención de contenido en tareas legales.
- Sesgos conocidos: no se detallan en la información disponible.
- Limitaciones de idioma: aunque se declaran 30 idiomas, no se aportan métricas por idioma; el rendimiento en idiomas distintos del chino e inglés puede ser inferior.
- Restricciones de licencia: licencia MIT, sin restricciones conocidas para uso comercial.
- Caveat de producción: esta publicación es una cuantización de terceros (AMAImedia) sobre el GGUF de bartowski; conviene validar la fidelidad respecto al modelo original antes de desplegar en producción.
- La model card de esta cuantización incluye avisos y llamadas a donaciones del autor de la cuantización; no afectan al uso del modelo pero deben tenerse en cuenta al citar la fuente.
- El contexto de 256K requiere hardware de clase H200/B300 con 4 GPUs; en configuraciones menores habrá que reducir la longitud de contexto.
- No se han publicado datos de entrenamiento ni de ajuste (RLHF/DPO), lo que limita la evaluación de riesgos de alineación.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/AMAImedia/Ling3.2-124B-A5.5B-FP8-GGUF
- Modelo original: https://huggingface.co/inclusionAI/Ling-3.2-air
- GGUF base: https://huggingface.co/bartowski/Ling-3.2-air-GGUF
- ModelScope: https://www.modelscope.cn/models/inclusionAI/Ling-3.2-air
- Organización inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- Ling-3.0-flash-VL: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- Perfil del autor de la cuantización en X: https://x.com/AMAImediacom
- LinkedIn del autor: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram del autor: https://t.me/djbionicl
