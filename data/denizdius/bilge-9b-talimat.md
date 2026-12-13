# DenizDius/Bilge-9B-Talimat

## Resumen

Bilge-9B-Talimat es un ajuste fino por supervisión (SFT) del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM, y adaptado por el usuario independiente DenizDius. Se trata de un modelo de lenguaje de 9.031 millones de parámetros orientado a conversación e instrucciones, con el turco como idioma prioritario y el inglés como secundario. La model card subraya explícitamente que se trata de un trabajo comunitario no oficial, no respaldado ni probado por TÜBİTAK.

El modelo parte de la arquitectura Qwen3 del modelo base y aplica un ajuste fino sobre una mezcla de conjuntos de datos turcos (instrucciones, chat, matemáticas, razonamiento y comprensión lectora) combinada con datasets generales en inglés como Tulu-3 y SmolTalk2. El resultado es un modelo conversacional con formato ChatML, pensado para sustituir el comportamiento de completación del modelo base por respuestas de chat coherentes y con mucho menor índice de repetición.

Su relevancia actual radica en que cubre un hueco poco poblado: modelos de ~9B con calidad conversacional específicamente en turco, comparado contra otros ajustes finos de la misma base (KTS, Tigin, Mert). La model card publica una batería de benchmarks en turco e inglés que sitúan al modelo en cabeza en varias pruebas de comprensión e instrucciones, aunque por detrás en otras.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3, según tags) |
| Parámetros totales | 9.031.693.312 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 8.192 tokens (configuración recomendada en vLLM); entrenado con secuencias de 4.096 tokens |
| Tipos de cuantización | bf16 nativo; GGUF en preparación (repo separado Bilge-9B-Talimat-GGUF) |
| Idiomas soportados | Turco (prioritario), inglés |
| Licencia | bilge-community-1.0 (licencia "other", enlace a bilge.gov.tr/license) |
| Formato de pesos | safetensors; GGUF en preparación |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del checkpoint Bilge-9B-base, que a su vez se apoya en la arquitectura Qwen3 según los tags del repositorio. No se documenta en la información disponible si hubo fases de RLHF o DPO posteriores al SFT; la model card solo menciona entrenamiento supervisado sobre todos los parámetros del modelo base ("tüm parametreleri ... denetimli ince ayardan geçirilmiştir"), lo que sugiere un ajuste completo y no LoRA.

La mezcla de datos combina corpus turcos específicos (Turkce-Atlas-Instruct, Marul-SFT-TR, turkish-chat-sft-v4, turkish-chat-max-25k, Turkish-SFT-Dataset-v1.0, Turkish-CoT-Instruct-Dataset, turkish-math-186k, turkish-general-reasoning-28k, preguntas de examen universitario, TQuAD2, gsm8k-tr) con datasets generales en inglés (openai/gsm8k, MetaMathQA, tulu-3-sft-mixture, smoltalk2). Las secuencias de entrenamiento fueron de 4.096 tokens; no se documenta el número total de tokens vistos ni la composición porcentual exacta. El formato de chat es ChatML y la plantilla viene incluida en el repositorio. Los ajustes de generación recomendados son temperatura 0,6, top_p 0,9 y repetition_penalty 1,0.

## Capacidades

- Generación de texto conversacional multi-turno en turco e inglés, con formato ChatML.
- Instrucciones y seguimiento de restricciones (IFEval en inglés: 45,9 % estricto a nivel de prompt, 60,2 % flexible a nivel de instrucción).
- Razonamiento y conocimiento general en turco (TurkishMMLU 39,7 %, ARC-TR 70,5 %).
- Comprensión lectora en turco (TQuAD2 incluido en el entrenamiento; Belebele turco 76,7 %, INCLUDE turco 54,9 %).
- Matemáticas básicas y razonamiento aritmético (GSM8K inglés sin ejemplos 64,7 %, GSM8K-TR 56,5 %).
- Reducción drástica de bucles de repetición: del 68,1 % en el base al 0,5 % en este ajuste, y respuestas bien terminadas en el 99,6 % de los casos.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Asistente conversacional en turco para atención al cliente: el modelo mantiene diálogos multi-turno con contexto de hasta 8.192 tokens y un formato ChatML estable, adecuado para integrarse en un backend con vLLM y API compatible con OpenAI.
- Generación de contenido y resúmenes en turco: su buen rendimiento en Belebele e INCLUDE (comprensión lectora y conocimiento cultural) lo hace útil para tareas de resumen y respuesta sobre documentos turcos.
- Tutoría educativa en turco: entrenado con preguntas de examen universitario turco (yeniguno/turkish-university-entrance-exam-questions) y con TurkishMMLU como referencia, puede apoyar la resolución guiada de preguntas tipo test y explicaciones.
- Razonamiento matemático básico en turco e inglés: con GSM8K-TR al 56,5 % y GSM8K inglés al 64,7 % sin ejemplos, sirve para asistentes de problemas aritméticos de nivel escolar, no para matemáticas avanzadas.
- Chatbot de soporte en inglés con instrucciones estrictas: el 45,9 % en IFEval estricto permite usarlo en flujos donde se requiere cumplir restricciones de formato, aunque conviene validar la salida.
- Prototipado e investigación en PLN turco: al ser un ajuste fino abierto con benchmarks reproducibles (vLLM 0.28.0, bf16), es útil como línea base para comparar futuros ajustes sobre Bilge-9B.
- Despliegue en infraestructura propia sin dependencia de APIs externas: al publicarse pesos safetensors y estar previsto GGUF, permite inferencia local con vLLM o llama.cpp.

## Benchmarks y rendimiento

Puntuaciones en porcentaje, media de 10 ejecuciones ± desviación típica en las filas generativas. Medido con vLLM 0.28.0 en bf16.

| Benchmark | Bilge-9B-base | Bilge-9B-Talimat | KTS | Tigin | Mert |
|---|---|---|---|---|---|
| ARC-TR | 9,2 ± 0,7 | 70,5 ± 0,8 | 70,2 ± 1,1 | 47,8 ± 1,0 | 58,7 ± 1,0 |
| HellaSwag-TR | 40,1 ± 1,1 | 68,0 ± 1,3 | 69,6 ± 1,2 | 65,1 ± 0,9 | 68,5 ± 0,9 |
| PIQA-TR | 4,6 ± 0,4 | 71,0 ± 0,7 | 73,8 ± 0,7 | 73,0 ± 0,8 | 72,2 ± 0,9 |
| TurkishMMLU | 18,5 ± 1,4 | 39,7 ± 0,9 | 35,6 ± 1,1 | 12,6 ± 0,8 | 20,1 ± 0,6 |
| Belebele (turco) | 57,2 ± 0,7 | 76,7 ± 0,9 | 74,1 ± 0,7 | 64,5 ± 0,7 | 60,4 ± 1,0 |
| INCLUDE (turco) | 39,7 ± 1,6 | 54,9 ± 0,5 | 51,9 ± 1,4 | 42,4 ± 0,8 | 41,5 ± 1,1 |
| TokSuite (turco) | 38,2 ± 1,2 | 85,1 ± 0,8 | 87,2 ± 0,7 | 81,3 ± 1,1 | 72,2 ± 1,4 |
| Global PIQA (turco) | 10,9 ± 2,3 | 81,2 ± 2,7 | 81,5 ± 2,7 | 80,3 ± 2,5 | 84,4 ± 2,0 |
| MMLU (inglés, 1 de cada 3 preguntas) | 8,3 ± 0,4 | 50,7 ± 0,4 | 51,3 ± 0,2 | 51,9 ± 0,5 | 51,0 ± 0,5 |
| GSM8K-TR, chat, sin ejemplos | 47,5 ± 1,9 | 56,5 ± 1,1 | 61,3 ± 1,0 | 65,6 ± 0,7 | 63,6 ± 1,1 |
| GSM8K (inglés), chat, sin ejemplos | 35,4 ± 1,5 | 64,7 ± 0,9 | 62,2 ± 0,9 | 59,9 ± 1,5 | 59,7 ± 1,6 |
| GSM8K-TR, 4 ejemplos | 57,4 ± 2,4 | 58,7 ± 1,6 | 58,5 ± 2,5 | 54,6 ± 2,4 | 58,9 ± 2,6 |
| GSM8K (inglés), 4 ejemplos | 48,5 ± 2,8 | 52,1 ± 2,4 | 51,5 ± 2,1 | 46,9 ± 3,2 | 52,6 ± 3,3 |
| IFEval (inglés), estricto a nivel de prompt | 21,5 ± 1,7 | 45,9 ± 1,2 | 29,2 ± 1,7 | 27,9 ± 0,9 | 36,5 ± 0,9 |
| IFEval (inglés), flexible a nivel de instrucción | 37,1 ± 1,8 | 60,2 ± 1,3 | 42,3 ± 1,3 | 42,1 ± 1,4 | 49,6 ± 1,0 |
| Respuestas con bucle de repetición ↓ | 68,1 ± 2,7 | 0,5 ± 0,9 | 0,7 ± 0,9 | 0,4 ± 0,8 | 0,4 ± 0,6 |
| Respuestas bien terminadas | 23,8 ± 4,3 | 99,6 ± 0,6 | 99,0 ± 1,0 | 99,6 ± 0,8 | 84,6 ± 3,0 |

La propia model card reconoce que Talimat es el mejor en TurkishMMLU, Belebele, INCLUDE e IFEval, pero queda por detrás de los otros tres ajustes en GSM8K-TR conversacional, PIQA-TR y TokSuite. También indica que en log-probabilidad de HellaSwag-TR y probabilidad de texto de Wikipedia es ligeramente peor que el modelo base.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 18 GB solo para pesos, más overhead de KV cache; en la práctica se recomienda al menos 24 GB para inferencia con contexto moderado.
- VRAM estimada en cuantización de 8 bits: aproximadamente 9-10 GB de pesos, viable en GPUs consumer de 12-16 GB.
- VRAM estimada en cuantización de 4 bits (GGUF Q4): aproximadamente 5-6 GB de pesos, viable en GPUs consumer de 8 GB (RTX 3060 Ti, RTX 4060, etc.), aunque con contexto limitado.
- GPUs recomendadas: A100 40/80 GB o H100 para despliegue en producción con contexto completo; RTX 4090 (24 GB) para bf16 en una sola GPU; RTX 3090 también válida.
- Consumer GPU: sí, en bf16 cabe en RTX 4090/3090; en cuantización 4-8 bits cabe en GPUs de 8-16 GB.
- Opciones de despliegue: vLLM (comando documentado en la model card), Transformers >= 5 con `dtype="bfloat16"` y `device_map="auto"`, llama.cpp/Ollama cuando esté disponible el GGUF (anunciado como "en preparación").
- Latencia y throughput: no se publican cifras concretas de latencia ni tokens por segundo en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Bilge-9B-Talimat | 9,03B | 8.192 tokens (recomendado) | bilge-community-1.0 | Hugging Face (safetensors), GGUF en preparación | Mejor en TurkishMMLU, Belebele, INCLUDE e IFEval del grupo |
| KTS-Bilge-9B-Sohbet | no disponible | no disponible | no disponible | Hugging Face | Mejor en PIQA-TR y TokSuite; similar en ARC-TR |
| Tigin-9B-Instruct | no disponible | no disponible | no disponible | Hugging Face | Mejor en GSM8K-TR conversacional; peor en TurkishMMLU |
| Mert-Bilge-9B-Instruct-TR | no disponible | no disponible | no disponible | Hugging Face | Mejor en Global PIQA turco; peor en TurkishMMLU del grupo |

Los tres comparadores son ajustes finos sobre la misma base Bilge-9B y comparten la limitación de que sus fichas técnicas no están detalladas en la información disponible.

## Limitaciones y advertencias

- Modelo comunitario no oficial: la model card indica expresamente que no es una versión oficial de TÜBİTAK ni de TÜBİTAK BİLGEM, y que no ha sido aprobado, probado ni respaldado por esas instituciones.
- Licencia "bilge-community-1.0": es una licencia personalizada (no OSI estándar) enlazada a bilge.gov.tr/license; conviene revisar sus términos antes de cualquier uso comercial, ya que no se detallan en la información disponible.
- Riesgo de alucinación: como todo LLM de 9B, puede generar información falsa; no se documentan mecanismos de mitigación específicos.
- Rendimiento matemático limitado en turco: GSM8K-TR sin ejemplos está por debajo de los otros tres ajustes comparados (56,5 % frente a 61-65 %), lo que desaconseja su uso como solver matemático principal en turco.
- Contexto efectivo de 4.096 tokens en entrenamiento: aunque vLLM se configure a 8.192, la model card advierte que no se midió el comportamiento en conversaciones más largas, por lo que la calidad más allá de 4.096 tokens no está garantizada.
- Idiomas: aunque declara inglés, los benchmarks en inglés muestran un rendimiento moderado (MMLU 50,7 % en un subconjunto de un tercio de preguntas); no es un modelo multilingüe generalista.
- Sesgos: no se documenta ninguna evaluación de sesgos, toxicidad o seguridad en la información disponible.
- Sin datos de tool calling ni agentes: no se debe asumir soporte de function calling en producción sin validación previa.
- GGUF aún no publicado: el despliegue en CPU o GPUs de gama baja queda pendiente de la disponibilidad del repositorio GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenizDius/Bilge-9B-Talimat
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- GGUF (en preparación): https://huggingface.co/DenizDius/Bilge-9B-Talimat-GGUF
- Repositorio de código y evaluación: https://github.com/Denizdius/bilge-9b-talimat
- Licencia Bilge: https://bilge.gov.tr/license
- Comparador KTS: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet
- Comparador Tigin: https://huggingface.co/OrkhonAI/Tigin-9B-Instruct
- Comparador Mert: https://huggingface.co/merterbak/Mert-Bilge-9B-Instruct-TR
