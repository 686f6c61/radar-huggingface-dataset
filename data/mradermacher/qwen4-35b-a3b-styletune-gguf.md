# mradermacher/Qwen4-35B-A3B-StyleTune-GGUF

## Resumen

Qwen4-35B-A3B-StyleTune es un ajuste fino (style-tune) del modelo Qwen4-35B-A3B, una arquitectura Mixture of Experts (MoE) de la familia Qwen4. El ajuste ha sido desarrollado por Gryphe, conocido en la comunidad por sus finetunes orientados a escritura creativa y roleplay, y esta version concreta ha sido cuantizada a GGUF por mradermacher para facilitar su despliegue en entornos con recursos limitados. El modelo esta orientado a generacion conversacional, escritura creativa y roleplay, manteniendo las capacidades instruct del modelo base.

El modelo declara 56.376.690.560 parametros totales en safetensors, aunque su denominacion comercial "35B-A3B" sugiere 35 mil millones de parametros totales con aproximadamente 3 mil millones activos por token, una configuracion MoE tipica de la familia Qwen. Esta discrepancia entre el nombre y el recuento real de parametros debe tenerse en cuenta al planificar el despliegue. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que combina un modelo MoE de gran tamano con cuantizaciones GGUF listas para usar en llama.cpp y Ollama, ademas de incluir un proyector multimodal (mmproj) que sugiere capacidades de vision. El repo ocupa 413 GB e incluye 12 cuantizaciones distintas, desde Q2_K hasta Q8_0, lo que permite ajustar el equilibrio entre calidad y requisitos de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer (presuntamente, segun nomenclatura Qwen4) |
| Parametros totales | 56.376.690.560 (safetensors); nombre comercial indica 35B |
| Parametros activos | aproximadamente 3B (segun nomenclatura "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16, mas variantes i1 (imatrix) en repo separado |
| Idiomas soportados | en (segun model card); resto no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es Gryphe/Qwen4-35B-A3B-StyleTune, un finetune de estilo sobre Qwen4-35B-A3B. La nomenclatura "A3B" indica una arquitectura Mixture of Experts con aproximadamente 3 mil millones de parametros activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano total. El recuento real de parametros en safetensors (56,4B) es superior al que sugiere el nombre comercial, algo habitual cuando se incluyen embeddings y capas auxiliares en el conteo total.

El entrenamiento especifico del style-tune (datos, numero de tokens, uso de RLHF/DPO) no esta documentado en la informacion disponible. Los tags indican orientacion a conversacion, instruct, roleplay, escritura creativa y style-tune, lo que sugiere un ajuste supervisado sobre datos de dialogo y narrativa. La presencia de archivos mmproj (multi-modal supplement) indica que el modelo base incorpora un proyector para entrada de imagenes, aunque la model card no detalla la arquitectura de vision.

## Capacidades

- Generacion de texto conversacional multi-turno, con enfasis en estilo narrativo y creativo.
- Roleplay y escritura creativa: el ajuste style-tune esta especificamente orientado a estos usos.
- Modo instruct: responde a instrucciones directas segun los tags del modelo.
- Capacidades multimodales: la presencia de archivos mmproj sugiere soporte de entrada de imagenes (vision), aunque no se detalla en la model card.
- Idiomas: la model card declara unicamente ingles ("en"); el soporte multilingue no esta confirmado.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay y narrativa interactiva: el ajuste style-tune esta disenado para mantener personajes y tono narrativo coherente en conversaciones largas, adecuado para videojuegos de texto y plataformas de ficcion interactiva.
- Escritura creativa asistida: generacion de borradores de relatos, dialogos y descripciones con estilo controlado, aprovechando el finetune sobre datos narrativos.
- Chatbot de entretenimiento: conversaciones abiertas con personalidad definida, donde el modelo mantiene registro y estilo a lo largo de multiples turnos.
- Generacion de contenido para comunidades de rol: respuesta a prompts de personaje con consistencia estilistica, desplegable en Ollama o llama.cpp con cuantizaciones Q4_K_M para hardware de consumo.
- Prototipado de asistentes conversacionales: gracias a la licencia Apache 2.0 y a las cuantizaciones GGUF, se puede integrar en pipelines de desarrollo sin coste de licencia y desplegar en estaciones de trabajo con GPU consumer.
- Investigacion sobre estilo y alineacion: comparar el comportamiento del style-tune frente al modelo base Qwen4-35B-A3B para estudiar como el ajuste de estilo afecta a la coherencia y la fidelidad instruct.
- Analisis multimodal experimental: si se carga junto con el proyector mmproj, puede emplearse para experimentar con descripcion de imagenes en contextos narrativos, aunque la documentacion es escasa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: aproximadamente 25,7 GB.
  - Q3_K_M: aproximadamente 29,6 GB.
  - Q4_K_M: aproximadamente 36,7 GB (recomendado por el autor).
  - Q5_K_M: aproximadamente 41,6 GB.
  - Q6_K: aproximadamente 51,8 GB.
  - Q8_0: aproximadamente 60,4 GB.
  - Sumar aproximadamente 0,7-1,0 GB si se usa el proyector multimodal mmproj.
- GPU recomendadas: A100 80 GB o H100 para cuantizaciones altas (Q6_K, Q8_0) con contexto largo; A100 40 GB o RTX 6000 Ada para Q4_K_M; configuraciones multi-GPU para Q5 en adelante.
- GPU consumer: Q4_K_S (35,3 GB) y Q4_K_M (36,7 GB) no caben en una RTX 4090 (24 GB) ni en una RTX 3090 (24 GB) en una sola GPU. Requieren configuracion multi-GPU o offloading parcial a RAM del sistema, con la consiguiente penalizacion de velocidad. Las cuantizaciones Q2_K y Q3_K_S (25,7-27,9 GB) siguen sin caber en 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (koboldcpp, LM Studio). El tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles. Al ser MoE con aproximadamente 3B parametros activos, el throughput por token deberia ser notablemente superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-StyleTune (este) | 56,4B (safetensors) | aprox. 3B | no disponible | Apache 2.0 | GGUF | Finetune de estilo/roleplay |
| Gryphe/Qwen4-35B-A3B-StyleTune (base) | 56,4B | aprox. 3B | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| Qwen4-35B-A3B (modelo base original) | aprox. 35B | aprox. 3B | no disponible | no disponible | no disponible | Modelo instruct generalista |
| mradermacher/Qwen4-35B-A3B-StyleTune-i1-GGUF | 56,4B | aprox. 3B | no disponible | Apache 2.0 | GGUF (imatrix) | Variante con cuantizaciones ponderadas |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada; las alternativas listadas pertenecen a la misma familia.

## Limitaciones y advertencias

- El ajuste style-tune prioriza estilo y creatividad sobre fidelidad instruct; puede desviarse de instrucciones estrictas o producir respuestas menos precisas en tareas tecnicas.
- Riesgo de alucinacion inherente a los modelos generativos, potencialmente acentuado en roleplay y narrativa donde la coherencia estilistica prima sobre la veracidad.
- Idiomas: la model card solo declara ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin verificar experimentalmente el limite real.
- Discrepancia entre el nombre comercial (35B) y los parametros reales (56,4B): los requisitos de VRAM deben calcularse sobre el recuento real, no sobre el nombre.
- Las cuantizaciones Q2_K y Q3_K reducen la calidad de forma notable; el autor recomienda Q4_K_M o superior para uso en produccion.
- El repo ocupa 413 GB; la descarga completa no es practica, conviene descargar solo la cuantizacion necesaria.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener terminos adicionales que conviene revisar antes de desplegar en produccion.
- No hay informacion sobre sesgos especificos del finetune; se heredan los del modelo base, no documentados aqui.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-StyleTune-GGUF
- Modelo base (style-tune): https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-StyleTune-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-StyleTune-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
