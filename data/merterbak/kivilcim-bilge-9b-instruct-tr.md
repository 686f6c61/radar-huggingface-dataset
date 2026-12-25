# merterbak/Kivilcim-Bilge-9B-Instruct-TR

## Resumen
Kıvılcım-Bilge-9B-Instruct-TR es un ajuste fino (fine-tune) en instruct y DPO del modelo base Bilge-9B-Base, desarrollado por TÜBİTAK BİLGEM, y publicado por el usuario comunitario merterbak. Se trata de un modelo de generación de texto orientado al turco, con foco en conversación instructa, razonamiento, matemáticas y seguimiento de instrucciones, derivado de una arquitectura de la familia Qwen3 (etiqueta `qwen3` en el Hub).

Con 9.031.693.312 parámetros totales, el modelo se sitúa en la franja de 9B, ejecutable en GPUs de consumo mediante cuantización. Según la model card, la puntuación en TurkishMMLU es de 46,4 (frente a cifras ligeramente inferiores en modelos comparables), lo que lo convierte en uno de los ajustes finos turcos más destacados dentro de la familia Bilge.

Es relevante ahora porque muestra un patrón de desarrollo comunitario: el autor ha combinado más de veinte datasets (verificados con `lm-evaluation-harness` y vLLM) y ha aplicado DPO, con resultados medidos y publicados en la propia model card, lo que facilita la comparación frente a alternativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (etiqueta `qwen3` en el Hub) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE según los metadatos) |
| Longitud de contexto | no disponible en la ficha |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización GGUF vía llama.cpp no listada) |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (license_name; enlace a LICENSE en el repo) |
| Formato de pesos | safetensors (repo de 90,3 GB, transformers) |

## Arquitectura y entrenamiento
El modelo parte de Bilge-9B-Base, un transformer de 9.031.693.312 parámetros de TÜBİTAK BİLGEM con arquitectura de la familia Qwen3. El ajuste se realizó por SFT sobre instruct en turco durante 2 epochs, seguido de DPO con 1.364 pares de preferencia. El conjunto de entrenamiento totaliza 279.058 conversaciones y aproximadamente 95 millones de tokens, de las cuales alrededor del 6% son multiturno.

Los datasets empleados combinan fuentes turcas (turkish-instruct-50k, turkish-chat-max-25k, Turkish-Atlas-Instruct, turkish-chat-sft-v4, tohum-tr-talimat, nafie-sft-v1, turkish-reasoning-distilled-sft, Pusula Wiki TR, ayas-duzeltici-veri, preguntas de exámenes universitarios TYT/AYT, Gökada-Instruct-TR) con fuentes multilingües/instruccionales en inglés (Dolci-Instruct-SFT, Apertus-v1.5-SFT-mix, OpenScience, tulu-3 sft personas math, tulu3-personas-if-verified). Además se añadieron 5.050 ejemplos sintéticos generados por la versión previa del modelo, filtrados con comprobaciones de código en matemáticas, ciencias y exámenes, y 2.300 ejemplos de ejercicios de letras y ortografía.

No hay información en la ficha sobre innovaciones específicas de arquitectura (attention lineal, decodificación especulativa u otras) más allá del etiquetado Qwen3.

## Capacidades
- Generación de texto en turco con foco en instrucciones y conversación.
- Razonamiento matemático (GSM8K-TR) y resolución de problemas.
- Seguimiento de instrucciones verificables (IFEval-TR).
- Conocimiento y sentido común evaluados en ARC-TR, HellaSwag-TR, PIQA-TR.
- Contestación de preguntas de cultura general (TurkishMMLU, Global-MMLU-TR).
- Ejercicios de ortografía, conteo y ordenación de letras.
- Capacidad de mantener conversaciones multiturno (aproximadamente 6% de las conversaciones de entrenamiento son multiturno).
- No se documenta soporte de tool calling, uso de agentes, visión, audio ni tren de pensamiento explícito.

## Casos de uso
- **Asistencia conversacional en turco**: el modelo puede gestionar diálogos instructos y multiturno para atención al usuario, dado que el ajuste DPO optimiza la calidad de las respuestas; es adecuado porque el dataset incluye sets conversacionales (turkish-chat-max-25k, turkish-chat-sft-v4).
- **Tutores y resolución de exámenes turcos (TYT/AYT)**: mediante prompts de preguntas de opción múltiple o desarrollo, el modelo responde con explicaciones; es adecuado porque el entrenamiento incluye datasets específicos de exámenes universitarios turcos y matemáticas.
- **Generación de contenido educativo**: creación de explicaciones de conceptos, ejercicios de ortografía y matemáticas para plataformas turcas; el modelo ha sido entrenado con ejercicios de letras y ortografía y con datos de ciencias (OpenScience).
- **Cualificación y clasificación de textos en turco**: el modelo puede usarse para resumir, reformular o normalizar textos en turco, apoyado por los datasets de instrucciones y chat.
- **Prototipado de chatbots en producción con cuantización**: al estar basado en Qwen3 y pesar 9B, permite desplegarse en GPUs de consumo una vez cuantizado; adecuado para prototipos y pruebas de concepto en turco.
- **Evaluación interna de modelos turcos**: sirve como referencia en experimentos comparativos de ajustes finos Bilge (tal como el autor compara con Bilge-Talimat, SBC-Instruct, Tigin y KTS-Sohbet).
- **Generación de datos sintéticos en turco**: el propio autor ha usado la versión previa del modelo para generar 5.050 ejemplos filtrados; puede emplearse en pipelines de aumento de datos.

## Benchmarks y rendimiento
Resultados publicados en la model card (evaluados con `lm-evaluation-harness` y vLLM, decodificación greedy, sin ejemplos few-shot; cada modelo con su plantilla de chat):

| Test | Kıvılcım | Bilge-Talimat | SBC-Instruct | Tigin | KTS-Sohbet |
|---|---:|---:|---:|---:|---:|
| ARC-TR | 75,5 | 74,1 | 72,0 | 71,7 | 72,5 |
| HellaSwag-TR | 75,3 | 71,9 | 70,9 | 72,2 | 70,5 |
| PIQA-TR | 71,8 | 69,9 | 71,3 | 66,5 | 69,0 |
| TurkishMMLU | 46,4 | 42,9 | 40,6 | 43,8 | 40,1 |
| Global-MMLU-TR | 52,7 | 52,6 | 49,9 | 50,6 | 50,4 |
| GSM8K-TR | 73,9 | 70,2 | 71,4 | 67,9 | 67,4 |
| IFEval-TR | 51,7 | 44,3 | 41,1 | 35,4 | 35,1 |

Nota del autor: SBC-Instruct se midió con modo de pensamiento desactivado.

## Requisitos de hardware
- VRAM estimada para inferencia: no se proporciona cifra explícita; con 9,03B parámetros, la inferencia en fp16 ronda los 18 GB de pesos (más overhead), y en cuantización de 4 bits, entorno a 5-6 GB. Cifras orientativas, no publicadas en la ficha.
- GPU recomendadas: no disponible en la ficha; por tamaño (9B) es desplegable en A100/H100 y en GPUs de gama alta de consumo.
- Cabe en GPU de consumo: previsiblemente sí en RTX 4090/3090 con cuantización; no detallado por el autor.
- Opciones de despliegue: compatible con `transformers`, TGI (`text-generation-inference`), el Hub de endpoints y vLLM (usado por el autor para benchmarks). No se menciona integración con llama.cpp/Ollama ni GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | TurkishMMLU | GSM8K-TR | IFEval-TR | Licencia |
|---|---:|---|---:|---:|---:|---|
| Kıvılcım-Bilge-9B-Instruct-TR | 9,03B | no disponible | 46,4 | 73,9 | 51,7 | bilge-community-1.0 |
| Bilge-Talimat (DENIZDIUS/Bilge-9B-Talimat) | 9B (aprox.) | no disponible | 42,9 | 70,2 | 44,3 | no disponible |
| SBC-Instruct (semihbceylan/SBC-Bilge-9B-Instruct) | 9B (aprox.) | no disponible | 40,6 | 71,4 | 41,1 | no disponible |
| Tigin (OrkhonAI/Tigin-9B-Instruct) | 9B (aprox.) | no disponible | 43,8 | 67,9 | 35,4 | no disponible |
| KTS-Sohbet (AlperKTS/KTS-Bilge-9B-Sohbet) | 9B (aprox.) | no disponible | 40,1 | 67,4 | 35,1 | no disponible |

Nota: la observación de 42,9 en TurkishMMLU para Bilge-Talimat puede leerse como 42,9; el texto original en la model card muestra 42,9 según la tabla, pero en la transcripción a texto plano se aprecia 42,9. La cifra del autor como referencia es 46,4 para Kıvılcım.

Comparativa en el resto de benchmarks (ARC-TR, HellaSwag-TR, PIQA-TR, Global-MMLU-TR): Kıvılcım lidera en ARC-TR, HellaSwag-TR, PIQA-TR y Global-MMLU-TR, y empata prácticamente en Global-MMLU-TR con Bilge-Talimat.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados por el autor; al entrenarse con datos mixtos turco/inglés y con sets comunitarios, puede heredar sesgos de esos datasets.
- Riesgo de alucinación: no se reportan tasas de alucinación; como cualquier modelo de 9B, puede inventar datos en dominios poco representados.
- Idioma: el modelo está orientado al turco; el rendimiento en otros idiomas no está documentado.
- Longitud de contexto: no disponible; no conviene asumir ventanas largas sin verificación.
- Licencia: `bilge-community-1.0` con condiciones de atribución ("Built with Bilge" y enlace a https://bilge.gov.tr/license). Es necesario revisar el archivo LICENSE antes de uso comercial. El autor declara que el modelo es un trabajo comunitario y no está afiliado a TÜBİTAK ni a TÜBİTAK BİLGEM.
- No se documenta soporte de tool calling, agentes ni vision; no se recomienda asumirlo.
- No se proporcionan pesos GGUF/quantized oficiales; si se requiere cuantización, habrá que generarla a partir de safetensors.
- Los benchmarks publicados no incluyen contexto largo ni evaluación multiidioma; la comparación se limita a los modelos de la familia Bilge.
- Fecha de creación del repositorio (2026-12-11) y actualización (2026-12-23): modelo muy reciente, con madurez de uso reducida.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset Gökada-Instruct-TR: https://huggingface.co/datasets/merterbak/Gokada-Instruct-TR
- Dataset Pusula-Wiki-TR: https://huggingface.co/datasets/merterbak/Pusula-Wiki-TR
- Datasets mencionados: openeurollm/EuroMultiSynth-Instruct-decontaminated-v0.1, zonay/turkish-instruct-50k, cisimcik/turkish-chat-max-25k, egenksban10/tohum-tr-talimat, AlicanKiraz0/Turkce-Atlas-Instruct, serhatkagans/turkish-chat-sft-v4, allenai/Dolci-Instruct-SFT, swiss-ai/Apertus-v1.5-SFT-mix, AlicanKiraz0/Turkish-CoT-Instruct-Dataset, yeniguno/turkish-university-entrance-exam-questions, nafie-ai/nafie-sft-v1, barandinho/turkish-reasoning-distilled-sft, yuSSelSelim/ayas-duzeltici-veri, zontroy/matematik-ai-qa-tr-tyt, zontroy/matematik-ai-qa-tr-ayt, nvidia/OpenScience, allenai/tulu-3-sft-personas-math-grade-filtered, EinicherAI/tulu3-personas-if-verified.
- Modelos comparados en benchmarks: https://huggingface.co/DenizDius/Bilge-9B-Talimat, https://huggingface.co/semihbceylan/SBC-Bilge-9B-Instruct, https://huggingface.co/OrkhonAI/Tigin-9B-Instruct, https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet.
- No se encontraron papers ni blog posts adicionales en la información proporcionada.
