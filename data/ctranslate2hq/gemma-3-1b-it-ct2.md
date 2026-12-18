# CTranslate2HQ/gemma-3-1b-it-ct2

## Resumen

CTranslate2HQ/gemma-3-1b-it-ct2 es la conversion a CTranslate2 del modelo google/gemma-3-1b-it, la variante de 1.000 millones de parametros de la familia Gemma 3 de Google DeepMind orientada a instrucciones. El repositorio no contiene pesos originales de PyTorch, sino un artefacto optimizado para inferencia con el motor CTranslate2, cuantizado en bfloat16, pensado para despliegues con baja latencia en CPU y GPU.

La relevancia de esta conversion radica en que permite ejecutar un modelo conversacional multilingue de 1B en entornos donde no es viable cargar el checkpoint original: servidores de traduccion, microservicios de generacion de texto, entornos sin GPU o pipelines de CTranslate2 ya existentes. El modelo base Gemma 3 1B IT esta entrenado para seguir instrucciones, mantener conversaciones multi-turno y traducir entre idiomas, aunque su tamano limita el razonamiento complejo y la generacion de codigo extensa.

Al tratarse de una cuantizacion de un modelo de terceros, la licencia y las condiciones de uso son las de Gemma, no las de CTranslate2. El repositorio ocupa 2,0 GB y se publica bajo la libreria ctranslate2 con el pipeline text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base google/gemma-3-1b-it) |
| Parametros totales | 1.000 millones (1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat16 (unica cuantizacion publicada en este repo) |
| Idiomas soportados | multilingue (sin lista cerrada en la informacion disponible) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | CTranslate2 (directorio de modelo compatible con ctranslate2.Generator); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es google/gemma-3-1b-it, un transformer decoder-only de la familia Gemma 3 de Google DeepMind. Esta conversion no modifica la arquitectura: CTranslate2 transforma los pesos a su formato interno y los almacena en bfloat16, manteniendo la tokenizacion original (se copian added_tokens.json, generation_config.json, special_tokens_map.json, tokenizer.json, tokenizer.model y tokenizer_config.json). La conversion se realizo con CTranslate2 4.9.4 y transformers 5.27.1 mediante el comando ct2-transformers-converter con --quantization bfloat16.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas especificas de la conversion mas alla del propio pipeline de CTranslate2.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat (apply_chat_template).
- Seguimiento de instrucciones en modo instruct (sufijo IT del modelo base).
- Traduccion automatica multilingue: la evaluacion publicada cubre ingles-ucraniano sobre FLORES-200.
- Soporte multilingue declarado en los tags del repositorio (language: multilingual).
- Inferencia optimizada mediante CTranslate2 con seleccion automatica de dispositivo y tipo de computo (device="auto", compute_type="auto").
- Generacion con decodificacion greedy (sampling_topk=1) y control de longitud (max_length).
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes, modo de razonamiento extendido, vision ni audio para esta conversion.

## Casos de uso

- Traduccion automatica en produccion: el modelo se evaluo en FLORES-200 en-uk con BLEU 14,98 y chrF 43,19, por lo que es adecuado para traducir texto corto y medio en servicios con requisitos de latencia bajos. El ejemplo de la model card muestra exactamente este uso con plantilla de chat.
- Microservicio de generacion de texto en CPU: al estar en formato CTranslate2 con bfloat16, puede servirse sin GPU en contenedores ligeros para tareas de resumen, reescritura o clasificacion con generacion.
- Chatbot conversacional de bajo coste: el modelo base es instruct y acepta mensajes con roles, lo que permite gestionar conversaciones multi-turno en asistencia basica o FAQ, siempre que las respuestas se validen por el riesgo de alucinacion de un modelo de 1B.
- Pipelines existentes de CTranslate2: equipos que ya usan ctranslate2.Generator (por ejemplo, para traduccion neuronal) pueden sustituir modelos NMT clasicos por este modelo generativo sin cambiar la infraestructura de inferencia.
- Generacion de borradores y autocompletado: util para sugerir frases, titulos o respuestas cortas en editores y formularios, con max_length acotado para controlar coste y latencia.
- Procesamiento por lotes (batch): la API generate_batch permite procesar varios prompts en paralelo, adecuada para tareas offline de etiquetado o generacion masiva de texto corto.
- Prototipado y evaluacion de modelos Gemma: sirve como punto de entrada rapido para probar la familia Gemma 3 en entornos con recursos limitados antes de escalar a variantes mayores.

## Benchmarks y rendimiento

La unica evaluacion publicada en la informacion disponible es la traduccion FLORES-200 devtest, direccion en-uk, primeras 400 frases, decodificacion greedy:

| Benchmark | Metrica | Resultado |
|---|---|---|
| FLORES-200 devtest (en-uk, 400 frases, greedy) | BLEU | 14,98 |
| FLORES-200 devtest (en-uk, 400 frases, greedy) | chrF | 43,19 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar para esta conversion.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,0 GB en bfloat16; en GPU se requiere aproximadamente esa cantidad mas el overhead de runtime de CTranslate2 (del orden de 2-3 GB en total). En CPU el consumo es de RAM, no de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente por tamano; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, por el tamano de 1B en bfloat16; no se detallan modelos concretos en la informacion disponible.
- Opciones de despliegue: CTranslate2 (ctranslate2.Generator) es el motor nativo del repositorio; no se documentan conversiones a vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CTranslate2HQ/gemma-3-1b-it-ct2 | 1B | no disponible | CTranslate2 (bfloat16) | gemma | Hugging Face, 0 descargas, 0 likes |
| google/gemma-3-1b-it | 1B | no disponible en la informacion | safetensors (checkpoint original) | gemma | Hugging Face (modelo base referenciado) |
| Otras alternativas de 1B | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar la conversion con su modelo base google/gemma-3-1b-it: misma arquitectura y parametros, pero distinto formato (CTranslate2 frente al checkpoint original) y misma licencia Gemma. No se dispone de datos de rendimiento de terceros para una comparativa mas amplia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo de 1B entrenado con datos web, es esperable que herede sesgos del corpus, pero no hay datos publicados aqui.
- Riesgo de alucinacion: un modelo de 1.000 millones de parametros tiene capacidad limitada de razonamiento y verificacion factual; conviene validar sus salidas en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica en la informacion disponible; los idiomas soportados se declaran solo como "multilingual" sin lista cerrada, y la evaluacion publicada cubre unicamente en-uk.
- Restricciones de licencia: la licencia es gemma (Gemma Terms of Use); el uso comercial esta sujeto a dichos terminos, que se aplican a esta conversion igual que al modelo base. Deben revisarse antes de desplegar en produccion.
- Caveat de conversion: los pesos estan en bfloat16, no en cuantizacion de menor precision; no se ofrecen variantes int8 o int4 en este repositorio, lo que limita el ahorro de memoria en CPU.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- Compatibilidad de runtime: requiere CTranslate2 (version de referencia 4.9.4) y transformers 5.27.1; versiones distintas pueden no cargar el modelo correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CTranslate2HQ/gemma-3-1b-it-ct2
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- CTranslate2 (GitHub): https://github.com/OpenNMT/CTranslate2
