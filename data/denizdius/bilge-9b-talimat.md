# DenizDius/Bilge-9B-Talimat

## Resumen

Bilge-9B-Talimat es un ajuste fino de tipo instrucción y conversación sobre el modelo base BILGEM-AI/Bilge-9B-base, desarrollado por el usuario DenizDius (Deniz) como una iniciativa comunitaria independiente, no oficial de TÜBİTAK ni de TÜBİTAK BİLGEM. El modelo tiene 9.031.693.312 parámetros y está orientado al turco como idioma principal, con soporte secundario de inglés. Hereda la arquitectura tipo Qwen3 del modelo base (etiquetado como `qwen3` en los metadatos del Hub) y se publica en formato safetensors con licencia `bilge-community-1.0`.

El modelo ha pasado por un pipeline de alineamiento en varias etapas: ajuste supervisado (SFT) sobre una mezcla de datasets en turco e inglés, seguido de DPO y dos rondas de GRPO. Incorpora capacidades de llamada a herramientas en formato Hermes con etiquetas `tool_call` y un modo de razonamiento opcional activado mediante el sufijo `/think` en el mensaje del usuario. La versión actual (v1.5, actualizada el 15 de diciembre de 2026) convive con la versión anterior v1.4, accesible mediante la rama `v1.4` del repositorio.

Su relevancia radica en ser uno de los pocos modelos de 9B con entrenamiento intensivo en turco que publica mediciones reproducibles frente a otros ajustes de la misma familia (KTS, Tigin, Mert), con mejoras notables en GSM8K-TR (77,6 % sin ejemplos) y TokSuite (82,8 %) respecto al modelo base y a la versión v1.4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (heredada de BILGEM-AI/Bilge-9B-base) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de vLLM usa `--max-model-len 8192`) |
| Tipos de cuantizacion | no disponible en la model card; existen versiones GGUF en repositorio separado |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base, un transformer decoder-only de 9.031 millones de parámetros con arquitectura etiquetada como `qwen3` en los metadatos del Hub. Sobre ese base se aplicó un ajuste fino completo (todos los parámetros) con una mezcla de datos centrada en turco pero con componentes en inglés. El pipeline de alineamiento documentado consta de tres fases: SFT, DPO y dos rondas de GRPO, lo que indica un entrenamiento por preferencias seguido de optimización con recompensa verificable.

Los datasets empleados en SFT son numerosos y en su mayoría en turco: AlicanKiraz0/Turkce-Atlas-Instruct, MarulAI/Marul-SFT-TR, serhatkagans/turkish-chat-sft-v4, cisimcik/turkish-chat-max-25k, AlicanKiraz0/Turkish-SFT-Dataset-v1.0, AlicanKiraz0/Turkish-CoT-Instruct-Dataset, ituperceptron/turkish-math-186k, ituperceptron/turkish-general-reasoning-28k, yeniguno/turkish-university-entrance-exam-questions, husnu/tquad2, malhajar/gsm8k-tr, BEG19/GSM8K-TR-Math-SFT, zonay/turkish-instruct-50k, egenksban10/tohum-tr-talimat y barandinho/turkish-reasoning-distilled-sft. Se complementan con datasets en inglés y multilingües como openai/gsm8k, meta-math/MetaMathQA, allenai/tulu-3-sft-mixture, HuggingFaceTB/smoltalk2, OpenCoder-LLM/opc-sft-stage2 y bigcode/self-oss-instruct-sc2-exec-filter-50k. Para la llamada a herramientas se usan bilalabic/turkish-tool-calling, atasoglu/turkish-tool-calling-10k y Tuguberk/turkish-hermes-function-calling. No se han publicado en la model card el número total de tokens de entrenamiento ni la composición exacta por fase.

La innovación técnica destacable es la combinación de DPO y dos rondas de GRPO sobre un modelo de 9B entrenado específicamente para turco, junto con un modo de razonamiento opcional que el modelo activa cuando el usuario añade `/think` al final del mensaje, produciendo contenido de razonamiento en etiquetas think antes de la respuesta final. El formato de chat es ChatML y la plantilla viene incluida en el repositorio.

## Capacidades

- Generación de texto conversacional multi-turno en turco e inglés.
- Razonamiento aritmético y matemático, con mejoras sustanciales en GSM8K-TR (77,6 % sin ejemplos) y GSM8K en inglés (74,3 % sin ejemplos).
- Razonamiento de sentido común y comprensión lectora en turco (ARC-TR, HellaSwag-TR, PIQA-TR, Belebele, INCLUDE, TokSuite, Global PIQA).
- Llamada a herramientas y function calling: con el parámetro `tools`, el modelo invoca funciones en formato Hermes dentro de etiquetas `tool_call` con payload JSON.
- Modo de razonamiento opcional: añadiendo `/think` al final del mensaje del usuario, el modelo genera razonamiento interno en etiquetas think antes de responder.
- Capacidades de agente y razonamiento multi-paso, habilitadas por la combinación de tool calling y modo think.
- Capacidades multilingües limitadas a turco e inglés.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Atención al cliente en turco: el modelo gestiona conversaciones multi-turno con formato ChatML y responde con `temperature=0.6` y `top_p=0.9`. Su entrenamiento en datasets conversacionales turcos (Marul-SFT-TR, turkish-chat-sft-v4, turkish-chat-max-25k) lo hace adecuado para asistentes de soporte en ese idioma.
- Asistente matemático educativo en turco: con GSM8K-TR en 77,6 % sin ejemplos, puede resolver problemas aritméticos escolares y de exámenes de acceso a la universidad (dataset yeniguno/turkish-university-entrance-exam-questions).
- Integración en pipelines con function calling: el soporte de tool calling en formato Hermes permite conectar el modelo a APIs externas, bases de datos o servicios internos mediante el parámetro `tools`, útil en agentes de automatización de tareas.
- Generación de código asistida: los datasets OpenCoder-LLM/opc-sft-stage2 y bigcode/self-oss-instruct-sc2-exec-filter-50k aportan capacidad de generación de código, aprovechable en asistentes de programación en turco o inglés.
- Razonamiento con modo think para tareas complejas: activando `/think`, el modelo produce una cadena de razonamiento antes de la respuesta, útil en depuración de problemas lógicos, análisis de casos o explicaciones paso a paso.
- Servicio de inferencia con vLLM y API compatible con OpenAI: el modelo se sirve con `vllm serve DenizDius/Bilge-9B-Talimat --dtype bfloat16 --max-model-len 8192` y expone un endpoint compatible con el cliente OpenAI, lo que facilita su integración en aplicaciones existentes.
- Evaluación comparativa de modelos en turco: por su publicación de mediciones reproducibles frente a KTS, Tigin y Mert, sirve como referencia para equipos que investigan ajustes de la familia Bilge en turco.

## Benchmarks y rendimiento

Los resultados publicados en la model card son porcentajes, con medias ± desviación estándar sobre 10 ejecuciones en las filas de generación. Todos los modelos se midieron con el mismo script sobre vLLM 0.28.0 en bf16.

| Medición | Bilge-9B-base | Bilge-9B-Talimat | v1.4 | KTS | Tigin | Mert |
|---|---|---|---|---|---|---|
| ARC-TR | 9,2 ± 0,7 | 71,6 ± 0,7 | 70,5 ± 0,8 | 70,2 ± 1,1 | 47,8 ± 1,0 | 58,7 ± 1,0 |
| HellaSwag-TR | 40,1 ± 1,1 | 67,0 ± 1,0 | 68,0 ± 1,3 | 69,6 ± 1,2 | 65,1 ± 0,9 | 68,5 ± 0,9 |
| PIQA-TR | 4,6 ± 0,4 | 73,4 ± 0,5 | 71,0 ± 0,7 | 73,8 ± 0,7 | 73,0 ± 0,8 | 72,2 ± 0,9 |
| TurkishMMLU | 18,5 ± 1,4 | 38,8 ± 1,0 | 39,7 ± 0,9 | 35,6 ± 1,1 | 12,6 ± 0,8 | 20,1 ± 0,6 |
| Belebele (turco) | 57,2 ± 0,7 | 76,1 ± 0,9 | 76,7 ± 0,9 | 74,1 ± 0,7 | 64,5 ± 0,7 | 60,4 ± 1,0 |
| INCLUDE (turco) | 39,7 ± 1,6 | 54,3 ± 1,2 | 54,9 ± 0,5 | 51,9 ± 1,4 | 42,4 ± 0,8 | 41,5 ± 1,1 |
| TokSuite (turco) | 38,2 ± 1,2 | 82,8 ± 1,1 | 85,1 ± 0,8 | 87,2 ± 0,7 | 81,3 ± 1,1 | 72,2 ± 1,4 |
| Global PIQA (turco) | 10,9 ± 2,3 | 84,2 ± 1,9 | 81,2 ± 2,7 | 81,5 ± 2,7 | 80,3 ± 2,5 | 84,4 ± 2,0 |
| MMLU (ingles, 1 de cada 3 preguntas) | 8,3 ± 0,4 | 51,3 ± 0,2 | 50,7 ± 0,4 | 51,3 ± 0,2 | 51,9 ± 0,5 | 51,0 ± 0,5 |
| GSM8K-TR, chat, sin ejemplos | 47,5 ± 1,9 | 77,6 ± 1,1 | 56,5 ± 1,1 | 61,3 ± 1,0 | 65,6 ± 0,7 | 63,6 ± 1,1 |
| GSM8K (ingles), chat, sin ejemplos | 35,4 ± 1,5 | 74,3 ± 0,9 | 64,7 ± 0,9 | 62,2 ± 0,9 | 59,9 ± 1,5 | 59,7 ± 1,6 |
| GSM8K-TR, 4 ejemplos | 57,4 ± 2,4 | 61,5 ± 2,0 | 58,7 ± 1,6 | 58,5 ± 2,5 | 54,6 ± 2,4 | 58,9 ± 2,6 |
| GSM8K (ingles), 4 ejemplos | 48,5 ± 2,8 | 55,0 ± 3,7 | 52,1 ± 2,4 | 51,5 ± 2,1 | 46,9 ± 3,2 | 52,6 ± 3,3 |

La fila de IFEval (inglés, nivel de prompt, estricto) aparece truncada en la información disponible: el valor del modelo base es 21,5 ± 1,7 y el de Bilge-9B-Talimat comienza por "4", sin que se pueda leer el resto. No se han publicado en la información disponible resultados de HumanEval, MBPP ni otros benchmarks de código.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 18 GB solo para pesos (9.031 millones de parámetros × 2 bytes), más overhead de activaciones y KV cache; el ejemplo de vLLM usa `--max-model-len 8192`.
- GPU recomendadas para bf16: A100 40 GB, H100 80 GB, L40S 48 GB o A6000 48 GB; también cabe en RTX 4090 24 GB con contexto reducido y cuantización o con `max-model-len` ajustado.
- Cabe en GPU de consumo con cuantización GGUF (repositorio Bilge-9B-Talimat-GGUF); no se detallan los niveles de cuantización disponibles en la model card.
- Opciones de despliegue: vLLM (comando documentado con `--dtype bfloat16 --max-model-len 8192`), Transformers (requiere `transformers>=5` según la model card), endpoints compatibles con OpenAI y text-generation-inference (etiqueta del Hub). Existen versiones GGUF para llama.cpp y Ollama, aunque no se documenta el procedimiento en la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bilge-9B-Talimat | 9,03B | no disponible | bilge-community-1.0 | Hugging Face (DenizDius), GGUF en repo separado |
| KTS-Bilge-9B-Sohbet | 9B (derivado de Bilge-9B) | no disponible | no disponible | Hugging Face (AlperKTS) |
| Tigin-9B-Instruct | 9B (derivado de Bilge-9B) | no disponible | no disponible | Hugging Face (OrkhonAI) |
| Mert-Bilge-9B-Instruct-TR | 9B (derivado de Bilge-9B) | no disponible | no disponible | Hugging Face (merterbak) |

En rendimiento, Bilge-9B-Talimat lidera en ARC-TR (71,6), PIQA-TR (73,4), Global PIQA (84,2) y GSM8K en ambas variantes sin ejemplos; KTS lidera en TokSuite (87,2) y HellaSwag-TR (69,6); Mert lidera ligeramente en Global PIQA (84,4) y HellaSwag-TR (68,5). En TurkishMMLU, Belebele e INCLUDE las diferencias entre Bilge-9B-Talimat y KTS son pequeñas (menos de 3 puntos). No se dispone de datos de contexto ni de licencia de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Es un trabajo comunitario independiente, no oficial de TÜBİTAK ni de TÜBİTAK BİLGEM, y no ha sido aprobado, probado ni respaldado por esas instituciones.
- La licencia `bilge-community-1.0` es de tipo `other`; las condiciones exactas de uso comercial deben consultarse en el archivo LICENSE del repositorio, no disponibles en la información proporcionada.
- El alcance lingüístico se limita a turco e inglés; el rendimiento en otros idiomas no está documentado.
- La longitud de contexto no está documentada en la model card; el ejemplo de vLLM sugiere 8192 tokens, pero no se confirma como máximo oficial.
- Los benchmarks en inglés muestran valores moderados (MMLU 51,3 % muestreando 1 de cada 3 preguntas; IFEval truncado), por lo que el modelo está optimizado para turco y no para tareas generales en inglés.
- El modo `/think` y el tool calling dependen de seguir el formato Hermes y ChatML; un formateo incorrecto del prompt puede degradar el comportamiento.
- El código de DPO y GRPO no está publicado en el repositorio de GitHub (solo el de entrenamiento de v1.4 y el de medición), lo que limita la reproducibilidad completa del pipeline.
- Riesgo de alucinación no cuantificado en la información disponible; al ser un modelo de 9B, conviene validar salidas en dominios factuales.
- La versión v1.4 sigue accesible en la rama `v1.4`; hay que fijar la revisión adecuada para reproducir resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenizDius/Bilge-9B-Talimat
- Versión GGUF: https://huggingface.co/DenizDius/Bilge-9B-Talimat-GGUF
- Rama v1.4: https://huggingface.co/DenizDius/Bilge-9B-Talimat/tree/v1.4
- Repositorio de código: https://github.com/Denizdius/bilge-9b-talimat
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- KTS-Bilge-9B-Sohbet: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet
- Tigin-9B-Instruct: https://huggingface.co/OrkhonAI/Tigin-9B-Instruct
- Mert-Bilge-9B-Instruct-TR: https://huggingface.co/merterbak/Mert-Bilge-9B-Instruct-TR
