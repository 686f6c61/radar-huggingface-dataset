# merterbak/Mert-Bilge-9B-Instruct-TR

## Resumen

Mert-Bilge-9B-Instruct-TR (publicado internamente como Kıvılcım-Bilge-9B-Instruct-TR) es un ajuste fino de tipo instruct sobre el modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM, elaborado por el usuario de Hugging Face merterbak como iniciativa comunitaria independiente. El entrenamiento combina una fase de supervisión sobre 279.058 conversaciones (unos 95 millones de tokens) y una posterior fase de optimización directa de preferencias (DPO) con 1.364 pares de preferencias.

El objetivo es disponer de un modelo de chat conversacional de 9.031.693.312 parámetros (aproximadamente 9B) especializado en turco, con soporte de instrucciones, razonamiento de cadena de pensamiento y matemáticas escolares en el contexto del sistema de examen turco (TYT/AYT). La arquitectura es de tipo transformer con soporte en la familia Qwen3 según las etiquetas del Hub, aunque la model card no detalla explícitamente la configuración interna; la longitud de contexto y el número de parámetros activos no se explicitan en la información disponible.

Su relevancia actual radica en que es uno de los pocos modelos instructivos de 9B entrenados casi exclusivamente en turco y con evaluación pública frente a modelos comparables de la misma familia base (Bilge-Talimat, SBC-Instruct, Tigin y KTS-Sohbet), lo que facilita la comparación directa. El modelo está publicado con licencia comunitaria Bilge Community 1.0 derivada de la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3 segun etiquetas del Hub; configuracion interna no disponible) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones publicadas; el repo contiene safetensors) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (licencia comunitaria derivada de Bilge) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base y se somete a ajuste fino instructivo con un conjunto agregado de 279.058 conversaciones que suman aproximadamente 95 millones de tokens, con un 6 % de conversaciones multiturno. La composicion incluye datasets publicos en turco (turkish-instruct-50k, turkish-chat-max-25k, Turkce-Atlas-Instruct, turkish-chat-sft-v4, tohum-tr-talimat, nafie-sft-v1, turkish-reasoning-distilled-sft, EuroMultiSynth-Instruct, Pusula-Wiki-TR, ayas-duzeltici-veri, preguntas de examenes de universidad turcos, ejercicios de conteo de letras y ortografia) y datasets multilingues en ingles (Dolci-Instruct-SFT, Apertus-v1.5-SFT-mix, OpenScience, tulu-3-sft-personas-math-grade-filtered, tulu3-personas-if-verified). Tambien se incluyen 5.050 conversaciones sinteticas generadas por la version anterior del propio modelo, con verificacion automatica de respuestas de matematicas y ciencia.

El entrenamiento se realiza durante 2 epocas sobre este conjunto, seguido de una fase de DPO con 1.364 pares de preferencias. Parte del material (Pusula-Wiki-TR) fue generado a partir de pasajes de Wikipedia en turco con DeepSeek-V4.1-Flash como modelo generador de respuestas. No se documentan innovaciones arquitectonicas propias, decodificacion especulativa ni tecnicas de atencion lineal; el modelo es un ajuste fino estandar con SFT + DPO.

## Capacidades

- Generacion de texto conversacional en turco con formato de chat instructivo.
- Razonamiento de cadena de pensamiento (los datos de entrenamiento incluyen Turkish-CoT-Instruct-Dataset y turkish-reasoning-distilled-sft).
- Matematicas escolares y resolucion de problemas tipo examen turco TYT/AYT.
- Instrucciones con formato verificable (IFEval-TR evaluado en la model card).
- Conocimiento enciclopedico general en turco a partir de Wikipedia (Pusula-Wiki-TR).
- Correccion ortografica y de escritura (dataset ayas-duzeltici-veri y ejercicios de conteo de letras).
- Conversaciones multiturno (aproximadamente un 6 % del dataset SFT).
- No se documenta soporte de tool calling, function calling, uso de agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente conversacional en turco para atencion al cliente: el modelo esta entrenado sobre conversaciones multiturno y puede mantener diálogos con formato de chat; la longitud de contexto no se especifica, por lo que conviene limitar el historial hasta validar la ventana real.
- Generacion de respuestas a preguntas academicas tipo examen de acceso a la universidad turca (TYT/AYT): el dataset contiene preguntas reales de este tipo y el modelo esta evaluado en GSM8K-TR y TurkishMMLU.
- Correccion ortografica y de estilo en textos turcos: se entreno especificamente con datos de correccion (ayas-duzeltici-veri) y ejercicios de conteo de letras.
- Resolucion de problemas matematicos paso a paso en turco: combina datos CoT y datasets de matematicas con verificacion automatica.
- Sistemas de pregunta-respuesta sobre conocimiento enciclopedico en turco: se incluyo Pusula-Wiki-TR con pasajes de Wikipedia, adecuado para tareas de QA factual en turco.
- Asistente de instrucciones estructuradas en produccion (IFEval-TR): utiles para pipelines que exigen respuestas conformes a formatos (listas, JSON, longitudes maximas) en turco.
- Prototipado de aplicaciones de chat en turco desplegables con vLLM o TGI: el modelo esta etiquetado con text-generation-inference y endpoints_compatible en el Hub.

## Benchmarks y rendimiento

La model card publica resultados medidos con lm-evaluation-harness y vLLM, con decodificacion greedy, sin ejemplos (zero-shot) y cada modelo con su propia plantilla de chat. Los modelos comparados son todos ajustes en turco sobre la misma base Bilge-9B.

| Test | Mert-Bilge/Kivilcim | Bilge-Talimat | SBC-Instruct | Tigin | KTS-Sohbet |
|---|---:|---:|---:|---:|---:|
| ARC-TR | 75,5 | 74,1 | 72,0 | 71,7 | 72,5 |
| HellaSwag-TR | 75,3 | 71,9 | 70,9 | 72,2 | 70,5 |
| PIQA-TR | 71,8 | 69,9 | 71,3 | 66,5 | 69,0 |
| TurkishMMLU | 46,4 | 42,9 | 40,6 | 43,8 | 40,1 |
| Global-MMLU-TR | 52,7 | 52,6 | 49,9 | 50,6 | 50,4 |
| GSM8K-TR | 73,9 | 70,2 | 71,4 | 67,9 | 67,4 |
| IFEval-TR | 51,7 | 44,3 | 41,1 | 35,4 | 35,1 |

Notas de la model card: SBC-Instruct se midio con el modo de pensamiento desactivado; el resto, con su configuracion por defecto. No se publican resultados para HumanEval ni para benchmarks multilingues fuera de los indicados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Por el tamano (9B en pesos safetensors, repo de 90,3 GB en bf16/fp32 con multiplicidad de ficheros), en bf16 cabe aproximadamente en una GPU de 24 GB (RTX 3090/4090) solo con cuantizacion 8 bits o inferiores; en 16 bits completos son necesarios en torno a 18-20 GB solo para pesos, lo que tambien permite RTX 4090 de 24 GB en precision bf16 con margen limitado.
- GPU recomendadas: A100 40GB, H100 80GB, L40S 48GB para despliegue en produccion en bf16; RTX 4090 24GB y RTX 3090 24GB para prototipado en bf16 con margen ajustado.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24GB) en bf16 con contexto corto, o en GPUs de 12-16 GB si se dispone de cuantizaciones GGUF/AWQ (no publicadas por el autor en la informacion disponible).
- Opciones de despliegue: el autor ha evaluado con vLLM; el modelo esta etiquetado como endpoints_compatible y text-generation-inference, por lo que es compatible con TGI. Olama y llama.cpp no se mencionan explicitamente, pero despues de convertir a GGUF serian viables (conversion no publicada por el autor).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Todos los modelos de la comparativa son ajustes de tipo instruct en turco sobre la misma base Bilge-9B-Base de TUBITAK BILGEM, por lo que la arquitectura, tamano (aproximadamente 9B) y licencia son comparables.

| Modelo | Base | Tamano | Contexto | Licencia | TurkishMMLU | GSM8K-TR | IFEval-TR | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| Mert-Bilge-9B-Instruct-TR | Bilge-9B-Base | 9,03B | No disponible | Bilge Community 1.0 | 46,4 | 73,9 | 51,7 | Hugging Face |
| Bilge-9B-Talimat | Bilge-9B-Base | ~9B | No disponible | Bilge Community 1.0 | 42,9 | 70,2 | 44,3 | Hugging Face |
| SBC-Bilge-9B-Instruct | Bilge-9B-Base | ~9B | No disponible | Bilge Community 1.0 | 40,6 | 71,4 | 41,1 | Hugging Face |
| Tigin-9B-Instruct | Bilge-9B-Base | ~9B | No disponible | Bilge Community 1.0 | 43,8 | 67,9 | 35,4 | Hugging Face |
| KTS-Bilge-9B-Sohbet | Bilge-9B-Base | ~9B | No disponible | Bilge Community 1.0 | 40,1 | 67,4 | 35,1 | Hugging Face |

Mert-Bilge supera a los cuatro modelos comparados en todas las tareas listadas, con mayor ventaja en IFEval-TR (51,7 frente a 44,3 del siguiente) y en Global-MMLU-TR muy ajustado con Bilge-Talimat (52,7 frente a 52,6).

## Limitaciones y advertencias

- Idioma: el modelo esta entrenado y evaluado exclusivamente en turco; no hay evidencia de rendimiento fiable en castellano u otros idiomas.
- Sesgos: el dataset proviene en gran parte de Wikipedia en turco, foros/chat turcos y conjuntos sinteticos generados por modelos (DeepSeek-V4.1-Flash y la propia version anterior), por lo que pueden heredar sesgos de esas fuentes; no se documentan analisis de sesgo.
- Riesgo de alucinacion: en tareas factuales abiertas no hay evaluacion mas alla de TurkishMMLU y Global-MMLU-TR; las respuestas sobre conocimiento especifico en turco (Wikipedia o currículo escolar) deben verificarse.
- Datos sinteticos: 5.050 conversaciones provienen de auto-generacion del modelo anterior con verificacion automatica parcial, lo que puede introducir errores sistematicos en dominios no cubiertos por el filtro automatico.
- Restricciones de licencia: licencia bilge-community-1.0 derivada del modelo base BILGEM; el autor indica que el modelo es independiente de TUBITAK y TUBITAK BILGEM, pero no se detallan en la informacion disponible las condiciones exactas de uso comercial, atribucion ni redistribucion de la licencia comunitaria; hay que leer el fichero LICENSE del repositorio antes de desplegar en produccion.
- Modo de pensamiento: la model card compara SBC-Instruct con el modo de pensamiento desactivado, pero no documenta explicitamente si este modelo tiene un modo de pensamiento activado por defecto ni como controlarlo (las etiquetas think no aparecen en la informacion disponible).
- Ventana de contexto: la longitud no se publica; funciones que dependan de contextos largos (RAG con muchos documentos, historiales extensos) deben validarse empiricamente.
- Tamano del repositorio: 90,3 GB, lo que sugiere multiple precisiones o ficheros duplicados en safetensors; antes de descargar el repo completo conviene revisar las variantes disponibles.
- Fecha: creado el 2026-12-11 y actualizado el 2026-12-23; el modelo es muy reciente y no tiene todavia validacion independiente amplia (2.029 descargas y 12 likes en el momento de redactar la ficha).

## Enlaces

- Modelo: https://huggingface.co/merterbak/Mert-Bilge-9B-Instruct-TR
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia del base: https://bilge.gov.tr/license
- Modelo hermano (Kivilcim): https://huggingface.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR
- Dataset Gokada-Instruct-TR: https://huggingface.co/datasets/merterbak/Gokada-Instruct-TR
- Dataset Pusula-Wiki-TR: https://huggingface.co/datasets/merterbak/Pusula-Wiki-TR
- Comparados: https://huggingface.co/DenizDius/Bilge-9B-Talimat, https://huggingface.co/semihbceylan/SBC-Bilge-9B-Instruct, https://huggingface.co/OrkhonAI/Tigin-9B-Instruct, https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet
- Datasets principales: https://huggingface.co/datasets/openeurollm/EuroMultiSynth-Instruct-decontaminated-v0.1, https://huggingface.co/datasets/zonay/turkish-instruct-50k, https://huggingface.co/datasets/cisimcik/turkish-chat-max-25k, https://huggingface.co/datasets/nafie-ai/nafie-sft-v1, https://huggingface.co/datasets/egenksban10/tohum-tr-talimat, https://huggingface.co/datasets/AlicanKiraz0/Turkce-Atlas-Instruct, https://huggingface.co/datasets/barandinho/turkish-reasoning-distilled-sft, https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4, https://huggingface.co/datasets/allenai/Dolci-Instruct-SFT, https://huggingface.co/datasets/yusselseelim/ayas-duzeltici-veri, https://huggingface.co/datasets/swiss-ai/Apertus-v1.5-SFT-mix, https://huggingface.co/datasets/zontroy/matematik-ai-qa-tr-tyt, https://huggingface.co/datasets/zontroy/matematik-ai-qa-tr-ayt, https://huggingface.co/datasets/AlicanKiraz0/Turkish-CoT-Instruct-Dataset, https://huggingface.co/datasets/yeniguno/turkish-university-entrance-exam-questions, https://huggingface.co/datasets/nvidia/OpenScience, https://huggingface.co/datasets/EinicherAI/tulu3-personas-if-verified, https://huggingface.co/datasets/allenai/tulu-3-sft-personas-math-grade-filtered
