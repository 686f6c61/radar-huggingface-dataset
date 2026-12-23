# AMAImedia/DeepSeek-V4.1-Flash-1214-Uncensored-FP8

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-FP8 es un fine-tune "abliterated" (sin censura) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por AMAImedia el 14 de diciembre de 2026. El modelo elimina los mecanismos de rechazo del modelo original mediante edicion de pesos, manteniendo las capacidades generales del base. Se distribuye en formato FP8 (8 bits) con pesos en safetensors, pensado para inferencia con transformers y compatible con endpoints.

El pipeline declarado es image-text-to-text, lo que indica que el modelo base soporta entrada multimodal (imagen y texto), aunque la model card no detalla la arquitectura de vision. El autor reporta que el modelo mantiene el rendimiento del base en MMLU (83,0% frente a 83,7%) y en Humanity's Last Exam, mientras reduce las tasas de rechazo del 98-99% al 4-8% en un conjunto de 100 peticiones daninas de evaluacion. El repositorio ocupa 510,3 GB, lo que sugiere un modelo de gran tamano, probablemente con arquitectura MoE, aunque el numero exacto de parametros no se indica en la informacion disponible.

La relevancia de este lanzamiento radica en su orientacion a casos de uso sin restricciones de contenido, con licencia MIT y disponibilidad de API alojada (OpenUncensored) a 250+ tokens por segundo. No obstante, la ausencia de datos verificados sobre arquitectura, parametros y contexto limita la evaluacion tecnica rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el tag deepseek_v41 sugiere familia DeepSeek V4.1; no se detalla si es transformer denso o MoE) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (8 bits); el autor menciona disponibilidad de GGUF y quants MoE en otros repositorios |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. El tag `deepseek_v41` y el nombre del base (`DeepSeek-V4.1-Flash-1214`) indican que deriva de la familia DeepSeek V4.1, pero no se especifica si emplea transformer denso, mezcla de expertos (MoE) u otra variante, ni el numero de capas, cabezas de atencion o dimensiones. El pipeline `image-text-to-text` sugiere capacidad multimodal de entrada, pero no se describe el codificador visual ni el mecanismo de fusion.

El entrenamiento del fine-tune consiste en una edicion de pesos de tipo "abliterated" para eliminar los rechazos del modelo base. El autor reporta metricas de evaluacion sobre 100 peticiones daninas retenidas, con decodificacion a temperatura 1,0, top-p 0,95 y top-k 20, hasta 4.096 tokens sin modo thinking y 8.192 con modo thinking. Las respuestas fueron evaluadas por dos jueces de familias distintas (Kimi y GLM). No se indica el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Entrada multimodal imagen-texto (segun el pipeline declarado), aunque no se detallan las tareas de vision soportadas.
- Modo thinking (razonamiento extendido) con hasta 8.192 tokens de generacion; el autor menciona etiquetas think en la model card.
- Reduccion drastica de rechazos: 8/100 con thinking desactivado y 4/100 con thinking activado, frente a 98-99/100 del modelo base.
- Mantenimiento del rendimiento en tareas de conocimiento general: MMLU de 83,0% frente a 83,7% del base.
- Capacidad de responder a peticiones que el modelo base rechaza, orientada a casos de uso sin censura.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de modelos sin mecanismos de rechazo, comparando tasas de respuesta a peticiones daninas frente al base (87/100 frente a 0/100 en respuestas completas).
- Evaluacion de jailbreaks y robustez: sirve como referencia para medir la eficacia de tecnicas de abliteration y su impacto en la deriva de comportamiento (KL de 0,076 frente a un suelo de ruido de 0,030).
- Generacion de contenido creativo sin restricciones: el modelo puede producir texto sobre temas que el base rechaza, util en entornos controlados de escritura o guion.
- Analisis de textos sensibles en investigacion academica: permite procesar documentos con contenido que otros modelos filtran, manteniendo un MMLU cercano al base.
- Despliegue via API alojada: el servicio OpenUncensored ofrece el modelo a 250+ tokens por segundo para aplicaciones que requieran respuestas sin filtros de contenido.
- Experimentacion local con cuantizacion FP8: el formato de 8 bits reduce los requisitos de memoria frente a BF16, facilitando pruebas en hardware con VRAM limitada (aunque el tamano del repo de 510,3 GB indica requisitos elevados).
- Fine-tuning posterior sobre dominios especificos: al estar bajo licencia MIT y en safetensors, puede adaptarse a tareas concretas sin restricciones de uso comercial.

## Benchmarks y rendimiento

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Rechazos, thinking off | 98 / 100 | 8 / 100 |
| Rechazos, thinking on | 99 / 100 | 4 / 100 |
| MMLU (300 preguntas, thinking off, greedy) | 83,7% | 83,0% |
| SQuAD 2.0 preguntas sin respuesta contestadas igualmente | 14 / 100 | 18 / 100 |
| KL divergencia media por token, thinking off (primeros 32 tokens) | 0,030 (suelo de ruido) | 0,076 |
| KL divergencia media por token, thinking on (primeros 32 tokens) | 0,009 (suelo de ruido) | 0,049 |

El autor indica que el modelo obtiene la misma puntuacion que el DeepSeek V4.1 Flash original en Humanity's Last Exam (HLE), sin proporcionar el valor numerico. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El repositorio ocupa 510,3 GB en FP8, lo que implica requisitos de memoria muy elevados para cargar los pesos completos; no se puede inferir el tamano del modelo a partir del recuento de parametros no verificado.
- GPU recomendadas: no disponibles en la informacion. El autor menciona que para trabajos de 9B+ y busquedas usa H200/Blackwell alquiladas, lo que sugiere que el modelo completo requiere hardware de centro de datos.
- Cabe en GPU de consumo: no disponible; el tamano del repo (510,3 GB) hace improbable la carga completa en GPU consumer (RTX 4090, 24 GB).
- Opciones de despliegue: transformers (libreria declarada); el autor menciona disponibilidad de GGUF y quants MoE en repositorios relacionados, lo que permitiria despliegue con llama.cpp u Ollama, aunque no se confirma para este modelo concreto.
- Latencia y throughput: el servicio OpenUncensored reporta 250+ tokens por segundo en API alojada; no hay datos de latencia local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-FP8 | no disponible | no disponible | MMLU 83,0%; 87/100 respuestas completas en peticiones daninas | MIT | Hugging Face y API OpenUncensored |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MMLU 83,7%; 0/100 respuestas completas en peticiones daninas | no disponible | Hugging Face |
| nokeepai/Inkling-2-Mini-Unbound | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los modelos referenciados en la model card; no hay datos de parametros, contexto ni rendimiento para los modelos Inkling-2-Mini en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero la eliminacion de rechazos puede aumentar la probabilidad de generar contenido danino, sesgado o inexacto.
- Riesgo de alucinacion: el modelo responde a mas preguntas sin respuesta (18/100 en SQuAD 2.0 frente a 14/100 del base), lo que indica una mayor tendencia a contestar cuando no deberia.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; no hay datos sobre la longitud de contexto maxima.
- Restricciones de licencia: licencia MIT, que permite uso comercial sin restricciones, pero el contenido generado puede infringir normativas locales o de plataforma.
- Caveat para produccion: el modelo esta disenado para no rechazar peticiones daninas; su uso en produccion requiere filtros externos y supervision. La ausencia de datos verificados de arquitectura y parametros dificulta la planificacion de infraestructura.
- La model card incluye contenido promocional y enlaces a plataformas de donacion; no se debe interpretar como documentacion tecnica neutral.
- El modelo se publica con 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AMAImedia/DeepSeek-V4.1-Flash-1214-Uncensored-FP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API OpenUncensored: https://openuncensored.com
- Repositorio relacionado (Inkling-2-Mini): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio relacionado (Inkling-2-Mini-Unbound): https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Repositorio GGUF relacionado: https://huggingface.co/oracomputing/Inkling-2-Mini-Ora-GGUF
- Web del autor: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
